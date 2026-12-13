# skaledev/paddle-dgx

## Resumen

`skaledev/paddle-dgx` no es un modelo de lenguaje, sino un repositorio de distribucion de wheels precompilados de `paddlepaddle-gpu` para la plataforma NVIDIA DGX Spark (SoC GB10 Grace Blackwell, arquitectura aarch64 con capacidad de computo sm_121 y CUDA 13). Lo mantiene el usuario `skaledev`, y su proposito es cubrir un hueco que PaddlePaddle upstream no cubre: no publica binarios para esta plataforma ni tiene previsto hacerlo, segun el issue Paddle#76215 referenciado en la model card.

El repositorio contiene tres wheels correspondientes a las versiones 3.3.0, 3.3.1 y 3.4.0 (esta ultima en estado de desarrollo) de PaddlePaddle, todas para CPython 3.12 sobre Linux aarch64. Cada wheel va acompanado de un fichero sidecar con su hash sha256 para verificacion de integridad. El tamano total del repositorio es de aproximadamente 0,7 GB.

Es relevante para desarrolladores que trabajen con el stack de PaddlePaddle (por ejemplo, PaddleOCR, PP-OCRv6 o PaddleOCRVL) sobre hardware DGX Spark, ya que sin estos binarios no es posible ejecutar esos pipelines con aceleracion GPU en dicha plataforma. La receta de compilacion y los parches aplicados se mantienen en el repositorio de GitHub `devskale/paddle-dgx`; este repositorio de Hugging Face actua como espejo de los wheels para permitir instalaciones con `pip` en una sola linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de wheels binarios de PaddlePaddle, no un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo) |
| Longitud de contexto | No disponible (no es un modelo) |
| Tipos de cuantizacion | No disponible (no es un modelo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuyen wheels `.whl` (CPython 3.12, linux_aarch64) con sidecars `.sha256` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura neuronal, dataset, tokens de entrenamiento ni fases de RLHF/DPO que describir. Lo que se distribuye son artefactos de compilacion de PaddlePaddle construidos especificamente para el SoC GB10 de NVIDIA (Grace Blackwell), con soporte para aarch64, capacidad de computo sm_121 y CUDA 13. La receta de compilacion y los parches necesarios (incluido un parche `flashattn-arm` requerido para construir el wheel 3.4.0) se documentan en el repositorio de GitHub del autor.

Segun la model card, los wheels han sido verificados mediante `run_check()` sobre GPU. El wheel 3.4.0 (dev20260909) se valido ademas con el pipeline PaddleOCRVL; el wheel 3.3.0 (dev20251226) se valido con OCR de lineas PP-OCRv6 sobre escaneos reales. El entorno de referencia es Python 3.12, Ubuntu 24.04 arm64, CUDA 13 y driver 580.x.

## Capacidades

- Proporciona binarios `paddlepaddle-gpu` funcionales en DGX Spark (GB10), plataforma sin soporte upstream.
- Permite ejecutar PaddleOCR sin que `pip` arrastre una version CPU de `paddlepaddle`.
- Habilita pipelines PaddleOCRVL con aceleracion GPU en aarch64 (requiere el parche `flashattn-arm` para compilar el wheel 3.4.0).
- Soporta OCR de lineas PP-OCRv6 sobre escaneos reales con el wheel 3.3.0.
- Incluye verificacion de integridad mediante ficheros sha256 sidecar.
- Compatibilidad declarada: Python 3.12, Linux aarch64, CUDA 13, driver 580.x.

## Casos de uso

- Despliegue de PaddleOCR en DGX Spark: instalar el wheel 3.4.0 y `paddleocr` para ejecutar pipelines de reconocimiento de texto con GPU en el SoC GB10, donde no existe binario oficial.
- Procesamiento documental con PaddleOCRVL: usar el wheel 3.4.0 verificado con el pipeline PaddleOCRVL para tareas de comprension de documentos en aarch64.
- Digitalizacion de escaneos con PP-OCRv6: emplear el wheel 3.3.0, validado con OCR de lineas sobre escaneos reales, en flujos de digitalizacion masiva.
- CI/CD reproducible: fijar la instalacion por URL del wheel y verificar el sha256 en cada build para garantizar entornos deterministas.
- Entornos de investigacion en DGX Spark: disponer de PaddlePaddle con CUDA en un nodo GB10 para experimentacion con modelos del ecosistema Paddle.
- Migracion desde CPU: sustituir instalaciones de `paddlepaddle` CPU en equipos aarch64 con GPU Blackwell por el wheel GPU correspondiente.
- Validacion de entorno: ejecutar el smoke test `paddle.is_compiled_with_cuda()` para confirmar que la instalacion detecta la GPU antes de desplegar pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica verificaciones funcionales (`run_check()` correcto en GPU, pipelines PaddleOCRVL y PP-OCRv6 ejecutados), sin cifras de latencia ni throughput.

## Requisitos de hardware

- Plataforma objetivo: NVIDIA DGX Spark con SoC GB10 Grace Blackwell (aarch64, sm_121).
- CUDA 13 y driver 580.x; sistema operativo Ubuntu 24.04 arm64.
- Python 3.12 (los wheels son `cp312`).
- No es compatible con GPU x86_64 ni con capacidades de computo anteriores a sm_121.
- Despliegue mediante `pip install` directo de la URL del wheel; no aplica a vLLM, llama.cpp, Ollama ni TGI.
- VRAM, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Plataforma | Version Paddle | Licencia | Disponibilidad |
|---|---|---|---|---|
| `skaledev/paddle-dgx` | DGX Spark GB10, aarch64, sm_121, CUDA 13 | 3.3.0, 3.3.1, 3.4.0 (dev) | Apache-2.0 | Hugging Face + GitHub |
| Wheels oficiales de PaddlePaddle | x86_64 con CUDA (sin soporte GB10) | Multiples | Apache-2.0 | Upstream |
| Compilacion desde fuente | Cualquiera (requiere receta y parches) | A eleccion | Apache-2.0 | GitHub de PaddlePaddle |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni tiene capacidades cognitivas; cualquier evaluacion como modelo es improcedente.
- Solo cubre una plataforma muy concreta (DGX Spark GB10, aarch64, sm_121, CUDA 13); no sirve en x86_64 ni en GPU con otra capacidad de computo.
- El wheel 3.4.0 es una version de desarrollo (`dev20260909`), no una release estable; puede presentar inestabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.
- Depende de un mantenimiento externo (GitHub `devskale/paddle-dgx`); si el autor deja de actualizarlo, no habra wheels para futuras versiones de PaddlePaddle.
- Riesgo de cadena de suministro: conviene verificar siempre el sha256 del wheel antes de instalarlo y revisar la receta de compilacion en GitHub.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias; el software se distribuye "tal cual".
- No se declaran idiomas soportados ni pipeline en la ficha de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skaledev/paddle-dgx
- Receta de compilacion y parches: https://github.com/devskale/paddle-dgx
- Issue de PaddlePaddle sobre soporte GB10: https://github.com/PaddlePaddle/Paddle/issues/76215
- Repositorio de PaddlePaddle: https://github.com/PaddlePaddle/Paddle
