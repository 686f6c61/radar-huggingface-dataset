# Shokou1/Qwen3.5-4B-Twinkle-Think

## Resumen

Twinkle-Think es un adaptador LoRA (PEFT) sobre el modelo base Qwen3.5-4B, desarrollado por el usuario Shokou1, que aborda un problema concreto de los modelos con modo de razonamiento: los bucles de repetición durante el pensamiento extendido. Segun la model card, con Qwen3.5-4B en modo thinking voraz y un presupuesto de 2048 tokens, exactamente 84 de 128 problemas de matematicas y codigo caen en bucles de repeticion de 16 gramos, desperdiciando cerca del 35% de los tokens de pensamiento. El adaptador se entrena para producir trazas cortas y sin bucles, y se complementa con controladores de parada en tiempo de ejecucion.

El modelo base Qwen3.5-4B emplea una arquitectura hibrida de 32 capas con atencion lineal Gated DeltaNet y GQA en proporcion 3:1. El adaptador aqui publicado tiene rango r=8, alpha=16 y 5,41 millones de parametros, y se entrena durante 3 epocas sobre 77 trazas cortas verificadas sin bucles. Segun los datos del autor, alcanza 105/128 aciertos en 46,4 segundos sobre un conjunto ciego de 136 items, frente a 102/128 en 63,5 segundos del modelo base en modo thinking.

La relevancia del proyecto reside en su enfoque de eficiencia en test-time compute: en lugar de aumentar el presupuesto de razonamiento, reduce el desperdicio computacional detectando y evitando bucles, con controladores sin entrenamiento adicional y un detector de replay calibrado que logra 104/128 aciertos en 29,9 segundos (2,13x mas rapido) sobre el mismo conjunto ciego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B hibrida: 32 capas, 3:1 Gated DeltaNet (atencion lineal) + GQA; adaptador LoRA sobre el modelo base |
| Parametros totales | 4B (modelo base); adaptador LoRA de 5,41M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los experimentos cubren ventanas de 8K, 16K y hasta 24,7K tokens |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; existen pesos fusionados en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); pesos fusionados BF16 en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer hibrido de 32 capas que combina capas de atencion lineal Gated DeltaNet con capas de atencion GQA en una proporcion 3:1. El adaptador LoRA tiene rango 8, alpha 16 y 5,41 millones de parametros entrenables, y se entrena durante 3 epocas (91,7 segundos, 9,58 GiB de memoria) sobre 77 trazas cortas sin bucles verificadas con WASI. Segun el autor, el adaptador fusionado no introduce coste de velocidad (factor 1,000x respecto al base).

El proyecto incluye ademas componentes sin entrenamiento y de analisis: un controlador de aterrizaje suave en cache viva (`twinkle_shift.py`) que no anade pesos ni KV extra; un detector de replay calibrado (`replay_detector.py`) con umbral fijo q_dev=0,7469 y auditoria contrafactual bit-exacta sobre la cache hibrida GDN+GQA; y un indexador Lookahead de 3 capas y 2,72M de parametros para monitorizacion asincrona en un side-stream CUDA. La innovacion central es el control del pensamiento (thinking control) y la parada contrafactual (counterfactual halting) para reducir el test-time compute sin degradar la precision.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con presupuesto controlado de tokens.
- Razonamiento matematico y resolucion de problemas con trazas cortas sin bucles de repeticion.
- Generacion y comprension de codigo, incluyendo tareas de depuracion y trazas verificadas.
- Control de parada temprana (early stopping) mediante detectores de replay calibrados.
- Monitorizacion asincrona en side-stream para reranking durante la decodificacion.
- Recuperacion estricta de informacion en ventanas largas (8K y 16K tokens) en modo no-thinking.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible; el protocolo de evaluacion es estrictamente de un turno y sin herramientas.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico en produccion con coste controlado: el adaptador reduce el desperdicio de tokens en bucles, lo que abarata la inferencia en tareas de matemáticas con presupuesto de pensamiento acotado.
- Generacion de codigo con trazas verificadas: el entrenamiento sobre trazas cortas sin bucles permite integrar el modelo en pipelines que necesitan respuestas concisas y verificables.
- Sistemas de atencion al cliente con contexto largo: la recuperacion estricta en ventanas de 8K y 16K tokens en modo no-thinking lo hace adecuado para conversaciones multi-turno con documentos extensos.
- Despliegue en dispositivo (on-device): el tamano de 4B y el adaptador de 5,41M de parametros permiten ejecucion en hardware de consumo, segun la orientacion del autor hacia inferencia on-device.
- Investigacion sobre test-time compute: el conjunto de controladores (parada por replay, side-stream, indexador Lookahead) sirve como banco de pruebas para estudiar la relacion calidad-latencia en modelos con razonamiento.
- Evaluacion de eficiencia en decodificacion: el detector de replay calibrado permite auditar contrafactualmente la cache hibrida y medir el ahorro de tokens post-bucle en entornos de investigacion.
- Moderacion de contenido generado: el control de parada y la deteccion de repeticiones ayudan a evitar salidas degeneradas en sistemas de generacion automatica.

