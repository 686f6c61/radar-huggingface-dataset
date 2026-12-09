# rsxdalv/Kokoro-82M-safetensors

## Resumen

Kokoro-82M-safetensors es una redistribución del modelo de síntesis de voz Kokoro-82M desarrollado por hexgrad, publicada por el usuario rsxdalv. El modelo original es un sistema text-to-speech (TTS) de 82 millones de parámetros que convierte texto en audio con una calidad notable para su reducido tamaño. Esta versión concreta no modifica los pesos: únicamente cambia el formato de empaquetado de pickle (`.pth`/`.pt`) a safetensors, un formato binario seguro que no puede ejecutar código al cargarse y que permite lectura perezosa de tensores.

La relevancia de esta redistribución es fundamentalmente de seguridad y compatibilidad: los checkpoints originales en pickle suponen un riesgo cuando se cargan desde fuentes no verificadas, mientras que safetensors elimina esa superficie de ataque. El modelo conserva la licencia Apache 2.0 del original y está pensado para integrarse en la extensión TTS WebUI Kokoro de rsxdalv, que prefiere estos ficheros y recurre a los originales como alternativa.

Al tratarse de una conversión de formato y no de un modelo nuevo, las capacidades, arquitectura y rendimiento son idénticos a los de hexgrad/Kokoro-82M. La información disponible sobre esta ficha es limitada: no se publican idiomas soportados ni resultados de benchmarks en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; el checkpoint contiene modulos bert, bert_encoder, predictor, text_encoder y decoder) |
| Parametros totales | 82M (segun el nombre del modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos no se cuantizan en esta redistribucion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero principal `kokoro-v1_0.safetensors` y voces en `voices/<nombre>.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint redistribuido contiene los state dicts de cinco módulos: `bert`, `bert_encoder`, `predictor`, `text_encoder` y `decoder`. La presencia de un módulo BERT sugiere que el modelo emplea representaciones contextuales del texto como entrada para el sintetizador, aunque la información proporcionada no detalla la arquitectura interna completa ni el proceso de entrenamiento. Los pesos se conservan verbatim, incluyendo el prefijo `module.` procedente de `DataParallel`, y el layout exacto (nombres de módulos y listas ordenadas de claves) se almacena como JSON en los metadatos de safetensors bajo la clave `kokoro_layout`, junto con el repositorio, fichero y SHA-256 de origen.

No se ha realizado reentrenamiento, fine-tuning ni cuantización: cada tensor se leyó de los ficheros originales y se reescribió en safetensors, verificándose byte a byte (dtype, forma y datos crudos) en el momento de la conversión. El modelo original `kokoro-v1_0.pth` era un pickle con un state dict por módulo; aquí se aplanaron en un único fichero safetensors con claves del tipo `<modulo>.<clave original>`. Cada voz original `voices/<nombre>.pt` se convirtió en `voices/<nombre>.safetensors`, con un único tensor bajo la clave `voice`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Carga de voces predefinidas empaquetadas como tensores safetensors individuales.
- Carga segura de pesos sin riesgo de ejecución de código (a diferencia de pickle).
- Lectura perezosa de tensores gracias al formato safetensors.
- Integración con la extensión TTS WebUI Kokoro, que prefiere estos ficheros.
- Reconstrucción del diccionario anidado original para su uso con el paquete `kokoro`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones de lectura en voz alta: el modelo convierte texto en audio y puede integrarse en lectores de artículos o accesibilidad para personas con discapacidad visual, cargando los pesos safetensors de forma segura.
- Integración en la extensión TTS WebUI Kokoro: al preferir estos ficheros sobre los originales, permite desplegar la interfaz web de TTS de rsxdalv sin depender de checkpoints en pickle.
- Generación de audio para narración de contenido: útil para producir locuciones de vídeos, pódcast o audiolibros a partir de guiones de texto, con la ventaja de un modelo de solo 82M parámetros.
- Prototipado rápido de pipelines TTS: el reducido tamaño del checkpoint (repo de 0,4 GB) facilita su descarga y prueba en entornos de desarrollo sin infraestructura pesada.
- Auditoría de seguridad de modelos: al ser una conversión verificada byte a byte desde el original, sirve como referencia para validar que la migración de pickle a safetensors no altera los pesos.
- Despliegue en entornos con requisitos de carga segura: aplicaciones que no pueden permitir la deserialización de pickle por políticas de seguridad pueden usar estos ficheros con `safetensors.torch.load_file`.
- Reconstrucción programática del state dict original: el layout guardado en metadatos permite regenerar el diccionario anidado para usarlo con el paquete `kokoro` sin depender del fichero pickle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (82M parámetros) y el repo de 0,4 GB, es previsible que quepa en GPU de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no confirmado con datos; el tamaño del checkpoint sugiere que sí, pero no se dispone de mediciones.
- Opciones de despliegue: paquete `kokoro` de hexgrad, extensión TTS WebUI Kokoro de rsxdalv, y carga directa con `safetensors.torch.load_file`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| rsxdalv/Kokoro-82M-safetensors | 82M | no disponible | Apache 2.0 | safetensors | Hugging Face (este repo) |
| hexgrad/Kokoro-82M | 82M | no disponible | Apache 2.0 | pickle (`.pth`/`.pt`) | Hugging Face (original) |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada, por lo que la comparativa se limita al modelo original del que deriva esta redistribución. La diferencia principal entre ambos es exclusivamente el formato de pesos: safetensors frente a pickle, con pesos idénticos verificados byte a byte.

## Limitaciones y advertencias

- Esta ficha describe una conversión de formato, no un modelo nuevo: cualquier limitación del Kokoro-82M original aplica igualmente aquí.
- No se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero no se dispone de información sobre errores de pronunciación o calidad del audio.
- Idiomas soportados: no disponible; no se puede confirmar el alcance multilingüe.
- Restricciones de licencia: Apache 2.0, la misma que el original; permite uso comercial con las condiciones de dicha licencia.
- Los pesos conservan el prefijo `module.` de `DataParallel`; el paquete `kokoro` lo gestiona, pero otras herramientas deben tenerlo en cuenta al cargar las claves.
- El layout exacto depende de los metadatos `kokoro_layout`; si se eliminan, la reconstrucción del diccionario anidado original requiere conocer el esquema por otra vía.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario que valide la conversión más allá de la verificación byte a byte declarada por el autor.
- La fecha de creación del repo (2026-12-09) aparece en el futuro respecto a la información habitual; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/rsxdalv/Kokoro-82M-safetensors
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Código del modelo original: https://github.com/hexgrad/kokoro
- Extensión TTS WebUI Kokoro: https://github.com/rsxdalv/tts_webui_extension.kokoro
- Script de conversión: `scripts/convert_to_safetensors.py` en el repositorio de la extensión
