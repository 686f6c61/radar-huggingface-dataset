# whcl412/FinchAI-Rune3.1-Preview

## Resumen

FinchAI-Rune3.1-Preview es un ajuste fino por LoRA del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, desarrollado por el usuario whcl412 bajo el paraguas del proyecto FinchAI. Se trata de un modelo de generacion de texto de aproximadamente 8.950 millones de parametros (9.01B segun la model card) orientado a conversacion multi-turno, tool calling y razonamiento con contexto largo. Su relevancia radica en que es la primera version del proyecto entrenada en la nube (RTX PRO 6000 de 96 GB) sobre una base de 9B con contexto nativo de 256K, frente a la version anterior construida sobre MiniCPM5-2B con contexto de solo 1024 tokens.

El modelo hereda la arquitectura de MiMo-V2.6, que combina atencion lineal con atencion completa (24 capas lineales y 8 capas full), e incorpora un tokenizador y plantilla de chat compatibles con el ecosistema Qwen. El ajuste se realizo con LoRA de rango 32 sobre 7 capas de proyeccion, con 58,2 millones de parametros entrenables (0,65 % del total), y se fusiono posteriormente en los pesos finales en formato safetensors.

La ficha del autor documenta explicitamente los defectos detectados y corregidos (salida de meta-razonamiento en preguntas cortas), los problemas de integracion con transformers (dos tokens EOS, carga separada del tokenizador) y los riesgos de sobreajuste, lo que lo convierte en un caso interesante para evaluar practicas de publicacion transparente en modelos pequenos ajustados por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion lineal y atencion completa (24 capas linear + 8 capas full), clase Qwen3_5ForConditionalGeneration con torre visual |
| Parametros totales | 8.953.803.264 (~9.01B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256K nativo (entrenado con secuencias de 32768; datos de ajuste de 8K a 15K) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/f16; el autor menciona f16 completo de 16,69 GiB) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Parametros entrenables (LoRA) | 58,2M (0,65 %) con r=32, alpha=64 |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Tamano del repo | 17,9 GB |

## Arquitectura y entrenamiento

El modelo parte de MiMo-V2.6-Distill-Qwen-9B, una arquitectura hibrida que intercala 24 capas de atencion lineal con 8 capas de atencion completa, lo que permite manejar contextos muy largos con un coste computacional subcuadratico. La clase de transformers es Qwen3_5ForConditionalGeneration e incluye una torre visual heredada del modelo base, aunque el ajuste de FinchAI se centra exclusivamente en texto. El autor senala que no se instalaron las dependencias opcionales flash-linear-attention ni causal_conv1d, por lo que la inferencia usa la implementacion de referencia (mas lenta pero numericamente correcta).

El ajuste fino se realizo en dos fases sobre un conjunto de datos propio de 1272 muestras mas 40 muestras de reparacion especifica. La composicion del dataset es: 302 de multiturno (40 de ellas de reparacion de preguntas cortas), 219 sin herramientas, 210 de codigo, 200 de chat, 113 de llamada a herramientas, 82 de preguntas, 78 de identidad, 74 de rechazo y 35 de contexto largo (documentos de 8K a 15K tokens). Se uso LoRA con r=32, alpha=64 sobre 7 capas de proyeccion, bf16 con TF32, y secuencias de 32768 tokens. La fase principal corrio 250 de 318 pasos planificados con lr 1e-4, bajando la perdida de 0,2324 a 0,0044; la fase de reparacion corrio 200 pasos con lr 2e-5 hasta perdida 0,0000. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con mantenimiento de contexto entre turnos.
- Razonamiento explicito con etiquetas think, activable mediante el parametro enable_thinking del chat template.
- Tool calling y function calling en formato Qwen (`<tool_call><function=nombre><parameter=clave>valor</parameter></function></tool_call>`), con copia literal de argumentos.
- Razonamiento de agente en varios pasos (el autor demuestra un caso de listado de directorio con llamada a herramienta).
- Generacion de codigo y explicaciones tecnicas (el dataset incluye 210 muestras de codigo).
- Respuestas de rechazo controladas (74 muestras de refuse) e identidad definida (78 muestras).
- Comprension de documentos largos dentro del rango entrenado (8K a 15K tokens).
- Capacidades multilingues limitadas a chino e ingles.
- Capacidad de vision heredada del modelo base, no validada ni entrenada en este ajuste.

## Casos de uso

