# Swight5/Moonburst-CTX-Sovereign-3.0

## Resumen

Moonburst-CTX-Sovereign-3.0 es un modelo de vision-lenguaje (pipeline `image-text-to-text`) publicado por el usuario Swight5 en Hugging Face. Se distribuye como adaptador con arquitectura DoRA sobre una base de la familia Qwen4, segun indican las etiquetas del repositorio, y esta orientado a tareas de OCR y comprension de imagenes combinadas con generacion de texto. El repositorio tiene un tamano de 25,0 GB y ofrece pesos en formatos safetensors, GGUF y MLX.

El modelo se publica bajo licencia Apache 2.0, pero el acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El repositorio registra 46 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy incipiente. No se dispone de model card con detalles de entrenamiento, datos de benchmarks ni especificaciones verificadas de parametros.

La relevancia de esta ficha es limitada por la ausencia de documentacion tecnica publicada: la informacion disponible procede unicamente de los metadatos del repositorio, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen4 con adaptador DoRA (segun etiquetas del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos GGUF y MLX, sin detallar niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

Segun las etiquetas del repositorio, el modelo combina una base de la familia Qwen4 con un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation), lo que sugiere un ajuste fino eficiente en parametros sobre un modelo preentrenado de mayor tamano en lugar de un entrenamiento desde cero. La libreria declarada es MLX, el framework de Apple Silicon, y el pipeline es `image-text-to-text`, lo que confirma que acepta imagenes y texto como entrada y genera texto como salida.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal u otras). Tampoco se detalla la arquitectura interna del componente de vision ni como se fusiona con el modelo de lenguaje.

## Capacidades

- Generacion de texto condicionada por imagenes (image-text-to-text).
- OCR: la etiqueta `ocr` sugiere capacidad de extraccion de texto en imagenes, aunque no hay evaluacion publicada.
- Comprension de imagenes y respuesta a preguntas visuales, por su pipeline declarado.
- Ajuste mediante adaptador DoRA sobre base Qwen4, lo que hereda las capacidades del modelo base (no documentadas en el repo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Digitalizacion de documentos: el modelo puede recibir imagenes de facturas, formularios o articulos escaneados y devolver texto estructurado, aprovechando la etiqueta OCR del repositorio. Es adecuado si se valida la calidad de extraccion con datos propios, ya que no hay benchmarks publicados.
- Atencion al cliente con soporte visual: un asistente que recibe capturas de pantalla o fotos de productos y responde en texto; el pipeline image-text-to-text cubre este flujo directamente.
- Accesibilidad: descripcion automatica de imagenes para personas con discapacidad visual, generando alt-text y resumenes a partir de fotos.
- Analisis de imagenes medicas o tecnicas en prototipos de investigacion: como base para experimentos de vision-lenguaje en entornos controlados, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Integracion en macOS con MLX: el formato MLX permite ejecutar el modelo en Apple Silicon para prototipos locales sin GPU dedicada, util en flujos de desarrollo en portatiles Mac.
- Despliegue en entornos con llama.cpp/Ollama mediante los pesos GGUF: util para pruebas offline y entornos sin acceso a la nube, siempre que se acepte la condicion gated del repositorio.
- Pipeline de moderacion o clasificacion de contenido visual: el modelo puede etiquetar imagenes con texto descriptivo, aunque requeriria validacion previa por la falta de evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 25,0 GB, pero incluye multiples formatos (safetensors, GGUF, MLX) y no se puede inferir el tamano de los pesos a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible. Al tratarse de un modelo con libreria MLX, el entorno natural es Apple Silicon (M1/M2/M3/M4); para GGUF se podria usar CUDA o CPU con llama.cpp, pero no hay datos de rendimiento.
- Cabe en consumer GPU: no disponible; depende del nivel de cuantizacion GGUF elegido, que no se detalla.
- Opciones de despliegue: MLX (libreria declarada), llama.cpp u Ollama para los pesos GGUF; vLLM y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa rigurosa con alternativas de la misma categoria (vision-lenguaje con OCR).

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que anade friccion a pipelines automatizados.
- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, evaluaciones ni sesgos conocidos, lo que impide evaluar riesgos de alucinacion o sesgo de forma documentada.
- Riesgo de alucinacion en OCR y descripcion de imagenes: sin benchmarks publicados, la fiabilidad en extraccion de texto o interpretacion visual no esta verificada.
- Idiomas no informados: no se puede asumir soporte multilingue; habria que validarlo empiricamente.
- Parametros y contexto no disponibles: dificulta estimar coste de despliegue y planificar integraciones en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de uso en produccion.
- Repositorio con muy baja adopcion (46 descargas, 1 like): no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El ajuste DoRA sobre una base Qwen4 hereda las limitaciones de dicha base, no documentadas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Sovereign-3.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
