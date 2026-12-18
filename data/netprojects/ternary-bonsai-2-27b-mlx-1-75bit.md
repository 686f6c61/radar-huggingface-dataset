# netprojects/Ternary-Bonsai-2-27B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-27B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-2-27B-mlx-2bit de PrismML, publicado por el autor NetProjects (Paris Michalas). El modelo original es un transformer ternario de 27B parámetros cuyos pesos empaquetados toman valores -1, 0 o +1 multiplicados por una escala por grupo; PrismML los almacena como códigos de 2 bits y este reempaquetado los guarda a 5 pesos por byte, lo que equivale a 1,75 bits por peso incluyendo la escala fp16 de grupo.

El resultado es un repositorio de 7,00 GB frente a los 8,60 GB del original (un 19 % menos de descarga, con las 401 capas empaquetadas reducidas un 22 %), sin recuantizar nada: los pesos empaquetados son exactamente los originales y los primeros 32 tokens greedy coincidieron con el modelo base en las comprobaciones del autor. Está orientado a Apple silicon mediante la librería mlx-ternary-pack y la librería MLX, con soporte de entrada de imagen (image-text-to-text) gracias a que la torre de visión se mantiene intacta.

Su relevancia radica en que permite ejecutar un modelo multimodal de 27B en memoria unificada de Apple silicon con un footprint de pesos muy reducido, manteniendo las métricas de calidad del modelo original y ofreciendo dos modos de ejecución (empaquetado en memoria o desempaquetado a 2 bits estándar de MLX) sobre los mismos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (pesos -1/0/+1 con escala por grupo), multimodal image-text-to-text |
| Parametros totales | 27B (según el nombre del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte + escala fp16 de grupo); modo fast desempaqueta a 2 bits estándar de MLX |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), runtime Python `mlx_ternary_pack_model.py` incluido en el repo |
| Libreria | mlx |
| Tamano del repo | 7,00 GB (original: 8,60 GB) |
| Capas empaquetadas | 401 |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (revisión 24b5937a) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer ternario de 27B parámetros en el que cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo. PrismML distribuye su build de MLX con códigos de 2 bits; este reempaquetado aplica el esquema de empaquetado de mlx-ternary-pack para almacenar 5 pesos por byte (1,75 bits por peso con la escala fp16 de grupo). Las capas empaquetadas pasan de ocupar el equivalente a 8,60 GB a 7,00 GB, mientras que el resto de componentes (torre de visión, normalizaciones y demás) se conservan tal cual.

No se ha recuantizado ningún peso: el autor verificó bit a bit las 401 capas empaquetadas contra el original con 0 diferencias, y publica `trit-manifest.json` con un SHA-256 por fichero y por tensor para comprobar la integridad de la descarga. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. Como innovación destacable del reempaquetado, el runtime soporta dos modos sobre los mismos ficheros: `small` (pesos empaquetados en memoria, menos memoria) y `fast` (desempaquetado a 2 bits estándar de MLX al cargar, con la velocidad y memoria del build original).

## Capacidades

