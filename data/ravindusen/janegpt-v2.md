# RavinduSen/JaneGPT-v2

## Resumen

Raxen-v2 (anteriormente JaneGPT-v2) es un clasificador de intenciones de 7,87 millones de parametros desarrollado por Ravindu Senanayake (Raxen Labs, Sri Lanka). Su proposito es identificar la intencion de comandos de voz cortos en ingles dentro de un conjunto cerrado de 22 clases, sirviendo como nucleo de enrutamiento de comandos para el asistente de voz offline JANE. El modelo nace de la necesidad de sustituir a Llama 3 8B en tareas simples, donde este ultimo introducia latencias de 10 a 22 segundos para comandos como subir el volumen.

Arquitectura transformer decoder-only de 8 capas con cabeza de clasificacion, dimension de embedding de 256, 8 cabezas de atencion con GQA (4 cabezas KV), RoPE, SwiGLU y RMSNorm. Con un checkpoint de unos 30 MB y 256 tokens de longitud maxima de secuencia, esta disenado para despliegue en edge y hardware de consumo. Alcanza un 88,6 % de accuracy en validacion y aproximadamente 17 ms de inferencia en GPU.

Es relevante por su enfoque hiperespecializado: en lugar de un LLM generativo, un modelo compacto entrenado desde cero (arquitectura, tokenizador BPE propio y pipeline incluidos) que resuelve una unica tarea con baja latencia y sin dependencia de la nube. El repositorio tiene 14 descargas y 2 likes en Hugging Face en el momento de la consulta, y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only + cabeza de clasificacion |
| Parametros totales | 7,87 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoint de ~30 MB; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de ~30 MB, segun la model card); no se indica safetensors ni GGUF |
| Dimension de embedding | 256 |
| Cabezas de atencion / KV | 8 / 4 (GQA) |
| Capas | 8 |
| Dimension oculta FFN | 672 |
| Tamano de vocabulario | 8.192 |
| Tokenizador | BPE propio |
| Clases de salida | 22 intenciones |
| Accuracy (validacion / entrenamiento) | 88,6 % / ~96,7 % |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una cabeza de clasificacion sobre la representacion final, configurado para clasificacion de secuencias cortas. Las decisiones tecnicas documentadas son GQA con 4 cabezas KV frente a 8 cabezas de atencion (reduce memoria sin perder expresividad), codificacion posicional RoPE (mejor generalizacion de longitud que embeddings aprendidos), activacion SwiGLU (gradientes mas suaves que ReLU en este tamano) y RMSNorm (mas simple y rapido que LayerNorm). El tokenizador BPE se construyo especificamente para comandos hablados cortos, con un vocabulario de 8.192 tokens.

El entrenamiento se realizo con PyTorch 2.0+ sobre una NVIDIA RTX 3050 Ti (4 GB de VRAM), CPU AMD Ryzen 9 5900HX y 16 GB de RAM, complementado con ejecuciones extendidas en Google Colab. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card indica explicitamente que los datos de entrenamiento son privados y no se publican. Tampoco se documenta ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de intenciones en 22 clases cerradas: volumen (subir, bajar, fijar, silenciar), brillo (subir, bajar, fijar), media (reproducir, pausar, siguiente, anterior), apps (abrir, cerrar, cambiar), busqueda en navegador, recordatorios, captura de pantalla, lectura y explicacion de pantalla, deshacer, salir de JANE y conversacion general (`chat`).
- Prediccion con puntuacion de confianza y top-k (se documenta `predict_top_k` con k configurable).
- Clasificacion sensible al contexto conversacional: el metodo `predict` acepta un diccionario `context` con la ultima intencion, lo que permite resolver entradas ambiguas como "not enough" tras `volume_up`.
- No genera texto: el modelo devuelve unicamente la etiqueta de intencion y su confianza.
- No realiza extraccion de entidades; no hay slots ni parametros asociados a la intencion.
- Soporte de tool calling / function calling: no disponible en el modelo (el enrutamiento de comandos haria las veces de despacho de acciones, pero no se documenta un protocolo de herramientas).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingue: solo ingles.

## Casos de uso

- Enrutamiento de comandos en asistentes de voz offline: integrado en un pipeline de ASR a modelo a ejecutor de acciones, clasifica frases de 1 a 15 palabras en aproximadamente 17 ms en GPU, eliminando la latencia de 10 a 22 segundos que introducia un LLM de 8B en el asistente JANE.
- Control domotico por voz en dispositivos empotrados: con 7,87 M de parametros y un checkpoint de ~30 MB, cabe en placas con poca memoria y permite clasificar ordenes de volumen, brillo y media sin conexion a la nube.
- Deteccion de intenciones en chatbots de dominio acotado: las 22 clases cubren volumen, media, apps, recordatorios y busqueda, por lo que sirve como primera etapa de un enrutador que derive las peticiones a manos o flujos especificos.
- Desambiguacion con contexto de dialogo breve: el parametro `context={"last_intent": ...}` permite resolver respuestas elipticas ("not enough", "a bit more") en conversaciones multi-turno de pocos turnos.
- Filtro previo a un LLM mayor: clasificar primero si el comando es una accion del sistema o una consulta abierta (`chat`) evita invocar un modelo generativo costoso en las ordenes rutinarias.
- Prototipado y educacion en NLP: al ser un modelo entrenado desde cero con arquitectura, tokenizador y pipeline propios, sirve como referencia didactica de clasificacion de intenciones con transformer pequeno.
- Clasificacion de comandos en aplicaciones de escritorio: los ejemplos de la model card muestran predicciones de alta confianza en frases como "open chrome" (98 %) o "play some music" (96 %), utiles para automatizacion de escritorio local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son los siguientes.

