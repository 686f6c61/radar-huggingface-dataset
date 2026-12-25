# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Artefacto NInfer v3 del modelo denso Gemma 4 31B it de Google, cuantizado con QAT a Q4_0 e integrado con el asistente de predicción multi-token (MTP) y la torre de visión originales. Lo publica WaveCut y esta preparado específicamente para NInfer-all, el fork de NInfer de iamwavecut, con soporte de decodificación especulativa y entrada de imagen y vídeo. No es un modelo nuevo: es un empaquetado de inferencia que conserva byte a byte los bloques ggml del release de Google.

El modelo subyacente es un transformer denso de 31B parámetros con 60 bloques (50 con atención de ventana deslizante y 10 con atención completa) de anchura 5376 y MLP GeGLU denso de anchura 21.504. Su interés ahora es práctico: permite ejecutar un modelo multimodal de 31B en una sola GPU de consumo (RTX 3090, RTX 4090) aprovechando el asistente MTP como borrador para decodificación especulativa, y el repo ocupa 19,1 GB.

La licencia declarada es Apache-2.0, aunque la model card enlaza la licencia propia de Gemma 4, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso Gemma 4 con 60 bloques (50 de ventana deslizante, 10 de atención completa), anchura 5376, MLP GeGLU de 21.504, cabezal atado, torre de visión gemma4v |
| Parámetros totales | 31B (modelo lingüístico) más torre de visión y asistente MTP |
| Parámetros activos | No disponible (modelo denso, sin expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (matrices del modelo), Q6_K (tabla de tokens y cabezal), FP32 (normas y escalares de capa), BF16 (matrices de la torre de visión), Q4_0 (asistente MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en la ficha; la model card enlaza la licencia de Gemma 4 |
| Formato de pesos | GGUF dentro de artefacto NInfer v3 (`gemma-4-31B_q4_0-it.gguf`, `mtp-gemma-4-31B-it.gguf`, `gemma-4-31B-it-mmproj.gguf`, integrados) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B it entrenado con quantización consciente (QAT) por Google, con objetivos específicos para Q4_0. La publicación de WaveCut no reentrena ni recuantiza: reempaqueta los bloques ggml del GGUF de Google para que el motor NInfer multiplique los bloques en su lugar. Añade dos componentes: un asistente MTP de cuatro bloques de anchura 1024 que lee la caché KV y los estados de 5376 del modelo principal, y usa su propia tabla de tokens Q4_0 como cabezal para proponer borradores; y una torre de visión de 27 bloques de anchura 1152 con matrices BF16, normas FP32, proyección de parches y tabla posicional.

El entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO, etc.) no está detallado en la información disponible. La innovación técnica destacable del artefacto es la combinación de QAT nativo, decodificación especulativa con MTP y torre de visión en una sola GPU con NInfer-all. Una actualización del 27 de noviembre de 2026 corrigió el tokenizador con la remediación de tokens defectuosos de Google, sin tocar los pesos.

## Capacidades

- Generación de texto y razonamiento, con canal de razonamiento separado cuando se activa el modo thinking.
- Comprensión multimodal de imagen y vídeo a texto junto al texto mediante la torre de visión.
- Salida estructurada y llamadas a herramientas devueltas como tool calls estilo OpenAI, a partir del markup de Gemma.
- Decodificación especulativa con el asistente MTP (`--spec mtp`).
- Procesamiento concurrente de una a 64 peticiones con reutilización de prefijos (incluidas imágenes).
- Ejecución integral en una sola GPU.

## Casos de uso

- Asistente de visión para atención al cliente: analizar capturas o vídeos enviados por el usuario y responder textualmente con la torre de visión y el modelo, todo en una GPU de 24-80 GB.
- Análisis documental multimodal: extraer datos de imágenes de facturas, formularios o tickets mediante salida estructurada.
- Automatización con herramientas: integrar llamadas a herramientas estilo OpenAI en agentes internos usando el markup de Gemma convertido a tool calls.
- Chat concurrente de alto rendimiento: hasta 64 peticiones simultáneas con reutilización de prefijos para sistemas de asistencia o soporte.
- Generación de código con modelo denso 31B en estación de desarrollo equipada con RTX 3090 o RTX 4090.
- Investigación en decodificación especulativa: usar MTP como banco de pruebas para estudios de throughput con borradores.
- Procesado de vídeo en pipeline de contenido: describir clips usando la torre de visión en un servidor con A100 o L40S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de velocidad sí están publicados y corresponden a la decodificación sin borradores del modelo en NInfer-all:

| GPU | Velocidad (tok/s) |
|---|---|
| RTX 5090 | 81,9 |
| A100 80 GB | 59,3 |
| A100 40 GB | 56,3 |
| RTX 4090 | 49,1 |
| RTX 3090 | 42,5 |
| L40S | 37,4 |

Con `--spec mtp` activado los datos de throughput no están publicados. En una prueba de repetición exacta de 30 cadenas de tokens con decodificación greedy y thinking desactivado, el artefacto repite 24 de 30 frente a 16 de 30 de la versión anterior tras la corrección del tokenizador.

## Requisitos de hardware

- VRAM: el repo ocupa 19,1 GB en disco; para inferencia en una sola GPU se requiere una tarjeta con al menos ~24 GB para el juego de pesos Q4_0 más caché KV.
- GPU recomendadas por el autor: RTX 5090, A100 80 GB, A100 40 GB, RTX 4090, RTX 3090 y L40S, todas con las velocidades citadas.
- Cabe en GPU de consumo: RTX 3090 y RTX 4090, según los datos del autor.
- Despliegue: solo NInfer-all (fork de NInfer), desde GitHub Releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). El NInfer estándar rechaza este fichero.
- Restricciones del motor: el modelo es denso, sin expertos enrutados, por lo que `--expert-residency` y `--tensor-parallel` lo rechazan.
- Latencia/throughput: entre 37,4 y 81,9 tok/s sin borradores según GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Velocidad |
|---|---|---|---|---|---|
| Gemma 4 31B it QAT Q4_0 (Google) | 31B denso | No disponible | Gemma 4 | Hugging Face (GGUF) | Base del artefacto |
| Este artefacto (WaveCut, NInfer v3) | 31B denso + MTP + visión | No disponible | Apache-2.0 en ficha | Solo NInfer-all | 37,4-81,9 tok/s sin borradores |
| Unsloth GGUF de Gemma 4 31B it QAT (MTP) | 31B denso + MTP | No disponible | No disponible | Hugging Face | No disponible |
| Google gemma-4-31B-it-qat-q4_0-unquantized-assistant | Asistente MTP | No disponible | No disponible | Hugging Face | No disponible |

