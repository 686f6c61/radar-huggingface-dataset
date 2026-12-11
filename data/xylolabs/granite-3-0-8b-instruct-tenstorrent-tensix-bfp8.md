# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Este repositorio contiene una versión cuantizada del modelo ibm-granite/granite-3.0-8b-instruct, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs y emplea una técnica propia de cuantización en bloque de coma flotante (block floating point, BFP) junto con un esquema de plegado de escalas residuales (residual folding) que permite almacenar y ejecutar los pesos en formatos bfloat8_b y bfloat4_b dentro del ecosistema tt-metal/ttnn/tt-forge.

El modelo base es un transformer denso de 8.372 millones de parámetros (8,37 mil millones) publicado por IBM bajo licencia Apache 2.0, orientado a generación de texto e instrucciones. La contribución de este repositorio no es un nuevo modelo entrenado, sino un artefacto de despliegue: los mismos pesos de Granite 3.0 8B Instruct reempaquetados en varios formatos (bf16 con escala residual plegada, BFP8 y BFP4) con el objetivo de reducir el uso de memoria y aprovechar las unidades de cómputo de las NPU de Tenstorrent.

Es relevante para quienes trabajan con hardware de inferencia alternativo a las GPU convencionales, ya que ofrece una ruta concreta para ejecutar un modelo de 8B en NPU con pérdidas de calidad medidas (KL divergence) explícitamente documentadas frente a la referencia Q4_K_M. El repositorio incluye además scripts de empaquetado y verificación para validar que los valores empaquetados coinciden tensor a tensor con los publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.0 8B Instruct) |
| Parámetros totales | 8.372.187.136 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bf16 con escala residual plegada, bfloat8_b (BFP8), bfloat4_b (BFP4); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | No disponible en la información proporcionada (las pruebas de KL usan texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas bf16, bfp4, bfp4-packed, bfp8, bfp8-packed |

## Arquitectura y entrenamiento

El modelo subyacente es Granite 3.0 8B Instruct de IBM, un transformer denso de aproximadamente 8,37 mil millones de parámetros. Este repositorio no aporta información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card original de IBM. Lo que sí documenta este repositorio es el proceso de cuantización posterior: se aplica cuantización en bloque de coma flotante sobre las capas de atención y MLP (bfloat8_b o bfloat4_b), mientras que el resto de tensores permanece en bf16.

La innovación técnica destacable es el plegado de escalas residuales (residual folding), que permite almacenar una versión bf16 con la escala residual ya incorporada, y un empaquetado en tiles Tensix (carpetas *-packed) que almacena los pesos como bytes de tile listos para cargar con tensix-runner. Los scripts pack_tensix.py y verify_grid.py permiten empaquetar y verificar que los valores empaquetados coinciden con los publicados, salvo el signo del cero (-0.0 se carga como +0.0). La calidad de la cuantización se mide mediante divergencia KL sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto e instrucciones en el marco de un modelo de chat (pipeline text-generation).
- Razonamiento y respuesta a instrucciones heredados del modelo base Granite 3.0 8B Instruct.
- Ejecución sobre NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga en transformers con dtype bfloat16 y device_map automático para las carpetas no empaquetadas.
- Empaquetado y verificación de pesos en tiles Tensix con tensix-runner.
- Evaluación de fidelidad de cuantización mediante KL divergence frente a la referencia bf16 y Q4_K_M.
- Capacidades específicas del modelo base (tool calling, multilingüismo, código, matemáticas) no están documentadas en este repositorio; deben consultarse en la model card de ibm-granite/granite-3.0-8b-instruct.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar Granite 3.0 8B Instruct sobre aceleradores Wormhole o Blackhole usando las carpetas bfp8 o bfp8-packed, reduciendo el peso en memoria frente a bf16 (8,871 GB frente a 16,34 GB empaquetados).
- Evaluación de pérdida de calidad por cuantización: usar la tabla de KL media del repositorio para decidir entre BFP8 (KL 0,00120) y BFP4 (KL 0,06716) según la tolerancia del caso de uso.
- Investigación en formatos de bloque de coma flotante: servir como referencia reproducible para comparar bfloat8_b y bfloat4_b en hardware Tensix con métricas KL documentadas.
- Prototipado de pipelines de chat en transformers: cargar la carpeta bfp8 con AutoModelForCausalLM y aplicar la plantilla de chat para probar respuestas antes de pasar a la NPU.
- Validación de empaquetado en producción: ejecutar verify_grid.py y el round-trip con --device para asegurar que los tiles cargados en la NPU coinciden con los pesos publicados.
- Integración en el ecosistema tt-forge: incorporar los pesos empaquetados en flujos de compilación de tt-forge para modelos de 8B en despliegues de borde o servidores con NPU Tenstorrent.
- Comparación de fidelidad entre formatos: emplear las métricas KL por carpeta para seleccionar bf16 (KL 0,00083), BFP8 o BFP4 en función del presupuesto de memoria del dispositivo.

## Benchmarks y rendimiento

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bf16 | bf16 con escala residual plegada | 16,34 | 0,000832725213 |
| bfp4 | bfloat4_b en atención y MLP; resto bf16 | 4,886 | 0,06716 |
| bfp4-packed | Igual que bfp4, en tiles Tensix | 5,292 | 0,06716 |
| bfp8 | bfloat8_b en atención y MLP; resto bf16 | 8,871 | 0,00120 |
| bfp8-packed | Igual que bfp8, en tiles Tensix | 9,277 | 0,00120 |

Las cifras de KL corresponden a 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 16,34 GB para bf16, 8,871 GB para BFP8 y 4,886 GB para BFP4 (tamaños empaquetados; las versiones *-packed ocupan algo más: 9,277 GB y 5,292 GB respectivamente).
- GPU recomendadas: no especificadas en el repositorio; el destino principal son NPU Tensix de Tenstorrent (Wormhole, Blackhole). Para la ruta transformers con device_map automático se requiere una GPU con memoria suficiente para el formato elegido.
- ¿Cabe en GPU de consumo? No hay datos oficiales; por tamaño, BFP4 (4,886 GB) y BFP8 (8,871 GB) podrían caber en GPU de consumo con 8-12 GB de VRAM, pero no está verificado en la información disponible.
- Opciones de despliegue: transformers (carpetas no empaquetadas), ttnn/tt-metal y tensix-runner (carpetas empaquetadas), tt-forge. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8 (este) | 8,37 B | No disponible | Apache 2.0 | Hugging Face, 184 descargas | Cuantizado para NPU Tensix; KL media 0,00120 en BFP8 |
| ibm-granite/granite-3.0-8b-instruct | 8,37 B | No disponible en esta ficha | Apache 2.0 | Hugging Face (IBM) | Modelo base sin cuantizar; referencia de calidad |
| Referencia Q4_K_M | 8,37 B | No disponible | Según implementación | Depende del runtime | Usada como umbral de KL (1,5x) en este repositorio |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría; la comparación se limita a formato, tamaño y fidelidad de cuantización.

## Limitaciones y advertencias

- El repositorio no entrena un modelo nuevo: hereda los sesgos, alucinaciones y limitaciones del modelo base Granite 3.0 8B Instruct.
- BFP4 introduce una pérdida de calidad notable (KL media 0,06716 frente a 0,00120 en BFP8); no es adecuado para tareas que exijan alta fidelidad.
- Las métricas KL se calculan solo sobre inglés y coreano; el comportamiento en castellano no está documentado.
- La longitud de contexto del modelo base no se indica en esta información; conviene verificarla antes de desplegar conversaciones largas.
- El soporte de tool calling, agentes y multilingüismo depende del modelo base y no está validado en esta versión cuantizada.
- El destino principal es hardware Tensix; el uso en GPU requiere la ruta transformers y no está optimizado ni verificado por el autor.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo base y las notas del archivo NOTICE.
- Los scripts pack_tensix.py y verify_grid.py requieren tensix-runner 1cd8d64 o posterior para las carpetas empaquetadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
