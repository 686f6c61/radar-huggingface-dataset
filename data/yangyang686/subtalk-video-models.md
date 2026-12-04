# yangyang686/subtalk-video-models

## Resumen

Subtalk Video Local Models es un conjunto de pesos GGUF derivados de Qwen/Qwen3.5-4B, publicados por el usuario yangyang686 para el motor de inferencia WebGPU `mt-webgpu` del proyecto Subtalk Video. No se trata de un modelo entrenado desde cero, sino de una poda de vocabulario sin pérdida sobre una cuantización Q4_K_M existente de Qwen3.5-4B, orientada a traducción y generación de subtítulos multilingües que se ejecutan localmente en el navegador.

El modelo conserva los 3.784.846.336 parámetros del Qwen3.5-4B original (arquitectura transformer densa, sin mezcla de expertos) y reduce el vocabulario de 248.320 a 83.904 tokens, recortando el tamaño del fichero de 2,74 GB a 2,39 GB (-353 MB). La poda preserva el 100% de los bytes UTF-8, todos los tokens especiales y de control, la totalidad de sílabas vietnamitas con y sin diacríticos, 30.000 tokens latinos/ingleses y 20.000 CJK, además del cierre exacto del árbol de merges BPE.

Su relevancia actual radica en que demuestra una vía práctica para desplegar traducción de subtítulos en tiempo real en navegador mediante WebGPU, sin re-cuantizar los pesos: las 32 capas del transformer se copian byte a byte y solo se recortan las filas de embedding Q6_K. La licencia Apache-2.0 y la compatibilidad con endpoints facilitan su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 3.784.846.336 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (con filas de embedding en Q6_K); pesos GGUF con poda de vocabulario |
| Idiomas soportados | Inglés, chino, japonés, coreano y vietnamita (según vocabulario preservado y pruebas del autor); lista oficial de idiomas no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo es una poda de vocabulario sin pérdida (lossless vocabulary pruning) aplicada sobre `unsloth/Qwen3.5-4B-GGUF`, concretamente sobre el fichero `Qwen3.5-4B-Q4_K_M.gguf` (commit `e87f176479d0855a907a41277aca2f8ee7a09523`). La herramienta empleada es `tools/prune-gguf-vocab.py` con el perfil `core --max-ascii 30000 --max-cjk 20000`. No hay reentrenamiento ni ajuste fino: las 32 capas del transformer se copian byte a byte y las filas de embedding en Q6_K se recortan directamente, sin re-cuantización.

La innovación técnica principal es la reducción del vocabulario de 248.320 a 83.904 tokens preservando la cobertura completa de bytes UTF-8, todos los tokens especiales y de control, el 100% de las sílabas vietnamitas acentuadas y no acentuadas, 30.000 tokens latinos/ingleses y 20.000 CJK/ japonés/coreano, junto con el cierre exacto del árbol de merges BPE. El resultado es un GGUF un 12,9% más pequeño que se ejecuta en el motor fusionado WebGPU `mt-webgpu` del proyecto Subtalk Video. No se dispone de información sobre el dataset de entrenamiento original de Qwen3.5-4B ni sobre procesos de RLHF/DPO en esta ficha.

## Capacidades