## Limitaciones y advertencias

- Requiere NInfer-all (rama `master` de iamwavecut/ninfer-all); no funciona en NInfer estándar ni en otros motores.
- El 31B de este artefacto no admite `--expert-residency` ni `--tensor-parallel` por ser denso.
- La licencia declarada es Apache-2.0, pero la model card enlaza la licencia de Gemma 4; verificar términos reales antes de uso comercial.
- Torres de visión y asistente son componentes auxiliares con sus propias cuantizaciones; la calidad puede variar frente al modelo completo en BF16.
- Riesgo de alucinación propio de un modelo de lenguaje de 31B; no hay datos publicados de evaluación de fiabilidad.
- Idiomas soportados no declarados en la ficha; no asumir multilingüismo amplio.
- El despliegue depende del mantenimiento del fork por un autor individual con búsqueda activa de patrocinio.
- Los datos de velocidad no cubren la decodificación especulativa activada; el throughput real con MTP puede diferir.
- Aviso de tokens defectuosos: corregido en la versión del 27 de noviembre de 2026; con la versión anterior la fidelidad en repetición exacta era sensiblemente menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base (GGUF QAT Q4_0): https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente QAT sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- GGUF de Unsloth con MTP: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- NInfer original: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de anchuras del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Tabla de rendimiento en GPU: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
