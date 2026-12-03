# peng12345/WY-decision-v1

## Resumen

WY-decision-v1 es un modelo multimodal de decisión (texto e imagen) publicado por el usuario peng12345, construido como fine-tune de una modificación de Fastino sobre Qwen3.8-27B. No es un modelo generativo al uso: su salida es una elección entre opciones etiquetadas, con probabilidades y un valor de confianza, obtenida en un único pase hacia delante sin generar tokens de respuesta. Esta orientación lo hace adecuado para experimentos de comparación y evaluación de preferencias o clasificaciones cerradas.

El backbone lingüístico tiene 64 capas y emplea "recurrent depth": las capas 24 a 47 se dividen en dos bloques (24-35 y 36-47) que se ejecutan dos veces con pesos compartidos, aplicando en cada pase una actualización de Euler amortiguada sobre la entrada y la salida. Las capas de atención completa permiten atención bidireccional sobre los tokens no de relleno, mientras que las capas Gated DeltaNet mantienen su cómputo recurrente. La liberación fusiona tres checkpoints afinados.

Con 26.085.330.160 parámetros (~26,1 mil millones) y un repo de 52,2 GB (unos 49 GiB de pesos), el modelo está pensado para servirse en GPU NVIDIA con soporte BF16 y al menos 80 GB de VRAM. Su relevancia actual es acotada: se trata de un artefacto de investigación con 35 descargas y sin likes, orientado a reproducir el benchmark Decision Index (edición Text Public 0.3) más que a uso general en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + Gated DeltaNet) con recurrent depth; backbone de 64 capas derivado de Qwen3.8-27B modificado por Fastino |
| Parametros totales | 26.085.330.160 (~26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.000 tokens por pregunta, incluidos los tokens visuales |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el runtime exige BF16) |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license: other), con licencia upstream de Qwen incluida |
| Formato de pesos | safetensors (incluye `readout.safetensors` para la cabeza de decisión de 255 vías) |

## Arquitectura y entrenamiento

El modelo parte de una modificación de Fastino sobre Qwen3.8-27B y se presenta como la fusión de tres checkpoints afinados. El backbone de 64 capas introduce recurrent depth en el tramo central: los bloques de capas 24-35 y 36-47 se ejecutan dos veces cada uno con pesos compartidos, y en cada pase se interpola la entrada y la salida mediante una actualización de Euler amortiguada. Las capas de atención completa admiten atención bidireccional entre tokens no de relleno, mientras que las capas Gated DeltaNet conservan su cómputo recurrente, lo que da lugar a una arquitectura híbrida entre atención cuadrática y estado recurrente.

La interfaz de inferencia no es generativa: el prompt contiene el estado, la pregunta y las opciones, y el estado oculto del último token se proyecta mediante una cabeza de decisión de 255 vías almacenada en `readout.safetensors`. El runtime aplica softmax sobre los logits de las opciones suministradas y devuelve las probabilidades mapeadas a las claves originales, con un único pase por pregunta para hasta 255 opciones. Para imágenes, el runtime decodifica RGB, redimensiona a dimensiones divisibles por 32 dentro de los límites de píxeles configurados, las codifica con los pesos de visión incluidos e inserta las embeddings visuales antes del texto de estado con posiciones rotatorias multimodales. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión entre opciones etiquetadas (hasta 255) con probabilidades y confianza por pregunta, sin generación de tokens.
- Preguntas de tipo `choice`: devuelve la opción elegida y su distribución de probabilidad.
- Preguntas de tipo `noul`: devuelve la probabilidad de que la afirmación sea verdadera.
- Preguntas de tipo `score`: devuelve el nivel más probable y su valor esperado.
- Procesamiento multimodal de texto e imagen, con imágenes en base64 inline o data URLs.
- Entrada de estado compuesto por partes de texto e imagen, o un array `images` de nivel superior.
- Manejo de múltiples preguntas por petición mediante un objeto `questions` indexado por ID.
- Contexto de hasta 40.000 tokens por pregunta, incluidos los tokens visuales.
- Soporte de autenticación por bearer token mediante `DECISION_API_KEY`.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Evaluación de preferencias en experimentos de comparación: el modelo recibe un estado y un conjunto de opciones etiquetadas y devuelve una distribución de probabilidad, lo que permite medir preferencias de forma cuantitativa en lugar de con generación libre.
- Clasificación cerrada de imágenes: con el estado compuesto por una parte de texto y una imagen en data URL, se puede preguntar por la categoría de la imagen entre un conjunto fijo de opciones, aprovechando la codificación visual integrada.
- Reproducción del benchmark Decision Index: el servicio implementa el formato HTTP del benchmark y permite ejecutar la suite Public 0.3 con el cliente `decide` (protocolo `decisions`, ruta `/v1/systemone`, codificación `data_url`).
- Verificación de afirmaciones con preguntas `noul`: útil para obtener una probabilidad de verdad sobre un enunciado dado un estado textual, sin generar explicaciones.
- Puntuación ordinal con preguntas `score`: aplicable a encuestas o anotaciones donde se necesita el nivel más probable y su valor esperado sobre una escala definida.
- Servicio local de decisión por API: el runtime incluido (`serve.py`) expone `POST /v1/systemone` en un puerto local, lo que facilita integrarlo en pipelines de evaluación internos con `GET /health` como comprobación previa.
- Comparación de checkpoints en investigación: al ser una fusión de tres fine-tunes con manifiesto de release (`release_manifest.json`) y revisión de reproducción etiquetada, sirve para contrastar resultados entre variantes bajo las mismas 100 peticiones oficiales de muestra.

