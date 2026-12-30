# waqasm86/Atalla-AI

## Resumen

Atalla-AI es un repositorio de Hugging Face, publicado por el usuario waqasm86, que distribuye un paquete de software y no un modelo de lenguaje con pesos en el sentido habitual. Concretamente, contiene una compilación experimental (alpha) de vLLM 0.25.1 especializada en backend de inferencia basado únicamente en Triton para GPU NVIDIA Blackwell (SM 12.0), junto con el SDK `atalla` (versión 0.1.0a22), que también se publica en PyPI como `atalla-ai`. Su objetivo es ofrecer una alternativa de ejecución sin FlashAttention, FlashInfer ni FlashMLA para hardware Blackwell, entorno que todavía carece de soporte maduro en estas bibliotecas.

El paquete está compilado para Python 3.13, PyTorch 2.11.0+cu130 y Linux x86_64. En el repositorio se documentan sesiones de cualificación sobre un único modelo de GPU (RTX PRO 6000, según la guía de instalación), y el SDK incluye soporte declarado para admitir modelos como Qwen3.5-27B-FP8 en el backend de vLLM. El tamaño del repositorio es de 0,1 GB, lo que confirma que se trata de ruedas (wheels) de software precompilado y artefactos auxiliares, no de pesos de un modelo.