- Traducción y generación de subtítulos multilingües (inglés, chino, japonés, coreano y vietnamita verificados por el autor).
- Generación de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Procesamiento de líneas de subtítulo hablado con salida alineada por línea.
- Ejecución local en navegador mediante WebGPU (motor `mt-webgpu`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de cuantización GGUF con imatrix (tag `imatrix`).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Subtitulado automático de vídeo en tiempo real: el modelo traduce líneas de diálogo hablado a medida que se generan, con una latencia medida de 764 ms por línea (45,5 tok/s) en Chrome 158 con WebGPU, lo que lo hace adecuado para reproducción de vídeo con subtítulos sincronizados.
- Traducción de contenido audiovisual al vietnamita: la poda preserva el 100% de las sílabas vietnamitas acentuadas y no acentuadas, por lo que es idóneo para localizar vídeos al mercado vietnamita sin pérdida de cobertura léxica.
- Aplicaciones web sin backend: al ejecutarse en WebGPU dentro del navegador, permite ofrecer traducción de subtítulos sin enviar el audio o el texto a servidores externos, útil para requisitos de privacidad.
- Herramientas de accesibilidad: generación de subtítulos traducidos para personas con discapacidad auditiva en plataformas de vídeo, con despliegue en el cliente y sin coste de infraestructura de GPU en servidor.
- Prototipado de pipelines de traducción multilingüe EN/ZH/JA/KO: el autor verificó 20 líneas de subtítulo multilingües con 0 errores de lint, lo que respalda su uso en pruebas de calidad de traducción.
- Distribución de modelos en entornos con ancho de banda limitado: el fichero de 2,39 GB (frente a 2,74 GB) reduce el tiempo de descarga y el espacio en disco para aplicaciones de escritorio o web que empaquetan el modelo.
- Integración en el proyecto Subtalk Video: cualquier aplicación que use el motor `mt-webgpu` puede cargar estos pesos directamente para traducción de subtítulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta una verificación cualitativa y de latencia:

| Prueba | Resultado |
|---|---|
| Líneas de subtítulo multilingües EN/ZH/JA/KO | 20 líneas, 0 errores de lint |
| Latencia mediana | 764 ms/línea |
| Throughput | 45,5 tok/s |
| Entorno | Chrome 158, WebGPU |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, coherente con un fichero de 2,39 GB más overhead de contexto.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada); en servidor, A100, H100 o RTX 4090 para despliegues con vLLM o TGI, aunque el modelo está optimizado para WebGPU en cliente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y en GPUs integradas compatibles con WebGPU.
- Opciones de despliegue: motor `mt-webgpu` (WebGPU, objetivo principal), llama.cpp, Ollama, vLLM y TGI para GGUF; endpoints compatibles según el tag del repositorio.
- Latencia y throughput: 764 ms/línea y 45,5 tok/s medidos en Chrome 158 con WebGPU; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Subtalk Video Local Models (este) | 3,78 B | no disponible | Q4_K_M con vocabulario podado | Apache-2.0 | GGUF en HF, optimizado para WebGPU |
| Qwen/Qwen3.5-4B (base) | 3,78 B | no disponible | múltiples | Apache-2.0 | HF, safetensors y GGUF |
| unsloth/Qwen3.5-4B-GGUF | 3,78 B | no disponible | Q4_K_M entre otras | Apache-2.0 | GGUF en HF |

La diferencia principal frente a sus alternativas es el vocabulario reducido (83.904 frente a 248.320 tokens) y el tamaño de fichero menor (2,39 GB frente a 2,74 GB), a costa de perder cobertura en tokens no incluidos en el perfil de poda. No se dispone de comparativas de rendimiento con otros modelos de traducción.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens fuera de los límites configurados (30.000 latinos/ingleses y 20.000 CJK), lo que puede degradar la traducción de idiomas distintos del inglés, chino, japonés, coreano y vietnamita.
- No es un modelo entrenado para traducción: hereda los sesgos y el riesgo de alucinación de Qwen3.5-4B, que no han sido evaluados en esta ficha.
- La longitud de contexto no está documentada; no se debe asumir la del modelo base sin verificación.
- El rendimiento medido (764 ms/línea, 45,5 tok/s) corresponde a un único entorno (Chrome 158, WebGPU) y puede variar en otras GPUs o navegadores.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la traducción en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El modelo está pensado para el motor `mt-webgpu`; su uso en otros runners GGUF puede no aprovechar las optimizaciones y requerir verificación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/yangyang686/subtalk-video-models
- Repositorio del proyecto Subtalk Video: https://github.com/yangyang1508/subtalk-video
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