## Benchmarks y rendimiento

La información disponible menciona la ejecución completa de Decision Index Text Public 0.3 y un informe de reproducción offline, pero no incluye cifras concretas de resultados en la model card proporcionada.

| Benchmark | Resultado |
|---|---|
| Decision Index Text Public 0.3 | no disponible (resultados publicados en el dataset `peng12345/WY-decision-v1-decision-index-results`) |
| MMLU, HumanEval, GSM8K u otros | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 80 GB en BF16 según la model card; los pesos ocupan unos 49 GiB en disco.
- GPU recomendadas: NVIDIA con soporte BF16 y 80 GB o más (por ejemplo, A100 80 GB o H100); no se confirman otros modelos.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090 con 24 GB queda muy por debajo del requisito declarado).
- Sistema: Linux x86-64, Python 3.12, `uv` y driver NVIDIA compatible con CUDA 13.0 o biblioteca de compatibilidad.
- Despliegue: runtime propio incluido en el repo (`serve.py`) con `huggingface-hub==1.33.0` y `requirements.lock`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se indica un único pase por pregunta para hasta 255 opciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY-decision-v1 | ~26,1 mil millones | 40.000 tokens por pregunta | Decisión multimodal con cabeza de 255 vías | fastino-community | Hugging Face (35 descargas) |
| Qwen3.8-27B (upstream) | ~27 mil millones (según nombre) | no disponible | Generación de texto | licencia Qwen incluida | Hugging Face |
| Alternativas de clasificación cerrada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve elecciones, probabilidades y confianza sobre opciones predefinidas; no sirve para tareas generativas.
- El límite de 255 opciones por pregunta y el contexto máximo de 40.000 tokens por pregunta acotan los escenarios posibles.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- No se detallan sesgos conocidos, datos de entrenamiento ni composición del dataset, lo que dificulta evaluar riesgos de alucinación o sesgo; la calibración de las probabilidades no está verificada de forma independiente.
- La licencia `fastino-community` (license: other) debe revisarse en el archivo `LICENSE` antes de cualquier uso comercial; además se incluyen la licencia upstream de Qwen y avisos de atribución en `NOTICE` y `licenses/Qwen3.8-27B-LICENSE`.
- El requisito de 80 GB de VRAM y CUDA 13.0 limita el despliegue a infraestructura específica.
- El modelo tiene un historial muy reducido (35 descargas, 0 likes) y procede de un autor individual; conviene tratarlo como artefacto de investigación y validar los resultados antes de usarlo en producción.
- La fecha de creación indicada (2026-11-30) es posterior a la actual, lo que conviene tener en cuenta al evaluar la madurez del release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peng12345/WY-decision-v1
- Resultados de evaluación (dataset): https://huggingface.co/datasets/peng12345/WY-decision-v1-decision-index-results/tree/main/runs/WY-decision-v1-text-public-0.3
- Kit de reproducción de Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Licencia: https://huggingface.co/peng12345/WY-decision-v1/blob/main/LICENSE
- Atribución upstream: https://huggingface.co/peng12345/WY-decision-v1/blob/main/NOTICE
- Licencia de Qwen3.8-27B: https://huggingface.co/peng12345/WY-decision-v1/blob/main/licenses/Qwen3.8-27B-LICENSE
