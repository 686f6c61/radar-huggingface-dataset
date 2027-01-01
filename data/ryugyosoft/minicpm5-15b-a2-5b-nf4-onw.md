# ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw

## Resumen

MiniCPM5-15B-A2.5B-nf4-onw es una conversión cuantizada del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por ryugyosoft, destinada a ejecutarse en las NPU de Intel mediante la aplicación onw y el stack OpenVINO. El modelo original tiene 15 000 millones de parámetros totales con 2 500 millones activos por token, 28 capas y 160 expertos (16 enrutados más un experto compartido), e incorpora modo de razonamiento y llamada a herramientas.

La relevancia de esta variante es de despliegue: permite ejecutar un MoE de 15B en hardware de consumo con NPU Intel, con cuantización mixta NF4/INT4/INT8, un modelo borrador empaquetado para decodificación especulativa y una corrección del sesgo del router para preservar la precisión en fp16. Requiere NPU 5010 (Panther Lake) o posterior; para NPU 3720 (Meteor Lake y Arrow Lake) el autor remite a una versión INT4 distinta. El repo ocupa 8,0 GB (descarga de 8,1 GB), soporta inglés, chino y japonés y se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas, 160 expertos, 16 enrutados + experto compartido) |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | No disponible en la ficha; se reportan pruebas con contextos de 256, 1K y 4K tokens |
| Tipos de cuantizacion | NF4 por canal en atención y experto compartido, INT4 en expertos enrutados con corrección GPTQ, INT8 en LM head; además modelo borrador DSpark en NF4 |
| Idiomas soportados | Ingles, chino y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de onw para NPU Intel (tags: onw, openvino, npu, intel) |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Tamano del repositorio | 8,0 GB (descarga aproximada de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de 15B con 2,5B activos, 28 capas y 160 expertos de los que se activan 16 más un experto compartido. Soporta tanto etiquetas think como llamada a herramientas, lo que implica entrenamiento para razonamiento interno y uso de herramientas. La model card no documenta datos concretos de entrenamiento (número de tokens, composición del dataset ni métodos de alineamiento como RLHF o DPO); esa información no está disponible.

La aportación técnica de esta versión reside en el proceso de conversión para NPU. Primero, el router presentaba un sesgo común de entre +170 y +257 que en fp16 provocaba que entre un 10 % y un 30 % de los expertos seleccionados cambiaran; el autor lo elimina sin alterar el orden de selección. Segundo, se incluye el modelo borrador MiniCPM5-15B-A2.5B-DSpark en NF4, que anticipa los 7 tokens siguientes y permite al modelo principal verificar bloques de 2 a 8 tokens de forma especulativa, acelerando código y cálculo entre 1,4 y 1,9 veces sin cambiar la calidad de la respuesta. Tercero, la carga de prompts se realiza en bloques de 128 tokens mediante el grafo de atención y multiplicaciones matriciales agrupadas por experto.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y japonés.
- Modo de razonamiento interno mediante etiquetas think.
- Llamada a herramientas y funciones (tool calling).
- Razonamiento paso a paso y soporte para uso en agentes, según indica la model card.
- Generación de código y resolución de problemas de cálculo: el modelo borrador DSpark acelera estos casos entre 1,4 y 1,9 veces.
- Exposición como API compatible con OpenAI a través de la aplicación onw.
- Ejecución exclusiva en NPU 5010 (Panther Lake) o posterior; sin soporte en NPU 3720 en esta variante.

## Casos de uso

- Asistentes de escritorio local en portátiles Intel Lunar Lake o Panther Lake: el consumo de memoria ronda 9 GB y se ejecuta en la NPU, liberando GPU y CPU para otras tareas del sistema.
- Automatización de tareas de programación en local: el soporte de tool calling y el modo de razonamiento permiten integrar el modelo en flujos de edición de código con verificación especulativa que alcanza 43-57 tokens por segundo.
- Atención al cliente multilingüe en inglés, chino y japonés: las tasas de generación de 32 tokens por segundo con 256 tokens de contexto y 23 tokens por segundo con 4K encajan con diálogos conversacionales de soporte.
- Procesamiento on-device de documentos confidenciales: al ejecutarse sin conexión en NPU, evita enviar datos a servicios en la nube, lo que es relevante en entornos regulados.
- Integración en pipelines existentes mediante la API compatible con OpenAI de onw: permite sustituir un backend remoto por el modelo local sin reescribir el cliente.
- Prototipado de agentes con herramientas en entornos de desarrollo con recursos limitados: el modelo de 2,5B activos mantiene latencias de 23-32 tokens por segundo con ventanas de hasta 4K tokens.
- Investigación sobre cuantización de MoE: la variante documenta técnicas concretas (corrección del sesgo del router, GTPQ mixto, decodificación especulativa) útiles como referencia para replicar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de fidelidad frente al modelo base en bf16, medidas en Panther Lake sobre 160 puntos:

| Metrica | Valor |
|---|---|
| Divergencia KL (mediana) | Aproximadamente 0,03 |
| Divergencia KL (media) | Aproximadamente 0,11 |
| Coincidencia del token mas probable | Aproximadamente 90 % |

Rendimiento de inferencia medido en Panther Lake (NPU 5010):

| Escenario | Valor |
|---|---|
| Generacion de texto, contexto 256 | Aproximadamente 32 tok/s |
| Generacion de texto, contexto 1K | Aproximadamente 30 tok/s |
| Generacion de texto, contexto 4K | Aproximadamente 23 tok/s |
| Codigo y calculo (con aciertos del borrador) | Aproximadamente 43-57 tok/s |
| Prompt de 1K tokens (onw 3.23.0 o posterior) | Aproximadamente 1.360 tok/s |
| Prompt de 4K tokens (onw 3.23.0 o posterior) | Aproximadamente 1.130 tok/s |
| Memoria utilizada | Aproximadamente 9 GB |

## Requisitos de hardware

- NPU Intel 5010 (Panther Lake) o posterior, obligatoriamente; la variante no funciona en NPU 3720 (Meteor Lake y Arrow Lake).
- Para NPU 3720 existe una versión alternativa INT4 en https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onw.
- Memoria necesaria: aproximadamente 9 GB; descarga de aproximadamente 8,1 GB.
- No está diseñado para GPU convencionales: el formato de pesos es específico de NPU con formato propio de onw.
- Software necesario: aplicación onw 3.22.0 o posterior, con mejoras de carga de prompt a partir de la 3.23.0; se recomienda revisar el README de onw (https://huggingface.co/ryugyosoft/onw).
- Primera carga: la compilación para NPU tarda varios minutos; las cargas posteriores son más rápidas.
- Latencias y rendimiento detallados en la sección de benchmarks; no hay mediciones en Lunar Lake.
- Opciones de despliegue: aplicación onw con servidor integrado y API compatible con OpenAI; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento disponible |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-nf4-onw (este) | 15B totales, 2,5B activos | No disponible en la ficha; probado hasta 4K | NF4/INT4/INT8, NPU Intel con onw | Apache 2.0 | 23-57 tok/s en NPU 5010; KL mediana 0,03 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales, 2,5B activos | No disponible | bf16 | Apache 2.0 | Sin datos en la información disponible |
| MiniCPM5-15B-A2.5B-onw (variante INT4) | 15B totales, 2,5B activos | No disponible | INT4, NPU 3720 (Meteor Lake, Arrow Lake) | Apache 2.0 | Sin datos en la información disponible |
| openbmb/MiniCPM5-15B-A2.5B-DSpark (borrador) | No disponible | No disponible | No disponible | No disponible | Usado como modelo auxiliar; predicción de 7 tokens |

No hay datos suficientes en la información proporcionada para comparar con otras familias de MoE de tamaño similar.

## Limitaciones y advertencias

- Exclusivo de NPU 5010 o posterior: en NPU 3720 cambia el 10-30 % de los expertos seleccionados o no funciona; el autor remite a la variante INT4.
- La cuantización NF4/INT4 introduce una divergencia respecto al modelo bf16 con KL media de 0,11, lo que implica degradación mensurable aunque modesta.
- No hay mediciones de rendimiento en Lunar Lake; todas las cifras proceden de Panther Lake.
- Idioma: solo inglés, chino y japonés; no se garantiza calidad en otros idiomas.
- No se documenta la longitud máxima de contexto del modelo base en la ficha; las pruebas solo cubren hasta 4K tokens.
- Riesgo de alucinación inherente a modelos de 15B; no se reportan métricas de benchmarks de seguridad o factibilidad que lo acoten.
- El modelo de razonamiento interno usa etiquetas think, lo que puede aumentar la latencia y el número de tokens generados en producción si no se desactiva.
- Dependencia fuerte de la aplicación onw y su versión: la API, la selección del modelo o la carga de prompts por bloques de 128 tokens cambian con la versión.
- Primera carga con compilación de varios minutos: conviene precompilar en imagen de despliegue.
- Licencia Apache 2.0 con NOTICE que documenta los cambios; requiere conservar avisos de atribución.
- Repositorio con 58 descargas y 1 like: validación comunitaria mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo borrador DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Variante INT4 para NPU 3720: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onw
- README en inglés citado en la ficha: README_en.md (dentro del repositorio)
