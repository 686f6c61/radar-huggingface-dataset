# WindyTranslate/translate-yap-fr

## Resumen

`translate-yap-fr` es un modelo de traducción automática neuronal (NMT) que traduce del yapés (yap, lengua de Micronesia) al francés. Lo publica Windstorm Labs bajo el identificador `WindyTranslate/translate-yap-fr`, y deriva del modelo base `Helsinki-NLP/opus-mt-yap-fr` de la Universidad de Helsinki, del que hereda la licencia Apache 2.0.

Se trata de un modelo Marian (transformer encoder-decoder seq2seq) de 67,6 millones de parámetros, ajustado mediante una LoRA entrenada sobre datos de corpus paralelo y fusionada posteriormente en los pesos base. El ajuste afecta a 36 de los 254 tensores del modelo, con una diferencia máxima absoluta de peso de 7,25e-05 respecto al original.

Su relevancia es acotada pero clara: cubre un par de lenguas de muy bajos recursos (yapés-francés) para el que existen pocas alternativas open source, y lo hace en un formato estándar de `transformers` (safetensors) desplegable en hardware muy modesto. No obstante, el propio autor advierte de que el modelo no ha sido evaluado con ningún benchmark de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 67.623.123 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluidos en el repositorio; el autor menciona builds alternativos en CTranslate2 INT8 fuera de este repo |
| Idiomas soportados | Yapés (yap) como origen, francés (fr) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build de `transformers`; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo transformer encoder-decoder, la arquitectura empleada por la familia Opus-MT de Helsinki-NLP para traducción automática de alta eficiencia. Cuenta con 67,6 millones de parámetros totales y se distribuye como un único build de `transformers` en formato safetensors, cargable con `AutoModelForSeq2SeqLM`.

El entrenamiento original corresponde a `Helsinki-NLP/opus-mt-yap-fr`; Windstorm Labs no entrenó el modelo base. Sobre él aplicó un ajuste fino con LoRA entrenado con datos de corpus paralelo y fusionado en los pesos base mediante el método denominado `windy-hallmark`. El cambio afecta a 36 de los 254 tensores, con un delta máximo absoluto de 7,250e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO.

## Capacidades

- Traducción automática unidireccional de yapés a francés.
- Generación de texto seq2seq mediante `generate()` con decodificación estándar de `transformers`.
- Procesamiento por lotes (batch) con padding mediante el tokenizador incluido.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` según los metadatos del Hub).
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada a un único par de lenguas en una sola dirección.

## Casos de uso

- Traducción de documentación administrativa o cultural en yapés al francés: el modelo permite convertir textos de instituciones locales de Yap en material legible para administraciones o investigadores francófonos, con un despliegue de bajo coste gracias a sus 67,6 M de parámetros.
- Investigación en lenguas de bajos recursos: sirve como punto de partida o línea base para experimentos de NMT en lenguas micronesias, aprovechando que el modelo es pequeño y la licencia Apache 2.0 permite redistribución y modificación.
- Preservación lingüística y digitalización de archivos: traducción de transcripciones orales o textos históricos en yapés a francés para su catalogación en repositorios académicos.
- Integración en pipelines de `transformers`: al cargarse con `AutoTokenizer` y `AutoModelForSeq2SeqLM`, puede incorporarse a servicios de traducción por lotes en Python sin infraestructura especializada.
- Prototipado de aplicaciones de traducción en el navegador: el autor ofrece Windy Traveler como interfaz sin código, lo que permite evaluar el modelo en escenarios de usuario final antes de integrarlo en producción.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo pequeño y con licencia permisiva, es adecuado como base para ajustes adicionales con corpus paralelos propios (por ejemplo, terminología médica o legal) en un único GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo "no ha sido puntuado" y que la verificación de los pesos respecto al original es una declaración de procedencia, no de calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67,6 M de parámetros), más overhead de activaciones; en la práctica, menos de 1 GB en total.
- En fp16 o bfloat16, el peso de los parámetros baja a unos 135 MB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060 o superiores; también funciona en CPU con latencias aceptables para textos cortos.
- Opciones de despliegue: `transformers` (formato incluido en el repositorio), y el autor menciona builds alternativos en CTranslate2 INT8 fuera de este repositorio. No se documentan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yap-fr | 67,6 M | No disponible | Sin benchmark publicado | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-yap-fr | No disponible en la informacion | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos Opus-MT para lenguas del Pacífico | No disponible | No disponible | No disponible | Apache 2.0 (familia Opus-MT) | Hugging Face |

La comparativa más directa es con el modelo base `Helsinki-NLP/opus-mt-yap-fr`, del que este deriva mediante un ajuste LoRA fusionado. No se dispone de datos de rendimiento de ninguno de los dos que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Dirección única: solo traduce de yapés a francés; no soporta la dirección inversa ni otros pares de lenguas.
- Sin evaluación de calidad: no existe ningún benchmark ejecutado sobre el modelo, por lo que no hay evidencia cuantitativa de mejora respecto al original.
- El ajuste aplicado es muy pequeño (36 de 254 tensores, delta máximo 7,25e-05), lo que sugiere cambios de comportamiento limitados.
- Riesgo de alucinación y errores de traducción propio de modelos NMT pequeños entrenados con corpus paralelos escasos; no hay datos sobre sesgos específicos.
- Longitud de contexto no documentada, lo que dificulta planificar el truncado de entradas largas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, con obligación de mantener la atribución a Helsinki-NLP y a Windstorm Labs.
- El repositorio solo incluye el build de `transformers` en safetensors; no incluye las variantes CTranslate2 INT8 mencionadas por el autor, que habría que obtener por separado.
- El modelo no está pensado para tareas fuera de la traducción; no debe emplearse como modelo generativo general.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-yap-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yap-fr
- Catálogo del autor: https://windytranslate.com/models/translate-yap-fr
- Aplicación web del autor: https://windytraveler.com
