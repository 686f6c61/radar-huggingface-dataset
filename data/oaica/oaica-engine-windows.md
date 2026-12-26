# oaica/oaica-engine-windows

## Resumen
OAICA Engine para Windows es el binario de inferencia CUDA propietario de OAICA (distribuido por BizTransit Sdn Bhd) que sirve contenedores de modelos `.oqm` cifrados: Qwen3.5-MoE, Qwen4, KAT-Coder, entre otros. El repositorio de Hugging Face `oaica/oaica-engine-windows` contiene exclusivamente los ejecutables y scripts de instalación (unos 56 MB en total, 0,3 GB de espacio ocupado en el repo), no los pesos de los modelos, que residen en repositorios separados bajo la organización `oaica/`.

El objetivo del proyecto es ofrecer un motor de inferencia para Windows x64 que combine kernels CUDA sellados (sin código fuente en texto plano), compilación NVRTC en tiempo de ejecución, atención dispersa con tensor cores (QSA), soporte de bloques MTP embebidos para Qwen4, KV cache INT8 automático en GPUs de 16 GB o más y una gestión de licencias mediante arrendamiento remoto obligatorio contra `license.oaica.com`. La versión del 23 de diciembre de 2026 incluye cinco builds por arquitectura (`sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_120`) y una ruta puramente CPU.

Es relevante ahora porque muestra una alternativa cerrada y comercial a los stacks abiertos (llama.cpp, vLLM, Ollama, TGI) para desplegar modelos MoE grandes en estaciones de trabajo Windows y servidores NVIDIA, con cifrado de pesos y control de licencia en origen. No obstante, la falta de documentación pública sobre arquitectura de los modelos servidos, pesos descargables y datos de benchmarks limita seriamente su evaluación técnica independiente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA propietario; el motor no es un modelo, sirve contenedores `.oqm`. Los modelos servidos incluyen Qwen3.5-MoE, Qwen4 y KAT-Coder, con arquitectura MoE (mezcla de expertos) y soporte MTP. Arquitectura interna exacta de cada modelo: no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (los modelos servidos son MoE, pero no se publican cifras) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `dense_q8` (prefetch/row tile) y KV cache INT8 automático en GPUs de 16 GB o más; otros formatos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | `other` (licencia propietaria OAICA; requiere clave y arrendamiento de `license.oaica.com`) |
| Formato de pesos | Contenedores `.oqm` cifrados por extensión, incompatibles con llama.cpp, vLLM y Transformers |
| Plataforma | Windows 10/11 x64 |
| GPU soportadas | NVIDIA Ampere+ (`sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_120`); Pascal, Maxwell, Volta y Turing no soportadas |
| Requisitos de software | CUDA Toolkit 13.x (para kernels NVRTC), driver actual, Python 3 opcional para la UI web |
| Tamano del repositorio | 56 MB (binarios); 0,3 GB en Hugging Face |

## Arquitectura y entrenamiento
Esta ficha describe un motor de inferencia y no un modelo entrenado. La información disponible indica que `oaica_server` implementa kernels CUDA compilados vía NVRTC, con 60 fuentes de kernel cifradas dentro del binario (sin cuerpos `extern "C" __global__` en texto plano), sin bypass de desarrollo ni sobrescritura en tiempo de ejecución de la URL de licencia o de la clave pública. Los builds por arquitectura cubren desde `sm_80` (A100) hasta `sm_120` (RTX 50 y PRO 6000 WS), más un ejecutable puramente CPU.

La build del 23 de diciembre incorpora optimizaciones del 22 de diciembre: atención dispersa QSA sobre tensor cores, `dense_q8` con prefetch por fila, KV cache INT8 automático en tarjetas de 16 GB o más y soporte de bloques MTP embebidos para Qwen4 activable con `OAICA_MTP=1`. Se desconoce la composición de los datasets de entrenamiento de los modelos servidos, si hubo RLHF o DPO, y los detalles de la arquitectura exacta de cada modelo más allá de que Qwen3.5-MoE y Qwen4 son modelos MoE de la familia Qwen.

