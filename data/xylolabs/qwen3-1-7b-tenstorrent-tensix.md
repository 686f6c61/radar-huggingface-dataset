# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-1.7B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix mediante el formato de coma flotante por bloques (block floating point, BFP) y el stack de software tt-metal/ttnn. La publica Xylolabs, un estudio que mantiene la herramienta tensix-bfp-gptq, y resuelve el problema de desplegar un modelo de lenguaje de 1.700 millones de parámetros en hardware de inferencia no-GPU con un consumo de memoria reducido y una degradación controlada de la calidad.

El repositorio incluye dos variantes de cuantización: BFP4, que empaqueta las proyecciones gate y up del MLP en bfloat4_b y el resto de matrices relevantes en bfloat8_b, con un tamaño empaquetado de 1,768 GB; y BFP8, que mantiene atención y MLP en bfloat8_b con 2,120 GB. Ambas variantes conservan el resto de pesos en bf16 y se distribuyen con scripts de empaquetado y verificación para Tensix, además de poder cargarse directamente con Transformers.

La relevancia actual del modelo radica en que demuestra una ruta práctica para llevar modelos de la familia Qwen3 (con modo de razonamiento y soporte de más de 100 idiomas) a aceleradores Tensix, manteniendo la licencia Apache 2.0 del modelo base y ofreciendo métricas explícitas de divergencia (KL) frente a la referencia en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo de razonamiento y modo directo |
| Parámetros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atención y down del MLP, resto bf16); BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | más de 100 idiomas y dialectos según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`), con metadatos `quant4.json` e índice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B original: un transformer denso de 1.700 millones de parámetros entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento a gran escala seguido de alineación mediante preferencias humanas (RLHF/DPO, según los rasgos descritos en la model card del modelo base). Qwen3 incorpora un mecanismo de conmutación entre modo de razonamiento (thinking) y modo directo dentro del mismo modelo, lo que permite activar cadenas de razonamiento largas para matemáticas, código y lógica, o desactivarlas para diálogo general de baja latencia. El modelo base soporta más de 100 idiomas y está orientado a tareas de agente con integración de herramientas externas.

La contribución de Xylolabs no altera el entrenamiento, sino la representación numérica de los pesos para hardware Tensix. Emplea cuantización post-entrenamiento con formato block floating point: cada bloque de valores comparte un exponente y almacena mantisas de 4 u 8 bits (bfloat4_b y bfloat8_b de ttnn). En la variante BFP4, las matrices gate y up del MLP usan bfloat4_b mientras que atención y la proyección down del MLP usan bfloat8_b, dejando el resto en bf16. La variante BFP8 aplica bfloat8_b a atención y MLP. El repositorio incluye `pack_tensix.py` para empaquetar matrices al formato Tensix y `verify_grid.py` para verificar el round-trip de los valores empaquetados, con soporte de `--device` para comprobar la ida y vuelta contra el acelerador.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación a preferencias humanas.
- Razonamiento explícito en modo thinking, con bloque de pensamiento previo a la respuesta por defecto (etiquetas think).
- Conmutación entre modo de razonamiento y modo directo dentro del mismo modelo.
- Generación de código y resolución de problemas matemáticos.
- Razonamiento lógico y de sentido común.
- Soporte de agentes y uso de herramientas externas (tool calling / function calling) en ambos modos.
- Capacidades multilingües amplias (más de 100 idiomas y dialectos según el modelo base).
- Escritura creativa, role-play e instrucciones complejas.
- Ejecución en aceleradores Tenstorrent Tensix mediante ttnn, además de carga estándar con Transformers en bf16.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato BFP4 reduce el peso empaquetado a 1,768 GB, lo que permite servir el modelo en tarjetas Tensix con memoria limitada usando tt-metal y ttnn, sin depender de GPUs NVIDIA.
- Asistente de razonamiento en el borde: con 1.700 millones de parámetros y cuantización BFP8 (2,120 GB), el modelo cabe en entornos con recursos ajustados y puede ejecutar tareas de matemáticas o lógica activando el modo thinking.
- Generación de código asistida: el modelo base sobresale en generación de código y puede integrarse en flujos de autocompletado o revisión, con la variante BFP8 como opción de mayor fidelidad (KL media de 0,0016 frente a bf16).
- Agentes con herramientas: al soportar tool calling en modo directo y de razonamiento, encaja en pipelines de automatización que requieren llamadas a APIs externas con baja latencia.
- Atención al cliente multilingüe: el soporte de más de 100 idiomas del modelo base permite construir asistentes conversacionales para mercados diversos, con la ventaja de un peso reducido para despliegues masivos.
- Evaluación y prototipado en hardware Tensix: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la fidelidad numérica de la cuantización antes de llevar el modelo a producción en un acelerador.
- Investigación en cuantización BFP: las métricas de KL publicadas (0,04263 para BFP4 y 0,0016 para BFP8 sobre 16.240 posiciones de inglés y coreano) sirven como referencia para estudiar el impacto del block floating point en modelos pequeños.

## Benchmarks y rendimiento

| Variante | Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en gate/up del MLP; bfloat8_b en atención y down del MLP; resto bf16 | 1,768 | 0,04263 |
| Xylolabs BFP8 | bfloat8_b en atención y MLP; resto bf16 | 2,120 | 0,0016 |

La KL de la variante BFP4 se calcula sobre 16.240 posiciones de texto en inglés y coreano (test de WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; el repositorio remite a BENCHMARKS.md para la comparación completa con otras variantes.

## Requisitos de hardware

- VRAM/memoria estimada: 1,768 GB para la variante BFP4 y 2,120 GB para BFP8 en formato empaquetado; la carga con Transformers en bf16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas para la ruta Transformers: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo cabe holgadamente en GPUs de consumo.
- Aceleradores objetivo: Tenstorrent Tensix mediante tt-metal y ttnn, con las variantes BFP4 y BFP8 empaquetadas para ese hardware.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 8 GB o más.
- Opciones de despliegue: Transformers con `device_map="auto"` y dtype bfloat16; ttnn para Tensix; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Tenstorrent-Tensix (BFP4/BFP8) | 1.700 M | no disponible | BFP4 / BFP8 / bf16 | Apache 2.0 | Hugging Face, orientado a Tensix |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1.500 M | no disponible | bf16, GPTQ, AWQ | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la generación anterior de Qwen, ya que la información proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con alternativas de otros fabricantes. La ventaja diferencial de esta variante es la disponibilidad de pesos empaquetados para Tensix con métricas de KL publicadas, algo que el modelo base no ofrece.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible frente a bf16 (KL media de 0,04263), superior a la de BFP8 (0,0016); para tareas sensibles a la fidelidad numérica conviene usar BFP8 o bf16.
- El modelo base es de 1.700 millones de parámetros, por lo que su capacidad de razonamiento y conocimiento factual es inferior a la de modelos mayores de la misma familia.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en preguntas factuales y contextos largos.
- La model card no detalla sesgos específicos del modelo base ni evaluaciones de seguridad; se recomienda auditar antes de un despliegue en producción.
- La lista concreta de idiomas soportados no está disponible; solo se indica "más de 100 idiomas y dialectos" en la model card del modelo base.
- La longitud de contexto no se especifica en la información proporcionada.
- El uso principal está orientado a hardware Tenstorrent Tensix; la ruta con Transformers funciona, pero las ventajas de empaquetado y verificación solo aplican en tt-metal/ttnn.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y la atribución correspondiente.
- El repositorio tiene un volumen de descargas bajo (123) y ningún "like", lo que sugiere una validación comunitaria todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/blob/main/LICENSE
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
