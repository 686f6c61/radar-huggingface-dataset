# swdq/NemoChonk-Nano-95B-A7B-Uncensored-OMP-10K

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-OMP-10K es un checkpoint experimental de generacion de texto y uso de herramientas publicado por el usuario swdq en Hugging Face. Deriva de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez basado en Mistral's NemoChonk Nano Preview, un modelo Mixture-of-Experts (MoE) de Mistral con 95B parametros nominales y aproximadamente 7B activos por token. El modelo nombre "OMP-10K" indica que se ha aplicado una poda selectiva sobre los expertos enrutables: de los 14.336 expertos originales se eliminan 4.336, dejando 10.000 y reduciendo el numero de expertos seleccionados por token de 14 a 10 en cada capa.

El checkpoint es autocontenido: incluye los pesos necesarios para inferencia en cuatro shards safetensors que suman 48.769.625.942 bytes (48,8 GB en el Hub), manteniendo el empaquetado MXFP4 original. La poda se realizo sin reentrenamiento ni cuantizacion adicional, y se verifico byte a byte que los 43.517 tensores exportados coinciden con los del modelo fuente. El modelo esta orientado a tareas de agente (Oh My Pi) y soporta tool calling, con soporte declarado para japones e ingles.

La relevancia de este checkpoint es principalmente metodologica: demuestra una tecnica de poda de expertos guiada por trazas reales de agente que reduce el tamano del modelo manteniendo comportamiento funcional en tareas de edicion de codigo y analisis de logs. No obstante, el autor advierte explicitamente de que los cargadores estandar (Transformers, vLLM, llama.cpp) no han sido validados para este layout no uniforme de expertos, por lo que su uso en produccion requiere el runtime Python incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Mistral NemoChonk Nano Preview; layout no uniforme de expertos tras poda |
| Parametros totales | 41.908.923.887 (metadatos del Hub); 95B nominales del modelo original |
| Parametros activos | ~7B (A7B, segun nomenclatura del modelo base) |
| Longitud de contexto | 16.384 tokens en el servidor incluido (entrada + salida); salida maxima 4.096 tokens; atencion densa completa por encima de 2.048 tokens de historial |
| Tipos de cuantizacion | MXFP4 (empaquetado original de los shards); etiqueta 8-bit en el Hub |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", con aviso de atribucion a Mistral) |
| Formato de pesos | safetensors (4 shards, 48.769.625.942 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts derivado de Mistral NemoChonk Nano Preview. Cada capa MoE principal dispone de un espacio de 512 IDs de experto en el modelo fuente; tras la poda, cada capa conserva un subconjunto no uniforme de al menos 288 expertos, y el enrutador selecciona 10 expertos por token (frente a 14 en el modelo original). El archivo `agent10000.json` mapea cada capa a una mascara binaria sobre los 512 IDs originales; los tensores de experto conservan sus IDs originales y las filas compactas de gate y bias siguen el orden ascendente de los IDs retenidos. `params.json` describe la arquitectura fuente y el runtime deriva el numero real de expertos por capa a partir de la mascara.

La seleccion de expertos se realizo replicando dos historiales locales de Oh My Pi (una correccion de bug en Python y un analisis de logs) que suman 13.383 tokens. La puntuacion combinaba normas de salida ponderadas por el enrutador (60%), frecuencia de seleccion (10%), coeficientes acumulados del enrutador (10%) e importancia previa con prompts cortos (20%). No hubo reentrenamiento ni cuantizacion adicional. Los shards conservan el empaquetado MXFP4 original y la poda deja intactos los tensores auxiliares MTP y de vision, aunque el servidor de texto incluido no los utiliza. El checkpoint fuente ya habia pasado por ablacion direccional (directional ablation) para eliminar comportamiento censurado, de ahi el sufijo "Uncensored".

## Capacidades

- Generacion de texto en japones e ingles.
- Razonamiento y resolucion de tareas de codigo: correccion de bugs en Python, analisis de logs y agregacion de CSV.
- Soporte de tool calling / function calling: el servidor incluido admite una herramienta por respuesta.
- Flujos de agente multi-paso en el entorno Oh My Pi, con proveedor compatible con la API de OpenAI.
- Modo de decodificacion greedy en el servidor incluido (no se documentan otras estrategias de muestreo).
- Capacidad de vision y MTP presente en los tensores del checkpoint, pero no utilizada por el servidor de texto incluido.
- Evaluacion cualitativa limitada: en 24 operaciones cortas de herramienta los argumentos coincidieron; en una historia fija de 13 operaciones, 12 coincidieron en nombre de herramienta y 7 en argumentos.

## Casos de uso

- Correccion automatica de bugs en Python: el modelo se evaluo directamente en tareas de arreglo de codigo (2 tests publicos y 6 privados superados en dos condiciones de instruccion), por lo que encaja en pipelines de revision de parches o asistentes de depuracion locales.
- Analisis de logs y diagnostico: una de las trazas usadas para la poda era un analisis de logs, y el modelo mantiene capacidad de inspeccionar texto largo hasta 16.384 tokens de contexto total.
- Agregacion y transformacion de datos tabulares: se documento una tarea de agregacion de CSV con guardado del total, recarga y reporte, adecuada para automatizaciones de ETL ligeras.
- Agentes de codigo en entorno local con Oh My Pi: el checkpoint esta pensado para conectarse como proveedor OpenAI-compatible en `http://127.0.0.1:18495/v1` con model ID `nemochonk-nano-omp-10k`, integrable en flujos de edicion asistida.
- Asistente de terminal con tool calling: al soportar function calling con una herramienta por respuesta, puede invocar comandos o APIs de forma controlada en scripts de automatizacion.
- Evaluacion de tecnicas de poda de MoE: el checkpoint y su mascara `agent10000.json` sirven como referencia reproducible para investigar pruning guiado por trazas de agente sin reentrenamiento.
- Procesamiento bilingue japones-ingles: util para soporte tecnico o documentacion en entornos que mezclan ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta evaluaciones cualitativas internas:

| Evaluacion | Resultado |
|---|---|
| Operaciones cortas de herramienta (24 casos) | Coincidencia de argumentos en los 24 |
| Historia fija de plan de release (13 operaciones) | 12/13 coincidencia en nombre de herramienta; 7/13 en argumentos |
| Correccion de bug en Python (2 condiciones) | 2 tests publicos y 6 privados superados en ambas; en una condicion la respuesta final excedio la linea especificada |
| Agregacion de CSV | Total correcto guardado, recarga y reporte completados |
| Smoke test con los pesos exportados | Primeros tokens predichos: `['4', 'OK', '東京']` |

El autor advierte que son evaluaciones de una sola prueba por condicion y que no garantizan el mantenimiento del rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 48,8 GB en safetensors MXFP4, por lo que se necesita al menos ese espacio en memoria o VRAM para cargar los pesos completos.
- El servidor incluido (`server.py`) mantiene los pesos en memoria al arrancar, por lo que requiere mas memoria libre que el script de humo (`smoke.py`), que carga capa por capa.
- GPU recomendadas: el autor verifico en NVIDIA GB10 con PyTorch 2.14.1+cu130, Triton 3.8.0 y mistral-common 2.0.0rc1. No se documentan otras GPU validadas.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de 48,8 GB excede la VRAM de tarjetas consumer habituales (RTX 4090, 24 GB) para carga completa.
- Opciones de despliegue: solo el runtime Python incluido (`smoke.py`, `server.py`). El autor indica que Transformers, vLLM y llama.cpp no han sido validados para este layout no uniforme de expertos.
- Latencia y throughput: no disponibles.
- Entorno: Linux, Python 3.12; dependencias en `requirements.txt` y verificacion con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-OMP-10K (este) | 41,9B reales / 95B nominales, ~7B activos | 16.384 tokens (servidor incluido) | Solo evaluaciones cualitativas del autor | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime propio |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B nominales, ~7B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Mistral NemoChonk Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95B nominales, ~7B activos | no disponible | no disponible | no disponible | Hugging Face (origen) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base y origen en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo describe como version de prueba para trabajo de agente, no como modelo de proposito general.
- Layout no uniforme de expertos: Transformers, vLLM y llama.cpp no han sido validados; el uso fuera del runtime incluido puede fallar.
- Evaluacion muy limitada: una sola prueba por condicion; no garantiza el mantenimiento del rendimiento general tras la poda.
- El servidor incluido es solo para evaluacion local: texto unicamente, decodificacion greedy, 16.384 tokens de entrada y salida combinados, salida maxima de 4.096 tokens y una herramienta por respuesta.
- Por encima de 2.048 tokens de historial se usa atencion densa completa, por lo que las salidas pueden diferir de las del modelo original con atencion dispersa.
- El checkpoint fuente ya habia pasado por ablacion direccional; el autor recomienda usar un entorno aislado al evaluar ejecucion de herramientas.
- Idiomas limitados a japones e ingles; no se declara soporte para castellano.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Licencia Mistral 5 Ecosystem Open-Weight License con aviso de atribucion a Mistral: es necesario revisar la seccion 2 antes de uso o redistribucion, y las restricciones comerciales no estan detalladas en la informacion disponible.
- Los tensores de vision y MTP estan presentes pero no se usan en el servidor de texto incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/swdq/NemoChonk-Nano-95B-A7B-Uncensored-OMP-10K
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Revision fuente del modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- Modelo origen de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (incluida en el repositorio): LICENSE.md