Su relevancia radica en que permite ejecutar inferencia con vLLM en configuraciones SM 12.0 donde las bibliotecas de atención estándar no están disponibles, a costa de asumir un estado alpha con verificación limitada (sin reconstrucción independiente ni revisión legal de licencias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de software: wheel de vLLM 0.25.1 con backend Triton y SDK atalla; no contiene un modelo con pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el SDK menciona admisión de Qwen3.5-27B-FP8, pero no se detalla la cuantización del peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se distribuyen wheels `.whl`, ficheros de lock, SBOM y JSON de cualificación; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay ninguna arquitectura de modelo neuronal definida en el repositorio. El contenido es un entorno de ejecución: una rueda `vllm-0.25.1+atalla.sm120.1-cp313-cp313-linux_x86_64.whl` y el SDK `atalla_ai` (versión 0.1.0a22, con versiones anteriores a12–a21 conservadas). La compilación sustituye los kernels de atención habituales por backends Triton en target SM 120 (Blackwell), y exige variables y flags concretas: instalación con `--no-deps`, comprobación de sombreado mediante `python -m atalla.inference.admission`, y `VLLM_USE_FLASHINFER_SAMPLER=0` cuando no se usa el SDK.

El material de entrenamiento no aplica porque no se publican pesos. La documentación incluye recetas de compilación y parches en `provenance/`, un SBOM (`sbom.cdx.json`) con componentes y licencias declaradas, y sumas de verificación (`SHA256SUMS.txt`). Las pruebas recogidas se limitan a dos sesiones sobre un único modelo de GPU de un proveedor, sin reconstrucción independiente.

## Capacidades

- Ejecución de inferencia con vLLM 0.25.1 sobre NVIDIA Blackwell (SM 12.0) usando kernels Triton.
- Compatibilidad declarada con Python 3.13, PyTorch 2.11.0+cu130 y Linux x86_64.
- Instalación del SDK `atalla` (0.1.0a22) desde PyPI junto a la rueda de vLLM del repositorio.
- Utilidades de auditoría del entorno: informe de versiones, copias sombreadas, hashes de ficheros y orígenes de importación mediante `atalla.inference.admission`.
- Integración opcional con RAPIDS en un directorio aislado (`--target`), con las variables `ATALLA_RAPIDS_PYTHON` y `ATALLA_RAPIDS_OVERLAY`.
- Admisión declarada de Qwen3.5-27B-FP8 en el backend de vLLM y reporte del "finish reason" real.
- Registro de cualificación por sesión (`qualification-*.json`) y sumas de verificación publicadas.

## Casos de uso

- Despliegue de vLLM en servidores con Blackwell (SM 12.0) donde FlashAttention, FlashInfer y FlashMLA no funcionan o no están soportados: la rueda permite levantar el servidor con kernels Triton sin recompilar.
- Validación de entornos efímeros (por ejemplo, marimo molab con RTX PRO 6000): la guía de instalación con `--no-deps` y el script `atalla.inference.admission` permiten verificar que no hay copias de torch o paquetes sombreados antes de servir tráfico.
- Puesta en marcha de modelos FP8 como Qwen3.5-27B-FP8 en el backend de vLLM, verificando que el SDK admite el modelo y que el campo "finish reason" se reporta correctamente.
- Integración de RAPIDS junto a vLLM en un mismo host sin contaminar el entorno base, usando un directorio de destino y variables de overlay.
- Auditoría de cadena de suministro: consultar `sbom.cdx.json`, `provenance/` y `SHA256SUMS.txt` para comprobar componentes, licencias declaradas y hashes antes de aprobar la instalación en un equipo.
- Reproducción de las sesiones de cualificación publicadas (`qualification-2026-12-30-a22.json`, `2026-12-20-a20`, etc.) para comparar resultados sobre el mismo proveedor de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los ficheros de cualificación (`qualification.json` y los `qualification-2026-*-*.json`) recogen mediciones de entorno y comprobaciones funcionales, pero en la información disponible no se detallan valores de rendimiento comparables (latencia, throughput, MMLU, etc.).

## Requisitos de hardware

- GPU NVIDIA Blackwell con capacidad de cómputo SM 12.0; la guía de instalación cita una RTX PRO 6000.
- Plataforma x86_64 con Linux, Python 3.13 y PyTorch 2.11.0+cu130.
- No cabe en GPU consumer anteriores a Blackwell: la compilación está orientada a SM 12.0, por lo que gráficas Ampere, Ada o Hopper no son el objetivo declarado.
- Opciones de despliegue: servidor vLLM 0.25.1 con los kernels Triton de esta rueda, más el SDK `atalla` (instalación de la rueda local o `pip install atalla==0.1.0a22` desde PyPI).
- Latencia y throughput: no disponibles; las sesiones de cualificación no detallan valores en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Atalla-AI (vLLM Triton SM 12.0) | vLLM upstream | Otros backends de inferencia |
|---|---|---|---|
| Tipo de artefacto | Rueda de vLLM + SDK, sin pesos | Código fuente y ruedas oficiales | SGLang, TensorRT-LLM, llama.cpp |
| Soporte SM 12.0 | Declarado, vía Triton | No disponible en la información proporcionada | No disponible |
| Dependencias | Sin FlashAttention, FlashInfer ni FlashMLA; requiere `--no-deps` | Usa FlashAttention/FlashInfer según plataforma | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Varía según proyecto |
| Estado | Alpha experimental, dos sesiones de cualificación, un modelo de GPU | Estable | Estable |
| Modelos compatibles | Admisión declarada de Qwen3.5-27B-FP8 | Amplia | No disponible |

## Limitaciones y advertencias

- Es una distribución experimental alpha; no se ha realizado una reconstrucción independiente ni una revisión legal de licencias, según el propio autor.
- Las mediciones proceden de dos sesiones sobre un único modelo de GPU de un solo proveedor; no hay validación independiente en otras configuraciones.
- La instalación debe hacerse con `--no-deps` y `--require-hashes`; un instalador con resolución de dependencias puede colocar un segundo torch sobre el del sistema.
- Sin el SDK, la rueda de vLLM exige `VLLM_USE_FLASHINFER_SAMPLER=0`.
- No contiene pesos ni tarjeta de modelo con datos de idioma, contexto o cuantización; no debe citarse como modelo de lenguaje.
- Riesgo de sesgos y alucinaciones: no evaluable desde la información disponible, ya que el repositorio no describe el comportamiento de ningún modelo concreto.
- Compatibilidad limitada a Python 3.13, PyTorch 2.11.0+cu130, Linux x86_64 y SM 12.0; otros entornos no están soportados de forma declarada.
- Aunque la licencia es Apache 2.0, las licencias de los componentes de terceros figuran solo como declarativas en `sbom.cdx.json` y no han sido revisadas legalmente según la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/waqasm86/Atalla-AI
- SDK en PyPI: https://pypi.org/project/atalla-ai/
- SDK `atalla` en PyPI: https://pypi.org/project/atalla/
- Índice adicional de paquetes NVIDIA (RAPIDS): https://pypi.nvidia.com
- Ficheros citados en el repositorio: `requirements-vllm.lock`, `requirements-rapids.lock`, `SHA256SUMS.txt`, `sbom.cdx.json`, `provenance/`, `qualification-2026-12-30-a22.json`, `qualification-2026-12-20-a20.json` y versiones previas de cualificación.
