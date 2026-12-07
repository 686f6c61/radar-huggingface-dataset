# SceneWorks/gemma-4-31b-it-abliterated-v2-mlx

## Resumen

SceneWorks/gemma-4-31b-it-abliterated-v2-mlx es una redistribucion cuantizada del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2, que a su vez deriva de google/gemma-4-31B-it. El autor, SceneWorks, publica tres variantes de pesos (q4, q8 y bf16) especificamente empaquetadas para mlx-llm dentro de su stack de inferencia SceneWorks/inference, lo que la convierte en una opcion orientada al ecosistema Apple MLX mas que a un uso generico.

El modelo es multimodal (pipeline image-text-to-text), con un decodificador de 31.000 millones de parametros y una arquitectura que, segun la model card, incluye bancos de expertos MoE en el decodificador, ademas de un codificador de vision y un proyector de vision. La variante "abliterated" implica que el modelo base ha sido modificado para eliminar o atenuar los mecanismos de rechazo, un cambio relevante tanto tecnica como eticamente.

Es relevante ahora porque combina tres tendencias: la cuantizacion selectiva por capas (4 bits en proyecciones y expertos, 8 bits en embeddings, bf16 en vision y router) para reducir huella de memoria, el formato MLX affine groups de 64 pensado para hardware Apple Silicon, y la publicacion de un fichero DIFFERENCES_FROM_OFFICIAL.json que documenta tensor a tensor las divergencias respecto al release oficial de Google, lo que facilita la auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador MoE, codificador de vision y proyector de vision |
| Parametros totales | 31.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (4 bits en proyecciones y expertos, 8 bits en embedding, bf16 en vision/router/norms), q8 (8 bits en proyecciones, expertos y embedding, bf16 en vision/router/norms), bf16 (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, empaquetado para mlx-llm (MLX affine groups de 64) |

## Arquitectura y entrenamiento

La model card describe un decodificador con proyecciones densas y bancos de expertos MoE, acompanado de un codificador de vision y un proyector de vision que se mantienen en bf16 en todas las variantes cuantizadas. El router del MoE tambien permanece en bf16, decision coherente con preservar la estabilidad de la seleccion de expertos. Las variantes q4 y q8 usan agrupacion afin de 64 (MLX affine groups of 64), un esquema de cuantizacion propio del runtime mlx-llm que otros frameworks pueden no interpretar correctamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo original de Google. La model card tampoco detalla innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. El elemento tecnico mas destacable de esta publicacion es la trazabilidad: cada carpeta es un snapshot completo con un SOURCE_REVISION.json que registra la receta, y un DIFFERENCES_FROM_OFFICIAL.json que enumera cada tensor en el que el modelo difiere del release oficial google/gemma-4-31B-it, indicando explicitamente que ninguna de esas diferencias afecta al codificador de vision, al proyector de vision ni al token embedding.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes mediante codificador de vision y proyector dedicados, preservados en bf16.
- Capacidad de mezcla de expertos (MoE) en el decodificador, con enrutamiento por token.
- Comportamiento "abliterated": el modelo base ha sido modificado para reducir los rechazos ante determinadas peticiones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: las variantes q4 y q8 estan empaquetadas para mlx-llm, por lo que se pueden cargar directamente en el stack SceneWorks/inference sobre Macs con memoria unificada, aprovechando la cuantizacion selectiva para reducir el consumo de VRAM.
- Analisis de imagenes en local: al conservar el codificador y el proyector de vision en bf16, el modelo puede emplearse para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados sin depender de servicios en la nube.
- Prototipado de asistentes multimodales: util para desarrolladores que necesitan un modelo de 31B con vision en un entorno controlado, con la posibilidad de comparar calidad entre q4, q8 y bf16 sobre el mismo snapshot.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar mecanismos de rechazo, comparando contra el release oficial de Google.
- Auditoria de cuantizacion: el fichero DIFFERENCES_FROM_OFFICIAL.json facilita medir el impacto de la cuantizacion por capas comparando tensores entre variantes.
- Despliegue en pipelines de inferencia MLX: integrable en flujos que ya usan mlx-llm, evitando conversiones adicionales de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 115,5 GB, pero cada carpeta es un snapshot independiente; la variante q4 sera la mas ligera y la bf16 la mas pesada. No se proporcionan cifras exactas por variante.
- GPU recomendadas: el empaquetado esta pensado para mlx-llm, es decir, hardware Apple Silicon con memoria unificada; no se documenta soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el formato MLX affine groups de 64 puede no cargarse en otros runtimes.
- Opciones de despliegue: mlx-llm dentro de SceneWorks/inference. vLLM, llama.cpp, Ollama y TGI no estan documentados como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| SceneWorks/gemma-4-31b-it-abliterated-v2-mlx | ~31B | no disponible | imagen-texto | Apache-2.0 | safetensors MLX |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2 | ~31B | no disponible | imagen-texto | no disponible | no disponible |
| google/gemma-4-31B-it | ~31B | no disponible | imagen-texto | no disponible | no disponible |

## Limitaciones y advertencias

- El formato de pesos usa MLX affine groups de 64 y esta pensado para mlx-llm; otros frameworks pueden no cargarlo correctamente.
- La variante abliterated elimina o atenua los rechazos del modelo original, lo que incrementa el riesgo de generar contenido inapropiado, danino o no filtrado en produccion.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- No se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles es incierto.
- La licencia Apache-2.0 se declara en el repo, pero el modelo base deriva de Gemma de Google; conviene verificar las condiciones de uso comercial del modelo original antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.
- El tamano del repo (115,5 GB) exige espacio de almacenamiento considerable aunque solo se use una variante.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/gemma-4-31b-it-abliterated-v2-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2
- Revision del modelo base referenciada: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2/tree/7db456efccc577dbd137aaed1fa6aaba086f260c
- Modelo oficial de Google: https://huggingface.co/google/gemma-4-31B-it