## Capacidades
- Ejecución de modelos MoE y de código (Qwen3.5-MoE, Qwen4, KAT-Coder) sobre contenedores `.oqm` cifrados.
- Atención dispersa con tensor cores (QSA) para reducir coste computacional en contexto largo.
- Decodificación especulativa mediante bloques MTP embebidos en Qwen4 (`OAICA_MTP=1`).
- Cuantización en inferencia con `dense_q8` y KV cache INT8 automático en GPUs con 16 GB o más.
- Descarga automática de pesos a RAM de sistema (`--gpu-mem auto`) cuando el modelo no cabe en VRAM, con gestión de pagefile.
- Ruta CPU pura para máquinas sin GPU compatible o con tarjetas Pascal/Maxwell/Volta/Turing.
- Interfaz web de chat incluida (`scripts/local/webui`).
- Comandos de diagnóstico: `oaica-engine --diag` imprime build, device id, licencia y prueba de arrendamiento.
- Instalación automatizada por PowerShell con verificación de SHA-256, selección de build CUDA según `nvidia-smi` y prueba de activación en vivo.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio; no disponible.

## Casos de uso
- Despliegue de modelos MoE en estaciones de trabajo Windows con RTX 40 o RTX 50: el instalador elige el build `sm_89` o `sm_120` automáticamente y arranca `oaica_server` con `--diag` para validar la GPU, la licencia y el arrendamiento antes de servir inferencia local.
- Servido de modelos de programación (KAT-Coder) en entornos corporativos Windows: el contenedor cifrado `.oqm` y la licencia por arrendamiento permiten distribuir pesos sin exponerlos en claro a los usuarios finales, algo útil cuando el código del modelo no puede salir del perímetro de la empresa.
- Evaluación de Qwen4 con decodificación especulativa en servidores A100/H100: activando `OAICA_MTP=1` y `--gpu-mem auto` en un build `sm_80`/`sm_90`, se puede medir el impacto del bloque MTP respecto a decodificación autoregresiva estándar.
- Ejecución en escritorios con RTX 3060 de 12 GB: el motor descarga automáticamente a RAM de sistema las capas de expertos enrutados que no caben en VRAM y mantiene residentes cabecera y capas densas, evitando OOM en la última subida.
- Inferencia en máquinas sin GPU Ampere o sin GPU: la ruta CPU (`oaica_server-cpu.exe`) permite servir modelos que quepan en RAM mientras se valida el flujo de licencias, a costa de una velocidad mucho menor.
- Integración en pipelines de datos en Windows sin stack Python: la CLI `oaica-engine` y el servidor `oaica_server` permiten automatizar inferencias offline en batch desde PowerShell, con `OAICA_GPU_MEM` controlando el reparto VRAM/RAM.
- Distribución conforme a licencia propietaria en producto OEM: el binario symbol-stripped, el cifrado por extensión de los pesos y el bloqueo de sobrescritura de la URL de licencia facilitan la auditoría del cumplimiento de licencia en despliegues comerciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible; el motor soporta modelos que no caben en VRAM mediante descarga automática a RAM (`--gpu-mem auto`).
- GPU soportadas: `sm_80` (A100), `sm_86` (RTX 30, A10, A40), `sm_89` (RTX 40, L40, RTX 6000 Ada), `sm_90` (H100, H200), `sm_120` (RTX 50, PRO 6000 WS). Pascal, Maxwell, Volta y Turing no soportadas.
- Ruta CPU: `oaica_server-cpu.exe`, sin GPU ni CUDA Toolkit; debe caber el modelo en RAM de sistema. Detección de RAM y pagefile con preaviso de thrashing; `OAICA_LOWRAM_STRICT=1` rechaza la carga si no cabe.
- Consumer GPU: sí, siempre que sea Ampere o posterior (RTX 30, RTX 40, RTX 50). En RTX 3060 12 GB el offload a RAM es automático.
- Opciones de despliegue: `oaica_server-<arch>.exe` y `oaica-engine` en `%LOCALAPPDATA%\OAICA Engine`; interfaz web local; no compatible con vLLM, llama.cpp ni Transformers.
- Software: Windows 10/11 x64, CUDA Toolkit 13.x para kernels NVRTC, driver NVIDIA actual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Motor | Plataforma | Pesos admitidos | Licencia | Instalación | Cifrado de pesos |
|---|---|---|---|---|---|
| OAICA Engine (este proyecto) | Windows x64, CUDA Ampere+ y CPU | Contenedores `.oqm` propietarios (Qwen3.5-MoE, Qwen4, KAT-Coder) | Propietaria OAICA con arrendamiento | `install.ps1` con selección de arquitectura y prueba de activación | Sí, por extensión |
| llama.cpp | Multiplataforma | GGUF abiertos | MIT | Compilación o binarios | No |
| vLLM | Linux, CUDA | Safetensors y GGUF (familia abierta) | Apache 2.0 | pip / contenedor | No |
| Ollama | Linux, macOS, Windows | GGUF abiertos | MIT | Instalador | No |
| TGI (Hugging Face) | Linux, CUDA | Safetensors de modelos Hugging Face | Apache 2.0 | Contenedor | No |

