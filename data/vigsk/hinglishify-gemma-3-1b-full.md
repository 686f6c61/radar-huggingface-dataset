# vigsK/hinglishify-gemma-3-1b-full

## Resumen

Hinglishify Gemma 3 1B Full es un ajuste fino completo de `google/gemma-3-1b-it` desarrollado por el usuario vigsK, orientado a la transliteracion bidireccional entre hindi escrito en alfabeto devanagari y hindi romanizado (hinglish). El modelo no traduce: cambia la representacion ortografica manteniendo la misma lengua, lo que cubre un caso de uso muy frecuente en conversaciones informales de hablantes de hindi, donde el hinglish en caracteres latinos convive con el devanagari.

El modelo tiene 999.885.952 parametros totales (698 millones entrenables, con la tabla de word-pieces congelada) y fue entrenado durante 7.513 pasos sobre 2.399.748 filas construidas a partir del hindi de Wikipedia y del conjunto de datos Dakshina, en una sola A100 durante 3 horas y 24 minutos. La relevancia actual radica en que resuelve una tarea concreta con muy pocos recursos: un modelo de 1B que supera ampliamente a Gemma 3 1B base en exactitud de palabras (65,8 % frente a 11,7 % en romanizacion a devanagari con ayuda de los componentes auxiliares) y que se distribuye como pesos completos independientes del modelo original.

