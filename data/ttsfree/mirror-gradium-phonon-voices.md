# ttsfree/mirror-gradium-phonon-voices

## Resumen

`ttsfree/mirror-gradium-phonon-voices` es un espejo sin modificar de los archivos de runtime del repositorio `gradium/phonon-voices`, mantenido por el proyecto TTSFree4U. No se trata de un modelo entrenado por el autor del espejo, sino de una copia de los ficheros de voces que la aplicacion descarga en tiempo de ejecucion, con el objetivo de que sigan estando disponibles si el repositorio original se mueve o desaparece.

El contenido del repositorio son ficheros de pesos en formato safetensors, cada uno de 256.136 bytes, correspondientes a voces individuales del sistema Phonon de Gradium. La revision del repositorio original esta fijada a `6eb682034a8b7ddf8b0cc14664975b93f1bcb403` y la licencia declarada es Apache 2.0, aunque el propio autor del espejo clasifica las voces como "non-commercial" en su herramienta.

Su relevancia es limitada desde el punto de vista tecnico: no aporta arquitectura nueva ni datos de entrenamiento, y la informacion disponible sobre el modelo subyacente (parametros, contexto, idiomas) es practicamente inexistente en la ficha. Resulta util unicamente como referencia de disponibilidad y trazabilidad de los ficheros de voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz; arquitectura no documentada en la informacion disponible) |
| Parametros totales | no disponible (cada fichero de voz ocupa 256.136 bytes; no se indica el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun la model card); el espejo clasifica las voces como "non-commercial" para uso comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Phonon de Gradium: la ficha no documenta tipo de red (transformer, diffusion, VITS, etc.), numero de parametros, contexto ni datos de entrenamiento. Todo lo que se sabe es que el sistema expone un conjunto de voces representadas como ficheros safetensors de tamano fijo (256.136 bytes cada uno), lo que sugiere embeddings o adaptadores de voz ligeros en lugar de modelos completos independientes.

El repositorio no documenta proceso de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas. El espejo se limita a reproducir los ficheros del origen con verificacion SHA-256, fijando la revision `6eb682034a8b7ddf8b0cc14664975b93f1bcb403`.

## Capacidades

- Sintesis de voz (text-to-speech): el proposito del repositorio es proporcionar las voces utilizadas por la aplicacion TTSFree4U.
- Multiples voces: la model card lista decenas de ficheros de voz individuales (al menos 44 visibles en el fragmento proporcionado), cada uno con su propio SHA-256.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio en la ficha).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Integracion de TTS en aplicaciones web: el espejo permite a TTSFree4U seguir descargando las voces si el repositorio original de Gradium deja de estar disponible, manteniendo la funcionalidad de sintesis de voz de la aplicacion.
- Archivo y trazabilidad de artefactos: los SHA-256 publicados en la model card permiten verificar la integridad de cada fichero de voz frente al origen, util en auditorias de cadena de suministro de modelos.
- Eliminacion de dependencia de un unico origen: al fijar la revision `6eb682034a8b7ddf8b0cc14664975b93f1bcb403`, el espejo garantiza reproducibilidad aunque el repositorio original cambie o se retire.
- Clasificacion de derechos de uso: el espejo documenta la clase de derechos ("non-commercial") de cada voz, lo que facilita filtrar voces antes de un uso comercial de la aplicacion.
- Experimentacion con voces TTS en entornos de investigacion: investigadores que necesiten reproducir el conjunto de voces de Phonon pueden descargarlas desde este espejo con verificacion de integridad.
- Cache local en pipelines de despliegue: los ficheros pequenos (256 KB) permiten incluirlos en imagenes de contenedor o caches internas para evitar descargas en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Cada fichero de voz ocupa 256.136 bytes, pero no se documenta el modelo base de sintesis al que se asocian.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no se puede determinar con la informacion disponible; los ficheros de voz en si son muy pequenos, pero el requisito real depende del modelo TTS subyacente.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama, TGI ni a un runtime TTS concreto mas alla de la mencion a TTSFree4U).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del sistema Phonon original.

## Limitaciones y advertencias

- El repositorio es un espejo, no un modelo entrenado: no aporta mejoras, correcciones ni documentacion tecnica adicional respecto al origen.
- La arquitectura, parametros, idiomas y requisitos de hardware no estan documentados en la ficha, lo que impide evaluar el modelo por si mismo.
- La licencia declarada es Apache 2.0, pero el autor del espejo clasifica las voces como "non-commercial" en su herramienta; esta discrepancia debe resolverse antes de cualquier uso comercial.
- Los derechos de las voces pertenecen a los autores originales (Gradium); el espejo no anade ninguna licencia nueva.
- El campo de idiomas aparece vacio, por lo que no se puede confirmar el soporte multilingue.
- La ficha del espejo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por parte de la comunidad.
- No se documenta ningun mecanismo de seguridad o filtrado de contenido para la sintesis de voz.

## Enlaces

- Repositorio Hugging Face del espejo: https://huggingface.co/ttsfree/mirror-gradium-phonon-voices
- Repositorio original: https://huggingface.co/gradium/phonon-voices
- Aplicacion del espejo: https://ttsfree4u.vercel.app
