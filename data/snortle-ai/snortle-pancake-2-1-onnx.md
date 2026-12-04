# Snortle-AI/Snortle-Pancake-2.1-ONNX

## Resumen
Snortle Pancake 2.1 es un modelo de lenguaje pequeno (unos 200,9 millones de parametros) desarrollado por Snortle-AI (Hiram Jiang) y construido sobre bloques xLSTM con atencion mLSTM en lugar de un transformer clasico. Se trata de un fine-tune de chat del modelo base Snortle Pancake 2, entrenado sobre el dataset completo SmolTalk, y su objetivo es ofrecer generacion de texto conversacional en CPU convencional sin necesidad de GPU.

La relevancia de este lanzamiento esta en su distribucion en formato ONNX, con pesos en fp32 e int8, pensada para ejecucion en navegador o en maquina local. Con 27 bloques, dimension de modelo de 768 y una ventana de contexto de solo 512 tokens, el modelo se posiciona como una alternativa ligera para prototipos, demos y aplicaciones de chat de baja latencia en hardware de consumo.

El modelo esta publicado bajo licencia "other" (no estandar), solo soporta ingles y su repo ocupa 1,1 GB. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (bloques mLSTM) |
| Parametros totales | 200.853.828 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | fp32 (model.onnx) e int8 (model_i8.onnx) |
| Idiomas soportados | ingles (en) |
| Licencia | other (no estandar, consultar terminos del autor) |
| Formato de pesos | ONNX |
| Bloques | 27 |
| d_model | 768 |
| Cabezas de atencion | 6 (tamano de cabeza 128) |
| Vocabulario | 12.288 tokens (BPE byte-level) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento
La arquitectura se basa en xLSTM con bloques mLSTM, una familia recurrente propuesta como alternativa a los transformers con coste de contexto lineal. El modelo tiene 27 bloques, d_model de 768 y 6 cabezas de atencion con tamano de cabeza 128, lo que da un total de 200.853.828 parametros. El tokenizador es un BPE byte-level con vocabulario de 12.288 tokens.

El modelo se inicializa desde los pesos preentrenados de Snortle Pancake 2, cuyo corpus de preentrenamiento incluye Cosmopedia-v2, FineWeb-Edu (deduplicado), Python-Edu y GSM8K. El fine-tune de chat usa la configuracion "all" de SmolTalk (HuggingFaceTB/smoltalk) durante 1 epoca, mas un pequeno conjunto propio de conversaciones de identidad y politica matematica repetido 3 veces. Se entreno con learning rate 1e-4, warmup y decaimiento lineal, alcanzando una perdida de validacion final de 0,936 sobre datos de chat reservados. El formato de chat es `<s> <mask> question <unk> answer </s>`, con la perdida calculada solo sobre la respuesta.

## Capacidades
- Generacion de texto conversacional en ingles con formato de chat multi-turno.
- Fine-tune especifico para dialogos de asistente (SmolTalk), con respuestas de estilo instructivo.
- Razonamiento matematico basico: el modelo plantea problemas pero comete errores aritmeticos y de unidades en cadenas de varios pasos.
- Generacion de codigo limitada, heredada del preentrenamiento con Python-Edu; no hay datos publicados de rendimiento en codigo.
- Ejecucion en CPU pura gracias al formato ONNX int8, con aproximadamente 68-72 tokens/s en un Intel i5-9600K a 4 hilos en decodificacion greedy.
- Despliegue en navegador mediante ONNX Runtime Web (el autor menciona uso en navegador).
- No se documenta soporte de tool calling, function calling, agentes ni vision o audio.