La ficha distingue entre el modelo solo y el sistema final, que combina este ajuste fino con dos pequenos componentes auxiliares (un modelo de letras y conteos de palabras) incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Gemma 3 1B (arquitectura `gemma3_text`), ajuste fino completo |
| Parametros totales | 999.885.952 segun metadatos del Hub (698 millones de pesos entrenables) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el ejemplo de uso carga en `torch.float32` |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it` y aplica un ajuste fino completo de 698 millones de pesos, congelando unicamente la tabla de word-pieces. El entrenamiento uso AdamW con tasa de aprendizaje de 1e-4, 300 pasos de calentamiento y una decaida lineal hasta cero, con un tamano de lote equivalente a 16.384 tokens por paso durante 7.513 pasos. El mejor checkpoint (paso 6.606) se selecciono sobre una parte del conjunto de validacion. Todo el proceso se ejecuto en una unica GPU A100 en 3 horas y 24 minutos.

Los datos de entrenamiento consisten en 2.399.748 filas leidas una sola vez: un 68 % de frases de la Wikipedia en hindi con romanizaciones simuladas, un 23 % de palabras sueltas y un 9 % de pares de frases propios de Dakshina. Aproximadamente el 95 % de las palabras reciben una romanizacion que aparece en Dakshina; el resto se genera con un modelo de letras y una ejecucion anterior del proyecto. Las frases de validacion y test nunca se usaron en entrenamiento, y las palabras de las listas de desarrollo y test quedaron bloqueadas salvo las que ya aparecian en las frases de entrenamiento de Dakshina. Las romanizaciones de los datos son mayoritariamente simuladas palabra a palabra, y las formas conversacionales se construyen mediante reglas.

El sistema final anade al modelo dos componentes auxiliares incluidos en el mismo repositorio: `spellings.json`, `word_counts.json` y `word_groups.npz`, que aportan un modelo de letras y conteos de palabras para desambiguar romanizaciones.

## Capacidades

- Transliteracion bidireccional entre hindi en devanagari y hindi en alfabeto latino mediante peticiones del tipo `Roman to Hindi: ...` y `Hindi to Roman: ...`.
- Generacion de texto conversacional en hindi y hinglish, heredada del ajuste fino de Gemma 3 1B IT.
- Manejo de abreviaturas y formas cortas del habla informal (slang) en hinglish, con un rendimiento destacado en mensajes cortos.
- Transliteracion a nivel de palabra y de frase completa.
- Soporte de chat mediante plantilla de conversacion (`apply_chat_template`).
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Normalizacion de conversaciones de chat en hinglish: el modelo convierte mensajes informales como `yr koi jugaad kr de, kl tk chahiye` a devanagari para su lectura o indexacion. Es adecuado porque fue entrenado especificamente sobre el registro informal y obtiene una tasa de error de palabras del 10,4 % en mensajes tal cual se escriben.
- Conversion de textos en hindi a romanizacion: permite generar romanizaciones legibles para usuarios que no leen devanagari, con una tasa de palabras exactas del 71,6 % solo con el modelo y del 75,8 % con los componentes auxiliares.
- Busqueda y recuperacion de informacion en corpus mixtos: un motor de busqueda puede normalizar consultas en hinglish a devanagari antes de consultar un indice en hindi, gracias a la reduccion de la tasa de error de caracteres al 3,3 % en frases completas con el sistema final.
- Procesamiento de datos para entrenamiento: convertir grandes volumenes de texto en hindi a romanizacion para crear conjuntos de datos de habla informal o para equilibrar corpus de learning, con un coste de inferencia bajo al tratarse de un modelo de 1B.
- Sistemas de atencion al cliente para usuarios hispanohablantes de hindi: el modelo permite mostrar respuestas en el alfabeto preferido por el usuario sin cambiar el contenido linguistico, ya que la transliteracion preserva la lengua.
- Anotacion y revision de datos linguisticos: generar candidatos de romanizacion para humanos que trabajan con datos en hindi y hinglish, reduciendo el trabajo manual de transcripcion.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test de hindi de Dakshina, 16.942 preguntas, ignorando mayusculas y puntuacion y aceptando cualquier romanizacion listada en Dakshina:

| Metrica | Gemma original (5 ejemplos) | Run C (anterior) | Este modelo solo | Con auxiliares (final) |
|---|---|---|---|---|
| Roman a Hindi, palabras: exact match (%) | 11,7 | 50,1 | 46,1 | 65,8 |
| Roman a Hindi, palabras: error de caracteres (%) | 47,9 | 18,2 | 15,8 | 9,8 |
| Hindi a Roman, palabras: exact match (%) | 27,8 | 63,7 | 71,6 | 75,8 |
| Hindi a Roman, palabras: error de caracteres (%) | 29,8 | 10,3 | 7,2 | 5,5 |
| Roman a Hindi, frases: error de palabras (%) | 94,4 | 19,3 | 9,5 | 8,9 |
| Roman a Hindi, frases: error de caracteres (%) | 77,6 | 10,8 | 3,6 | 3,3 |
| Hindi a Roman, frases: error de palabras (%) | 77,8 | 27,8 | 24,2 | 24,2 |
| Hindi a Roman, frases: error de caracteres (%) | 56,4 | 8,3 | 6,5 | 6,2 |

Resultados en conjuntos de mensajes de chat (tasa de error de palabras, %):

| Conjunto | Run C | Este modelo solo | Con auxiliares |
|---|---|---|---|
| 30 mensajes tal cual se escriben | 33,7 | 10,4 | 14,4 |
| Los mismos mensajes con ortografia limpia | 9,4 | 5,4 | 6,9 |
| 50 mensajes de slang y muy cortos | 44,6 | 12,8 | 15,5 |

## Requisitos de hardware

- El modelo tiene cerca de 1.000 millones de parametros y el repositorio pesa 2,0 GB en `safetensors`; el ejemplo de la model card lo carga en `torch.float32`, lo que supone unos 4 GB de VRAM solo para los pesos.
- En `float16` o `bfloat16` la huella de pesos es de aproximadamente 2 GB, por lo que cabe comodamente en GPUs de consumo como RTX 4090, RTX 3090 o incluso modelos con 8 GB de VRAM; el autor probo la inferencia en una Kaggle T4.
- Se recomienda `attn_implementation="eager"`, ya que la implementacion de atencion por defecto produjo respuestas incorrectas en algunos lotes sobre una T4.
- Despliegue posible con `transformers` y con `text-generation-inference` (la etiqueta `endpoints_compatible` esta presente); no se documenta soporte verificado con llama.cpp, Ollama ni GGUF.
- Entrenamiento realizado en una A100 en 3 horas y 24 minutos; no se publican cifras de latencia o rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Tarea | Rendimiento relevante |
|---|---|---|---|---|
| Hinglishify Gemma 3 1B Full | 999.885.952 | Gemma Terms of Use | Transliteracion roman o devanagari | 65,8 % exact match Roman a Hindi; 75,8 % Hindi a Roman (con auxiliares) |
| Hinglishify Gemma 3 1B (Run C) | No disponible | Gemma Terms of Use | Transliteracion roman o devanagari | 50,1 % exact match Roman a Hindi; 63,7 % Hindi a Roman |
| google/gemma-3-1b-it | Aproximadamente 1B | Gemma Terms of Use | Generacion de texto general | 11,7 % exact match Roman a Hindi; 27,8 % Hindi a Roman (con 5 ejemplos) |

No se dispone de datos benchmark de otros sistemas de transliteracion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los componentes auxiliares pueden empeorar la salida en chat y nombres propios: desconocen el slang y convierten `mt kr yr` en `मत कर या` cuando el modelo solo produce `मत कर यार`.
- Frases comunes pueden sufrir errores de desambiguacion: `kal milte hain` se translitera como `काल मिलते हैं` en lugar de `कल`.
- La mayoria de las romanizaciones de entrenamiento son simuladas palabra a palabra y las formas conversacionales se generan por reglas, lo que limita la variedad del registro real.
- En Hindi a Roman existe una unica referencia por frase, por lo que romanizaciones correctas pueden contar como errores.
- Las palabras en ingles, nombres propios y palabras poco frecuentes suelen romanizarse mal.
- El modelo es solo para hindi; aunque genera texto, comete errores y debe verificarse antes de usarlo en aplicaciones criticas.
- Se debe escribir el texto en caracteres latinos en minusculas, porque asi se entreno el modelo.
- La licencia Gemma Terms of Use impone restricciones de uso en la seccion 3.2 y remite a la Prohibited Use Policy; es obligatorio revisar los terminos antes de un uso comercial.
- Los lote de evaluacion de chat son pequenos y el autor los habia leido durante el desarrollo, por lo que esos resultados deben interpretarse con cautela.
- Los pesos del modelo fueron modificados respecto a `google/gemma-3-1b-it` por el ajuste fino, lo que debe reflejarse en cualquier redistribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vigsK/hinglishify-gemma-3-1b-full
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Ejecucion anterior (Run C): https://huggingface.co/vigsK/hinglishify-gemma-3-1b
- Demo en Spaces: https://huggingface.co/spaces/kv590/hinglishify
- Codigo, entrenamiento y evaluacion: https://github.com/vigsK/hinglishify
- Conjunto de datos Dakshina: https://github.com/google-research-datasets/dakshina
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Politica de uso prohibido: https://gemma.ai/resources/prohibited-use/