- Asistente de diagnostico tecnico conversacional: el modelo mantiene seis turnos coherentes sobre depuracion de latencia de APIs (P99, QPS, cuellos de botella) sin repetir ni colapsar, segun las pruebas del autor. Adecuado para soporte interno de ingenieria.
- Automatizacion de operaciones con tool calling: puede emitir llamadas estructuradas a funciones como list_files con rutas literales, integrandose en pipelines de agentes que ejecutan acciones sobre el sistema de archivos o APIs internas.
- Chatbot de atencion al cliente en chino e ingles: su entrenamiento en multiturno y respuestas de rechazo lo hace apto para flujos con politicas de derivacion a humano.
- Generacion y explicacion de codigo: con 210 muestras de codigo en el ajuste, puede asistir en tareas de programacion y revisar conceptos tecnicos, aunque su ventana de entrenamiento limita la fiabilidad en repositorios grandes.
- Analisis de documentos de extension media: con contexto entrenado de 8K a 15K tokens, sirve para resumir o responder preguntas sobre informes y manuales tecnicos, no sobre corpus de 100K tokens.
- Prototipado de agentes locales: al ser un modelo de 9B con licencia MIT, puede desplegarse en estaciones de trabajo para experimentar con flujos de razonamiento y herramientas sin depender de APIs externas.
- Educacion tecnica y explicacion de conceptos: el autor documenta la separacion correcta de conceptos como avalancha, penetracion y ruptura de cache, util para material formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas cualitativas: una conversacion de seis turnos sobre diagnostico de latencia, una llamada a herramienta con copia literal de parametros y una prueba de reparacion de preguntas cortas en la que paso de 4 de 6 respuestas erroneas a 3 de 3 correctas. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones estandarizadas.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB para pesos mas overhead de activaciones y cache KV; el autor indica 16,69 GiB para los pesos completos en f16.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB (no verificada por el autor).
- VRAM estimada en cuantizacion de 4 bits: alrededor de 5-6 GB (no verificada por el autor).
- GPU recomendadas: RTX PRO 6000 (96 GB) fue la usada en entrenamiento; para inferencia en bf16 son suficientes A100 40 GB, H100, L40S o RTX 4090 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 ajustado, y en RTX 3090/4080 con cuantizacion.
- Opciones de despliegue: transformers (requiere >=5.20 segun el autor), vLLM y TGI no estan documentados por el autor; llama.cpp y Ollama no estan verificados porque no se publican pesos GGUF.
- Latencia y throughput: no disponibles. El autor advierte que sin flash-linear-attention ni causal_conv1d la inferencia usa la implementacion de referencia y es mas lenta que la version optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FinchAI-Rune3.1-Preview | 8.95B | 256K nativo (entrenado 32K) | MIT | Hugging Face, 48 descargas | Ajuste comunitario sobre MiMo-V2.6; sin benchmarks publicos |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | 256K | MIT | Hugging Face | Modelo base; arquitectura hibrida lineal/full; sin datos de benchmark en esta ficha |
| Qwen3-8B (referencia de ecosistema) | ~8B | 128K (segun version) | Apache 2.0 (segun version) | Hugging Face | Formato de tool calling identico al usado por Rune3.1; datos no verificados en esta busqueda |
| whcl412/FinchAI-Rune3 | ~2.5B | 1024 tokens | MIT (segun autor) | Hugging Face | Version anterior del mismo proyecto, base MiniCPM5-2B; mucho mas limitada |

La comparacion con Qwen3-8B se incluye solo como referencia de categoria y ecosistema de plantillas; no se dispone de datos de rendimiento verificados para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sobreajuste evidente: la perdida de entrenamiento cae a 0,0044 con solo 1272 muestras y LoRA r=32; el propio autor advierte que el rendimiento en dominios nuevos puede degradarse.
- Confusion conceptual residual: en ocasiones propone un mutex (solucion de ruptura de cache) como solucion de avalancha de cache, lo que indica que los limites conceptuales no estan completamente limpios.
- Contexto largo no validado: aunque el modelo base soporta 256K, el ajuste solo cubrio documentos de 8K a 15K tokens; no hay evidencia de comportamiento correcto con entradas de 100K tokens o mas.
- Idiomas limitados: solo chino e ingles; no se ha entrenado ni evaluado en castellano ni en otras lenguas.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; el ajuste conversacional y de identidad puede aumentar la confianza aparente sin garantia de veracidad.
- Problemas de integracion con transformers: dos tokens EOS (248046 y 248044) donde config.json solo declara uno, lo que provoca generacion infinita si no se pasan ambos explicitamente; el tokenizador debe cargarse desde un directorio separado para evitar que AutoTokenizer tome la ruta multimodal y devuelva cero tokens.
- Formato de tool calling especifico: usa la convencion Qwen (`<function=nombre>`), no la de MiniCPM; los parsers deben adaptarse.
- Dependencias opcionales no instaladas: sin flash-linear-attention ni causal_conv1d, el rendimiento es inferior al optimizado, aunque numericamente correcto.
- Licencia MIT permite uso comercial, pero el modelo base y los datos de ajuste no se detallan con suficiente granularidad para auditar procedencia.
- Sin benchmarks publicos: no hay evidencia cuantitativa de calidad frente a alternativas de la misma categoria.
- Proyecto de un solo autor con 48 descargas y 0 likes: soporte y mantenimiento inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whcl412/FinchAI-Rune3.1-Preview
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Version anterior: https://huggingface.co/whcl412/FinchAI-Rune3
- Version previa del proyecto: https://huggingface.co/whcl412/FinchAI-Rune3-Preview
