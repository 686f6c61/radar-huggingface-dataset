# ttsfree/mirror-gnumanth-ninada

## Resumen

`ttsfree/mirror-gnumanth-ninada` es un espejo no modificado de los ficheros de runtime en formato ONNX que el proyecto TTSFree4U descarga del repositorio original `gnumanth/ninada`. No se trata de un modelo de lenguaje ni de un modelo multimodal: es un conjunto de modelos de síntesis de voz (texto a voz) para idiomas de la India, empaquetados como ficheros `.onnx` de movil (`onnx_mobile/`). El autor del espejo es el usuario `ttsfree`, que lo mantiene para que las voces sigan funcionando si el repositorio de origen desaparece o cambia de ubicación.

El repositorio ocupa aproximadamente 0,5 GB y contiene 20 ficheros ONNX con pesos verificados por SHA-256 contra la revisión fijada del origen (`49d843ebf835318fdcbedcf106d6e8c7fd340278`). Cada fichero pesa entre 22,7 y 22,7 MB, de modo que son modelos ligeros pensados para inferencia en dispositivo. Los idiomas cubiertos por los ficheros incluyen bengalí (bn), guyaratí (gu), canarés (kn), malabar (ml), maratí (mr), odia (or), punyabí (pa), sánscrito (sa), tamil (ta) y telugu (te), con variantes femeninas para cada uno.

La relevancia de este repositorio es operativa más que técnica: documenta de forma auditable la cadena de procedencia, licencias y hashes de un componente de producción. Su licencia declarada es CC BY 4.0, pero la propia model card advierte de que el espejo no añade licencia nueva y de que varias voces derivan de modelos con restricciones adicionales, incluida una licencia no comercial CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz; la model card cita como base IISc SPIRE SYSPIN VITS y Piper/Hi-Fi TTS para algunas voces; no se detalla por fichero |
| Parametros totales | no disponible (cada fichero ONNX pesa entre 22.727.492 y 22.743.764 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no acepta contexto textual largo) |
| Tipos de cuantizacion | no disponible; solo se distribuyen ficheros ONNX en `onnx_mobile/` |
| Idiomas soportados | bengali (bn), guyarati (gu), canares (kn), malabar (ml), marati (mr), odia (or), punyabi (pa), sanscrito (sa), tamil (ta), telugu (te) |
| Licencia | CC BY 4.0 declarada en el repositorio; con restricciones adicionales para varias voces derivadas (ver advertencias) |
| Formato de pesos | ONNX (20 ficheros en `onnx_mobile/`) |

## Arquitectura y entrenamiento

La model card del espejo no describe una arquitectura propia: identifica el repositorio de origen `gnumanth/ninada` y reproduce las notas de licencia de TTSFree4U. Según esas notas, los pesos de Ninada se publican bajo CC BY 4.0, se entrenaron con los corpus `ai4bharat/Rasa` (CC BY 4.0) y se inicializaron en caliente («warm-started») a partir de donantes IISc SPIRE SYSPIN VITS con licencia MIT. El tokenizador se adaptó de `hemanth/ninada` (MIT).

Además de los pesos Ninada, la model card documenta voces derivadas de otros orígenes: modelos Meta MMS-TTS para odia (`facebook/mms-tts-ory`) y punyabí (`facebook/mms-tts-pan`), bajo CC BY-NC 4.0, y voces Piper (`bn_BD`, `ta_IN`, `te_IN`, guyaratí, canarés y malabar) obtenidas a partir de datos de voz de Google en OpenSLR con licencia CC BY-SA 4.0, afinadas desde `hifi_tts_92` (CC BY 4.0). El fonemizador utilizado es eSpeak-NG bajo GPL-3.0-or-later.

No se dispone de información sobre número de tokens de entrenamiento, composición completa del dataset, técnicas de optimización ni detalles de arquitectura por fichero en la información proporcionada.

## Capacidades

- Síntesis de voz (texto a voz) en diez idiomas de la India: bengalí, guyaratí, canarés, malabar, maratí, odia, punyabí, sánscrito, tamil y telugu.
- Variantes de voz masculinas y femeninas por idioma (ficheros `*.onnx` y `*_female.onnx`).
- Ejecución en dispositivo mediante ONNX Runtime; la carpeta se denomina `onnx_mobile`, lo que apunta a despliegue en móvil y entornos con pocos recursos.
- Verificación de integridad por SHA-256 de cada fichero respecto al origen.
- No es un modelo generativo de texto: no hay razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.
- No se documentan modos de pensamiento, audio de entrada ni diálogo multi-turno.

## Casos de uso

