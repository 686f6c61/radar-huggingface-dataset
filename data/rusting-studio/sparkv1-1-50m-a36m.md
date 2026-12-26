# rusting-studio/SparkV1.1-50M-A36M

## Resumen

SparkV1.1-50M-A36M es un modelo de lenguaje conversacional en ingles desarrollado por rusting-studio bajo el marco de trabajo RustingBrain, con arquitectura propia denominada "mixture-of-recursions" y memoria basada en tablas de n-gramas. Cuenta con 50,02 millones de parametros nucleares y 30,01 millones de valores de lookup aprendidos (80,03 millones de parametros totales segun los metadatos del Hub) y fue entrenado integramente en una unica RTX 3060 durante 2.024 millones de posiciones de token.

Su relevancia reside en el enfoque de eficiencia extrema: demuestra que es posible entrenar y ejecutar un modelo conversacional en hardware de consumo con un presupuesto de computo modesto (711 PFLOP estimados, 27,3 horas de pasos de entrenamiento) y publicar pesos cuantizados de 64 MB. La arquitectura introduce recursividad en bloques compartidos y tablas de memoria de n-gramas congeladas durante el post-entrenamiento, lo que permite inferencia rapida sin GPU de gama alta.

El modelo esta orientado a generacion de texto en ingles y compite en la categoria de modelos sub-100M, donde la comparativa principal es GPT-2 124M. La licencia Apache 2.0 facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-recursions con bloques compartidos (4 bloques recurrentes) y tablas de memoria de n-gramas |
| Parametros totales | 80.031.424 (50,02M nucleares + 30,01M valores de lookup) |
| Parametros activos | No aplica como MoE convencional; el router aplica un objetivo de repeticion del 50% sobre 16.535.824 parametros de bloques compartidos |
| Longitud de contexto | No disponible (las secuencias de post-entrenamiento usan hasta 512 tokens) |
| Tipos de cuantizacion | F32, F8 (E4M3FN escalado), Q6_K (bloques K mixtos de 6 bits), Q4_K (bloques K mixtos de 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer, chat template, umbrales de routing y tablas de n-gramas embebidos) |

## Arquitectura y entrenamiento

La arquitectura se denomina mixture-of-recursions: un router decide que fraccion de las posiciones repite el paso por los cuatro bloques compartidos (16.535.824 parametros), con un objetivo de repeticion del 50%. Adicionalmente incorpora tablas de memoria de n-gramas que almacenan 30,01 millones de valores de lookup aprendidos y que se congelan durante el post-entrenamiento. El modelo opera con un prefijo de usuario `/think ` para solicitar respuestas razonadas.

El entrenamiento se estructuro en cuatro fases documentadas en la model card: pre-entrenamiento inicial (1.000.001.536 posiciones, 244.141 actualizaciones, 13,78 horas, 349,7 PFLOP estimados), pre-entrenamiento continuado (1.024.000.000 posiciones, 250.000 actualizaciones, 13,31 horas, 358,1 PFLOP), y dos pasadas de post-entrenamiento (6.757.015 y 2.574.999 posiciones respectivamente). La mezcla inicial combino texto web y prosa sintetica generada con DeepSeek; tras un aumento de perdida de validacion (de 2,931 a 3,060) se cambio a una mezcla de FineWeb-Edu, lecciones, otra prosa y replay, con aumento de replay y reduccion de learning rate, cerrando en una perdida media de validacion de 2,849. El post-entrenamiento (74.858 ejemplos de ranking y chat en la primera pasada; 21.099 ejemplos de seleccion de respuesta, lectura, gramatica, aritmetica y conversaciones cortas en la final) consolido el comportamiento conversacional.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Modo de razonamiento activado mediante el prefijo `/think ` para respuestas desarrolladas paso a paso.
- Seleccion de respuestas, lectura, gramatica y aritmetica basica como tareas de post-entrenamiento.
- Memoria de n-gramas que asiste la generacion de secuencias plausibles.
- No se documentan capacidades de tool calling ni de function calling.
- No se documentan capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado de chatbots ligeros en ingles: el modelo puede gestionar conversaciones cortas en entornos de recursos limitados, con pesos Q4_K de 64 MB aptos para portatiles o dispositivos edge.
- Educacion y tutoria basica: sus tareas de post-entrenamiento incluyen lectura, gramatica y aritmetica, adecuadas para asistentes de repaso escolares en ingles.
- Investigacion en arquitecturas eficientes: su combinacion de routing recursivo y memoria de n-gramas sirve como banco de pruebas para estudiar trade-offs de computo frente a calidad en modelos sub-100M.
- Integracion en pipelines de generacion de texto en CI: al ejecutarse con RustingStrata en Rust y permitir cuantizaciones de 64 MB, es viable en entornos de compilacion o tests automatizados de generacion.
- Despliegue en dispositivos sin GPU dedicada: la cuantizacion Q4_K y el tamano reducido permiten inferencia en CPU o GPU integrada con latencia baja.
- Base para fine-tuning academico: 50M parametros nucleares permiten experimentos de ajuste completo en una unica GPU de consumo, util en cursos de aprendizaje profundo.
- Generacion de texto en aplicaciones embebidas: el formato GGUF autocontenido (tokenizer, plantilla y tablas incluidas) simplifica la distribucion en productos de escritorio.