| Metrica | Valor |
|---|---|
| Accuracy de entrenamiento | ~96,7 % |
| Accuracy de validacion | 88,6 % |
| Inferencia en GPU | ~17 ms |
| Tamano del checkpoint | ~30 MB |

Ejemplos de prediccion publicados por el autor:

| Entrada | Intencion predicha | Confianza |
|---|---|---|
| "increase the volume" | volume_up | 86 % |
| "make it louder" | volume_up | 90 % |
| "turn down the brightness" | brightness_down | 80 % |
| "open chrome" | app_launch | 98 % |
| "play some music" | media_play | 96 % |
| "search for cats on youtube" | browser_search | 94 % |
| "set a reminder for 5 minutes" | set_reminder | 96 % |
| "take a screenshot" | screenshot | 88 % |
| "undo that" | undo | 92 % |
| "hello" | chat | 97 % |

No hay comparativa con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB con pesos en fp32 (checkpoint de ~30 MB), por lo que cabe en cualquier GPU de consumo y en CPU.
- GPU recomendadas: el autor entreno en una NVIDIA RTX 3050 Ti de 4 GB; la inferencia es viable en cualquier GPU, incluidas integradas.
- Cabe en GPU de consumo: si, en cualquier modelo (incluso RTX 20xx/30xx de gama baja, GTX 16xx o iGPU), dado el tamano de 7,87 M de parametros.
- CPU: entrenamiento realizado con un AMD Ryzen 9 5900HX y 16 GB de RAM; no se reportan metricas de inferencia en CPU.
- Opciones de despliegue: el codigo de ejemplo se distribuye como modulo Python (`from model.classifier import JaneGPTClassifier`) dentro del repositorio clonado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: ~17 ms por inferencia en GPU segun el autor; no se reporta throughput ni rendimiento en CPU.

## Comparativa con modelos similares

No se ha publicado una comparativa con modelos similares en la informacion disponible. Las alternativas dentro de la propia familia Raxen son las siguientes:

| Modelo | Descripcion | Parametros | Licencia |
|---|---|---|---|
| Raxen-v2 (este modelo) | Clasificador de 22 intenciones | 7,87 M | MIT |
| Raxen-v2-Janus | Modelo con conciencia de contexto, misma base de diseno | no disponible | no disponible |
| Raxen-v3 | Generacion 3: frases completas con hasta cuatro acciones | no disponible | no disponible |

Frente a clasificadores de intenciones basados en BERT o en LLM generativos, no hay datos comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasificacion de intenciones: no genera texto ni realiza ninguna otra tarea.
- Conjunto cerrado de 22 clases: cualquier comando fuera del conjunto se clasifica como `chat`, lo que puede ocultar errores en produccion.
- Solo ingles: no hay soporte multilingue documentado.
- Entradas cortas: optimizado para frases de 1 a 15 palabras y con longitud maxima de 256 tokens.
- Sin extraccion de entidades: devuelve unicamente la etiqueta de intencion, por lo que parametros como la aplicacion concreta o el valor exacto de volumen deben resolverse fuera del modelo.
- Riesgo de sobreajuste: la accuracy de entrenamiento (~96,7 %) supera en casi 8 puntos a la de validacion (88,6 %), lo que sugiere un margen de mejora en generalizacion; el dataset de entrenamiento es privado y no verificable de forma independiente.
- Sesgos: no se documentan analisis de sesgo; al ser un modelo pequeno entrenado con datos privados de comandos de voz, la cobertura de vocabulario, acentos y variantes idiomaticas del ingles es desconocida.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; debe conservarse el aviso de copyright y la licencia.
- Caveats de produccion: el codigo mantiene los nombres de clase originales `JaneGPT` por compatibilidad; la model card indica que hay modelos sucesores (Raxen-v2-Janus, Raxen-v3) y que el repositorio se ha renombrado de `RavinduSen/JaneGPT-v2` a `raxenlabs/Raxen-v2`, con redireccion automatica de los enlaces antiguos.

## Enlaces

- Hugging Face (repositorio original, redirige al nuevo): https://huggingface.co/RavinduSen/JaneGPT-v2
- Hugging Face (repositorio actual): https://huggingface.co/raxenlabs/Raxen-v2
- Organizacion Raxen Labs en Hugging Face: https://huggingface.co/raxenlabs
- Raxen-v2-Janus: https://huggingface.co/raxenlabs/Raxen-v2-Janus
- Raxen-v3: https://huggingface.co/raxenlabs/Raxen-v3
- Proyecto JANE AI Assistant en GitHub: https://github.com/Ravindu-S/JANE-AI-Assistant
- Codigo original de JaneGPT-v2 en GitHub: https://github.com/Ravindu-S/JaneGPT-v2
- Perfil de GitHub de Raxen Labs: https://github.com/raxenlabs
