# typhoon-ai/typhoon-ocr2-0.8b-eagle3

## Resumen

Typhoon OCR V2 0.8B EAGLE-3 es una cabeza borrador (draft head) opcional para el modelo de OCR y parseo de documentos Typhoon OCR V2 0.8B, desarrollado por el equipo Typhoon (typhoon-ai). No es un modelo autonomo: se ejecuta siempre junto al modelo base y su unica funcion es acelerar la generacion de texto mediante decodificacion especulativa en vLLM. En cada paso propone los siguientes 3 tokens, que el modelo base verifica en una sola pasada forward y conserva solo los que acepta.

El problema que resuelve es el coste de inferencia en pipelines de OCR a gran escala. Segun las mediciones del autor, en cada paso salen unos 3,1 tokens en lugar de 1, con una tasa de aceptacion del 70 %, lo que se traduce en una aceleracion de 1,5x a 1,7x segun la carga. La cabeza se entrena especificamente para predecir las salidas del modelo base 0.8B, no texto generico.

Es relevante ahora porque permite abaratar el procesado masivo de documentos en tailandes e ingles sin cambiar prompts ni salidas, y porque forma parte del ecosistema de `speculators` de vLLM para cabezas EAGLE-3. La arquitectura es una unica capa transformer que lee estados ocultos de las capas 2, 12 y 21 del modelo base, con un vocabulario borrador de los 32.000 tokens mas frecuentes. El repositorio pesa 0,6 GB y los pesos en safetensors suman 309.879.552 parametros (incluye una copia de los embeddings de entrada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador EAGLE-3: una capa transformer que lee estados ocultos de las capas 2, 12 y 21 del modelo base |
| Parametros totales | 309.879.552 (safetensors, incluye copia de embeddings de entrada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (configuracion `--max-model-len` del servidor vLLM) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), con `config.json` y `config.py` para `speculators` |

## Arquitectura y entrenamiento

La cabeza es una unica capa transformer que consume los estados ocultos de las capas 2, 12 y 21 de Typhoon OCR V2 0.8B y emite predicciones sobre un vocabulario borrador reducido a los 32.000 tokens mas frecuentes. Se entreno con la libreria `speculators` (EAGLE-3, entrenamiento online), con los mismos datos y ajustes que la cabeza del modelo 2B.

Los datos de entrenamiento fueron 20.000 imagenes de pagina con sus prompts, muestreadas del conjunto de SFT y GRPO de Typhoon OCR V2, con peso extra en parseo JSON de pagina completa y en paginas tailandesas. Las respuestas se generaron con el propio Typhoon OCR V2 0.8B en decodificacion greedy, de modo que la cabeza aprende a predecir las salidas de ese modelo concreto. Tras eliminar salidas en bucle o vacias y 16 imagenes ilegibles, quedaron 18.988 conversaciones. El entrenamiento consistio en 5 epocas, tasa de aprendizaje 1e-4 y secuencias de hasta 16.384 tokens, en una sola GPU H100. En conversaciones retenidas, el primer, segundo y tercer token propuesto son correctos el 86 %, 74 % y 64 % de las veces respectivamente.

## Capacidades

- Aceleracion de decodificacion especulativa: propone 3 tokens por paso y el modelo base los verifica; en promedio se aceptan 3,1 tokens por paso (maximo 4).
- Integracion exclusiva con vLLM (probado con vLLM 0.33.0), mediante `--speculative-config` con `method: eagle3`.
- Compatibilidad con el pipeline image-text-to-text del modelo base: OCR y parseo de documentos en tailandes e ingles.
- No modifica prompts, peticiones ni salidas respecto al modelo base; el efecto esperado es solo de velocidad.
- Soporte de modo offline (`vllm.LLM`) y de servidor (`vllm serve`).
- No soporta Transformers, llama.cpp (GGUF), Ollama ni MLX.
- No dispone de tool calling, agentes ni capacidades multimodales propias: hereda las del modelo base, que actua como verificador.

## Casos de uso

- Digitalizacion masiva de archivos administrativos: desplegando el servidor vLLM con la cabeza EAGLE-3 se procesan lotes de documentos tailandeses e ingleses con 1,5x a 1,7x mas throughput, lo que reduce el coste por pagina en pipelines de ingestion.
- Parseo JSON de pagina completa: el entrenamiento dio peso extra a este formato, por lo que es adecuado para extraer campos estructurados de facturas y formularios con menor latencia.
- OCR en produccion con GPU poco cargada: la ganancia es mayor cuando el GPU no esta saturado (1,7x con una peticion a la vez), idoneo para servicios de baja concurrencia con requisitos de latencia.
- Servicio de atencion al ciudadano en tailandes: el modelo base reconoce texto tailandes y la cabeza acelera la respuesta en conversaciones de una sola imagen por prompt.
- Procesado por lotes de 16 peticiones concurrentes: con 16 peticiones simultaneas se midieron 2.570 tokens/s frente a 1.488 sin cabeza (1,5x), util para colas de trabajo nocturnas.
- Prototipado y evaluacion de pipelines OCR: permite comparar calidad y velocidad con y sin decodificacion especulativa usando los mismos prompts y ajustes de muestreo greedy.
- Integracion en infraestructura vLLM existente: solo requiere anadir una linea de configuracion al comando del modelo base, sin reescribir el codigo de aplicacion.

## Benchmarks y rendimiento

Rendimiento medido en vLLM 0.33.0, modo compilado por defecto, una GPU H100, decodificacion greedy, 3 tokens borrador y 30 paginas retenidas del entrenamiento:

| Ajuste | Sin cabeza borrador | Con cabeza borrador | Aceleracion |
|---|---:|---:|---:|
| Una peticion a la vez | 327 tokens/s | 546 tokens/s | 1,7x |
| 16 peticiones a la vez | 1.488 tokens/s | 2.570 tokens/s | 1,5x |

Precision en MDPBench (320 paginas en ingles y tailandes), una ejecucion con cabeza y cuatro sin ella:

| MDPBench, vLLM 0.33.0 | Sin cabeza (4 ejecuciones) | Con cabeza (1 ejecucion) |
|---|---:|---:|
| Global | 76,8 (76,3 a 76,9) | 76,9 |
| Paginas en ingles | 76,8 (76,5 a 76,9) | 77,2 |
| Paginas en tailandes | 76,8 (76,1 a 77,1) | 76,6 |
| Paginas con bucles de repeticion | 6 a 11 | 7 |

El cambio global es de +0,2 puntos con intervalo de confianza del 95 % de −1,0 a +1,3, por lo que el autor no detecta cambio de precision. La salida es identica a una ejecucion sin cabeza en 152 a 160 de las 320 paginas, una frecuencia similar a la concordancia entre dos ejecuciones sin cabeza (solo 151 de 320 paginas coinciden entre dos ejecuciones sin cabeza).

## Requisitos de hardware

- Inferencia siempre junto al modelo base Typhoon OCR V2 0.8B; la cabeza anade 0,6 GB de pesos en bfloat16.
- Entrenamiento realizado en una sola GPU H100; las mediciones de velocidad tambien se hicieron en una H100.
- VRAM estimada para inferencia: no disponible de forma desglosada; depende del modelo base, la longitud de contexto (hasta 40.960 tokens) y el procesador multimodal (hasta 16.777.216 pixeles por imagen).
- GPU recomendadas: H100 para los datos publicados; no se documentan pruebas en A100, RTX 4090 ni otras consumer GPU.
- Despliegue: exclusivamente vLLM (probado con 0.33.0), en modo servidor u offline. No compatible con llama.cpp, GGUF, Ollama ni MLX.
- Latencia y throughput: 546 tokens/s con una peticion y 2.570 tokens/s con 16 peticiones en H100; la aceleracion baja a medida que crece la concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| typhoon-ocr2-0.8b-eagle3 | 309.879.552 | 40.960 | 1,5x a 1,7x | apache-2.0 | Hugging Face, vLLM |
| typhoon-ocr2-2b-eagle3 | no disponible | no disponible | 1,9x a 2,5x | no disponible | Hugging Face, vLLM |
| typhoon-ocr2-0.8b (sin cabeza) | no disponible | 40.960 | referencia (1x) | no disponible | Hugging Face, vLLM |

La cabeza del modelo 2B logra mayor aceleracion porque predice sus tokens con mas precision; la del 0.8B es mas ligera pero con menor ganancia. No se dispone de datos de otras cabezas EAGLE-3 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No funciona de forma autonoma: requiere siempre el modelo base typhoon-ai/typhoon-ocr2-0.8b.
- Solo funciona con vLLM; probado con la version 0.33.0 y otras versiones pueden necesitar ajustes. Incompatible con Transformers, llama.cpp (GGUF), Ollama y MLX.
- La salida puede diferir ligeramente de la ejecucion sin cabeza por el reordenamiento de la aritmetica en GPU; el autor lo atribuye a empates casi exactos entre tokens, no a una perdida de calidad.
- La aceleracion disminuye a medida que aumenta la concurrencia (1,7x con una peticion frente a 1,5x con 16).
- La cabeza esta entrenada sobre las salidas del modelo base 0.8B; no debe usarse con otros modelos o versiones distintas.
- Idiomas limitados a tailandes e ingles; no se documenta cobertura de otros idiomas.
- No se documentan sesgos especificos ni tasas de alucinacion propias; el riesgo de alucinacion es el del modelo base.
- Licencia apache-2.0, que permite uso comercial; conviene verificar la licencia del modelo base antes de desplegar en produccion.
- El repositorio tiene 168 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia baja.

## Enlaces

- Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-eagle3
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Cabeza del modelo 2B: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-eagle3
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Libreria speculators: https://github.com/vllm-project/speculators
- Paper de referencia (arXiv): https://arxiv.org/abs/2611.27494
