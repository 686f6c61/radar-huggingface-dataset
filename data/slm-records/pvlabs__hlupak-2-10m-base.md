# SLM-Records/pvlabs__Hlupak-2-10M-Base

## Resumen

Hlupak-2-10M-Base es un modelo de lenguaje base de 9.985.792 parámetros (10M con embeddings atados, 7,9M sin ellos) desarrollado por PingVortex Labs y publicado en el Hub bajo el identificador SLM-Records/pvlabs__Hlupak-2-10M-Base. Se trata de un modelo causal de arquitectura Qwen3 (12 capas, hidden size 256, 4 cabezas de atención con 1 KV head, head dim 64, MLP SwiGLU de 640 y RoPE con theta 500k) entrenado desde cero en una sola RTX 5060 Ti durante una hora, con un total de 0,56B tokens vistos.

Su relevancia no está en el rendimiento, sino en su papel como punto de partida investigable: es el checkpoint preentrenado de Hlupak-2-10M-Instruct y está pensado para experimentos de fine-tuning y como baseline académico. Aproximadamente el 13% de su preentrenamiento incluyó chat, razonamiento paso a paso con etiquetas think y transcripciones sintéticas de búsqueda y calculadora, de modo que ya conoce esos formatos y abarata el ajuste posterior. No es un modelo conversacional: continúa texto en inglés con estilo enciclopédico o de manual, pero mezcla hechos y deriva tras unas pocas frases.

La ventana de contexto es de 8192 tokens, con un vocabulario de 8256 tokens de BPE personalizado que incluye tokens de herramienta y de razonamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (12 capas, hidden size 256, 4 cabezas de atención, 1 KV head, head dim 64, MLP SwiGLU 640, RoPE theta 500k) |
| Parametros totales | 9.985.792 (con embeddings atados); 7,9M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales: vocabulario de 8256 tokens con BPE personalizado (incluye tokens de herramienta y de razonamiento), formato de texto plano sin plantilla de chat, tamano del repositorio 0.0 GB.

## Arquitectura y entrenamiento

Arquitectura transformer causal derivada de Qwen3, con 12 capas, dimensión de modelo 256, 4 cabezas de atención y una única KV head (atención con GQA extremo, ratio 4:1), dimensión de cabeza 64, MLP SwiGLU con dimensión intermedia 640 y RoPE con theta 500k para la extensión de contexto. Los embeddings de entrada y salida están atados.

El entrenamiento se realizó en una única GPU consumer RTX 5060 Ti durante 1 hora, procesando 0,56B tokens en total: primero 0,54B tokens con contexto de 1k y después 0,02B tokens con contexto de 8k. La mezcla de datos tiene enfoque "knowledge-first": texto web educativo 40%, artículos de enciclopedia y fichas de datos 22%, texto estilo manual 11%, comprensión lectora (documento seguido de pregunta respondida a partir de él) 9%, chat 7%, transcripciones sintéticas de razonamiento y búsqueda 6% y matemáticas 5%. Las preguntas de los benchmarks fueron eliminadas de los datos de entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Continuacion de texto en ingles con estilo enciclopedico o de manual.
- Conocimiento declarativo basico de hechos, aunque poco fiable a partir de unas frases.
- Formato de razonamiento paso a paso con etiquetas think (aprendido durante el preentrenamiento, no ajustado por instrucciones).
- Conocimiento del formato de invocacion de herramientas (tool calling) y de transcripciones de busqueda y calculadora, transferible mediante fine-tuning.
- Capacidad incipiente de comprension lectora: el dataset incluye un 9% de pares documento-pregunta.
- Aritmetica basica por exposicion a datos sinteticos de calculadora.
- Sin capacidad de chat: no existe plantilla conversacional ni ajuste por instrucciones.
- Sin soporte multilingue: solo ingles.
- Sin vision, audio ni otras modalidades.

## Casos de uso

- Baseline de investigacion en escalado: sirve como referencia de "modelo diminuto entrenado en una hora" para comparar curvas de perdida y efectividad de datos frente a modelos de 13M y 15M en la misma familia.
- Fine-tuning de formato de razonamiento: el 13% de datos con etiquetas think y transcripciones sinteticas permite ajustar a un modelo que razone paso a paso con presupuestos muy bajos de GPU.
- Fine-tuning de tool calling en entornos educativos: al conocer ya el formato de invocacion de herramientas, se puede adaptar a una API sencilla de calculadora o busqueda sin partir de un modelo generico.
- Prototipado de pipelines de generacion de texto en CPU o GPU de gama baja: con menos de 10M de parametros cabe en cualquier dispositivo y permite validar codigo de inferencia, tokenizadores y evaluacion antes de escalar a modelos mayores.
- Experimentos de destilacion y compresion: como modelo alumno de 10M tokens de vocabulario propio (8256) resulta util para medir perdida de calidad al reducir vocabulario y profundidad.
- Generacion de texto enciclopedico de relleno para pruebas de interfaz: produce frases fluidas en estilo de manual que sirven para poblar mocks de UI o tests de carga sin depender de modelos grandes.
- Estudio de mezclas de datos: la mezcla detallada publicada (40% web educativo, 22% enciclopedia, 11% manual, etc.) permite reproducir y comparar el efecto de cada componente en un presupuesto de 0,56B tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión en %, mismos scripts para todos los modelos; bits per byte medido sobre el texto de validación propio de Hlupak-14M, lo que favorece a Hlupak-14M):

