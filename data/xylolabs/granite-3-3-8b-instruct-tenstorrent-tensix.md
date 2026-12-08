# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix` es una cuantización del modelo `ibm-granite/granite-3.3-8b-instruct` de IBM, publicada por Xylolabs, orientada específicamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que preserva las capacidades del modelo base y las adapta al formato de bloque de coma flotante `bfloat8_b` que consumen los núcleos Tensix a través de las pilas `tt-metal`, `ttnn` y `tt-forge`.

El modelo base es un transformer denso de 8.000 millones de parámetros con capacidades de instrucción, tool calling y razonamiento multilingüe, publicado por IBM bajo licencia Apache 2.0. La versión de Xylolabs aplica cuantización de bloque en las capas de atención y MLP (manteniendo el resto en bf16), lo que reduce el peso empaquetado a 8,871 GB frente a los aproximadamente 16 GB en bf16, con una divergencia media de KL de 0,00262 respecto a la referencia bf16.

Su relevancia radica en que habilita el despliegue de un modelo de 8B en hardware de inferencia no-GPU (las NPU de Tenstorrent), un nicho en crecimiento para entornos de borde y centros de datos con requisitos de eficiencia energética. Es una pieza de infraestructura más que un modelo de propósito general: su utilidad depende de disponer de hardware Tensix y de las herramientas de empaquetado y verificación incluidas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.3-8b-instruct); pesos cuantizados en formato de bloque bfloat8_b para Tensix |
| Parametros totales | 8.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP; resto en bf16); el repositorio incluye referencias a bfp4 en scripts, pero el artefacto publicado es bfp8 |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json`), carpeta `bfp8/`; scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `ibm-granite/granite-3.3-8b-instruct`, un transformer denso decoder-only de 8B parámetros con post-entrenamiento orientado a instrucciones. Esta ficha no dispone de los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada, por lo que no se detallan aquí.

La contribución específica de esta publicación es el proceso de cuantización: se aplica cuantización de bloque en coma flotante (`bfloat8_b`) a las matrices de atención y MLP, dejando el resto de tensores en bf16. El resultado se empaqueta en el layout `TILE_LAYOUT` de `ttnn` y se verifica mediante un round-trip a `torch` que comprueba igualdad exacta tras la conversión. La evaluación de calidad se realiza mediante divergencia KL sobre 15.840 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. El valor reportado (0,00262) queda muy por debajo de ese umbral.

## Capacidades

- Generación de texto e instrucciones en el mismo rango de capacidades que el modelo base granite-3.3-8b-instruct.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Tool calling y function calling: heredado del modelo base, que lo soporta de forma nativa.
- Razonamiento multi-paso y uso como agente: capacidad del modelo base, no verificada específicamente en esta cuantización.
- Capacidades multilingües: el modelo base es multilingüe; la evaluación de esta cuantización cubre inglés y coreano.
- Ejecución sobre NPU Tensix mediante `ttnn` y `tt-metal`, con empaquetado de matrices en `TILE_LAYOUT` y memoria DRAM del dispositivo.
- Verificación de integridad de pesos mediante `verify_grid.py` y round-trip opcional con `--device`.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar un modelo de 8B en NPU Wormhole o Blackhole sin GPU, usando los scripts de empaquetado incluidos para cargar las matrices en `ttnn`.
- Inferencia de borde con eficiencia energética: en entornos donde el consumo es crítico, las NPU Tensix ofrecen una alternativa a GPU; el modelo cuantizado a BFP8 reduce el peso a 8,871 GB, lo que facilita su residencia en memoria del dispositivo.
- Asistentes conversacionales autoalojados: la plantilla de chat y el soporte multi-turno del modelo base permiten integrarlo en servicios de atención al cliente o asistentes internos sobre infraestructura Tensix.
- Pipelines de generación de código asistida: el modelo base soporta tool calling; esta cuantización puede integrarse en flujos de CI/CD que ya dispongan de NPU Tensix para tareas de generación y revisión de código.
- Procesamiento de documentación en inglés y coreano: la evaluación KL cubre ambos idiomas, lo que respalda su uso en tareas de resumen o extracción sobre corpus en esas lenguas.
- Investigación en cuantización de bloque: el repositorio y los scripts asociados sirven como referencia para estudiar el impacto de BFP8 en la calidad de un modelo de 8B, con métricas KL reproducibles.
- Prototipado de agentes con herramientas: al conservar las capacidades del modelo base, puede usarse como backend de agentes en entornos de laboratorio con hardware Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP8) | 8,871 GB |
| KL media vs BF16 | 0,00262 |
| Cobertura de la evaluacion KL | 15.840 posiciones (WikiText-2 test, Wikipedia en coreano), texto plano y plantilla de chat |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` para la comparación completa, pero los valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPU convencional, aunque la carga en `transformers` con `device_map="auto"` es posible para inspección.
- VRAM/RAM estimada: el peso empaquetado es de 8,871 GB; en bf16 completo rondaría los 16 GB. En NPU, la residencia depende de la DRAM del dispositivo Tensix.
- GPU recomendadas: no aplica como objetivo principal; para la ruta `transformers` se necesitaría una GPU con al menos ~16 GB para bf16.
- Cabe en GPU de consumo: sí, en el rango de 16 GB o superior si se usa la ruta `transformers`, pero el diseño está orientado a NPU.
- Opciones de despliegue: `ttnn`/`tt-metal` sobre Tensix (ruta principal), `transformers` con `AutoModelForCausalLM` (ruta de inspección), scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / destino |
|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tenstorrent-Tensix | 8B | No disponible | Apache 2.0 | BFP8 para Tensix |
| ibm-granite/granite-3.3-8b-instruct | 8B | No disponible | Apache 2.0 | safetensors bf16, GPU/CPU |
| Cuantizaciones GGUF Q4_K_M del mismo base | 8B | No disponible | Apache 2.0 | GGUF, CPU/GPU |
| Otras cuantizaciones para NPU (no disponibles) | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría (cuantizaciones para NPU Tensix) no está disponible en la información proporcionada. Frente al modelo base y a las cuantizaciones GGUF, la diferencia clave es el destino de hardware y el formato de bloque BFP8.

## Limitaciones y advertencias

- Dependencia de hardware: el artefacto está diseñado para NPU Tenstorrent; fuera de ese hardware su utilidad es limitada y requiere la ruta `transformers` con pesos en bf16.
- Pérdida de calidad por cuantización: aunque la KL media es baja (0,00262), existe divergencia respecto a bf16; no se han publicado evaluaciones de tareas que confirmen la paridad en razonamiento o código.
- Idiomas evaluados: la validación KL cubre solo inglés y coreano; el comportamiento en castellano no está verificado en esta cuantización.
- Sesgos y alucinaciones: heredados del modelo base; no se documentan mitigaciones específicas en esta publicación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y la licencia del modelo base para cumplir con las atribuciones.
- Madurez del ecosistema: las herramientas `tt-metal`/`ttnn` están en evolución; los scripts de empaquetado y verificación pueden requerir versiones concretas.
- Contexto: la longitud de contexto no se detalla en la información proporcionada; conviene consultar la model card del modelo base antes de usarlo en tareas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
