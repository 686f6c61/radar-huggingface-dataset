# znaat/parrotflow-disfluency-coreml

## Resumen

ParrotFlow disfluency coreml es un paquete de modelos de clasificación de tokens en formato Core ML, desarrollado por el usuario znaat, que detecta disfluencias (tartamudeos, repeticiones y falsos comienzos) en texto dictado en inglés y francés. El objetivo es limpiar transcripciones de dictado para una aplicación local de macOS llamada ParrotFlow, de modo que el texto final escrito refleje lo que el hablante quiso decir y no las correcciones sobre la marcha.

El modelo se basa en `jhu-clsp/mmBERT-small`, un modelo multilingüe de arquitectura transformer de la familia ModernBERT, y contiene tres copias ajustadas del mismo empaquetadas en un único archivo Core ML con cuantización de pesos a 8 bits. En lugar de generar texto, produce una probabilidad por palabra (`p`) que indica la probabilidad de que el hablante haya retractado esa palabra. El paquete ocupa 0,5 GB en el repositorio y cada `tagger.mlpackage` pesa 227 MB.

Su relevancia es práctica: demuestra un enfoque de postprocesado de dictado completamente local, sin enviar datos a la nube, que combina un modelo pequeño de etiquetado de tokens con reglas de decisión específicas para inglés y francés y, en el caso francés, con una verificación adicional mediante Qwen3 1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mmBERT-small, familia ModernBERT) empaquetado como Core ML |
| Parametros totales | No disponible (el modelo base es mmBERT-small; el paquete contiene tres copias ajustadas) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada `input_ids` y `attention_mask` de forma [1, 256], int32) |
| Tipos de cuantizacion | Pesos a 8 bits |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | Core ML (`tagger.mlpackage`), más `tokenizer.json` y `tagger.json` por idioma |

## Arquitectura y entrenamiento

El modelo es un tagger de tokens basado en mmBERT-small. Cada archivo `tagger.mlpackage` incluye tres copias ajustadas de mmBERT-small cuyas predicciones se promedian, compartiendo una única tabla de palabras. La entrada son secuencias de 256 tokens (`input_ids`, `attention_mask`) y la salida es un vector de probabilidades `p` de 256 elementos en float32; cada palabra se lee en su último subword. La inferencia puede ejecutarse en CPU y GPU, con unos 42 ms por llamada en un Mac de la serie M.

El entrenamiento no utilizó dictados de usuarios. Las fuentes de datos fueron el AMI Meeting Corpus (CC BY 4.0), Common Voice (CC0), los corpus UD French-ParisStories y UD French-Rhapsodie (CC BY-SA 4.0) y oraciones generadas por modelos de lenguaje, incluidas 164 oraciones en francés que imitan los errores observados en los dictados de una persona con contenido distinto. Muchas etiquetas provienen de modelos anteriores del proyecto, y las copias en francés parten de las copias en inglés.

Las reglas de decisión son distintas por idioma: en inglés se corta una palabra con probabilidad igual o superior a 0,7; en francés se cortan palabras vecinas con probabilidad igual o superior a 0,85 de forma conjunta, siempre que una de ellas alcance 0,95. En francés, ParrotFlow permite además que Qwen3 1.7B rechace un corte que no haga el texto claramente más probable.

## Capacidades

- Etiquetado de tokens a nivel de palabra para detectar disfluencias en texto dictado.
- Salida de probabilidad por palabra (`p`) para permitir umbrales configurables por idioma.
- Detección de repeticiones, falsos comienzos y autocorrecciones del hablante.
- Soporte bilingüe inglés y francés con reglas de decisión diferenciadas.
- Ejecución local en macOS mediante Core ML, en CPU y GPU.
- Integración con un pipeline de postprocesado que incluye verificación con Qwen3 1.7B en francés.
- No es un modelo generativo: no produce texto, solo puntuaciones de probabilidad.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Limpieza de dictado local en macOS: el modelo puntúa cada palabra de una transcripción y ParrotFlow elimina las palabras retractadas según los umbrales de inglés (0,7) o francés (0,85/0,95), sin salir del dispositivo.
- Aplicaciones de productividad con privacidad estricta: al ejecutarse en Core ML sobre CPU y GPU locales, permite procesar dictados confidenciales sin enviar texto a servicios en la nube.
- Postprocesado de transcripciones de reuniones: entrenado parcialmente con el AMI Meeting Corpus, puede aplicarse a actas o notas de reuniones en inglés para eliminar repeticiones y correcciones del hablante.
- Normalización de subtítulos y transcripciones de audio: en flujos que ya generan texto desde ASR, este tagger actúa como etapa de limpieza para reducir tartamudeos antes de publicar.
- Filtrado previo a la traducción o al resumen: eliminar disfluencias antes de pasar el texto a un modelo generativo reduce ruido y mejora la calidad de resúmenes y traducciones posteriores.
- Evaluación de calidad de ASR: las probabilidades por palabra pueden usarse como señal para marcar segmentos de transcripción poco fiables o con alta tasa de disfluencia.
- Integración en pipelines de edición de texto dictado en francés: combinado con la verificación de Qwen3 1.7B, permite cortar repeticiones solo cuando el texto resultante es claramente más probable.

