# netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-4B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) de los pesos ternarios del modelo prism-ml/Ternary-Bonsai-2-4B-mlx-2bit, publicado por el usuario netprojects (Paris Michalas, NetProjects). El modelo original es un modelo multimodal imagen-texto de 4B parámetros con pesos ternarios (cada peso empaquetado vale -1, 0 o +1 multiplicado por una escala por grupo), distribuido en formato MLX para Apple Silicon. Este repack reduce el almacenamiento de 2 bits por peso a 1,75 bits por peso empaquetando 5 pesos por byte, lo que reduce la descarga un 12 % (de 1,87 GB a 1,65 GB) y las capas empaquetadas un 22 %, sin recuantizar nada.

La relevancia de este modelo radica en su extrema eficiencia de memoria: al mantener los pesos ternarios empaquetados en memoria (modo `small`), permite ejecutar un modelo multimodal de 4B parámetros en Apple Silicon con un consumo de memoria muy reducido, con velocidades de decodificación de en torno a 215 tok/s en un Apple M5 Max según la model card. Es una opción interesante para desarrolladores que necesitan desplegar modelos de visión-lenguaje en portátiles o equipos de escritorio con chip de Apple, sin GPU dedicada.

El modelo conserva íntegramente la torre de visión, las capas de normalización y el resto de componentes del modelo original; solo se reempaquetan las capas lineales cuantizadas. La licencia es Apache 2.0 y el formato de pesos es safetensors con runtime MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con pesos ternarios; arquitectura base no detallada en la informacion disponible |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (pesos -1, 0, +1 con escala fp16 por grupo); empaquetado 1,75 bits por peso (5 pesos por byte); modo `fast` descomprime a 2 bits estandar de MLX al cargar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se especifica es que el modelo es ternario: cada peso empaquetado toma valores -1, 0 o +1 multiplicado por una escala por grupo en fp16. El modelo original de PrismML almacena esos pesos como codigos de 2 bits; este repack los almacena a 1,75 bits por peso (5 pesos por byte), reduciendo el tamano de las capas empaquetadas un 22 % (200 capas empaquetadas). La torre de vision y las capas de normalizacion se mantienen sin cambios.

El proceso de reempaquetado es verificado bit a bit: cada capa empaquetada se comprobo contra el original con 0 diferencias, y el archivo `trit-manifest.json` contiene un SHA-256 por cada archivo y cada tensor. Segun la model card, los primeros 32 tokens generados en modo greedy coinciden con el modelo original en ambos modos, y todos los numeros de calidad del modelo original aplican sin cambios. El runtime `mlx-ternary-pack` ofrece dos modos de ejecucion sobre los mismos archivos: `small` (pesos empaquetados en memoria, menor consumo) y `fast` (desempaqueta a 2 bits estandar de MLX al cargar, velocidad y memoria equivalentes al original).

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `image-text-to-text`).
- Comprension de imagenes: la torre de vision se conserva intacta y se usa mediante el comando `vlm-generate` de `mlx-ternary-pack`.
- Razonamiento y generacion de texto en general, heredados del modelo base Ternary-Bonsai-2-4B.
- Ejecucion local en Apple Silicon mediante MLX, con soporte para `mlx-lm` 0.32.2 o superior (con `--trust-remote-code`).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni soporte multilingue especifico.

## Casos de uso

- **Asistente multimodal local en portatil Apple Silicon**: el modelo permite describir imagenes y mantener conversaciones de texto con un consumo de memoria reducido gracias al empaquetado de 1,75 bits, adecuado para equipos con 16-32 GB de memoria unificada.
- **Servidor de inferencia local compatible con OpenAI**: mediante `mlx-ternary-pack server --port 8080` se expone un endpoint compatible con la API de OpenAI, lo que facilita integrarlo en aplicaciones existentes que ya consumen esa interfaz sin cambios de codigo.
- **Prototipado rapido de aplicaciones vision-lenguaje**: el comando `vlm-generate` con `--image` permite probar descripcion de imagenes y preguntas sobre imagenes en local sin infraestructura de GPU, util para validar ideas antes de pasar a modelos mayores.
- **Generacion de texto en entornos con memoria limitada**: el modo `small` mantiene los pesos empaquetados en memoria, lo que lo hace adecuado para ejecutar un modelo de 4B en maquinas donde un modelo de 4B en fp16 no cabria comodamente.
- **Integracion en pipelines de CI/CD para pruebas de modelos**: al cargarse con `mlx-lm` estandar (con `--trust-remote-code`) y ofrecer verificacion de integridad mediante `mlx-ternary-pack verify` y `trit-manifest.json`, es util para pruebas reproducibles de inferencia en runners con Apple Silicon.
- **Investigacion en cuantizacion ternaria**: el repack sirve como referencia practica de empaquetado de pesos ternarios a 1,75 bits con verificacion bit a bit, util para quienes estudian tecnicas de compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todos los numeros de calidad del modelo original (prism-ml/Ternary-Bonsai-2-4B-mlx-2bit) aplican sin cambios, pero no se incluyen cifras concretas. Como dato de rendimiento de inferencia, la model card reporta 215 tok/s en modo `small` y 209 tok/s en modo `fast` en una prueba corta sobre un Apple M5 Max.

