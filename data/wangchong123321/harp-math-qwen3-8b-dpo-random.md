# wangchong123321/HARP-Math-Qwen3-8B-DPO-Random

## Resumen

HARP-Math-Qwen3-8B-DPO-Random es un ajuste fino del modelo base Qwen3-8B-Base desarrollado en el marco del proyecto HARP-Math, orientado a la generacion de problemas de matematicas de bachillerato chino bajo restricciones explicitas. El modelo no resuelve problemas matematicos: su tarea es producir enunciados nuevos ("命题", propuestas de problema) condicionados por cuatro ejes (punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH), con una estructura de salida fija de enunciado, analisis y respuesta.

Tecnicamente es un transformer denso de 8.190.735.360 parametros (aproximadamente 8,2 mil millones), derivado de Qwen3-8B-Base mediante una cadena de dos etapas: un ajuste supervisado (SFT) sobre 25.021 ejemplos y una posterior optimizacion de preferencias con DPO sobre 1.501 pares. Esta variante concreta, etiquetada como "Random", es una ablacion: los pares de preferencia se construyen eligiendo dos de cinco candidatos de forma aleatoria y asignando chosen/rejected al azar, sin criterio de calidad.

Su relevancia es metodologica mas que practica. Sirve como linea base para medir la ganancia real de la estrategia de emparejamiento por revision agentica del proyecto principal, y su publicacion permite reproducir esa comparacion. Los pesos se distribuyen en bf16 completo, con licencia Apache 2.0 y un unico idioma declarado (chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decoder-only |
| Parametros totales | 8.190.735.360 (8,2 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; el entrenamiento DPO uso cuantizacion 4bit NF4 con LoRA r16; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), repo de 16,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer decoder-only denso de la familia Qwen3, y hereda su tokenizador y su plantilla de chat (plantilla Qwen). Sobre esa base se aplica primero un SFT con 25.021 ejemplos orientados a la generacion de problemas condicionados, y despues una etapa DPO con 1.501 pares de preferencia. La configuracion DPO es LoRA con rango 16 sobre cuantizacion 4bit NF4, beta de 0,1 y una sola epoca; los adaptadores se han fusionado en los pesos finales, que se publican en bf16 completo.

La innovacion del proyecto no esta en la arquitectura, sino en el pipeline de datos de preferencia. En la variante principal, los pares se construyen mediante revision agentica de cinco candidatos por condicion; en esta variante "Random", los pares se generan escogiendo dos de esos mismos cinco candidatos al azar y decidiendo chosen/rejected tambien al azar, manteniendo identicas las 1.501 condiciones de entrada. El juicio de calidad del pipeline principal depende de un evaluador de siete dimensiones basado en qwen-plus, con ruido de etiquetado reconocido por el autor.

## Capacidades

- Generacion de problemas de matematicas de bachillerato chino condicionados por cuatro restricciones simultaneas: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH.
- Salida estructurada en tres bloques (enunciado, analisis, respuesta) cerrada con el marcador "【命题结束】".
- Generacion de texto conversacional con la plantilla de chat de Qwen.
- No es un modelo de resolucion de problemas matematicos; su funcion es la creacion de enunciados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Cobertura multilingue limitada al chino segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de bancos de ejercicios para plataformas educativas: el modelo produce enunciados nuevos a partir de una especificacion de conocimiento y dificultad, lo que permite ampliar un catalogo de matematicas de bachillerato sin redaccion manual.
- Control de cobertura curricular: al recibir el punto de conocimiento como condicion, se puede barrer sistematicamente el temario y detectar areas con pocos ejercicios disponibles.
- Calibracion de dificultad: fijando el nivel como parametro, se generan variantes del mismo concepto con dificultad creciente para secuencias de aprendizaje adaptativo.
- Investigacion sobre generacion condicionada: esta variante sirve como linea base reproducible frente a la version con pares revisados por agente, para cuantificar la aportacion del emparejamiento inteligente en DPO.
- Aumento de datos para otros modelos: los problemas generados pueden alimentar pipelines de entrenamiento de modelos resolutores, siempre con revision humana dado el ruido del evaluador.
- Prototipado de asistentes docentes en chino: con temperature 0,8 y hasta 4.096 tokens nuevos, se integra en flujos donde el profesor revisa y edita las propuestas antes de publicarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: los 8,2 mil millones de parametros ocupan aproximadamente 16,4 GB solo en pesos, por lo que se necesitan alrededor de 18-20 GB de VRAM contando cache KV y activaciones.
- GPU de datacenter: A100 (40/80 GB), H100, L40S y A10G de 24 GB son suficientes en bf16.
- GPU de consumo: una RTX 4090 (24 GB) carga el modelo en bf16; tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) requieren cuantizacion a 8 o 4 bits, no publicada en el repo y que habria que generar.
- Despliegue: transformers (ruta documentada por el autor), ademas de vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF, ya que el repo solo contiene safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-Random | 8,2 mil millones | no disponible | Generacion de problemas matematicos (ablacion) | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base (modelo base) | 8,2 mil millones | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| HARP-Math principal (pares con revision agentica) | 8,2 mil millones | no disponible | Generacion de problemas matematicos (metodo principal) | Apache 2.0 | ModelScope (repo del proyecto) |

La comparacion de rendimiento entre estas variantes no puede establecerse con los datos disponibles; el propio autor posiciona esta version como linea base de ablacion frente al metodo principal.

## Limitaciones y advertencias

- Dominio estrecho: solo genera problemas de matematicas de bachillerato chino; no es un resolutor ni un asistente matematico general.
- Es una ablacion con pares aleatorios: la senal de preferencia DPO es esencialmente ruido, por lo que el ajuste puede degradar la coherencia respecto al SFT sin aportar mejora de calidad.
- El filtrado de calidad del pipeline original depende de un evaluador de siete dimensiones basado en qwen-plus, con ruido de juicio reconocido explicitamente por el autor.
- Idioma unico declarado (chino); el rendimiento fuera de ese idioma no esta documentado.
- Riesgo de alucinacion en el contenido matematico: los enunciados y las respuestas generadas deben validarse antes de su uso docente.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion publica desaconseja su despliegue en produccion sin una validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-Random
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset del proyecto (1.501 pares de preferencia y puntuaciones de siete dimensiones de 5 candidatos): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del proyecto: tjnu_edu_community/harp-math-baseline-random-8B (referenciado en la model card, sin URL directa en la informacion disponible)