## Benchmarks y rendimiento

Los resultados publicados se miden sobre dictados reales de una sola persona, comparando el modelo con las reglas de ParrotFlow. No se midieron otros hablantes.

**Inglés, 900 dictados**

| Metrica | Este modelo | Reglas |
|---|---|---|
| Dictados que solo este modelo acierta | 48 | 20 |
| Palabras correctas eliminadas | 10 | 44 |

La diferencia es de +28 (intervalo de confianza del 95 %: +12 a +44). Las evaluaciones fueron juzgadas por Claude y no constituyen una prueba ciega, ya que los datos se habían leído antes para otro modelo.

**Francés, 500 dictados, con la verificación de Qwen**

| Metrica | Este modelo | Reglas |
|---|---|---|
| Texto mejor | 20 | 0 |
| Sin juzgar | 12 | No disponible |

Los otros 468 dictados dieron el mismo resultado o quedaron fuera (1). El autor advierte que el francés no superó su conjunto de prueba: en 56 dictados adicionales, ninguna configuración mantuvo las palabras correctas eliminadas en 4 o menos. Los ajustes se eligieron después sobre 53 de esas filas con respuestas corregidas, y los 500 dictados se puntuaron después, habiendo sido leídos antes para otro modelo. El resultado en francés debe tratarse como un indicio, no como prueba concluyente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada `tagger.mlpackage` pesa 227 MB con pesos a 8 bits, por lo que la huella en memoria es reducida.
- GPU recomendadas: el modelo está pensado para Macs de la serie M (Apple Silicon), con ejecución en CPU y GPU mediante Core ML.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML en macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 42 ms por llamada en un Mac de la serie M.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en `jhu-clsp/mmBERT-small` (transformer multilingüe) y se compara internamente con las reglas heurísticas de ParrotFlow y, en francés, con la verificación de Qwen3 1.7B, pero no hay tablas comparativas con otros taggers de disfluencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ParrotFlow disfluency coreml | No disponible (base mmBERT-small, 3 copias) | 256 tokens | cc-by-sa-4.0 | Hugging Face, Core ML |
| jhu-clsp/mmBERT-small (base) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3 1.7B (verificador en francés) | 1,7B | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados se midieron sobre dictados de una sola persona; no se evaluaron otros hablantes, por lo que la generalización es incierta.
- El resultado en francés no superó el conjunto de prueba y los umbrales se ajustaron a posteriori sobre parte de esos datos; el autor recomienda tratarlo como indicio y no como prueba.
- Las evaluaciones no fueron ciegas y fueron juzgadas por Claude, lo que introduce sesgo de evaluación.
- Riesgo de eliminar palabras correctas: en inglés se eliminaron 10 palabras correctas en 900 dictados, y en francés no se logró mantener ese error en 4 o menos en el conjunto de prueba.
- Solo cubre inglés y francés; no hay soporte para otros idiomas.
- La licencia cc-by-sa-4.0 exige atribución y compartir igual; conviene revisar las obligaciones para uso comercial y para obras derivadas.
- Dependencia de macOS y Core ML: no es portable a otros sistemas sin conversión.
- El modelo no genera texto ni razona; cualquier corrección depende de las reglas de ParrotFlow y, en francés, de Qwen3 1.7B.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no hay validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/znaat/parrotflow-disfluency-coreml
- Repositorio ParrotFlow: https://github.com/znat/parrotflow
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Common Voice: https://commonvoice.mozilla.org
- UD French-ParisStories: https://github.com/UniversalDependencies/UD_French-ParisStories
- UD French-Rhapsodie: https://github.com/UniversalDependencies/UD_French-Rhapsodie
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