## Casos de uso
- Prototipado de chatbots en local: el modelo puede gestionar conversaciones de chat de hasta 512 tokens de contexto en un portatil sin GPU, lo que permite iterar sobre prompts y formatos antes de pasar a un modelo mayor.
- Demos en navegador: al distribuirse en ONNX, puede cargarse con ONNX Runtime Web para una demo de chat completamente client-side, sin coste de servidor ni envio de datos a terceros.
- Asistente de texto en dispositivos de bajos recursos: con int8 y ~200M de parametros, cabe en entornos con poca RAM y CPU modesta, adecuado para aplicaciones de escritorio o embedded con requisitos de privacidad.
- Generacion de respuestas cortas y plantillas: util para tareas de reescritura breve, resumenes de una o dos frases o generacion de variaciones de texto donde no se requiere precision factual.
- Educacion y experimentacion con arquitecturas xLSTM: sirve como caso practico para estudiar el comportamiento de mLSTM en tareas de chat y comparar con transformers del mismo tamano.
- Filtrado o clasificacion conversacional ligera: puede emplearse para generar etiquetas o respuestas de fallback en pipelines donde el coste por token es critico.
- Base para fine-tunes propios: al ser un modelo pequeno con licencia abierta (aunque no estandar), es un punto de partida asequible para ajustar un chat de dominio especifico en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es de velocidad: aproximadamente 68-72 tokens/s en decodificacion greedy con ONNX int8, 4 hilos, sobre un Intel i5-9600K (CPU only), en ejecuciones en caliente de 256 tokens.

## Requisitos de hardware
- VRAM: no aplica; el modelo esta pensado para CPU. En fp32 ocupa aproximadamente 800 MB de pesos; en int8, alrededor de 200 MB, mas overhead de runtime.
- GPU: no se requieren. No hay datos publicados sobre rendimiento en GPU.
- CPU: funciona en CPU de consumo; el autor reporta 68-72 tokens/s en un Intel i5-9600K con 4 hilos.
- Memoria RAM: se estima por debajo de 2 GB para inferencia en int8, aunque no se documenta oficialmente.
- Despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), llama.cpp no soporta xLSTM de forma nativa, y vLLM/TGI no estan documentados para esta arquitectura.
- Latencia y throughput: solo el dato del autor en i5-9600K; el rendimiento variara segun maquina.

## Comparativa con modelos similares
No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas. A continuacion se comparan caracteristicas estructurales con modelos pequenos de proposito general, sin afirmar superioridad en rendimiento.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| Snortle Pancake 2.1 | ~200,9 M | 512 | xLSTM (mLSTM) | other | ONNX |
| SmolLM2-135M | 135 M | 8.192 | Transformer | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1 B | 2.048 | Transformer | Apache 2.0 | safetensors, GGUF |

La comparativa muestra que Snortle Pancake 2.1 tiene una ventana de contexto muy inferior (512 tokens) y un ecosistema de despliegue mas limitado (solo ONNX), mientras que los modelos transformer de tamano similar ofrecen contextos mucho mayores y soporte en llama.cpp, vLLM y Ollama.

## Limitaciones y advertencias
- Debil en matematicas de varios pasos: suele plantear bien el problema y fallar en la aritmetica o en las unidades.
- Repeticion de frases en salidas largas, especialmente sin penalizacion por repeticion.
- Sensibilidad a errores tipograficos en el prompt.
- Modelo pequeno: respuestas genericas, deriva del tema y ocasionalmente responde con historias o listas no relacionadas.
- No es una fuente fiable de hechos; cualquier dato importante debe verificarse.
- Solo soporta ingles; no se documenta multilinguismo.
- Contexto de 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia "other" no estandar: es necesario revisar los terminos del autor antes de uso comercial.
- El sistema de "Snortz Coins" del chat de Snortle cuenta el uso en tokens generados (on-device) o tiempo (servidor); conviene revisar si afecta a integraciones.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces
- Hugging Face: https://huggingface.co/Snortle-AI/Snortle-Pancake-2.1-ONNX
- Modelo base Snortle Pancake 2: no disponible en la informacion proporcionada (referenciado en la model card)
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Web del autor: https://snortle.net
