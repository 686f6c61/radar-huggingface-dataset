# ZedHez/Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt

## Resumen

Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt es una cuantizacion en formato NVFP4 del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB, publicada por el usuario ZedHez. El modelo base, desarrollado por NVIDIA, es un transformer de tipo Mixture of Experts (MoE) con 74.000 millones de parametros totales y 9.000 millones de parametros activos por token, disenado para generacion de texto. Esta variante concreta reduce el peso a 24 GB mediante cuantizacion NVFP4, pensada para ejecutarse en GPUs Blackwell (sm_120/sm_121, como la RTX 5090).

La ficha corresponde a un empaquetado experimental y de validacion tecnica: el autor advierte de que los pesos se estan subiendo y que la model card definitiva, los benchmarks y el fichero SHA256SUMS aun no estan publicados. Es relevante ahora porque demuestra la viabilidad de ejecutar un MoE de 74B en una unica GPU de consumo de gama alta usando NVFP4 y el motor Basalt (rama `nemotronh`), algo que normalmente requiere hardware de centro de datos.

Se trata de un pack solo de texto: no incluye la torre de vision RADIO que si acompanaria a las variantes VL del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura del modelo base (74B-A9B); detalles internos no disponibles |
| Parametros totales | 74.000 millones (74B) |
| Parametros activos | 9.000 millones (9B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante, formato NVIDIA para Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | no disponible (empaquetado para el motor Basalt; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con 74B parametros totales y 9B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 9B manteniendo la capacidad representacional de un 74B. Esta variante no aporta entrenamiento adicional: es una cuantizacion post-entrenamiento a NVFP4 del checkpoint original de NVIDIA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base, ya que la model card de esta ficha no los detalla. El empaquetado esta orientado al motor Basalt (rama `nemotronh`) y requiere GPU Blackwell con capacidad de computo `sm_120` o `sm_121` para aprovechar las operaciones NVFP4.

## Capacidades

- Generacion de texto en ingles y otros idiomas (no se especifica lista de idiomas).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Nemotron.
- Generacion de codigo y matematicas (capacidad esperable del modelo base, sin benchmarks publicados que la confirmen).
- No incluye vision: el pack `-Text-` omite la torre RADIO.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local de un MoE de 74B en una RTX 5090: el modelo cabe en 24 GB gracias a NVFP4, lo que permite ejecutar un modelo de gran capacidad en una estacion de trabajo con una sola GPU de consumo.
- Prototipado de motores de inferencia: util para validar el motor Basalt (rama `nemotronh`) y las rutas NVFP4 en hardware Blackwell antes de desplegar en produccion.
- Evaluacion de cuantizacion: sirve para medir la perdida de calidad de NVFP4 frente al checkpoint original en tareas de texto.
- Generacion de codigo asistida en local: con 9B parametros activos, el coste por token es bajo y permite autocompletado o generacion de fragmentos en entornos sin conexion.
- Procesamiento de documentos y resumenes: el modelo puede usarse para tareas de generacion de texto en pipelines internos, aunque la longitud de contexto no esta confirmada.
- Investigacion en eficiencia de inferencia: comparar throughput y latencia de un MoE cuantizado a 4 bits frente a alternativas en FP8 o BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la suite de benchmarks, graficas y parches del motor se publicaran proximamente.

## Requisitos de hardware

- VRAM estimada: 24 GB en NVFP4 (segun el nombre del modelo y el tag `24GB`).
- GPU recomendadas: NVIDIA Blackwell con `sm_120` o `sm_121`, por ejemplo RTX 5090. No es compatible con GPUs anteriores (Ampere, Ada) segun la advertencia de la model card.
- Cabe en GPU de consumo: si, en RTX 5090 (24 GB), siempre que se use el motor Basalt con soporte NVFP4.
- Opciones de despliegue: motor Basalt (rama `nemotronh`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el modelo base no cuenta con benchmarks publicados en esta ficha.

## Limitaciones y advertencias

- Estado experimental: los pesos se estaban subiendo en el momento de la publicacion y el autor recomienda no descargar hasta que se publique la model card final y el SHA256SUMS.
- Requiere hardware Blackwell (`sm_120`/`sm_121`); no funciona en GPUs anteriores.
- Solo texto: no incluye la torre de vision RADIO.
- Dependencia del motor Basalt: no hay confirmacion de compatibilidad con otros runtimes.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son inherentes a los modelos de lenguaje y deben evaluarse antes de produccion.
- Longitud de contexto e idiomas no confirmados, lo que limita planificar casos de uso que dependan de ventanas largas o multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/ZedHez/Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
