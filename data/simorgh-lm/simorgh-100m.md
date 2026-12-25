# simorgh-lm/simorgh-100m

## Resumen

Simorgh 100M es un modelo de lenguaje en persa (farsi) entrenado completamente desde cero por el proyecto simorgh-lm: tokenizador, arquitectura y entrenamiento, sin reutilizar pesos preentrenados de terceros. Se trata de un GPT decoder-only de aproximadamente 105,6 millones de parametros, con 14 capas, 12 cabezas de atencion y ancho 768, disenado para generar texto en persa y mantener conversaciones basicas.

El modelo resuelve un nicho concreto: disponer de un LM pequeno, entrenado de forma reproducible en hardware de consumo (una RTX 5060 de 8 GB y Colab gratuito) y con licencia MIT, orientado a experimentacion e investigacion en modelado del persa. Su contexto es de solo 512 tokens y su entrenamiento se baso en 2.000 millones de tokens procedentes de Wikipedia en persa y FineWeb-2.

Es relevante ahora por su caracter didactico y abierto: publica el checkpoint, el codigo de arquitectura, los datos usados y la receta de ajuste conversacional (incluida una fase de penalizacion tipo NPO a partir de valoraciones positivas y negativas), lo que lo convierte en una referencia util para estudiar pipelines completos de entrenamiento en idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 14 capas, 12 cabezas, ancho 768, posiciones aprendidas, embeddings atados |
| Parametros totales | ~105,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint de precision completa en PyTorch; cuantizacion a 8/4 bits posible via PyTorch pero no documentada) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, diccionario con `model`, `model_args` y `tokenizer` serializado como JSON) |
| Tokenizador | Byte-level BPE, 8.000 tokens, entrenado sobre los mismos datos |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT clasica de tipo decoder-only: 14 bloques transformer con 12 cabezas de atencion multi-cabeza, dimension de modelo de 768, codificacion de posiciones aprendida y embeddings de entrada y salida atados. El tokenizador es un Byte-level BPE de 8.000 tokens, entrenado conjuntamente a partir de los datos de preentrenamiento.

El preentrenamiento cubre 61.000 pasos sobre 2.000 millones de tokens, utilizando Wikipedia en persa y FineWeb-2 en persa. El proceso comenzo a partir de un modelo de 30 millones de parametros que se fue ampliando ("grown") y se ejecuto en una RTX 5060 de 8 GB y en Colab gratuito, promediando pesos cada 1.000 pasos entre entornos. La perdida de validacion final fue de 2,81 en el paso 61.000.

Sobre el modelo base se realizo un ajuste conversacional con los conjuntos Aya (persa), SynTran-fa, Persian Chat (traduccion de UltraChat), mauxitalk-persian y pares de titulo de Wikipedia al primer parrafo. Posteriormente se aplico un ajuste adicional a partir de valoraciones positivas y negativas recogidas en la pagina de chat del proyecto, con una penalizacion de estilo NPO para las respuestas negativas. El formato de chat es `پرسش: <pregunta>\nپاسخ: <respuesta><|endoftext|>`, repetido para turnos anteriores.

## Capacidades

- Generacion de texto en persa (farsi) con fluidez sintactica en frases cortas.
- Conversacion multi-turno muy basica, limitada por la ventana de 512 tokens.
- Formato de chat simple (`پرسش` / `پاسخ`) y cierre con el token `<|endoftext|>`.
- Generacion autoregresiva con muestreo top-k y temperatura (el ejemplo de la model card usa top-k 40 y temperatura 0,7).
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo de razonamiento explicito ni etiquetas think documentadas.
- No incluye capacidades de vision, audio ni multimodalidad.
- Ajuste conversacional a partir de valoraciones humanas escasas (NPO-style).

## Casos de uso

