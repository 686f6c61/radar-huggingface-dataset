# oaica/oaica-engine-windows

## Resumen

OAICA engine (build para Windows) es un motor de inferencia CUDA propietario distribuido por el proyecto oaica a través de Hugging Face. No se trata de un modelo de lenguaje en sí, sino de un binario servidor (`oaica_server`) para Windows x64 que ejecuta contenedores de modelo con extensión `.oqm`, entre los que la model card cita Qwen3.5-MoE, Qwen4 y KAT-Coder.

El repositorio contiene únicamente binarios: un ZIP de 21 MB con dos ejecutables compilados para las arquitecturas sm_89 (RTX 40, L40, RTX 6000 Ada) y sm_120 (RTX 50, PRO 6000), un instalador PowerShell, un script de arranque y una interfaz web de chat. La relevancia de esta ficha es limitada como "modelo": no hay pesos, no hay arquitectura descrita, no hay benchmarks ni datos de entrenamiento. Lo que sí documenta la model card es un esquema de distribución muy cerrado: kernels cifrados dentro del binario, modelos cifrados por extensión y una licencia que exige un lease contra `license.oaica.com`.

Para un desarrollador o investigador que evalúe el artefacto, la conclusión práctica es que no es evaluable de forma independiente: no se puede inspeccionar, no se puede cargar en llama.cpp, vLLM ni Transformers, y depende de un servicio externo de licencias para arrancar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto es un motor de inferencia, no un modelo; la model card menciona contenedores Qwen3.5-MoE, Qwen4 y KAT-Coder sin detallar arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia propietaria OAICA; requiere lease de `license.oaica.com`) |
| Formato de pesos | contenedores `.oqm` cifrados por extensión; no compatible con safetensors, GGUF ni formatos estándar |
| Plataforma | Windows 10/11 x64 con GPU NVIDIA |
| Arquitecturas CUDA soportadas | sm_89 (RTX 40, L40, RTX 6000 Ada) y sm_120 (RTX 50, PRO 6000) |
| Requisito de CUDA | CUDA Toolkit 13.x (NVRTC) para los kernels de Qwen4 / QSA / MTP |
| Tamano del repositorio | 0.0 GB (solo binarios; ZIP de 21 MB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay información sobre arquitectura del modelo ni sobre entrenamiento, porque el repositorio no contiene un modelo. Lo que describe la model card es la arquitectura del motor: `oaica_server` es un servidor de inferencia CUDA compilado como build `dist` con símbolos eliminados, en el que 60 fuentes de kernel aparecen cifradas dentro del binario (sin cuerpos `extern "C" __global__` en claro), sin vía de desarrollo alternativa y sin posibilidad de sobrescribir en tiempo de ejecución la URL de licencia ni la clave pública. El instalador detecta la arquitectura de la GPU mediante `nvidia-smi` y elige el ejecutable correspondiente, además de copiar `nvrtc64_*.dll` desde un CUDA Toolkit instalado.

La model card menciona componentes denominados Qwen4, QSA y MTP, que requieren compilación NVRTC, pero no se especifica qué son ni cómo se integran. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO, ya que el artefacto no es un modelo entrenado sino un runtime.

## Capacidades

- Ejecución de contenedores de modelo `.oqm` cifrados por extensión, presumiblemente derivados de Qwen3.5-MoE, Qwen4 y KAT-Coder según la model card.
- Servidor de inferencia local con interfaz web de chat incluida (`scripts/local/webui`, requiere Python 3 de forma opcional).
- Instalación automatizada en Windows mediante `install_windows.ps1` y arranque mediante `run_windows.ps1`.
- Selección automática del binario según la arquitectura CUDA detectada (sm_89 o sm_120).
- Gestión de licencia mediante fichero `license.key` en `%LOCALAPPDATA%\oaica\license.key` y validación contra `license.oaica.com`.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento ni multilingüismo del modelo subyacente.

## Casos de uso

- Despliegue local en estaciones de trabajo Windows con GPU NVIDIA: el instalador configura el motor, el PATH y un acceso directo en el menú Inicio, lo que permite poner en marcha un servidor de inferencia sin compilar nada.
- Evaluación de contenedores `.oqm` bajo licencia: si una organización ya dispone de un lease válido con OAICA, este build es la vía oficial para ejecutar esos modelos en Windows en lugar de Linux.
- Integración en flujos con requisitos de confidencialidad de kernels: los kernels van cifrados dentro del binario y los modelos cifrados por extensión, lo que encaja en entornos donde no se quiere distribuir código fuente de inferencia.
- Pruebas de compatibilidad de hardware en GPUs Ada (sm_89) y Blackwell (sm_120): los dos ejecutables permiten validar el soporte de cada generación con un único paquete.
- Uso como chat local mediante la interfaz web incluida, útil para demostraciones internas una vez cargado el contenedor.
- Escenarios de auditoría o cumplimiento: el binario está verificado con los mismos controles que los artefactos Linux según la model card, lo que facilita documentar la cadena de suministro.
- No es adecuado para pipelines de CI/CD, servidores Linux, entornos sin GPU NVIDIA ni para cargar pesos estándar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con driver actual (`nvcuda.dll`); Windows 10/11 x64.
- Arquitecturas soportadas: sm_89 (RTX 40, L40, RTX 6000 Ada) y sm_120 (RTX 50, PRO 6000). No se mencionan sm_80, sm_86 ni sm_90.
- CUDA Toolkit 13.x obligatorio para los kernels compilados con NVRTC (Qwen4 / QSA / MTP); el driver por sí solo no basta.
- VRAM estimada: no disponible (depende del contenedor `.oqm` cargado, que no se especifica).
- Opciones de despliegue: únicamente `oaica_server` en Windows. La model card indica explícitamente que los ficheros de modelo no son cargables por llama.cpp, vLLM ni Transformers.
- Latencia y throughput: no disponible.
- Python 3 solo es necesario, y de forma opcional, para la interfaz web de chat.

## Comparativa con modelos similares

| Motor / runtime | Plataforma | Formatos de modelo | Licencia | Carga en ecosistema estándar |
|---|---|---|---|---|
| OAICA engine (Windows) | Windows x64, CUDA sm_89/sm_120 | `.oqm` cifrado | Propietaria con lease | No |
| llama.cpp | Multiplataforma (CPU, CUDA, Metal) | GGUF | MIT | Sí |
| vLLM | Linux, CUDA | safetensors, PyTorch | Apache 2.0 | Sí |
| Ollama | Multiplataforma | GGUF | MIT | Sí |

La comparativa se limita al plano del runtime porque el repositorio no contiene un modelo con parámetros, contexto o benchmarks que comparar. Frente a llama.cpp, vLLM u Ollama, OAICA engine se diferencia por el cifrado de kernels y modelos y por la validación de licencia en línea, y queda fuera del ecosistema de pesos abiertos.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no hay pesos, ni arquitectura, ni contexto, ni benchmarks, por lo que no se puede evaluar su calidad.
- Dependencia obligatoria de un lease de licencia contra `license.oaica.com`: sin conexión o sin clave válida, el motor no arranca.
- Los modelos `.oqm` están cifrados por extensión y no son cargables por llama.cpp, vLLM ni Transformers, lo que impide auditoría y portabilidad.
- Los kernels están cifrados dentro del binario y sin símbolos; no hay posibilidad de revisar el código de inferencia.
- La licencia es "other" y no se detallan términos de uso comercial en la información disponible; hay que consultar el contrato de OAICA antes de usarlo en producción.
- Solo Windows x64 y solo GPUs NVIDIA sm_89/sm_120; requiere CUDA Toolkit 13.x instalado.
- Repositorio con 0 descargas y 0 likes y fecha de creación en 2026: sin evidencia pública de uso ni de mantenimiento.
- No hay información sobre sesgos, alucinación, idiomas ni comportamiento del modelo subyacente.
- El binario se distribuye sin verificación de reproducibilidad publicada más allá del SHA-256 del ZIP.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oaica/oaica-engine-windows
- Código fuente del motor (`oaica-cuda`, `scripts/local/windows/`): https://codez.sprapp.org/sprapp/oaica
- Servicio de licencias citado en la model card: https://license.oaica.com