Los alternativos son abiertos, no requieren licencia remota y admiten pesos estándar no cifrados; OAICA Engine es la única opción de la tabla con cifrado de pesos y control de activación por arrendamiento, a costa de estar restringida a Windows x64, modelos propios y GPU Ampere o posteriores. No hay benchmarks comparativos publicados.

## Limitaciones y advertencias
- Licencia `other` propietaria: uso comercial fuera de términos OAICA no permitido; requiere clave escrita en `%LOCALAPPDATA%\OAICA Engine\license.key` y validación contra `license.oaica.com`.
- Los modelos `.oqm` no son cargables por llama.cpp, vLLM ni Transformers, lo que bloquea auditoría independiente y migración a otros motores.
- Los kernels están sellados y symbol-stripped; no hay código fuente visible ni posibilidad de depuración interna.
- Exclusiva para Windows x64; no hay builds para Linux, macOS ni WSL documentados en este repositorio.
- Requiere CUDA Toolkit 13.x instalado (no basta el driver) para los kernels NVRTC de Qwen4, QSA y MTP.
- Pascal, Maxwell, Volta y Turing están explícitamente no soportadas; incluso con `compute_61` la carga falla con `CUDA_ERROR_INVALID_PTX`.
- La ruta CPU es lenta y depende de que el modelo quepa en RAM más pagefile; puede provocar thrashing si no se controla con `OAICA_LOWRAM_STRICT=1`.
- No se documentan idiomas soportados, ventana de contexto, benchmarks ni datos de entrenamiento, por lo que la evaluación técnica es parcial.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes; no hay evidencia pública de adopción ni de auditoría externa.
- El proveedor y soporte figuran en Kuala Lumpur, Malasia; no se informa de SLA ni de canal de soporte técnico distinto del correo `oaica@oaica.com`.
- Riesgo de alucinación aplicable a los modelos servidos en la misma medida que en sus modelos base (Qwen3.5-MoE, Qwen4, KAT-Coder), pero sin datos publicados.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/oaica/oaica-engine-windows
- Página del motor y descargas: https://oaica.com/engine/
- Script de instalación: https://oaica.com/engine/install.ps1
- Zips por arquitectura: https://oaica.com/download/oaica-engine-windows-2026-12-23-<arch>.zip
- Código fuente: https://codez.sprapp.org/sprapp/oaica
- Repositorios de modelos: https://huggingface.co/oaica
- Soporte: oaica@oaica.com
