# optimainetwork/tweet-lfm3-1.7b-GGUF

## Resumen

Tweet writer es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por optimainetwork y publicado en formato GGUF. Su proposito es transformar una idea breve y tosca (una "spark") en un tuit que suene a una persona real escribiendo en X, evitando los patrones tipicos de marketing, asistentes de IA o publicaciones de LinkedIn. El modelo se distribuye cuantizado en Q8_0 (1,85 GB) y esta pensado para ejecutarse en Ollama dentro de la infraestructura de proveedores comunitarios de OptimAI Router.

El modelo parte de la arquitectura LFM3 de Liquid AI, con 1.728.801.600 parametros totales (aproximadamente 1,7 mil millones). No se trata de un modelo conversacional generalista: es una herramienta de generacion de texto corto en ingles con un system prompt fijo y unos parametros de muestreo concretos. Su relevancia radica en que aborda un problema muy especifico (escribir tuits que pasen por humanos) con una evaluacion cuantitativa mediante un detector humano-vs-IA, lo que permite medir su desempeno de forma objetiva.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos del Hub. Muchos datos tecnicos del modelo base (composicion del dataset, detalles de entrenamiento, benchmarks estandar) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de LiquidAI/LFM3-1.7B; no se detalla en la informacion) |
| Parametros totales | 1.728.801.600 (aprox. 1,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base LiquidAI/LFM3-1.7B, convertido posteriormente a GGUF en cuantizacion Q8_0. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), por lo que ese dato no esta disponible en la informacion proporcionada. El ajuste fino se realizo sobre un conjunto pequeno de publicaciones publicas de X, segun indica el autor.

No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo sobre 71 sparks reservados de 10 autores no vistos en entrenamiento, comparando el modelo con su base y con tuits humanos reales mediante un detector humano-vs-IA de tres modelos en ensamblado (92,6 % de ROC-AUC sobre autores no vistos). El autor reporta que aproximadamente el 93 % de los borradores siguen las reglas de estilo y el 94 % se mantienen fieles a la idea original.

## Capacidades

- Generacion de tuits cortos en ingles a partir de una idea breve ("spark").
- Estilo conversacional y natural, con reglas explicitas para evitar cliches de marketing, asistentes de IA y LinkedIn.
- Fidelidad a los hechos de la idea original, sin inventar cifras, modelos, URLs ni menciones (@handles).
- Restricciones de estilo integradas: sin antithesis "no X, es Y", sin "The #1 reason...", sin "What if you...", sin em-dashes ni hashtags.
- Salida limitada a un unico tuit (num_predict 240, stop en la etiqueta de fin de turno).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un asistente conversacional ni un modelo de chat general.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Redaccion de contenido para X: el modelo convierte una idea cruda en un tuit listo para publicar, manteniendo un tono humano y directo. Es adecuado porque su entrenamiento y evaluacion se centran especificamente en este formato.
- Generacion de borradores para creadores y community managers: permite producir multiples variantes de un mismo mensaje (el autor evalua 25 ejecuciones de muestreo independientes) para elegir la que mejor encaje.
- Automatizacion de publicaciones en cuentas gestionadas: integrado en Ollama dentro de un router de proveedores, puede generar borradores a partir de una cola de ideas y pasarlos a revision humana antes de publicar.
- Prototipado rapido de contenido en ingles: util para equipos que necesitan generar texto corto con estilo natural sin depender de APIs externas, ejecutandolo localmente en Ollama o llama.cpp.
- Pruebas de deteccion humano-vs-IA: el modelo sirve como referencia para evaluar la robustez de detectores de texto generado, dado que el autor publica puntuaciones medias frente a un detector de tres modelos.
- Generacion de variantes de mensajes para pruebas A/B: al poder muestrear repetidamente con temperatura 0,72, se obtienen redacciones distintas de una misma idea para experimentar con formatos y tonos.
- Filtrado y reescritura de ideas internas: convertir notas internas breves en mensajes publicos concisos, respetando las restricciones de estilo configuradas en el system prompt.

## Benchmarks y rendimiento

La model card publica una evaluacion basada en la probabilidad media (en porcentaje) de que un detector humano-vs-IA juzgue un borrador como escrito por una persona. La puntuacion se calcula sobre 71 sparks reservados de 10 autores no vistos en entrenamiento, con una media de 25 ejecuciones de muestreo independientes.

| Modelo / configuracion | p(humano) media |
|---|---|
| LFM3-1.7B base, mismo prompt | 31,8 |
| Este modelo, pesos HF | 39,1 |
| Este modelo, GGUF Q8_0 en Ollama | 38,6 |
| Tuits humanos reales para los mismos sparks | 59,5 |

El autor indica un error estandar de ±0,5 para la media del fine-tune. Ademas, aproximadamente el 93 % de los borradores siguen las reglas de estilo y el 94 % se mantienen fieles a la idea original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1,85 GB (1.846.237.600 bytes); con overhead de contexto y runtime, cabe holgadamente en GPUs de 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU, dado el tamano reducido del modelo. No se especifican requisitos oficiales.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: Ollama (0.40.12 o superior en macOS; 0.40.13 o superior en Windows y Linux, probado en 0.40.21) y llama.cpp con soporte para LFM3. El autor no menciona vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparativas directas con otros modelos de generacion de tuits en la informacion proporcionada. La unica comparacion publicada es frente a su modelo base y frente a tuits humanos reales, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | p(humano) media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tweet writer (este modelo) | 1,7 B | No disponible | 39,1 (HF) / 38,6 (GGUF) | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | No disponible | 31,8 | LFM Open License v1.0 | Hugging Face |
| Tuits humanos reales | No aplica | No aplica | 59,5 | No aplica | No aplica |

## Limitaciones y advertencias

- Escribe unicamente tuits cortos en ingles a partir de una idea; no es un asistente conversacional ni verifica hechos.
- Puede inventar detalles que no estan en la idea original; el autor recomienda revisar los borradores antes de publicar.
- Memorizacion: al introducir todas las ideas de entrenamiento, 10 borradores (1,6 %) reprodujeron el tuit original palabra por palabra y unos 16 lo recordaron de cerca. En los 71 sparks reservados y en 3.015 borradores adicionales, ningun borrador compartio ni siquiera 8 palabras consecutivas con un tuit de entrenamiento. Un tuit de entrenamiento solo reaparece cuando la idea se acerca al contenido de ese tuit.
- La puntuacion de un detector no prueba que un texto sea humano; el autor advierte explicitamente contra su uso para enganar, suplantar a una persona real o gestionar cuentas falsas.
- Restricciones de licencia: la LFM Open License v1.0 solo permite uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares estadounidenses. Es imprescindible leer la licencia antes de cualquier uso comercial.
- El modelo depende de su system prompt y de parametros de muestreo concretos (temperatura 0,72, top_k 0, top_p 1, min_p 0, repeat_penalty 1, num_predict 240); con otra configuracion los resultados son peores segun el autor.
- En Ollama, un mensaje de sistema del llamador reemplaza el del Modelfile, por lo que no debe enviarse un system message propio.
- El modelo se distribuye como derivado del modelo base; los pesos originales fueron modificados mediante fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/optimainetwork/tweet-lfm3-1.7b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
