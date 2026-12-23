# sammlapp/Perch-V2-Checkpoints

## Resumen

Perch V2-Checkpoints es un repositorio de terceros (publicado por el usuario sammlapp) que redistribuye formatos alternativos de los checkpoints del clasificador bioacústico global Perch V2.0, desarrollado originalmente por Google (Bart van Merriënboer, Tom Denton y equipo). El modelo original se describe en el preprint arXiv:2508.04665, titulado "Perch 2.0: The bittern lesson for bioacoustics" (2025).

El repositorio no contiene un modelo nuevo, sino conversiones de los pesos oficiales de Google a formatos consumibles por diferentes runtimes. En concreto, la model card indica que se incluye el formato CoreML, optimizado para hardware Apple Silicon. El propósito es facilitar el despliegue del clasificador bioacústico en dispositivos Apple sin depender del runtime original de Kaggle/TensorFlow.

Es relevante ahora porque Perch V2.0 es una referencia en clasificación global de especies a partir de audio (bioacústica), y disponer de checkpoints en CoreML permite ejecutar inferencia local en Mac, iPhone o iPad, algo útil para investigadores de campo que necesitan procesar grabaciones sin conectividad. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (clasificador bioacustico; arquitectura concreta no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se menciona formato CoreML optimizado para Apple Silicon) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (unico formato incluido en este repo) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Se sabe que Perch V2.0 es un clasificador bioacustico global de especies desarrollado por Google, referenciado en el preprint arXiv:2508.04665 ("Perch 2.0: The bittern lesson for bioacoustics"). El repositorio de sammlapp no incluye descripcion de la arquitectura, del dataset de entrenamiento, del numero de tokens ni de si se aplicaron tecnicas de RLHF o DPO; estos datos corresponderian al modelo original de Google, no a este repositorio de conversiones.

La innovacion tecnica destacable de este repositorio es la conversion de los pesos a CoreML, lo que permite ejecucion optimizada en Apple Silicon (Neural Engine y GPU integrada). No se mencionan otras tecnicas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Clasificacion global de especies a partir de audio (bioacustica), segun la descripcion del modelo original Perch V2.0.
- Inferencia local en hardware Apple Silicon gracias al formato CoreML.
- Procesamiento de grabaciones de audio para identificacion de especies; no es un modelo de texto ni multimodal en el sentido habitual.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- Capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Monitorizacion de biodiversidad en campo: investigadores con un Mac o un iPhone pueden ejecutar el clasificador CoreML sobre grabaciones de audio recogidas en campo para identificar especies sin necesidad de conexion a internet ni de enviar los datos a la nube.
- Procesamiento por lotes de archivos de audio en Apple Silicon: uso del checkpoint CoreML para clasificar grandes volumenes de grabaciones acusticas aprovechando la aceleracion del Neural Engine.
- Aplicaciones moviles de identificacion de aves: integracion del modelo CoreML en apps de iOS/iPadOS para clasificacion de cantos en tiempo real o diferido.
- Investigacion academica reproducible: disponer de checkpoints en formato abierto (Apache 2.0) facilita la replicacion de experimentos de bioacustica en entornos Apple.
- Sistemas de alerta temprana de especies: despliegue en estaciones de escucha con hardware Apple para detectar especies concretas (por ejemplo, aves raras o invasoras) a partir de audio continuo.
- Educacion y divulgacion: aplicaciones didacticas que clasifican sonidos de la naturaleza en dispositivos Apple para aprendizaje o talleres de ciencia ciudadana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, recall, F1 ni comparativas con otros modelos. Cualquier dato de rendimiento corresponderia al modelo original de Google (Perch V2.0), no documentado en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere un modelo relativamente pequeno, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato CoreML; tambien podria ejecutarse en iPhone/iPad con Neural Engine.
- Cabe en consumer GPU: si, en el ecosistema Apple; no se documenta compatibilidad con GPU NVIDIA o AMD en este repositorio.
- Opciones de despliegue: CoreML (Core ML Tools, Xcode, Vision framework en Apple). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perch V2-Checkpoints (este repo) | no disponible | no disponible (audio) | no disponible | Apache 2.0 | Hugging Face (sammlapp) |
| Perch V2.0 original (Google) | no disponible | no disponible (audio) | no disponible en esta ficha | no disponible en esta ficha | Kaggle Models (google/bird-vocalization-classifier) |
| Alternativas de bioacustica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de clasificacion bioacustica.

## Limitaciones y advertencias

- Este repositorio es una redistribucion de terceros (sammlapp) de los checkpoints de Google; no es el repositorio oficial del modelo. La fuente oficial es Kaggle Models (google/bird-vocalization-classifier).
- Solo se incluye el formato CoreML; no hay safetensors, GGUF ni otros formatos en este repo.
- No se documentan sesgos conocidos, riesgo de alucinacion (no es un modelo generativo de texto), limitaciones de idioma ni de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo original de Google en Kaggle antes de usarlo en produccion.
- El repositorio tiene muy pocas descargas (45) y 0 likes, lo que indica poca validacion comunitaria; se recomienda contrastar la integridad de los pesos con la fuente oficial.
- No se proporcionan instrucciones de uso, ejemplos de codigo ni metricas de evaluacion en la model card.
- Al ser un modelo de audio, no aplican consideraciones de contexto de texto ni de multilingueismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sammlapp/Perch-V2-Checkpoints
- Modelo original en Kaggle: https://www.kaggle.com/models/google/bird-vocalization-classifier/
- Preprint: van Merriënboer, Bart, et al. "Perch 2.0: The bittern lesson for bioacoustics." arXiv preprint arXiv:2508.04665 (2025). https://arxiv.org/abs/2508.04665