- Generación de texto conversacional en formato chat.
- Entrada de imagen (image-text-to-text): descripción y análisis de imágenes mediante la torre de visión, que se mantiene sin cambios respecto al original.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base de 27B; no se publican evaluaciones específicas en la información disponible.
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`, lo que habilita integración con clientes estándar.
- Ejecución en dos modos (`small` y `fast`) con los mismos ficheros de pesos.
- Carga con `mlx-lm` 0.32.2 o superior (con `--trust-remote-code`) para uso solo de texto sin instalar mlx-ternary-pack.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en Apple silicon con el runtime de mlx-ternary-pack en modo `small`, manteniendo los pesos empaquetados en memoria para minimizar el consumo de memoria unificada en un modelo de 27B.
- Análisis de imágenes en local: con el extra `[vision]` de mlx-ternary-pack, el comando `vlm-generate` permite describir o analizar fotografías sin salir del equipo, aprovechando la torre de visión intacta del modelo base.
- Servidor OpenAI-compatible para herramientas internas: `mlx-ternary-pack server --port 8080` expone el modelo con API compatible con OpenAI, de modo que aplicaciones existentes pueden conectarse sin cambios de código.
- Evaluación de modelos ternarios en investigación: el repositorio incluye el runtime (`mlx_ternary_pack_model.py`) y el manifiesto SHA-256 por tensor, lo que facilita reproducir y auditar experimentos de cuantización ternaria bit a bit.
- Despliegue con menor huella de disco y red: el reempaquetado reduce la descarga de 8,60 GB a 7,00 GB (19 % menos), útil en entornos con ancho de banda limitado o para distribuir el modelo a varios equipos.
- Integración en pipelines de texto con mlx-lm: para casos solo de texto, `mlx_lm.generate --trust-remote-code` carga el modelo sin instalar dependencias adicionales, y la variable `MLX_TERNARY_MODE=fast` permite cambiar a la velocidad del 2-bit estándar.
- Comparación de modos de ejecución: los dos modos (`small` y `fast`) permiten medir el compromiso entre memoria y velocidad (48 tok/s frente a 47 tok/s en la comprobación del autor en un M5 Max) para elegir la configuración adecuada en cada máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que todas las métricas de calidad del modelo original (prism-ml/Ternary-Bonsai-2-27B-mlx-2bit) aplican sin cambios, al no haberse recuantizado ningún peso, y que los primeros 32 tokens greedy coincidieron con el original en ambos modos.

Datos de rendimiento publicados en la model card:

| Metrica | Valor |
|---|---|
| Decodificacion, modo `small` | 48 tok/s (comprobacion corta en M5 Max) |
| Decodificacion, modo `fast` | 47 tok/s (misma comprobacion, M5 Max) |
| Verificacion bit a bit de capas empaquetadas | 0 diferencias en 401 capas |

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma oficial; el repositorio ocupa 7,00 GB en disco y el modo `small` mantiene los pesos empaquetados en memoria (el modo `fast` desempaqueta a 2 bits estándar de MLX, con más memoria). El recuento de parámetros del repo no está verificado, por lo que no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: Apple silicon con MLX; el autor reporta pruebas en un M5 Max. No hay datos para GPU NVIDIA u otras plataformas.
- Cabe en GPU de consumo: sí, en equipos Apple silicon con memoria unificada suficiente para 7,00 GB de pesos más overhead de runtime y, en su caso, la torre de visión; no hay datos publicados para GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-ternary-pack (`generate`, `chat`, `server` con API OpenAI-compatible, `vlm-generate` para imagen, `verify` para integridad), o `mlx-lm` 0.32.2+ con `--trust-remote-code` para solo texto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48 tok/s en modo `small` y 47 tok/s en modo `fast` en una comprobación corta en M5 Max; no hay más mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-27B-mlx-1.75bit | 27B (nombre) | No disponible | MLX safetensors, ternario 1,75 bits | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27B (nombre) | No disponible | MLX safetensors, ternario 2 bits (8,60 GB) | apache-2.0 (heredada) | Hugging Face (modelo base) |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base de PrismML: este reempaquetado reduce el tamaño de 8,60 GB a 7,00 GB (19 %) con pesos idénticos bit a bit y velocidad prácticamente igual en la comprobación del autor (48 frente a 47 tok/s). No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple silicon con MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- El modo `fast` desempaqueta los pesos a 2 bits estándar de MLX al cargar, por lo que pierde la ventaja de memoria del empaquetado a 1,75 bits.
- La licencia apache-2.0 se hereda del modelo base; el autor conserva los ficheros de licencia y aviso originales, pero conviene revisar las condiciones del modelo base de PrismML antes de uso comercial.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este reempaquetado; son los del modelo base de 27B, cuyos detalles de entrenamiento no están disponibles.
- Idiomas soportados y longitud de contexto: no disponibles, lo que dificulta planificar despliegues multilingües o de contexto largo.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 27B proviene del nombre del modelo y no debe usarse para inferir VRAM.
- La model card advierte de que los ficheros de runtime de PrismML (`PACK-RUNTIME.md`, `quickstart.py`) se han omitido porque describen carpetas de runtime propias que no forman parte de este reempaquetado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte contrastado.
- El uso con `mlx-lm` requiere `--trust-remote-code` (o `mlx_ternary_pack.patch_mlx_lm()`), lo que implica ejecutar código del repositorio; conviene revisar `mlx_ternary_pack_model.py` antes de confiar en él.
- La verificación de integridad depende de `trit-manifest.json` y del comando `mlx-ternary-pack verify`; sin ejecutarlo no hay garantía de que la descarga coincida bit a bit con el original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-27B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Repositorio de la herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor (NetProjects): https://netprojects.com