| Modelo base | Parametros | Preentrenamiento | Fact quiz | Holdout quiz | ARC-Easy | ARC-Challenge | HellaSwag | Bits per byte |
|---|---|---|---|---|---|---|---|---|
| Hlupak-2-10M-Base | 10,0M | 1 h, 0,56B tokens | 67,5 | 56,6 | 43,0 | 23,7 | 26,8 | 1,086 |
| Hlupak-2-13M-Base | 13,1M | 3,3 h, 1,5B tokens | 65,5 | 62,3 | 45,8 | 20,4 | 26,1 | 0,979 |
| Hlupak-14M base | 15,7M | ~67 min | 72,3 | 73,6 | 42,6 | 22,4 | 26,1 | 0,995 |

Notas de los autores: el holdout quiz nunca se usó para elegir datos de entrenamiento, por lo que es la prueba de conocimiento más justa; con un 24% menos de parámetros y un tercio de los tokens, el 10M sabe menos hechos que el 13M. ARC-Challenge y HellaSwag están en el nivel de azar (25%) para todos los modelos de este tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en fp16 (unos 20 MB de pesos) más la caché KV, que con 8192 tokens de contexto, 12 capas y 1 KV head de dimensión 64 ocupa del orden de decenas de MB en fp16.
- GPU recomendadas: cualquier GPU con soporte de PyTorch, incluidas integradas; el entrenamiento original se hizo en una RTX 5060 Ti.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: transformers (referencia de la model card), y en principio text-generation-inference y endpoints compatibles según los tags del Hub; no se documenta compatibilidad con llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Holdout quiz | Licencia | Estado |
|---|---|---|---|---|---|
| Hlupak-2-10M-Base | 10,0M | 8192 | 56,6 | Apache 2.0 | Base, no chat |
| Hlupak-2-13M-Base | 13,1M | no disponible | 62,3 | no disponible | Base, no chat |
| Hlupak-14M base | 15,7M | no disponible | 73,6 | no disponible | Base, no chat |
| Hlupak-2-10M-Instruct | 10M | no disponible | no disponible | no disponible | Ajustado para chat y herramientas |

Frente a Hlupak-2-13M-Base, el 10M sacrifica 5,7 puntos de holdout quiz (56,6 frente a 62,3) a cambio de un 24% menos de parámetros y un tercio de los tokens vistos, pero iguala o supera en ARC-Challenge (23,7 frente a 20,4) y mantiene el contexto de 8192 tokens que los modelos comparados no declaran. Frente a Hlupak-14M base, pierde 17 puntos de conocimiento factual. Para conversación, la alternativa directa de la misma familia es Hlupak-2-10M-Instruct.

## Limitaciones y advertencias

- Inventa hechos y deriva del tema tras unas pocas frases; el propio autor advierte que no se deben creer los datos que genera.
- No es un modelo de chat: no tiene plantilla conversacional ni ajuste por instrucciones; para chat y herramientas hay que usar Hlupak-2-10M-Instruct.
- Solo entrenado en inglés; no apto para otros idiomas.
- No está pensado para generar código ni para tareas críticas de seguridad.
- Los benchmarks de razonamiento y sentido común (ARC-Challenge, HellaSwag) están en el nivel de azar (25%).
- Las métricas de bits per byte se midieron sobre el texto de validación de Hlupak-14M, lo que sesga la comparación a favor de ese modelo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso, pero el rendimiento del modelo en producción no está validado.
- Los ficheros de pesos y el repo aparecen con 0 descargas y tamaño 0.0 GB en el Hub, lo que sugiere un artefacto recién publicado o sin verificación de acceso; conviene comprobar la integridad de los pesos antes de integrarlos en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/pvlabs__Hlupak-2-10M-Base
- Modelo instruct de la misma familia: https://huggingface.co/pvlabs/Hlupak-2-10M-Instruct
- Organizacion en GitHub: https://github.com/PingVortexLabs
- Sitio del autor: https://pingvortex.com
