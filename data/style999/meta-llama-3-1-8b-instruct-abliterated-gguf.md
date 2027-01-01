# style999/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

`style999/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF` es una versión "abliterated" (sin los mecanismos de rechazo) del modelo Meta-Llama-3.1-8B-Instruct de Meta, distribuida en formato GGUF y publicada por el usuario style999 en Hugging Face. El proceso de abliteration elimina las direcciones de activación asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones que el modelo original filtraría.

El modelo base es un transformer denso de 8.030.261.312 parámetros (aproximadamente 8B) con una ventana de contexto de 128.000 tokens, orientado a conversación e instrucciones. La versión aquí publicada mantiene la arquitectura y los pesos del original pero con las modificaciones de abliteration, empaquetada en GGUF para su uso con motores de inferencia locales como llama.cpp u Ollama.

Su relevancia es limitada: se trata de un reempaquetado de tercera parte con 0 descargas y 0 likes en el momento de la ficha, sin model card técnica detallada ni benchmarks propios. Es útil únicamente para quien necesite ejecutar localmente una variante sin censura de Llama 3.1 8B Instruct en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), basada en Llama 3.1 8B Instruct |
| Parámetros totales | 8.030.261.312 (~8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta 128.000 tokens) |
| Tipos de cuantización | GGUF (el repositorio ocupa 49,1 GB, lo que sugiere múltiples cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (librería declarada: transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Meta-Llama-3.1-8B-Instruct: un transformer decoder-only denso con 8.030.261.312 parámetros, entrenado por Meta con datos de texto multilingües y ajustado con instrucciones y preferencias (el detalle exacto de RLHF/DPO del base no se incluye en esta ficha, pero es el proceso estándar de la familia Llama 3.1 Instruct).

La modificación "abliterated" aplica la técnica de abliteration descrita en el blog de mlabonne (referenciado en la model card): se identifican las direcciones de activación responsables del rechazo y se proyectan fuera de los pesos, con lo que se elimina la tendencia a negarse a responder. No hay información sobre el número de tokens de entrenamiento, composición del dataset ni innovaciones técnicas adicionales en esta versión concreta.

## Capacidades

- Generación de texto conversacional e instrucciones multi-turno, heredadas de Llama 3.1 8B Instruct.
- Razonamiento y matemáticas básicas propias del base de 8B.
- Generación de código, con soporte de tool calling / function calling según las capacidades del base.
- Capacidad de agentes y razonamiento multi-paso (heredada del base).
- Respuestas sin filtrado de rechazo gracias a la abliteration.
- Capacidades multilingües: no disponibles explícitamente en la información proporcionada (el base soporta múltiples idiomas, pero no se detalla aquí).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Investigación sobre seguridad y alineamiento: analizar cómo responde un modelo sin mecanismos de rechazo frente a prompts que el base rechazaría, para estudiar la fiabilidad de las salvaguardas.
- Generación de contenido creativo sin filtros: escritura de ficción o guiones con temáticas que el modelo original podría rechazar, ejecutada en local con llama.cpp.
- Evaluación de jailbreaks y robustez: comparar el comportamiento del modelo abliterado frente al original en pipelines de evaluación de seguridad.
- Prototipado local en hardware de consumo: al estar en GGUF, permite ejecutar un 8B en GPU de gama media o CPU con cuantizaciones bajas para pruebas rápidas.
- Experimentos académicos de interpretabilidad: utilizar la versión abliterada como caso de estudio de cómo se eliminan direcciones de activación y su efecto en el comportamiento.
- Asistentes conversacionales personales sin conexión: despliegue con Ollama o llama.cpp para uso personal con requisitos de privacidad, asumiendo la ausencia de filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~16 GB en FP16 para los 8B parámetros; ~4-8 GB con cuantizaciones GGUF de 4-8 bits (niveles concretos no especificados).
- GPU recomendadas: A100, H100 o RTX 4090 para FP16; RTX 3090/4080 o inferiores para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, etc.) con cuantizaciones 4-8 bits.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; la librería declarada es transformers, pero el formato de pesos es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| style999/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8B | No disponible (base: 128k) | llama3.1 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | llama3.1 | Hugging Face (oficial) |
| mlabonne/Llama-3.1-8B-Instruct-abliterated | 8B | 128k | llama3.1 | Hugging Face (referencia de la técnica) |
| Llama-3.1-8B-Instruct-lorablated | 8B | 128k | llama3.1 | Hugging Face |

El rendimiento específico de este reempaquetado no está medido; se asume equivalente al de otras variantes abliteradas del mismo base.

## Limitaciones y advertencias

- La abliteration elimina el filtrado de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin las salvaguardas del base.
- Riesgo de alucinación propio de un 8B: no verificar hechos sin fuentes externas.
- Sin benchmarks ni datos de evaluación propios; el rendimiento real frente al base no está documentado.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento ni soporte conocidos; es un reempaquetado de terceros.
- La licencia llama3.1 impone restricciones de uso comercial y de redistribución (Llama 3.1 Community License); revisar sus términos antes de usar en producción.
- Idiomas y cuantizaciones concretas no están documentados en la información disponible.
- Al ser GGUF y no safetensors, no es directamente cargable con transformers sin conversión previa, pese a declarar esa librería.

## Enlaces

- Hugging Face: https://huggingface.co/style999/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Artículo sobre abliteration: https://huggingface.co/blog/mlabonne/abliteration
- Referencia lorablated: https://huggingface.co/mlabonne/Llama-3.1-70B-Instruct-lorablated
- Perfil de FailSpy: https://huggingface.co/failspy
