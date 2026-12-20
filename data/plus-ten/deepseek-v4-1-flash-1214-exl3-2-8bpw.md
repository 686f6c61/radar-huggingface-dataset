# Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion en formato EXL3 (exllamav3) del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario Plus-Ten. Se trata de un modelo de arquitectura MoE con cuantizacion de precision mixta por experto: cada experto enrutado recibe un ancho de bits distinto (entre 2,5 y 4 bits para las matrices up, y entre 3 y 4 bits para las matrices down) asignado mediante un solver que optimiza el error ponderado por el trafico de enrutamiento en decodificacion.

El pack ocupa 203,2 GB y almacena los expertos enrutados a 2,778 bits de media, con atencion y experto compartido a 4 bits (5 bits en capas concretas), cabezal de salida e indexer a 6 bits, y el drafter DSpark a 4 bits. Las tablas Engram no se incluyen en el pack y se leen de los shards originales 47 y 48. El modelo esta orientado a generacion de texto y conversacion, con soporte declarado para ingles, coreano y chino, y licencia MIT.

Su relevancia radica en que demuestra una cuantizacion agresiva (2,778 bits medios en expertos enrutados) con una perdida de calidad medida muy contenida: KL de 0,0143 en respuestas finales frente al checkpoint original, y 97,31 % de coincidencia en el token top-1, superando en la misma herramienta de evaluacion al pack EXL3 de 2,9 bpw de Mia-AiLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, experto compartido, indexer y drafter DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se mencionan 6 de 384 expertos enrutados por capa en 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con precision mixta por experto (2,5 / 3 / 3,5 / 4 bits en up; 3 / 3,5 / 4 bits en down; 4-5 bits en atencion y experto compartido; 6 bits en cabezal de salida e indexer; 4 bits en drafter) |
| Idiomas soportados | en, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, requiere exllamav3 para decodificar) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 384 expertos enrutados por capa en 40 capas (6 activos por token), experto compartido, mecanismo de indexer, tablas Engram en las capas 1 y 14, y un drafter DSpark con cabezas markov y de confianza. El checkpoint original se publica en FP8/FP4 (revision `1589ebaa`). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

La innovacion de este pack es la asignacion de anchos de bits por experto: el peso de error de cada experto se calcula como el peso de la capa multiplicado por la cuota del experto en la potencia de salida enrutada en posiciones de decodificacion. Un solver elige un par (up, down) por experto sobre la rejilla disponible manteniendo fijos los bytes de decodificacion, y luego reparte el presupuesto restante de forma voraz. El resultado son 13.269 expertos up a 2,5 bits, 1.343 a 3, 517 a 3,5 y 231 a 4 (media 2,600), y 12.371 expertos down a 3 bits, 1.827 a 3,5 y 1.162 a 4 (media 3,135). Los anchos por capa y por experto estan en `config.json` (`quantization_config.widths`) y los detalles por paso en `quantization_report.json`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento: la evaluacion mide por separado tokens de "thinking" y respuestas finales, lo que indica soporte de etiquetas think.
- Capacidades multilingues en ingles, coreano y chino.
- Vision: el pack conserva el vision tower del checkpoint original sin cuantizar.
- Decodificacion especulativa mediante el drafter DSpark (mtp.0-2) cuantizado a 4 bits.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento multi-turno de alta calidad en produccion: el pack conserva el 97,31 % de coincidencia en el token top-1 en respuestas finales respecto al checkpoint original, lo que permite desplegar el modelo con menos memoria que la version FP8/FP4 sin degradar sustancialmente la calidad de respuesta.
- Servicio de chat multilingue (en/ko/zh): el modelo soporta los tres idiomas declarados y el modo de pensamiento, adecuado para asistentes conversacionales en esos mercados.
- Analisis de imagenes combinado con texto: el vision tower se mantiene sin cuantizar, por lo que las capacidades multimodales del modelo base se conservan en el pack.
- Inferencia en hardware con memoria limitada: al reducir el pack a 203,2 GB frente a los 213 GB del pack de 2,9 bpw, permite cargar el modelo en configuraciones de GPU con menos VRAM agregada, por ejemplo en un nodo multi-GPU o en un GB10 para evaluacion.
- Evaluacion y benchmarking de tecnicas de cuantizacion: el pack incluye `tools/kl/evalkl_dsv41.py` y `quantization_report.json`, utiles para reproducir la medicion de KL y comparar estrategias de precision mixta.
- Generacion de codigo y matematicas: no hay datos especificos de benchmarks en la informacion disponible, pero al ser un modelo de la familia DeepSeek-V4.1 conserva las capacidades del base; su uso en pipelines de CI/CD requeriria validacion propia.
- Despliegue con exllamav3: el formato EXL3 exige el runtime exllamav3 (`LinearEXL3`), por lo que es adecuado para entornos que ya usan ese stack de inferencia.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de cuantizacion (KL y coincidencia top-1) frente al checkpoint original, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles.

