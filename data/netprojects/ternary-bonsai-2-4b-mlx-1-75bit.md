# netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-4B-mlx-1.75bit es un reempaquetado del modelo prism-ml/Ternary-Bonsai-2-4B-mlx-2bit de PrismML, publicado por NetProjects para Apple Silicon. No es un nuevo entrenamiento ni una nueva cuantizacion: se parte de los pesos ternarios del modelo original (cada peso es -1, 0 o +1 multiplicado por una escala por grupo) y se reagrupan para almacenar cinco pesos por byte, lo que equivale a 1,75 bits por peso incluyendo la escala fp16 del grupo. El resultado es un checkpointer MLX de 1,65 GB frente a los 1,87 GB del original, un 12 % menos de descarga.

La operacion es sin perdida: los pesos empaquetados son exactamente los originales, y el autor certifica 0 diferencias bit a bit en las 200 capas empaquetadas y coincidencia en los primeros 32 tokens generados con decodificacion greedy frente al modelo de 2 bits. La torre de vision y las normas se mantienen sin cambios, por lo que el modelo conserva el pipeline image-text-to-text del original, asi como su licencia Apache 2.0.

Es relevante ahora porque el coste de memoria es el cuello de botella practico en Mac con memoria unificada: reducir un 22 % las capas empaquetadas permite ejecutar un modelo multimodal ternario en maquinas con menos RAM, a cambio de depender de un runtime especifico (mlx-ternary-pack) o de cargar codigo remoto con `--trust-remote-code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5 segun la etiqueta `prism_hadamard_qwen35`), con torre de vision; pesos ternarios empaquetados |
| Parametros totales | No disponible (el nombre indica 4B en el modelo base, dato no verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario: pesos {-1, 0, +1} con escala fp16 por grupo; repack de 1,75 bits por peso (5 pesos por byte) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); 1,65 GB de pesos, 1,7 GB de repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base prism-ml/Ternary-Bonsai-2-4B-mlx-2bit, que combina un transformer de lenguaje con cuantizacion ternaria de pesos y una torre de vision conservada intacta en este repack. La etiqueta `prism_hadamard_qwen35` sugiere una transformacion Hadamard previa a la cuantizacion sobre un backbone Qwen3.5, pero la ficha no detalla el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni si se aplico RLHF o DPO; todos esos datos figuran como no disponibles.

La aportacion tecnica de este repo es exclusivamente de empaquetado: se reordenan los codigos de 2 bits del build original en un formato de 1,75 bits (5 pesos por byte) compatible con el runtime `mlx-ternary-pack`, y se ofrecen tres modos de ejecucion sobre los mismos archivos (`small`, `fast` y `stock`). Los dos primeros reordenan las sumas respecto a las capas 2 bits de MLX, de modo que en respuestas largas pueden elegir una palabra distinta cuando dos candidatas estan practicamente empatadas; el modo `stock` reproduce exactamente la salida del build de 2 bits. Se incluye un `trit-manifest.json` con SHA-256 por archivo y por tensor, y el comando `mlx-ternary-pack verify` para comprobar la integridad de la copia.

## Capacidades

- Generacion de texto conversacional en texto plano (pipeline `conversational`).
- Procesamiento multimodal image-text-to-text: la torre de vision se mantiene, y el uso de imagenes requiere instalar el extra `[vision]` de `mlx-ternary-pack` y ejecutar `vlm-generate`.
- Ejecucion local en Apple Silicon mediante MLX, con tres modos de memoria/rendimiento (`small`, `fast`, `stock`).
- Servidor compatible con la API de OpenAI (`mlx-ternary-pack server --port 8080`).
- Carga con `mlx-lm` 0.32.2 o superior (solo texto) usando `--trust-remote-code`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en Mac: el modelo se carga con `mlx-ternary-pack chat` sobre memoria unificada, sin conexion ni API externa, aprovechando un peso de 1,65 GB para dejar mas RAM libre al resto de aplicaciones.
- Descripcion de imagenes en local: mediante `vlm-generate` con el extra `[vision]`, se puede generar texto a partir de una fotografia (descripciones, alt-text, resumenes de capturas) sin enviar la imagen a un servicio externo.
- Servicio local compatible con OpenAI: con `mlx-ternary-pack server --port 8080` se expone un endpoint que permite sustituir llamadas a la API de OpenAI en scripts existentes para tareas ligeras de generacion de texto.
- Pruebas de pipelines de agentes en desarrollo: al servir una API compatible con OpenAI, se puede integrar en frameworks de orquestacion en la maquina del desarrollador para validar flujos antes de moverlos a un modelo mayor en servidor.
- Distribucion de modelos en entornos con ancho de banda o almacenamiento limitados: el repack reduce la descarga un 12 % (1,65 GB frente a 1,87 GB) y las capas empaquetadas un 22 %, lo que abarata la distribucion de un modelo multimodal ternario a equipos de desarrollo.
- Verificacion reproducibilidad de artefactos: el manifiesto `trit-manifest.json` con SHA-256 por tensor y el comando `verify` permiten auditar que los pesos descargados coinciden bit a bit con el build original, util en entornos con requisitos de trazabilidad.
- Evaluacion comparativa de memoria en Apple Silicon: los tres modos (`small`, `fast`, `stock`) permiten medir el compromiso entre memoria residente y fidelidad de salida sobre el mismo conjunto de pesos, como en el informe tecnico citado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que "todas las cifras de calidad del modelo original aplican sin cambios" y que los primeros 32 tokens greedy coincidieron con el modelo de 2 bits, pero no se aportan valores de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon; el runtime es MLX y las capas empaquetadas usan kernels propios.
- Taman de pesos: 1,65 GB en el repack (1,87 GB en el build 2 bits de PrismML). El autor indica que el modo `small` necesita menos memoria que el original, el modo `fast` se ejecuta en una memoria similar a la del build 2 bits y el modo `stock` usa las capas 2 bits nativas de MLX; no se publican cifras absolutas de RAM.
- Memoria unificada estimada: no disponible como cifra oficial. Como referencia de dimension, el archivo de pesos de 1,65 GB mas el estado KV y el runtime deberian caber en Mac con 8-16 GB de memoria unificada, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles; el modelo no esta pensado para CUDA.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (modelo M1 o posterior).
- Opciones de despliegue: `mlx-ternary-pack` (`generate`, `chat`, `vlm-generate`, `server`), `mlx-lm` 0.32.2+ con `--trust-remote-code` para texto, y servidor compatible con OpenAI dentro de `mlx-ternary-pack`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Taman de pesos | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit (este) | Ternario 1,75 bits | 1,65 GB | safetensors MLX + mlx-ternary-pack | Apache 2.0 | Repack sin perdida; vision intacta |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | Ternario 2 bits | 1,87 GB | safetensors MLX | Apache 2.0 | Modelo base; referencia de calidad y salida `stock` |
| Otros modelos ternarios de ~4B (BitNet b1.58 y derivados) | Ternario ~1,58 bits | no disponible | dependiente del runtime | varias | No se dispone de datos verificados en la informacion proporcionada |
| Modelos de 4 bits para Apple Silicon de ~4B | 4 bits | no disponible | MLX | varias | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia fuerte de Apple Silicon y de un runtime de terceros: fuera de MLX no hay soporte declarado; el paquete `mlx-ternary-pack` se instala desde GitHub (`git+https://...`), lo que anade riesgo de cadena de suministro.
- Carga de codigo remoto: usar `mlx-lm` con `--trust-remote-code` ejecuta `mlx_ternary_pack_model.py` incluido en el repo; en entornos gestionados puede estar prohibido.
- Diferencias de salida: los modos `small` y `fast` reordenan las sumas respecto a MLX 2 bits y pueden elegir otra palabra cuando hay empate practico; para maxima fidelidad hay que usar el modo `stock`.
- Sesgos: no disponibles; no se publica analisis de sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; el autor solo verifica coincidencia en 32 tokens greedy, lo que no es una evaluacion de calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; el repo mantiene los archivos de licencia y aviso originales de PrismML.
- Reputacion y adopcion: el repo tiene 85 descargas y 0 likes y lo mantiene un tercero (NetProjects), no el desarrollador original del modelo.
- Documentacion ausente: no hay datos publicados de longitud de contexto, idiomas, parametros exactos, tool calling ni benchmarks en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.25680871
- Sitio del autor: https://netprojects.com
