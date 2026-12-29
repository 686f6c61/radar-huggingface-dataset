# sunshy-1/Ouro-2.6B-DSpark

## Resumen

Ouro-2.6B-DSpark es un modelo borrador (draft model) paralelo entrenado específicamente para acelerar la inferencia de ByteDance/Ouro-2.6B mediante decodificación especulativa. Lo publica el usuario sunshy-1 como parte del trabajo *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers* (arXiv:2612.41996), y forma parte de la colección LoopedSpec-Bench. No es un modelo generativo de propósito general: es un componente auxiliar que predice varios tokens en paralelo para que el modelo objetivo los verifique en una sola pasada.

El interés de esta pieza radica en que los transformers con bucles (looped transformers) como Ouro-2.6B repiten capas internas durante la inferencia, lo que cambia las condiciones en las que funciona la decodificación especulativa clásica. DSpark adapta además el número de posiciones a verificar de forma dinámica, de modo que el borrador propone una longitud variable según la confianza. El resultado que reporta el autor son métricas de speedup y longitud media de aceptación (mean acceptance length) tanto en peticiones individuales como en continuous batching.

El repositorio ocupa 0,6 GB y contiene únicamente los dos ficheros necesarios para el borrador (`config.json` y `model.safetensors`), con 303.066.625 parámetros según los metadatos del Hub. No se ha publicado información sobre licencia, idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador paralelo para decodificacion especulativa sobre un transformer con bucles (looped transformer); arquitectura interna no detallada |
| Parametros totales | 303.066.625 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

DSpark es un draft model paralelo: en lugar de generar tokens de forma autorregresiva uno a uno, predice múltiples tokens simultáneamente y decide cuántas posiciones someter a verificación en cada paso. Está diseñado como complemento de Ouro-2.6B, un modelo base de ByteDance construido sobre transformers con bucles, donde las capas se aplican repetidamente y por tanto el coste por token verificado difiere del de un transformer estándar. El paper asociado, *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers*, aborda precisamente cómo revisar la decodificación especulativa en ese régimen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; el modelo card no las menciona y el repositorio solo publica los pesos del borrador y las instrucciones de evaluación. La innovación técnica destacable es la combinación de predicción paralela con adaptación dinámica del número de posiciones a verificar, evaluada con las métricas de speedup y mean acceptance length en GSM8K bajo peticiones individuales y continuous batching.

## Capacidades

- Predicción paralela de múltiples tokens como borrador para decodificación especulativa sobre Ouro-2.6B.
- Adaptación dinámica del número de posiciones a verificar en cada paso de decodificación.
- Integración con el harness de evaluación LoopedSpec-Bench (tareas como GSM8K, métodos como DSpark).
- Evaluación en modo de petición individual y en continuous batching.
- No es un modelo de chat ni de generación autónoma: no se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo propias. Su única función es servir de borrador para el modelo objetivo.

## Casos de uso

- Aceleración de la inferencia de Ouro-2.6B en producción: DSpark se carga junto al modelo objetivo y propone tokens en paralelo que Ouro verifica en una pasada, reduciendo el número de pasos de decodificación necesarios para generar la misma secuencia.
- Servidores de inferencia con continuous batching: el autor reporta métricas de speedup y longitud media de aceptación específicamente en este régimen, que es el habitual en despliegues con vLLM o TGI y múltiples peticiones concurrentes.
- Evaluación comparativa de métodos de decodificación especulativa: el repositorio forma parte de LoopedSpec-Bench, de modo que sirve para reproducir los experimentos del paper con `bash code/run.sh --models ouro26 --tasks GSM8K --methods DSpark`.
- Investigación sobre transformers con bucles: al ser un borrador entrenado para un modelo de capas repetidas, permite estudiar cómo se comporta la aceptación especulativa cuando el coste de verificación no es el de un transformer estándar.
- Reducción de latencia en tareas de razonamiento matemático: la evaluación publicada se realiza sobre GSM8K, un escenario donde las respuestas son largas y la decodificación especulativa tiene margen para amortizar el coste de verificación.
- Reproducción de resultados académicos: el modelo card documenta los comandos exactos de descarga y ejecución, lo que facilita la réplica de las cifras del paper en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card indica que el harness LoopedSpec-Bench reporta speedup y mean acceptance length en peticiones individuales y continuous batching sobre GSM8K, pero no incluye las cifras concretas en la información proporcionada.

## Requisitos de hardware

- El borrador pesa 0,6 GB en safetensors y tiene 303 millones de parámetros, por lo que cabe holgadamente en cualquier GPU de consumo; el cuello de botella es el modelo objetivo Ouro-2.6B, no DSpark.
- VRAM estimada del borrador: aproximadamente 0,6 GB en precisión nativa (fp32/bf16 según el fichero) más overhead de activaciones; no se especifica la precisión exacta de los pesos.
- GPU recomendadas: no disponibles en la documentación; para el conjunto borrador + objetivo, una RTX 4090 o superior es suficiente por tamaño, y A100/H100 para cargas con continuous batching.
- Despliegue: el flujo documentado es el harness LoopedSpec-Bench con `hf download` y `bash code/run.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el autor remite al paper y al repositorio para los valores de speedup y mean acceptance length.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos borrador comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base ByteDance/Ouro-2.6B, cuya licencia tampoco se detalla aquí.
- El modelo es un borrador acoplado a Ouro-2.6B; no funciona como modelo generativo independiente ni se garantiza su utilidad con otros modelos objetivo.
- No se documentan idiomas soportados; la evaluación publicada se limita a GSM8K.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera de dominio, porque el modelo no genera respuestas finales por sí mismo.
- La fecha de creación del repositorio (2026) y el identificador arXiv asociado deben verificarse antes de citarlo en producción.
- El número de descargas (33) y de likes (0) indica un uso muy limitado; no hay evidencia comunitaria de estabilidad en despliegues reales.
- Solo se publican `config.json` y `model.safetensors`; cualquier dependencia de código del harness LoopedSpec-Bench debe obtenerse del repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunshy-1/Ouro-2.6B-DSpark
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B/tree/1ed04250da1a9936042725d302e81c8fa2ab5abd
- Colección LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Código: https://github.com/sunshy-1/LoopedSpec-Bench
- Paper: https://arxiv.org/abs/2612.41996
