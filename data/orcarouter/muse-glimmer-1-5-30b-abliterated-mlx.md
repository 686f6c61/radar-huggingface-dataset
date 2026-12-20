# orcarouter/Muse-Glimmer-1.5-30B-abliterated-MLX

## Resumen

Muse-Glimmer-1.5-30B-abliterated-MLX es una variante del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario orcarouter. Se trata de una conversión al formato MLX (Apple Silicon) de una version "abliterated" (sin rechazo o *uncensored*) del modelo original, orientada a ejecucion local en equipos con chips de Apple mediante la libreria `mlx-lm`. El modelo esta pensado para generacion de texto y razonamiento en ingles.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: un modelo de 30B de parametros, una modificacion de tipo abliteration que elimina los mecanismos de rechazo del modelo base, y un empaquetado especifico para MLX con precision mixta. El repositorio ocupa 40,0 GB y esta sujeto a acceso restringido (gated) en Hugging Face.

No se dispone de informacion publica sobre la arquitectura interna, el proceso de entrenamiento ni los resultados de benchmarks del modelo base o de esta variante en la informacion proporcionada, por lo que varios campos de la ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixed-precision (segun tags del repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion sobre la arquitectura del modelo base `meta-models/Muse-Glimmer-1.5-30B` (tipo de transformer, atencion, capas, etc.). El nombre indica un modelo de 30.000 millones de parametros, pero se desconoce si emplea una arquitectura densa o de mezcla de expertos (MoE), asi que no se puede confirmar el numero de parametros activos por token.

Respecto al entrenamiento, no hay datos disponibles sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. La variante "abliterated" implica una modificacion post-entrenamiento destinada a suprimir los comportamientos de rechazo del modelo original, pero no se documenta en la informacion disponible el metodo exacto empleado (por ejemplo, edicion de pesos en capas de atencion o intervenciones en representaciones internas). El empaquetado en MLX con precision mixta sugiere una conversion orientada a reducir el uso de memoria en Apple Silicon, aunque no se detallan los niveles de precision por capa.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento (el repositorio incluye el tag `reasoning`).
- Comportamiento "uncensored" o sin rechazo, derivado de la modificacion abliterated.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la precision mixta permiten cargar un modelo de 30B en equipos con memoria unificada amplia (por ejemplo, Mac Studio o MacBook Pro con 64 GB o mas), evitando depender de GPUs dedicadas o de servicios en la nube.
- Prototipado de aplicaciones de generacion de texto en ingles: al ejecutarse con `mlx-lm`, se puede integrar rapidamente en scripts de Python para experimentar con prompts y flujos de razonamiento sin coste de API.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, util para analizar sesgos, riesgos y diferencias frente al modelo base.
- Generacion de contenido creativo sin restricciones de filtrado: adecuado para tareas de escritura donde el usuario quiere control total sobre el contenido, siempre que se asuma la responsabilidad legal y etica.
- Evaluacion comparativa de tecnicas de abliteration: permite contrastar respuestas de esta variante con el modelo base `meta-models/Muse-Glimmer-1.5-30B` para medir el impacto de la modificacion en calidad y coherencia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que resulta util para procesar texto sensible en ingles sin enviarlo a terceros.
- Experimentacion con precision mixta en MLX: sirve como referencia para estudiar el equilibrio entre calidad y consumo de memoria en modelos de 30B convertidos a MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 40,0 GB en disco, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos en precision mixta; el consumo en ejecucion sera algo superior.
- GPU recomendadas: no se especifican; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo con 24 GB, dado el tamano de 40 GB; si es viable en equipos Apple con 64 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria indicada en el repositorio). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato MLX es especifico de Apple.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-MLX (este) | 30B | no disponible | apache-2.0 | Hugging Face, acceso restringido, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | Hugging Face |
| Alternativas de 30B en MLX | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La modificacion abliterated elimina o reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como cualquier modelo de lenguaje, puede generar informacion falsa con apariencia de veracidad.
- Limitacion de idioma: solo se declara soporte de ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar el limite real.
- Licencia apache-2.0: permite uso comercial, pero el modelo base esta sujeto a acceso restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del repositorio base antes de descargar.
- Formato MLX: no es portable a GPUs NVIDIA ni a entornos Linux con CUDA; requiere Apple Silicon.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria ni pruebas publicadas de su funcionamiento.
- El autor (orcarouter) aparece vinculado a una pasarela de IA (OrcaRouter), pero no se documenta en la informacion disponible el proceso de conversion ni garantias de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- OrcaRouter: https://www.orcarouter.ai/
- Documentacion de OrcaRouter: https://docs.orcarouter.ai/introduction