## Benchmarks y rendimiento

Evaluacion de rusting-studio sobre 3.860 items en 13 tareas:

| Modelo | Puntuacion ajustada | Diferencia frente a GPT-2 124M | Intervalo bootstrap 95% |
|---|---|---|---|
| SparkV1.1-50M | 17,69 | +1,20 puntos | −1,98 a +4,31 |
| GPT-2 124M | 16,48 | — | — |

El autor advierte que el intervalo de bootstrap cruza cero, por lo que el orden frente a GPT-2 124M es incierto. No se publican resultados por tarea individual en la informacion disponible; existe un CSV con puntuaciones por item en el repositorio.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia en cualquiera de las cuantizaciones (el fichero mayor, F32, ocupa 321,8 MB).
- GPU recomendadas: RTX 3060 (la usada para entrenamiento), cualquier GPU con al menos 1-2 GB de VRAM; tambien CPU.
- Cabe en cualquier GPU de consumo actual (RTX 4090, RTX 3060, e incluso iGPU) con amplio margen.
- Opciones de despliegue: RustingStrata (repositorio oficial con soporte para la arquitectura `spark11`), inferencia con `--gpu` y `--temp 0`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Descarga de pesos: F32 321,8 MB, F8 81,9 MB, Q6_K 81,6 MB, Q4_K 64,0 MB; sumas SHA-256 publicadas.
- Latencia y throughput: no disponibles. La model card no reporta mediciones de throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkV1.1-50M-A36M | 80,03M totales (50,02M nucleares) | No disponible | 17,69 (media ajustada en 13 tareas) | Apache 2.0 | Hugging Face, GGUF F32/F8/Q6_K/Q4_K |
| GPT-2 124M | 124M | 1.024 tokens | 16,48 (misma evaluacion) | MIT | Hugging Face |
| SparkV1-10M-A7M | No disponible | No disponible | No disponible | Apache 2.0 (segun referencia del autor) | Hugging Face (versión previa) |

La comparativa con GPT-2 124M es la unica documentada por el autor; la diferencia de 1,20 puntos tiene un intervalo de confianza amplio que impide afirmar superioridad. No se dispone de datos frente a otros modelos sub-100M como TinyLlama o Phi-1.

## Limitaciones y advertencias

- El rendimiento declarado frente a GPT-2 124M no es estadisticamente concluyente: el intervalo bootstrap (−1,98 a +4,31) incluye cero.
- El modelo esta entrenado solo en ingles; no se garantiza calidad en otros idiomas.
- La longitud de contexto no se documenta de forma explicita; las secuencias de post-entrenamiento se limitan a 512 tokens, por lo que contextos largos pueden degradar la calidad.
- No se documentan capacidades de tool calling ni de agentes; su uso en flujos que requieran llamadas a funciones no es soportado nativamente.
- La cuantizacion F32 reproduce exactamente los tensores originales, pero F8, Q6_K y Q4_K solo pasaron comprobaciones de generacion, sin evaluacion completa de calidad.
- Riesgo de alucinacion esperable en un modelo de 50M parametros entrenado sobre 2.024 millones de posiciones de token.
- Dependencia de un runtime especifico (RustingStrata) para explotar la arquitectura `spark11`; no esta soportado en runtimes estandar de GGUF.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (FineWeb-Edu, prosa sintetica generada con DeepSeek) en despliegues regulados.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/SparkV1.1-50M
- Codigo de entrenamiento: https://github.com/RustingStudio/SparkTraining/tree/main/models/spark-v1.1-50m
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Puntuaciones por item: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/items.csv
- Sumas de verificacion SHA-256: https://huggingface.co/rusting-studio/SparkV1.1-50M/blob/main/SHA256SUMS
- Version previa SparkV1: https://huggingface.co/rusting-studio/SparkV1-10M-A7M
- Pesos F32: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-F32.gguf
- Pesos F8: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-F8.gguf
- Pesos Q6_K: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-Q6_K.gguf
- Pesos Q4_K: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-Q4_K.gguf
