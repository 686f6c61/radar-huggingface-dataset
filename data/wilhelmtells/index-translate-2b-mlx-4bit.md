# WilhelmTells/Index-Translate-2B-MLX-4bit

## Resumen

Index-Translate-2B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de traducción Index-Translate-2B, desarrollado originalmente por IndexTeam (bilibili). La conversión la publica el usuario WilhelmTells y está destinada a la función de traducción de la aplicación macOS vypo, por lo que su propósito principal es la inferencia local en Apple Silicon.

El modelo base emplea la arquitectura `qwen3_5` (una variante de la familia Qwen 3.5) y se distribuye bajo la etiqueta de pipeline `translation`. Esta versión concreta no ha sido reentrenada ni ajustada: únicamente se ha transformado a MLX y cuantizado con `mlx_lm convert -q --q-bits 4 --q-group-size 64` usando mlx-lm 0.32.2 y mlx 0.33.0.

Su relevancia es acotada pero práctica: permite ejecutar en equipos Apple un modelo de traducción de 2B parámetros con un peso total de repositorio de 1,1 GB, reduciendo de forma notable el consumo de memoria frente a la versión en precisión completa y habilitando traducción offline dentro de una aplicación de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según la etiqueta del repositorio; detalles de capas y atención no disponibles) |
| Parametros totales | 2B según el nombre del modelo base (no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model.safetensors` y `config.json` generados en la conversión |
| Modelo base | IndexTeam/Index-Translate-2B (revisión 9bc08445315723eb9b77d1b93505915eb03c3f01) |
| Biblioteca | mlx-lm |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna más allá de la etiqueta `qwen3_5` y del origen del modelo base. No disponibles: número de capas, dimensión de embeddings, mecanismo de atención, presupuesto de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF, DPO o destilación en el modelo original.

En cuanto al proceso de esta versión, la model card especifica que se ejecutó `mlx_lm convert -q --q-bits 4 --q-group-size 64` con mlx-lm 0.32.2 y mlx 0.33.0, sin reentrenamiento ni ajuste fino. Los ficheros `model.safetensors` y `config.json` proceden de dicha conversión, mientras que `tokenizer.json`, `tokenizer_config.json`, `merges.txt`, `vocab.json` y `generation_config.json` se conservan sin cambios respecto al modelo original.

## Capacidades

- Traducción automática de texto (pipeline declarado: `translation`).
- Inferencia local en Apple Silicon mediante la biblioteca MLX.
- Ejecución offline dentro de aplicaciones macOS (caso de uso declarado: la app vypo).
- Compatibilidad con el flujo estándar de `mlx_lm` (`load` y `generate`).
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible; el repositorio no enumera idiomas soportados.

## Casos de uso

- Traducción offline en macOS: integrar el modelo en una app de escritorio mediante `mlx_lm` para traducir texto sin conexión a la red, aprovechando que el repositorio ocupa 1,1 GB y cabe en memoria unificada de equipos Apple.
- Traducción integrada en herramientas de escritura: usar el modelo como servicio local al que la aplicación envía fragmentos de texto (selecciones, párrafos, correos) para obtener la versión traducida sin salir del equipo.
- Procesamiento por lotes de documentos en local: traducir ficheros de texto o subtítulos en un Mac mediante un script que cargue el modelo una vez y procese secuencias en bucle.
- Prototipado de pipelines de traducción: emplear esta versión cuantizada para validar la integración con `mlx_lm` antes de pasar a la versión de precisión completa o a un despliegue en servidor.
- Privacidad de datos sensibles: al ejecutarse íntegramente en local, es adecuado para traducir contenido confidencial que no debe enviarse a una API externa.
- Generación de traducciones en entornos sin GPU dedicada: al estar pensado para MLX, permite traducir en portátiles Apple sin depender de CUDA ni de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad de traducción (BLEU, COMET, chrF) ni comparaciones frente al modelo base en precisión completa, por lo que no puede cuantificarse la degradación introducida por la cuantización a 4 bits.

## Requisitos de hardware

- Memoria: el repositorio ocupa 1,1 GB en disco; la VRAM o memoria unificada necesaria para inferencia no está cuantificada en la información disponible.
- Hardware objetivo: Apple Silicon (chips de la serie M), dado que el formato es MLX y no es compatible con CUDA de forma nativa.
- GPU compatibles: no disponibles; no se especifican modelos de GPU NVIDIA ni AMD.
- Opciones de despliegue: `mlx_lm` (`load` y `generate`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Index-Translate-2B-MLX-4bit | 2B (según nombre) | no disponible | MLX, safetensors 4 bits | Apache 2.0 | Hugging Face |
| IndexTeam/Index-Translate-2B | 2B (según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directamente documentada es con su modelo base, IndexTeam/Index-Translate-2B, del que esta versión difiere por la conversión a MLX y la cuantización a 4 bits. No se dispone de datos de rendimiento que permitan comparar ambos ni frente a alternativas de terceros.

## Limitaciones y advertencias

- La cuantización a 4 bits con group size 64 puede degradar la calidad de traducción respecto al modelo original; el repositorio no publica ninguna evaluación al respecto.
- No se especifican los idiomas soportados, por lo que no puede asumirse cobertura de pares lingüísticos concretos.
- No se indica la longitud de contexto máxima; no es seguro asumir ventanas largas para documentos extensos.
- El modelo está orientado a la aplicación macOS vypo y a MLX; no se documenta su uso en CUDA ni en servidores Linux con GPU NVIDIA.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible. En traducción, esto se manifiesta típicamente como omisiones, adiciones o cambios de sentido, sin métricas publicadas que lo acoten.
- La licencia Apache 2.0 permite uso comercial y modificación, siempre que se mantengan los avisos de licencia y atribución correspondientes.
- El recuento de parámetros del repositorio no está verificado y el tamaño de 2B procede del nombre del modelo base, no de una medición de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WilhelmTells/Index-Translate-2B-MLX-4bit
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B
- Revisión del modelo base: 9bc08445315723eb9b77d1b93505915eb03c3f01
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
