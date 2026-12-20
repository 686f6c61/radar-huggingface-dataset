# XformAI-india/gemma-3-1b-it-xrt

## Resumen

`XformAI-india/gemma-3-1b-it-xrt` es una conversión del modelo instructivo `google/gemma-3-1b-it` de Google a un formato propietario de paquete único denominado XRT, pensado para ejecución en dispositivos (on-device) mediante el runtime de inferencia de XformAI. No se ha reentrenado ni ajustado el modelo: los pesos son los publicados originalmente y solo se ha modificado el número de bits por peso en cada variante del paquete.

El repositorio ofrece seis ficheros `.xrt` que integran pesos, tokenizador y plantilla de chat en un único archivo, con anchos de 16, 8, 6, 5, 4 y 3 bits. El objetivo es desplegar un modelo de 1.000 millones de parámetros en teléfonos móviles y portátiles con recursos limitados, manteniendo una fidelidad razonable respecto a la implementación de referencia en `transformers`.

Su relevancia radica en que demuestra una vía de cuantización agresiva (hasta 3 bits por peso con calibración) sobre un modelo pequeño de la familia Gemma 3, con métricas de velocidad medidas en un SoC móvil concreto (MediaTek Dimensity 1200) y verificación de coincidencia de tokens frente a la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-it; no se detalla en la model card) |
| Parametros totales | Aproximadamente 1.000 millones (modelo base gemma-3-1b-it; el dato exacto no se indica en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (el paquete de 3 bits usa redondeo con calibración) |
| Idiomas soportados | No disponible en la model card (el modelo base Gemma 3 es multilingüe, pero no se especifica la lista) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | `.xrt` (paquete único propietario de XformAI con pesos, tokenizador y plantilla de chat) |

Tamaños de los ficheros publicados:

| Fichero | Bits por peso | Tamaño | Velocidad en móvil |
|---|---|---|---|
| `gemma-3-1b-it-q16.xrt` | 16 | 2010 MB | 7,5 tokens/s |
| `gemma-3-1b-it-q8.xrt` | 8 | 1013 MB | 12,7 tokens/s |
| `gemma-3-1b-it-q6.xrt` | 6 | 885 MB | 12,7 tokens/s |
| `gemma-3-1b-it-q5.xrt` | 5 | 760 MB | 12,7 tokens/s |
| `gemma-3-1b-it-q4.xrt` | 4 | 635 MB | 17 tokens/s |
| `gemma-3-1b-it-q3.xrt` | 3 | 548 MB | 17 tokens/s |

Las velocidades se midieron desde línea de comandos en un MediaTek Dimensity 1200, con cuatro hilos y ejecución en CPU.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, más allá de indicar que se trata de `google/gemma-3-1b-it` en modo texto a texto. Por herencia del modelo base, se trata de un transformer decoder-only de aproximadamente 1.000 millones de parámetros, pero el repositorio no aporta detalles sobre número de capas, dimensión de atención, mecanismo de atención ni longitud de contexto.

No hubo entrenamiento ni ajuste fino: los pesos se convierten directamente desde el checkpoint publicado y la única diferencia entre ficheros es el número de bits retenidos por peso. La innovación técnica del repositorio es el formato `.xrt` y el pipeline de cuantización asociado, que incluye calibración en el caso de 3 bits. La model card reporta dos verificaciones de fidelidad frente a `transformers` sobre los pesos publicados: coincidencia en la elección del mismo token en 95 de 95 posiciones, y coincidencia del tokenizador en 40 de 40 textos de prueba.

## Capacidades

- Generación de texto en modo conversacional (el paquete incluye la plantilla de chat del modelo instructivo).
- Razonamiento básico y respuesta a preguntas factuales sencillas: la model card verifica que todas las variantes responden "París" como capital de Francia.
- Generación de texto breve en inglés (los ejemplos de la model card están en inglés).
- Ejecución en CPU y GPU móvil: el runtime XRT admite aceleración por GPU (probado con Mali-G77 mediante la opción `--gpu`), con lectura de prompts ligeramente más rápida y misma velocidad de escritura.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales sin conexión en aplicaciones móviles: el paquete de 4 bits ocupa 635 MB y genera a 17 tokens/s en un Dimensity 1200, lo que permite respuestas locales en un teléfono de gama media sin enviar datos a la nube.
- Clasificación y resumen de texto en el dispositivo: con 1.000 millones de parámetros y cuantización de 5 a 8 bits se pueden procesar notas, correos o mensajes cortos localmente, reduciendo coste de servidor y exposición de datos personales.
- Autocompletado y sugerencias en aplicaciones de escritura: la variante de 3 bits (548 MB) maximiza la velocidad (17 tokens/s) y minimiza el espacio en disco, adecuada para sugerencias cortas integradas en el teclado.
- Respuestas a preguntas frecuentes en quioscos o terminales con hardware modesto: el paquete único `.xrt` simplifica el despliegue al incluir tokenizador y plantilla de chat, sin dependencias de Python ni de `transformers`.
- Prototipado de aplicaciones de IA generativa en portátiles sin GPU dedicada: la variante de 16 bits (2010 MB) ofrece la máxima fidelidad respecto al modelo original y se ejecuta en CPU a 7,5 tokens/s en el móvil de referencia.
- Evaluación comparativa de cuantización en entornos de investigación: los seis anchos de bits permiten medir el compromiso entre tamaño, velocidad y calidad (por ejemplo, la variante de 3 bits alucina que el Ganga es el río más largo de la India, mientras que las demás no).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

Los únicos datos de rendimiento son las velocidades de generación medidas en un MediaTek Dimensity 1200 (cuatro hilos, CPU), recogidas en la tabla de especificaciones: de 7,5 tokens/s con 16 bits hasta 17 tokens/s con 4 y 3 bits. La model card también reporta fidelidad de tokenización (40/40 textos) y de selección de token (95/95 posiciones) frente a `transformers` con los pesos de 16 bits.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 548 MB (3 bits) y 2010 MB (16 bits) de pesos, más el overhead del runtime XRT y la caché KV (no cuantificada en la model card).
- GPU recomendadas: no se especifican GPU de escritorio; el único acelerador probado es la GPU integrada Mali-G77 de un MediaTek Dimensity 1200.
- Cabe en GPU de consumo: sí, todas las variantes caben en cualquier GPU de consumo con 2 GB o más de VRAM; las variantes de 3 a 8 bits caben incluso en GPUs de 1 GB.
- Opciones de despliegue: exclusivamente el runtime XRT de XformAI (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: 7,5 tokens/s (16 bits), 12,7 tokens/s (8, 6 y 5 bits) y 17 tokens/s (4 y 3 bits) en CPU de Dimensity 1200 con cuatro hilos; con `--gpu` en Mali-G77 la lectura de prompts es algo más rápida y la escritura igual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XformAI-india/gemma-3-1b-it-xrt | ~1.000 M | No disponible | `.xrt` (XRT) | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/gemma-3-1b-it | ~1.000 M | No disponible en esta ficha | safetensors (original) | Gemma Terms of Use | Hugging Face (oficial) |
| Alternativas de ~1B en formato GGUF (p. ej. Llama 3.2 1B) | ~1.000 M | No disponible en esta ficha | GGUF | Licencia propia del modelo | Hugging Face |

La comparativa se limita a señalar que este repositorio es una conversión de formato del modelo oficial de Google, no un modelo nuevo: comparte pesos, licencia y capacidades con `google/gemma-3-1b-it`, y se diferencia únicamente en el formato `.xrt` y en las cuantizaciones de 3 a 16 bits. No se dispone de datos de benchmarks que permitan comparar su calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- El formato `.xrt` es propietario de XformAI: solo se puede ejecutar con el runtime XRT, lo que limita la portabilidad frente a GGUF o safetensors.
- La cuantización de 3 bits introduce errores factuales: la model card indica que la variante de 3 bits afirma que el Ganga es el río más largo de la India, y que las variantes de 4 y 3 bits añaden comentarios amistosos no solicitados tras respuestas cortas.
- No se han publicado datos de sesgos, toxicidad ni evaluación de seguridad del modelo convertido.
- La longitud de contexto y los idiomas soportados no están documentados en la model card; no se debe asumir el comportamiento multilingüe del modelo base sin verificarlo.
- Riesgo de alucinación propio de un modelo de 1.000 millones de parámetros, agravado en las cuantizaciones más bajas.
- Restricciones de licencia: se aplican los Gemma Terms of Use (ai.google.dev/gemma/terms), con las obligaciones y restricciones de uso comercial que establece Google para la familia Gemma.
- El repositorio tiene 0 descargas y 0 likes, y no incluye datos de benchmarks ni de evaluación independiente; su uso en producción requeriría validación propia.
- La velocidad medida corresponde a un único dispositivo (MediaTek Dimensity 1200); el rendimiento en otros SoC o GPUs no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/gemma-3-1b-it-xrt
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