- Investigacion y experimentacion academica sobre entrenamiento de LM desde cero en idiomas de bajos recursos: el proyecto publica tokenizador, arquitectura, datos y receta completa, por lo que sirve como caso de estudio reproducible en una GPU de gama de consumo.
- Prototipado rapido de interfaces conversacionales en persa con respuestas cortas: su formato de chat `پرسش`/`پاسخ` permite integrarlo directamente en un chat simple sin postprocesado complejo.
- Evaluacion de tecnicas de ajuste por preferencias (NPO-style) en modelos pequenos: la model card documenta el uso de valoraciones positivas y negativas para penalizar respuestas rechazadas, lo que lo hace adecuado como banco de pruebas para experimentos de alineamiento a baja escala.
- Benchmark de referencia para comparar arquitecturas o tecnicas de entrenamiento en un modelo de 100 M de parametros con presupuesto de 2B tokens: permite medir efectos de cambios en tokenizador, estrategia de croissance o learning rate.
- Fine-tuning ligero o destilacion para tareas persas de dominio restringido (por ejemplo, generacion de titulares cortos o completado de texto): el tamano de 105,6 M y el checkpoint PyTorch permiten adaptaciones en placas modestas.
- Demostracion docente de pipelines completos (datos, tokenizacion, pretraining, post-training y despliegue) gracias a que todo el codigo y los pesos estan publicados con licencia MIT.
- Generacion de borradores textuales para moderacion o clasificacion posterior en persa, siempre que se aplique una capa de validacion externa por su tendencia a inventar contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada por el autor es la perdida de validacion final: 2,81 en el paso 61.000.

## Requisitos de hardware

- Inferencia en CPU: el checkpoint en precision completa (~0,7 GB) cabe facilmente en RAM convencional y se ejecuta con PyTorch estandar; no hay datos de latencia publicados.
- VRAM estimada en GPU: aproximadamente 0,5-1 GB para el modelo en FP32 con contexto corto (512 tokens), segun el ejemplo de la model card; no se reportan cifras medidas.
- GPU de referencia del proyecto: RTX 5060 de 8 GB para entrenamiento; Colab gratuito tambien se uso para entrenamiento, lo que indica que la inferencia cabe holgadamente en cualquier GPU de gama media o baja con al menos 2-4 GB.
- Entrenamiento completo reproducible en GPU consumer de 8 GB y entornos en la nube gratuitos, segun el autor.
- Opciones de despliegue: la model card indica carga via `torch.load` con `huggingface_hub` y la clase `GPT` del repositorio de codigo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos en GGUF ni en formatos compatibles de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Simorgh 100M | ~105,6 M | 512 | Persa | MIT | Entrenado desde cero en hardware de consumo, checkpoint PyTorch |
| Modelos persa comparables (por ejemplo, familia de modelos persas pequenos disponibles en Hugging Face) | no disponible | no disponible | Persa (en general) | variable | No se dispone de datos especificos en la informacion proporcionada |

No se dispone en la informacion proporcionada de resultados de benchmarks ni de datos de modelos equivalentes de referencia para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es pequeno: escribe persa fluido pero comete errores de contenido, de razonamiento y hechos.
- Riesgo elevado de alucinacion: puede generar afirmaciones falsas, sesgadas o inventadas, incluso en respuestas de apariencia fluida.
- No debe usarse para decisiones medicas, legales, financieras ni de otra indole critica, segun la model card.
- Ventana de contexto muy limitada (512 tokens), lo que restringe conversaciones largas y tareas de recuperacion de informacion.
- Monolingue: solo persa (fa); no hay soporte documentado de castellano ni de otros idiomas.
- Ausencia de tool calling, function calling, modo de razonamiento y capacidades multimodales.
- Licencia MIT permisiva, pero los datos de origen tienen licencias diversas (Wikipedia CC BY-SA 4.0, FineWeb-2 ODC-By 1.0, Aya Apache 2.0, SynTran-fa, Persian Chat y mauxitalk-persian MIT), por lo que conviene revisar obligaciones de atribucion al redistribuir derivados.
- Solo se distribuye un checkpoint PyTorch (`best.pt`); no hay versiones cuantizadas oficiales y la integracion con motores de inferencia optimizados no esta documentada.
- Proyecto en fase temprana (creado en diciembre de 2026, sin descargas ni likes registrados), por lo que la validacion comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/simorgh-lm/simorgh-100m
- Codigo: https://github.com/Persian-GPT/simorgh
- Demo de chat: https://persian-gpt.github.io/simorgh/chat/
- Sitio del proyecto: https://persian-gpt.github.io/simorgh/
- Canal de Telegram: https://t.me/SimorghGPT
- Dataset FineWeb-2 (persa): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset SynTran-fa: https://huggingface.co/datasets/SLPL/syntran-fa
- Dataset Persian Chat: https://huggingface.co/datasets/saied/Persian_Chat_Dataset
- Dataset mauxitalk-persian: https://huggingface.co/datasets/xmanii/mauxitalk-persian
