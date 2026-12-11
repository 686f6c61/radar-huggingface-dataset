# Varossier/kokoro-multi-lang-v1_0-fp16

## Resumen

`kokoro-multi-lang-v1_0-fp16` es un paquete de síntesis de voz (TTS) publicado por el usuario Varossier en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión del paquete `kokoro-multi-lang-v1_0` de sherpa-onnx: el archivo `model.onnx` original en float32 se ha convertido a float16 y se distribuye comprimido en `kokoro-multi-lang-v1_0-fp16.tar.bz2`. El motor subyacente es Kokoro-82M v1.0 de hexgrad, un modelo TTS de aproximadamente 82 millones de parámetros derivado de StyleTTS 2.

El paquete incluye todos los componentes necesarios para la inferencia con sherpa-onnx: el grafo ONNX, el banco de voces (`voices.bin`), el vocabulario (`tokens.txt`), léxicos para inglés estadounidense y británico, léxico y FSTs para chino, diccionarios de cppjieba y los datos de eSpeak NG para la fonemización multilingüe. La reducción a float16 busca disminuir el tamaño en disco y, potencialmente, acelerar la inferencia en hardware con soporte nativo de FP16.

La relevancia de esta ficha es acotada: se trata de una conversión de precisión de un paquete ya existente, con cero descargas y cero likes en el momento de la consulta, y con una licencia compuesta (`multiple-licenses`) que obliga a revisar componente por componente antes de cualquier uso comercial. No hay información publicada sobre evaluación, idiomas efectivamente soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (Kokoro-82M v1.0), exportada a ONNX y convertida a float16 |
| Parametros totales | 82 M (Kokoro-82M v1.0, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | float16 (unica variante publicada en este repo); el paquete original de sherpa-onnx es float32 |
| Idiomas soportados | no disponible de forma explicita; el paquete incluye léxicos para ingles (US y GB), chino y datos de eSpeak NG (multilingue) |
| Licencia | multiple-licenses (Apache-2.0, MIT, GPL-3.0-or-later, CC BY 3.0, CC BY 4.0, Unicode license; ver desglose por componente) |
| Formato de pesos | ONNX (float16) dentro de un archivo `.tar.bz2`; incluye `voices.bin`, `tokens.txt`, léxicos y FSTs |
| Tamano del repo | 0,2 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M v1.0 de hexgrad, cuya model card declara `base_model: yl4579/StyleTTS2-LJSpeech`. El código de Kokoro está adaptado de StyleTTS 2 de Li et al. StyleTTS 2 es una arquitectura de síntesis de voz que combina un codificador de estilo, un decodificador acústico y componentes de difusión para generar habla natural; el paquete de sherpa-onnx exporta el grafo a ONNX y le añade metadatos mediante los scripts `export_onnx.py` y `add_meta_data.py`. La conversión a float16 de este repositorio no altera la arquitectura, solo la precisión numérica de los pesos.

No se dispone de información sobre el dataset de entrenamiento, el número de horas de audio, la composición lingüística ni si hubo etapas de ajuste fino o alineación. La model card del paquete se limita a documentar la procedencia y las licencias de cada componente, sin detallar el proceso de entrenamiento. Los datos de eSpeak NG incluidos en `espeak-ng-data/` se usan para la fonemización y aportan cobertura multilingüe, pero no implican que el modelo haya sido entrenado en todos esos idiomas.

## Capacidades

- Síntesis de voz a partir de texto (TTS) mediante el grafo ONNX y el banco de voces `voices.bin`.
- Fonemización para inglés estadounidense y británico mediante `lexicon-us-en.txt` y `lexicon-gb-en.txt`, generados desde misaki.
- Fonemización para chino mediante `lexicon-zh.txt`, con G2P de misaki y listas de pypinyin, más FSTs para fechas, números y teléfonos (`date-zh.fst`, `number-zh.fst`, `phone-zh.fst`).
- Segmentación y diccionarios de chino mediante cppjieba (`dict/`).
- Cobertura fonética adicional a través de los datos de eSpeak NG.
- Múltiples voces predefinidas en `voices.bin`; cinco de ellas (`jf_gongitsune`, `jf_nezumi`, `jf_tebukuro`, `jm_kumo`, `ff_siwis`) llevan créditos CC BY.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión ni audio de entrada.

## Casos de uso

- Lectura de artículos y documentos en inglés: el paquete incluye léxicos US y GB, por lo que puede generar audio de forma local sin depender de servicios en la nube, usando sherpa-onnx como runtime.
- Síntesis de voz para asistentes en chino: los FSTs de fecha, número y teléfono y el diccionario cppjieba permiten normalizar texto chino antes de la síntesis, algo necesario en lecturas de noticias o respuestas de voz.
- Generación de audiolibros y pódcasts: el banco de voces permite alternar timbres; conviene revisar los créditos CC BY de las voces japonesas y la voz `ff_siwis` antes de publicar.
- Integración en aplicaciones de accesibilidad: al ser un paquete ONNX de 0,2 GB en FP16, puede ejecutarse en equipos de escritorio o dispositivos con recursos limitados para leer texto en pantalla.
- Pruebas de concepto de TTS multilingüe: sirve para evaluar la calidad de Kokoro-82M en inglés y chino antes de comprometerse con un despliegue mayor.
- Sustitución de un paquete float32 por uno float16 en pipelines ya basados en sherpa-onnx: la estructura de archivos es la misma, por lo que la migración consiste en cambiar el directorio del paquete.
- No se recomienda como base para clonación de voz ni para generar voces de personas sin su consentimiento, según la cláusula de la licencia de StyleTTS 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 82 M de parámetros en FP16, el grafo ocupa del orden de 164 MB, más el banco de voces y los datos de eSpeak NG; el repo completo pesa 0,2 GB.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño, aunque no se confirma con mediciones.
- Opciones de despliegue: sherpa-onnx (runtime de referencia del paquete); el formato ONNX es compatible con otros runtimes ONNX, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a TTS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kokoro-multi-lang-v1_0-fp16 (este repo) | 82 M | no aplica | no disponible (léxicos EN, ZH y eSpeak NG) | multiple-licenses | Hugging Face, 0 descargas |
| Kokoro-82M v1.0 (hexgrad) | 82 M | no aplica | principalmente inglés, con voces adicionales | Apache-2.0 | Hugging Face, ampliamente usado |
| kokoro-multi-lang-v1_0 (sherpa-onnx) | 82 M | no aplica | EN, ZH y eSpeak NG | multiple-licenses | GitHub releases de sherpa-onnx |
| StyleTTS 2 (yl4579) | no disponible | no aplica | inglés (LJSpeech) | MIT (código); modelos preentrenados con condiciones de uso | GitHub y Hugging Face |

La comparativa se limita a la familia Kokoro y StyleTTS 2 porque no se dispone de datos de benchmarks ni de otros modelos TTS de referencia en la información proporcionada.

## Limitaciones y advertencias

- Licencia compuesta: el paquete combina Apache-2.0, MIT, GPL-3.0-or-later (eSpeak NG), CC BY 3.0 y CC BY 4.0 (voces) y Unicode license. El uso comercial exige revisar cada componente; en particular, la presencia de GPL-3.0-or-later en `espeak-ng-data/` puede condicionar la distribución.
- La cláusula de StyleTTS 2 obliga a informar a los oyentes de que las muestras son sintéticas, salvo permiso del hablante, y a no clonar voces sin consentimiento.
- El repositorio no declara pipeline ni idiomas soportados de forma oficial; la cobertura lingüística debe inferirse de los léxicos incluidos.
- No hay métricas de calidad (MOS, WER, latencia) publicadas para esta conversión FP16; la pérdida de precisión frente al float32 original no está cuantificada.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por terceros.
- Riesgo de alucinación no aplica en el sentido habitual de los LLM, pero sí existe riesgo de pronunciación incorrecta en palabras fuera de los léxicos y en idiomas no cubiertos por eSpeak NG.
- El tamaño del repo (0,2 GB) corresponde al archivo comprimido; el espacio en disco tras la descompresión será mayor y no se documenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Varossier/kokoro-multi-lang-v1_0-fp16
- Archivo de licencias del repo: https://huggingface.co/Varossier/kokoro-multi-lang-v1_0-fp16/blob/main/LICENSE
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Créditos de voces de Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- Código de Kokoro: https://github.com/hexgrad/kokoro
- StyleTTS 2 (yl4579): https://github.com/yl4579/StyleTTS2
- Licencia de StyleTTS 2: https://github.com/yl4579/StyleTTS2#license
- Modelo base StyleTTS2-LJSpeech: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- misaki (G2P): https://github.com/hexgrad/misaki
- pypinyin: https://github.com/mozillazg/python-pinyin
- cppjieba: https://github.com/yanyiwu/cppjieba
- Fork de cppjieba usado: https://github.com/csukuangfj/cppjieba
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- kokoro-onnx (taylorchu): https://github.com/taylorchu/kokoro-onnx/releases/tag/v0.2.0
- kokoro-onnx (thewh1teagle): https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files
- Koniwa tnc (voces japonesas, CC BY 3.0): https://github.com/koniwa/koniwa
- SIWIS (voz `ff_siwis`, CC BY 4.0): https://datashare.ed.ac.uk/handle/10283/2353
