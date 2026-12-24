# waqasm86/Atalla-AI

## Resumen
Atalla-AI es un repositorio de Hugging Face publicado por el usuario waqasm86 que no contiene los pesos de un modelo de lenguaje, sino un conjunto de binarios experimentales en fase alpha: un wheel de vLLM 0.25.1 modificado para funcionar con kernels Triton sobre NVIDIA Blackwell (SM 12.0) y un SDK propietario denominado Atalla. El objetivo declarado es ofrecer una pila de inferencia que prescinde de FlashAttention, FlashInfer y FlashMLA, orientada a Python 3.13, PyTorch 2.11.0+cu130 y Linux x86_64.

El repositorio ocupa 0,1 GB y esta bajo licencia Apache 2.0. No se especifica que modelo se sirve con esta pila: no hay parametros, arquitectura, contexto ni idiomas declarados. Por tanto, esta ficha documenta el artefacto tal y como aparece publicado, marcando como "no disponible" cualquier especificacion de modelo que la informacion proporcionada no incluye.

Su relevancia es acotada pero concreta para quienes trabajen con GPUs Blackwell: la model card indica que se midio en una unica GPU (RTX PRO 6000) en dos sesiones con el mismo proveedor, sin reconstruccion independiente ni revision legal de licencias.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio distribuye un wheel de vLLM 0.25.1+atalla.sm120.1 y el SDK atalla_ai 0.1.0a20; no incluye pesos de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (artefactos distribuidos: wheel `vllm-0.25.1+atalla.sm120.1-cp313-cp313-linux_x86_64.whl` y `atalla_ai-0.1.0a20-py3-none-any.whl`) |

Datos adicionales del repositorio: creado el 2026-12-14, actualizado el 2026-12-19, tamano de 0,1 GB, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
La informacion disponible no describe ningun modelo entrenado. Lo que se documenta es una pila de inferencia: vLLM 0.25.1 parcheado para Blackwell SM 12.0 con backend exclusivo de Triton, sin FlashAttention, FlashInfer ni FlashMLA, y un SDK llamado Atalla que incluye utilidades como `python -m atalla.inference.admission` (comprueba versiones, copias sombreadas, hashes de ficheros y origenes de importacion), integracion con RAPIDS en un directorio aparte mediante las variables `ATALLA_RAPIDS_PYTHON` y `ATALLA_RAPIDS_OVERLAY`, y funciones de chat de Studio y Ask que conocen la sesion y el modelo servido.

La instalacion recomendada por el autor usa siempre `--no-deps` con `requirements-vllm.lock` y `--require-hashes`, para evitar que un install con resolucion de dependencias superponga un segundo torch sobre el de la plataforma. Sin el SDK, el wheel de vLLM requiere `VLLM_USE_FLASHINFER_SAMPLER=0`. La receta de compilacion y los parches estan en `provenance/`, y los componentes con sus licencias declaradas, en `sbom.cdx.json`.

## Capacidades
- Distribucion de ruedas binarias para vLLM 0.25.1 con soporte Triton en SM 12.0 (Blackwell).
- SDK Atalla 0.1.0a20 instalable desde PyPI (`atalla-ai` y `atalla`), con los mismos bytes que el wheel del repositorio.
- Verificacion de integridad del entorno de ejecucion (`atalla.inference.admission`, `SHA256SUMS.txt`).
- Coinstalacion de RAPIDS en un directorio aislado mediante overlay.
- Chat de Studio y Ask que reciben contexto de sesion y del modelo servido.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues, porque el repositorio no incluye un modelo.

## Casos de uso
- Despliegue de inferencia en GPUs Blackwell sin depender de FlashAttention o FlashInfer: util si el soporte de esos kernels no esta disponible o resulta inestable para SM 12.0.
- Entornos con requisitos estrictos de reproducibilidad: los locks con `--require-hashes` y `SHA256SUMS.txt` permiten fijar exactamente las versiones de las dependencias.
- Auditoria de dependencias: `sbom.cdx.json` y `provenance/` sirven para revisar componentes, licencias declaradas y parches aplicados antes de llevar la pila a produccion.
- Pipelines de datos en GPU junto a vLLM: el overlay de RAPIDS en directorio separado permite usar cuDF o cuML sin alterar el entorno de inferencia.
- Investigacion sobre kernels Triton para Blackwell: la pila sirve de base para medir rendimiento de atencion sin kernels especializados.
- Integracion con Python 3.13 y CUDA 13.0: util para proyectos que ya han migrado a esas versiones y no pueden usar builds estandar de vLLM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las mediciones existen en los ficheros `qualification-2026-12-20-a20.json`, `qualification-2026-12-19-a19.json`, `qualification-2026-12-18-a18.json`, `qualification-2026-12-18-a16.json`, `qualification-2026-12-18-a15.json`, `qualification-2026-12-17-a14.json`, `qualification-2026-12-17.json` y `qualification.json`, pero no se han facilitado sus valores. La model card precisa que la medicion se hizo en un unico modelo de GPU, en dos sesiones con el mismo proveedor, sin reconstruccion independiente.

## Requisitos de hardware
- GPU compatible con compute capability SM 12.0 (NVIDIA Blackwell). La model card cita RTX PRO 6000 en el entorno marimo molab.
- Requisitos de software: Python 3.13, PyTorch 2.11.0+cu130, Linux x86_64.
- VRAM estimada para inferencia: no disponible (no se indica el modelo servido).
- GPU recomendadas: no disponible salvo la RTX PRO 6000 mencionada como entorno medido.
- Encaje en GPU de consumo: no disponible.
- Despliegue: servidor vLLM 0.25.1 + Atalla SDK; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. El repositorio no contiene un modelo, por lo que la comparacion con modelos de lenguaje de la misma categoria no aplica con los datos facilitados. El unico punto de comparacion documentado es frente a vLLM 0.25.1 estandar: esta version sustituye FlashAttention, FlashInfer y FlashMLA por kernels Triton para SM 12.0.

## Limitaciones y advertencias
- Binarios alpha experimentales: el propio autor los califica de "experimental alpha binaries".
- Cero descargas y cero likes en el momento de la consulta; sin validacion de terceros.
- Sin reconstruccion independiente y sin revision legal de licencias; las licencias de los componentes son declaradas por el autor en `sbom.cdx.json`, no verificadas.
- La distribucion del wheel de vLLM es exclusiva de este repositorio; el SDK esta en PyPI con los mismos bytes, lo que permite contrastar su integridad.
- Incompatibilidad potencial con el compilador de FlashInfer: sin el SDK hay que fijar `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Riesgo de dependencias duplicadas: la instalacion debe hacerse con `--no-deps`, o se puede superponer un segundo torch.
- Restriccion de plataforma estricta: solo SM 12.0, Linux x86_64 y Python 3.13.
- No hay informacion sobre sesgos, alucinacion ni idiomas, al no existir un modelo en el repositorio.
- Uso comercial: la licencia declarada es Apache 2.0, pero al no haber revision legal de licenciasqueda pendiente confirmar el encaje de los componentes binarios distribuidos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/waqasm86/Atalla-AI
- PyPI `atalla-ai`: https://pypi.org/project/atalla-ai/
- PyPI `atalla`: https://pypi.org/project/atalla/
- Indice de NVIDIA para RAPIDS: https://pypi.nvidia.com