## Benchmarks y rendimiento

Resultados sobre el conjunto ciego de 136 items (protocolo de un turno, sin herramientas, decodificacion voraz, BF16, 1x RTX 5090 Laptop 24 GB), segun los datos de la model card:

| Configuracion | Aciertos | Tiempo (s) | Factor de velocidad | Notas |
|---|---|---|---|---|
| Base_Think (2048) | 102/128 | 63,52 | 1,00x | Referencia; 84/128 con bucles |
| RFT_Think (adaptador LoRA) | 105/128 | 46,37 | 1,37x | 77 trazas, 5,41M parametros |
| Twinkle-Think (controlador sin entrenamiento) | 100/128 | 31,6 | 2,01x | Bucles 84 a 8 |
| S4.1 Replay-Stop + RFT_Think | 104/128 | 29,85 | 2,13x | 0/64 falsas paradas en matematicas |

Otros datos reportados: recuperacion estricta en 8K/16K de 8/8 en modo no-thinking con 3,07 segundos; indexador Lookahead con mejora de 28,6% a 38,7% en 1 capa y 84,4% en union de 8 capas; overhead del side-stream de +0,64% a 16K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los experimentos se ejecutaron en BF16 sobre una RTX 5090 Laptop de 24 GB, suficiente para el modelo base de 4B mas el adaptador y los controladores.
- GPU recomendadas: RTX 5090 (24 GB) validada por el autor; por tamano, cabria en RTX 4090 (24 GB) y GPUs de 16 GB con cuantizacion, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: si, segun la orientacion on-device del autor y el despliegue en 24 GB en BF16.
- Opciones de despliegue: PEFT para carga del adaptador; pesos fusionados BF16 en repositorio separado; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 46,4 segundos por conjunto de 128 items con el adaptador (0,36 s/item) y 29,9 segundos con el detector de replay (0,23 s/item) en la RTX 5090 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (conjunto ciego 128 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base, thinking 2048) | 4B | No disponible | 102/128 en 63,5 s | Apache 2.0 | Hugging Face (Qwen) |
| Twinkle-Think (este adaptador + controladores) | 4B + 5,41M | No disponible | 105/128 en 46,4 s (adaptador); 104/128 en 29,9 s (replay) | Apache 2.0 | Hugging Face (Shokou1) |
| Alternativas de 4B con razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa mas amplia; los unicos datos comparables son los del propio modelo base Qwen3.5-4B reportados por el autor.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0,0 GB, lo que puede indicar que los pesos no estan efectivamente subidos o que la publicacion es muy reciente.
- Los resultados proceden de un unico conjunto ciego de 136 items y un protocolo estrictamente de un turno y sin herramientas; no hay validacion independiente.
- El detector de replay reporta 2/64 falsas paradas en codigo ciego, lo que puede truncar respuestas validas en produccion.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento equivalente en castellano.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo corrige, solo reduce bucles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B y de los pesos fusionados en sus repositorios respectivos.
- El proyecto depende de controladores externos (scripts de Python y calibracion) para lograr los mejores resultados; el adaptador por si solo ofrece una mejora menor (1,37x).
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con otros modelos de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Think
- Pesos fusionados BF16: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Think-Merged
- Repositorio Stage 1: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1
- Pesos Stage 1 fusionados: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1-Merged
- Coleccion Twinkle-4B: https://huggingface.co/collections/Shokou1/twinkle-4b-qwen35-4b-hybrid-recurrence-and-pareto-study-6b160d40f60c9646a513e939
- Codigo y paper (GitHub): https://github.com/ShokouP/twinkle-think
- Demo interactiva (Space): https://huggingface.co/spaces/Shokou1/Twinkle-4B-Stage1-Explorer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