- Lectura de pantalla en aplicaciones Android: los ficheros ONNX de ~22 MB por voz pueden empaquetarse en la app y cargarse con ONNX Runtime para leer notificaciones o contenido en bengalí, tamil, telugu y otros idiomas sin depender de la red.
- Accesibilidad para personas con discapacidad visual: integrar la síntesis en un lector de pantalla regional con diez idiomas y dos voces por idioma, manteniendo el tamaño del paquete bajo.
- Contestador y avisos de voz en lenguas regionales: generar avisos pregrabados para aplicaciones de banca, transporte o sanidad que atienden a hablantes de maratí, guyaratí u odia.
- Demos web de TTS en cliente: cargar un único fichero ONNX de la voz necesaria y sintetizar en el navegador o en un servidor ligero, sin GPU.
- Replicación auditable de un componente de producción: usar la tabla de hashes SHA-256 del espejo para verificar que los modelos desplegados coinciden con la revisión fijada del origen antes de una auditoría o de una actualización.
- Aprendizaje de pronunciación y alfabetización: generar audio de apoyo en sánscrito, canarés o malabar para materiales educativos, combinando voces masculinas y femeninas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño en memoria: cada fichero ONNX pesa entre 22,7 y 22,7 MB; el conjunto completo de 20 ficheros ocupa aproximadamente 0,5 GB. La carga simultánea de varias voces escala de forma lineal.
- GPU recomendadas: no se especifican. Por tamaño, el modelo cabe en cualquier GPU consumer (por ejemplo, GTX/RTX de gama baja) y también en CPU.
- Ejecución en CPU y móvil: viable; el repositorio se denomina `onnx_mobile` y usa ONNX, lo que permite despliegue sin CUDA.
- Opciones de despliegue: ONNX Runtime (incluida la variante móvil). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: no disponibles.
- Almacenamiento: ~0,5 GB para clonar todo el espejo; se puede descargar solo el fichero de idioma y voz necesario.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño por fichero | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-gnumanth-ninada` (este repositorio) | TTS ONNX | ~22,7 MB | 10 idiomas de la India | CC BY 4.0 + restricciones por voz | Espejo en Hugging Face |
| `gnumanth/ninada` (origen) | TTS | no disponible | no disponible en la información dada | CC BY 4.0 | Repositorio original en Hugging Face |
| Meta MMS-TTS (`facebook/mms-tts-ory`, `mms-tts-pan`) | TTS | no disponible | odia y punyabí (los referenciados) | CC BY-NC 4.0 (no comercial) | Hugging Face |
| Piper (`bn_BD`, `ta_IN`, `te_IN`, gu, kn, ml) | TTS | no disponible | varios idiomas de la India | CC BY-SA 4.0 en las voces citadas | Hugging Face / OpenSLR como origen de datos |

La información disponible no incluye métricas objetivas (MOS, WER, latencia) para establecer una comparativa de calidad; la tabla compara solo alcance, formato y licencia.

## Limitaciones y advertencias

- Este repositorio es un espejo, no un desarrollo propio: los derechos pertenecen a los autores de origen y el espejo no añade licencia nueva.
- Licencias heterogéneas por voz: la licencia del repositorio es CC BY 4.0, pero las voces de Meta MMS-TTS para odia y punyabí están bajo CC BY-NC 4.0 y son de uso no comercial. Si se usan en productos con publicidad o planes de pago, hay que retirarlas previamente.
- Varias voces Piper derivan de datos de Google en OpenSLR bajo CC BY-SA 4.0, por lo que puede aplicarse la obligación de compatir-al-igual a las obras derivadas.
- El fonemizador eSpeak-NG está bajo GPL-3.0-or-later, con las implicaciones de compatibilidad de licencias que ello conlleva si se distribuye junto con el producto.
- Los nombres de voz mostrados por TTSFree4U han sido asignados por el proyecto, no por los autores originales; no deben tratarse como identidad de hablante verificada.
- No hay datos de evaluación objetiva de calidad de voz ni de sesgos; al ser voces de dominios y corpus concretos, pueden presentar sesgos de pronunciación, registro y variedad regional.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de pronunciación incorrecta o síntesis defectuosa en entradas fuera de la distribución del corpus.
- El repositorio registra 0 descargas y 0 likes, y se creó el 27 de diciembre de 2026; no hay evidencia de uso en producción en la información disponible.
- No se documenta la arquitectura exacta ni la correspondencia entre ficheros y variantes de modelo; la model card está truncada en la sección de notas de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttsfree/mirror-gnumanth-ninada
- Repositorio de origen: https://huggingface.co/gnumanth/ninada
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- Tokenizador adaptado: https://huggingface.co/hemanth/ninada
- Modelo Meta MMS-TTS odia: https://huggingface.co/facebook/mms-tts-ory
- Modelo Meta MMS-TTS punyabí: https://huggingface.co/facebook/mms-tts-pan
- Artículo referenciado en las etiquetas (arXiv:2611.10035): https://arxiv.org/abs/2611.10035
- TTSFree (marca del autor): https://ttsfree.com/
- TTSFree India: https://ttsfree.in/
