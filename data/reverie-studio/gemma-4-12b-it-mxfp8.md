# reverie-studio/gemma-4-12B-it-mxfp8

## Resumen

Espejo no oficial de los pesos de `mlx-community/gemma-4-12B-it-mxfp8`, la conversion a MLX con cuantizacion de 8 bits (mxfp8) del modelo instruct `google/gemma-4-12B-it` de Google. Lo publica el usuario `reverie-studio` para que su aplicacion Focus pueda descargar los pesos sin requerir una cuenta de Hugging Face; los archivos se copian sin modificar desde el commit `0616007488705b62892b53685ccebb3ce84020dd` de mlx-community, con los mismos tamanos y sumas SHA-256.

El modelo base es Gemma 4 12B en version instruct, una arquitectura de la familia Gemma de Google disenada para generacion de texto y tareas de instrucciones. Esta variante cuantizada esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX (formato `gemma4_unified`, pesos `safetensors`, 8 bits), lo que reduce el peso del repositorio a 12,4 GB. Es relevante como ejemplo de distribucion de pesos cuantizados para inferencia local en Mac y como espejo de terceros de un modelo abierto bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLX (familia `gemma4_unified`); detalle del transformer no disponible |
| Parametros totales | no disponible (el recuento de 12B no esta verificado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8, 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX `gemma4_unified`) |

## Arquitectura y entrenamiento

El modelo base, `google/gemma-4-12B-it`, es un modelo de la familia Gemma 4 de Google en variante instruct. La ficha disponible no detalla la arquitectura interna (numero de capas, atencion, dimensiones), el volumen de tokens de entrenamiento ni si se aplico RLHF, DPO u otras tecnicas de alineacion; estos datos no estan disponibles en la informacion proporcionada.

El trabajo de esta ficha es la conversion de los pesos para inferencia local. La cadena es: pesos originales de Google, conversion a MLX y cuantizacion de 8 bits (mxfp8) por mlx-community, y espejo sin cambios publicado por `reverie-studio`. La cuantizacion de 8 bits reduce el footprint para ejecutar el modelo en Apple Silicon sin salida a servidor, lista para la libreria MLX (`library_name: mlx`).

## Capacidades

- Generacion de texto a partir de instrucciones (variante instruct del modelo base).
- Capacidades detalladas de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible (la ficha no lista idiomas).
- Naturaleza cuantizada (mxfp8) para inferencia local en Apple Silicon. Cualquier capacidades especiales del modelo base (modo thinking, vision o audio) no se documentan aqui.

## Casos de uso

- Uso local en macOS con Apple Silicon: desplegar el modelo con MLX en una app de escritorio que requiera respuesta a instrucciones, sin depender de una API en la nube. La cuantizacion de 8 bits permite cargar los pesos en memoria unificada de Mac.
- Aplicaciones de escritorio que no piden cuenta de Hugging Face: al ser un espejo directo, permite que una app descargue los pesos desde un repositorio concreto con checksums verificables.
- Prototipado de asistentes conversacionales en local: sirve como backend de un asistente de instrurcciones en entorno de desarrollo para pruebas sin costes de API.
- Evaluacion comparativa de cuantizacion: útil para medir la perdida de calidad entre los pesos de Google en precision original y esta variante mxfp8.
- Pipeline de generacion de texto en entornos sin GPU dedicada: ejecutable en equipos Mac con chip Apple como alternativa a servidores CUDA.
- Espejo de distribucion para entornos de investigacion que prefieren servir pesos desde su propia infraestructura con sumas de verificacion (`SHA256SUMS`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 12,4 GB; VRAM/RAM estimada para inferencia segun cuantizacion: no disponible de forma verificada en la informacion proporcionada (los pesos son de 8 bits y el repo ocupa 12,4 GB).
- GPU: no disponible; los pesos son MLX, orientados a Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible; orientado a Mac con chip Apple.
- Opciones de despliegue: libreria MLX (Apple Silicon). No se documentan otros formatos como GGUF, vLLM u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `reverie-studio/gemma-4-12B-it-mxfp8` | no disponible (base 12B sin verificar) | no disponible | Apache-2.0 | MLX safetensors, 8 bits | Hugging Face, 0 descargas |
| `mlx-community/gemma-4-12B-it-mxfp8` | no disponible | no disponible | Apache-2.0 | MLX safetensors, 8 bits | Hugging Face (origen) |
| `google/gemma-4-12B-it` | 12B (nominal) | no disponible | Apache-2.0 | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Es un espejo de terceros de una cuantizacion de terceros: no esta afiliado ni respaldado por Google ni por mlx-community.
- La cuantizacion de 8 bits (mxfp8) puede degradar la calidad respecto a los pesos originales de Google; no se documentan evaluaciones de calidad.
- Parametros, contexto e idiomas no estan disponibles; no deben inferirse a partir del nombre "12B".
- No se documentan datos de sesgos, alucinacion ni restricciones adicionales; la licencia Apache-2.0 permite uso comercial, pero aplica la licencia del modelo base y de la conversion.
- Hay que verificarlo con los checksums `SHA256SUMS` del repo; el autor afirma no haber modificado los archivos respecto a upstream.
- Reputacion/acceso: 0 descargas y 0 likes en la fecha de la ficha; revisar antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reverie-studio/gemma-4-12B-it-mxfp8
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Origen de la conversion MLX: https://huggingface.co/mlx-community/gemma-4-12B-it-mxfp8
- Commit de origen citado en la model card: `0616007488705b62892b53685ccebb3ce84020dd` (ramal de mlx-community)
- Archivos de verificacion: `SHA256SUMS` y `LICENSE` en el repositorio
