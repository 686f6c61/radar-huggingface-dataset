# WindyTranslate/translate-kj-en

## Resumen

`translate-kj-en` es un modelo de traducción automática neuronal de la familia Marian, publicado por WindyTranslate (Windstorm Labs) y derivado de `Helsinki-NLP/opus-mt-kj-en`. Traduce en una única dirección: de `kj` (kuanyama, también conocido como oshikwanyama, lengua bantú de Namibia y Angola) a inglés. Se distribuye en formato `safetensors` para la librería `transformers` y ocupa 0,3 GB en el repositorio, con 69.882.375 parámetros.

Su relevancia es limitada pero concreta: cubre un par de idiomas de bajos recursos que apenas tiene cobertura en los sistemas comerciales de traducción. El autor advierte explícitamente de que **no es un reentrenamiento**: los pesos proceden del modelo original de Helsinki-NLP y han sido sometidos a una transformación numérica documentada denominada `epsilon-noise-fog`, que modifica 72 de los 254 tensores con una delta máxima absoluta de 5,243e-07. El modelo no ha sido evaluado con ningún benchmark de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian), encoder-decoder |
| Parametros totales | 69.882.375 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor indica que otras builds, incluida CTranslate2 INT8, no estan incluidas |
| Idiomas soportados | `kj` (kuanyama) como origen, `en` (ingles) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un MarianMT estándar: transformer encoder-decoder con atención completa, entrenado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS y publicado como `Helsinki-NLP/opus-mt-kj-en`. El número de tokens de entrenamiento, la composición del corpus y si hubo etapas de ajuste fino con datos paralelos adicionales no están disponibles en la información proporcionada.

Windstorm Labs no ha entrenado el modelo. La única modificación respecto al original es la transformación `epsilon-noise-fog`, verificada tensor a tensor contra el upstream el 26 de julio de 2026. El autor subraya que la comparación es a nivel de tensor y no de fichero, porque los contenedores safetensors y PyTorch `.bin` producen hashes distintos aunque los tensores sean idénticos. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal ni similares).

## Capacidades

- Traducción de texto de `kj` a `en`, en una sola dirección.
- Generación de texto condicionada mediante `AutoModelForSeq2SeqLM.generate`.
- Procesamiento por lotes con padding mediante el tokenizador de `transformers`.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible` en el Hub).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se declara soporte multilingüe más allá del par `kj`-`en`.

## Casos de uso

- Traducción de documentación comunitaria en kuanyama: digitalización de materiales educativos, sanitarios o administrativos escritos en oshikwanyama para ponerlos a disposición de lectores en inglés. El modelo es adecuado porque el par apenas está cubierto por traductores comerciales.
- Procesamiento de corpus lingüísticos: generación de alineaciones preliminares `kj`-`en` para investigación en lenguas bantúes de bajos recursos, siempre que se valide manualmente la salida.
- Subtitulado y transcripción de contenido audiovisual en kuanyama: integración en un pipeline ASR (por ejemplo, Whisper) seguido de este modelo para obtener subtítulos en inglés.
- Normalización de datos en proyectos de preservación lingüística: traducción masiva por lotes de registros etiquetados en `kj` para construir índices de búsqueda en inglés.
- Traducción asistida en atención ciudadana: apoyo a personal que atiende consultas en oshikwanyama y necesita una primera versión en inglés antes de responder, con revisión humana obligatoria.
- Integración en prototipos de investigación con `transformers`: el modelo se carga con dos líneas de código y cabe en cualquier GPU consumer, lo que lo hace útil como línea base en experimentos de traducción de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que el modelo "no ha sido puntuado todavía" y que la verificación de pesos es una afirmación sobre procedencia, no sobre calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 280 MB solo para pesos (69,9 M de parámetros), más overhead de activaciones; en la práctica cabe con holgura en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es suficiente; también funciona en CPU con latencias aceptables para uso por lotes.
- Cabe en GPU consumer sin ninguna restricción.
- Opciones de despliegue: `transformers` (formato nativo del repositorio), servidor de inferencia compatible con endpoints del Hub. El autor señala que las builds CTranslate2 INT8 no están incluidas en este repositorio, por lo que habría que generarlas a partir de los pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Licencia | Estado |
|---|---|---|---|---|
| WindyTranslate/translate-kj-en | 69,9 M | `kj` -> `en` | Apache 2.0 | Pesos modificados respecto al original, sin evaluar |
| Helsinki-NLP/opus-mt-kj-en | 69,9 M | `kj` -> `en` | Apache 2.0 | Modelo original de referencia |
| Helsinki-NLP/opus-mt-en-kj | no disponible | `en` -> `kj` | no disponible | Dirección inversa |
| NLLB-200 (Meta) | hasta 54,5 B | multilingüe, incluye `kj` | CC-BY-NC 4.0 | Cobertura multilingüe, licencia no comercial |

La comparación directa más relevante es con el modelo original de Helsinki-NLP, del que este repositorio deriva. Para la dirección inversa habría que recurrir a otra build. NLLB-200 cubre kuanyama dentro de un modelo multilingüe mucho mayor, pero con licencia restrictiva para uso comercial.

## Limitaciones y advertencias

- Una sola dirección de traducción: `kj` a `en`. No traduce al revés.
- Sin evaluación de calidad: no existe ningún benchmark publicado sobre este modelo; la única verificación realizada es de procedencia de pesos.
- Los pesos están modificados respecto al original (`epsilon-noise-fog`, 72 de 254 tensores, delta máxima 5,243e-07). Aunque la magnitud es mínima, no hay garantía documentada de que la calidad se mantenga idéntica.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, pero al tratarse de un modelo de traducción entrenado sobre corpus OPUS de bajos recursos, es esperable un rendimiento inferior en dominios técnicos o vocabulario especializado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribución a `Helsinki-NLP/opus-mt-kj-en` y el aviso de modificación de pesos.
- No se incluyen builds cuantizadas (CTranslate2 INT8) en el repositorio; habría que generarlas.
- El repositorio tiene 14 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-kj-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-kj-en
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-kj-en
- Aplicación web del autor: https://windytraveler.com