| Metrica (misma herramienta, 66 prompts, 333.615 tokens) | Este pack | Mia v3 2.9 bpw |
|---|---:|---:|
| KL en respuestas finales | 0,0143 | 0,0181 |
| Coincidencia top-1 en respuestas finales | 97,31 % | 97,06 % |
| KL en thinking | 0,0233 | 0,0292 |
| Coincidencia top-1 en thinking | 93,81 % | 93,11 % |
| KL en todos los tokens del asistente | 0,0218 | 0,0274 |
| Coincidencia top-1 en todos los tokens del asistente | 94,37 % | 93,75 % |
| KL en todas las posiciones (incluido prompt) | 0,0336 | 0,0410 |
| Bits en expertos enrutados / tamano del pack | 2,778 / 203,2 GB | 2,90 / 213 GB |

Distribucion de colas (KL por token, respuestas finales): mediana 9,29e-07 frente a 1,14e-06; p99 0,235 frente a 0,305; peor 1 % 0,415 frente a 0,544. PPL del original / este pack / Mia en respuestas finales: 1,223 / 1,233 / 1,236. Comprobacion de referencia superada: NLL medio menos entropia +0,0120 ± 0,0026 nats, top-1 hit menos probabilidad top media -0,29 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 203,2 GB en disco; ademas hay que cargar las tablas Engram desde los shards 47 y 48 del checkpoint original, mas las activaciones y el KV cache. No se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: no disponible de forma explicita; la evaluacion se realizo en una GB10 con el original y el pack ejecutandose capa a capa en paralelo.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere un entorno multi-GPU o con memoria agregada muy superior a 203 GB.
- Opciones de despliegue: exllamav3 (`LinearEXL3`, pesos y activaciones fp16, sumas fp32, sin prefill INT8) es el runtime implicito del formato; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se indica que un token decodificado lee 3,05 GB de pesos de expertos enrutados (frente a 2,96 GB si todos los expertos se leyeran por igual a la media almacenada).

## Comparativa con modelos similares

| Modelo | Bits en expertos enrutados | Tamano del pack | KL (respuestas finales) | Top-1 (respuestas finales) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este pack (Plus-Ten, EXL3 2.8 bpw) | 2,778 | 203,2 GB | 0,0143 | 97,31 % | MIT | Hugging Face |
| Mia-AiLab EXL3 v3 2.9 bpw | 2,90 | 213 GB | 0,0181 | 97,06 % | no disponible | Hugging Face |
| Checkpoint original DeepSeek-V4.1-Flash-1214 (FP8/FP4) | n/a | no disponible | referencia | referencia | no disponible en la informacion | Hugging Face |

La comparacion solo es valida con la misma herramienta, filas y scoring; el pack comparado reporta KL 0,0101 / top-1 97,13 % con sus propios datos y contexto, cifras no comparables entre si.

## Limitaciones y advertencias

- La cuantizacion a 2,778 bits introduce degradacion medida: KL de 0,0143 en respuestas finales y 0,0233 en tokens de pensamiento, con un peor 1 % de tokens llegando a KL 0,415.
- Las tablas Engram no estan en el pack: es obligatorio disponer de los shards 47 y 48 del checkpoint original para ejecutar el modelo.
- Requiere exllamav3 como runtime; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- No hay datos sobre sesgos, riesgo de alucinacion, longitud de contexto ni comportamiento fuera de en, ko y zh.
- El recuento de parametros no esta verificado y no debe inferirse de los tags ni del tamano del repo.
- La licencia MIT se declara en el pack, pero no se detalla la licencia del modelo base ni restricciones adicionales de uso comercial.
- El pack tiene 183 descargas y 1 like en el momento de la consulta; es una publicacion reciente (creada el 17 de diciembre de 2026) con validacion comunitaria limitada.
- La evaluacion de calidad se limita a 66 prompts generados por el propio modelo base, por lo que puede no representar todos los dominios de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack comparado de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Herramienta de evaluacion KL: `tools/kl/evalkl_dsv41.py` (incluida en el repositorio del modelo)