## Requisitos de hardware

- **VRAM/memoria**: el repo ocupa 1,7 GB en disco (1,65 GB de archivos de pesos segun la model card). El consumo en memoria en modo `small` es el menor de los dos modos; en modo `fast` equivale al del modelo original de 2 bits de MLX. No se proporcionan cifras exactas de memoria en ejecucion.
- **GPU recomendadas**: Apple Silicon exclusivamente (el runtime es MLX). No hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- **Consumer GPU**: no aplica en el sentido habitual; el modelo esta pensado para chips de Apple (se menciona un Apple M5 Max en las pruebas de velocidad). No se indica compatibilidad con otros chips de Apple.
- **Opciones de despliegue**: `mlx-ternary-pack` (comandos `generate`, `chat`, `server`, `vlm-generate`, `verify`) o `mlx-lm` 0.32.2+ con `--trust-remote-code` para texto. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 215 tok/s en modo `small` y 209 tok/s en modo `fast` en una prueba corta sobre Apple M5 Max (datos de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-4B-mlx-1.75bit (este) | 4B (segun nombre, no verificado) | No disponible | Safetensors MLX, 1,75 bits/peso | Apache 2.0 | Repack de 1,65 GB; 200 capas empaquetadas; vision incluida |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | 4B (segun nombre, no verificado) | No disponible | Safetensors MLX, 2 bits/peso | Apache 2.0 | Modelo base; 1,87 GB de pesos; mismo rendimiento de calidad |
| Otros modelos de 4B en MLX | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva este repack, ya que no se han proporcionado datos de otros modelos comparables de la misma categoria. La diferencia clave entre ambos es el tamano de descarga (1,65 GB frente a 1,87 GB) y el empaquetado (1,75 frente a 2 bits por peso), con identidad bit a bit en los pesos empaquetados.

## Limitaciones y advertencias

- **Exclusivo de Apple Silicon**: el runtime es MLX; no hay soporte documentado para GPU NVIDIA, AMD ni CPU, lo que limita su despliegue a equipos con chip de Apple.
- **Dependencia de codigo remoto**: para usar `mlx-lm` estandar es necesario `--trust-remote-code`, ya que el repo incluye el runtime `mlx_ternary_pack_model.py`; esto implica ejecutar codigo del repositorio.
- **Calidad heredada sin verificar**: la model card afirma que la calidad es identica al modelo original, pero no se publican benchmarks propios en la informacion disponible; la verificacion se limita a los primeros 32 tokens greedy en su comprobacion.
- **Riesgo de alucinacion**: no se documenta ningun analisis de sesgos ni de alucinacion para este modelo ni para su base; aplican los riesgos habituales de los modelos de lenguaje.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- **Contexto**: no se indica la longitud de contexto, dato relevante para planificar casos de uso con conversaciones largas.
- **Licencia**: Apache 2.0 permite uso comercial, pero se conservan las notas de licencia y aviso del autor original; conviene revisar los archivos de licencia incluidos en el repo.
- **Runtime de terceros**: el repack depende de `mlx-ternary-pack`, un proyecto de GitHub de internet-projects; su mantenimiento y estabilidad no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Repositorio del runtime: https://github.com/internet-projects/mlx-ternary-pack
- Perfil del autor: https://huggingface.co/models?author=netprojects&search=1.75bit
- Web del autor: https://netprojects.com
