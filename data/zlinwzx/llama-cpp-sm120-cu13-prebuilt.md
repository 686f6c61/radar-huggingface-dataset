# zlinwzx/llama-cpp-sm120-cu13-prebuilt

## Resumen

`zlinwzx/llama-cpp-sm120-cu13-prebuilt` no es un modelo de lenguaje, sino una distribucion binaria precompilada de `llama-server` y sus bibliotecas compartidas, extraida del repositorio `ggml-org/llama.cpp` (commit `88405c1`) y compilada de forma nativa para GPUs NVIDIA Blackwell con capacidad de computo `sm_120` (RTX PRO 6000 Blackwell de 96 GB, RTX 5090) sobre CUDA 13.0. El autor es el usuario de Hugging Face `zlinwzx` y el paquete se publica bajo licencia MIT.

El problema que resuelve es practico: compilar `llama.cpp` con soporte CUDA para arquitecturas Blackwell requiere una cadena de herramientas CUDA 13 y unos flags concretos que no estan cubiertos por los binarios genericos. Este paquete entrega un `llama-server` ya compilado con FlashAttention nativo para todos los tipos de cuantizacion (`GGML_CUDA_FA_ALL_QUANTS=ON`, incluido `head_dim=512`), grafos CUDA activados y optimizacion nativa de CPU.

Es relevante para quienes despliegan modelos GGUF en hardware Blackwell y quieren evitar el ciclo de compilacion. No contiene pesos de modelo, no tiene parametros, contexto ni capacidades de inferencia propias: es infraestructura de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (binario de inferencia, no modelo) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo GGUF cargado) |
| Tipos de cuantizacion | FlashAttention nativo sobre `f16`, `q8_0`, `q4_0` y otros (via `GGML_CUDA_FA_ALL_QUANTS=ON`) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | no aplica (el servidor consume GGUF; el paquete distribuido es un `.tar.gz`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento: el artefacto es un binario ELF para Linux `x86_64` empaquetado en `llama-sm120-cu13-fa-all-linux-x64.tar.gz` (65,04 MiB, SHA-256 `ecab1053a397886e1bfc0ea5c8d93179368dbbf541911597ab3c317b93e2e9c2`). Se compila con `CMAKE_BUILD_TYPE=Release`, `GGML_CUDA=ON`, `CMAKE_CUDA_ARCHITECTURES=120`, `GGML_CUDA_FA=ON`, `GGML_CUDA_FA_ALL_QUANTS=ON`, `GGML_CUDA_GRAPHS=ON` y `GGML_NATIVE=ON`, enlazando contra `libcudart.so.13`, `libcublas.so.13` y `libcublasLt.so.13` del toolkit CUDA 13.0.88.

El commit de origen (`88405c1`) incorpora soporte para Gemma-4, decodificacion especulativa `draft-dflash` y especulacion N-gram en 4 etapas. La innovacion tecnica destacable es el FlashAttention CUDA nativo para todos los tipos de cuantizacion, incluido `head_dim=512`, que evita caer en kernels genericos en modelos con cabezas de atencion grandes. Los grafos CUDA reducen el overhead de lanzamiento de kernels en decodificacion autoregresiva.

## Capacidades

- Ejecucion de modelos GGUF mediante `llama-server` con backend CUDA 13.0 en GPUs Blackwell `sm_120`.
- Servidor HTTP compatible con la API de `llama.cpp`, apto para exponer inferencia local.
- FlashAttention nativo en cuantizaciones `f16`, `q8_0`, `q4_0` y otras, lo que reduce el uso de memoria KV en contexto largo.
- Decodificacion especulativa mediante `draft-dflash` y especulacion N-gram en 4 etapas, orientada a mejorar el throughput en generacion.
- Soporte de modelos Gemma-4 segun el commit de origen.
- Grafos CUDA activados para reducir latencia de lanzamiento de kernels.
- No incluye capacidades de vision, audio ni tool calling propias: dependen del modelo GGUF cargado y de la version de `llama.cpp`.

## Casos de uso

- Despliegue de inferencia local en RTX PRO 6000 Blackwell de 96 GB: el binario esta compilado para `sm_120`, de modo que se evita el fallo de "no kernel image available" que aparece con builds genericos.
- Servidor de inferencia en estaciones de trabajo con RTX 5090: permite cargar modelos GGUF grandes en una unica GPU consumer de gama alta con FlashAttention activo.
- Evaluacion rapida de modelos GGUF en Google Colab G4 con CUDA 13.0: la instalacion en una linea descarga, descomprime y enlaza `llama-server` en `/usr/local/bin`.
- Backend de pruebas de cuantizacion: al soportar FlashAttention nativo en `q4_0` y `q8_0`, sirve para medir calidad y throughput por nivel de cuantizacion sobre el mismo binario.
- Benchmarking de decodificacion especulativa: el soporte de `draft-dflash` y N-gram en 4 etapas permite comparar velocidad de generacion con y sin modelo borrador.
- Entornos de CI que validan prompts y salidas: el servidor HTTP encaja en pipelines que necesitan un endpoint compatible con la API de `llama.cpp` sin recompilar en cada job.
- Reproducibilidad de experimentos: el commit fijado (`88405c1`) y el hash SHA-256 del archivo permiten replicar exactamente el entorno de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de tokens por segundo, latencia ni comparativas de throughput.

## Requisitos de hardware

- GPU con capacidad de computo `sm_120`: NVIDIA RTX PRO 6000 Blackwell (96 GB) o RTX 5090. Otras arquitecturas no cargaran los kernels compilados.
- Toolkit CUDA 13.0 con `libcudart.so.13`, `libcublas.so.13` y `libcublasLt.so.13` accesibles en el `LD_LIBRARY_PATH`.
- Sistema operativo Linux `x86_64`; el paquete no incluye builds para Windows ni macOS.
- VRAM: depende del modelo GGUF cargado y de su cuantizacion; el binario en si ocupa 65,04 MiB.
- Despliegue mediante `llama-server`; no se distribuyen builds para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Arquitectura objetivo | CUDA | Licencia | Notas |
|---|---|---|---|---|---|
| `zlinwzx/llama-cpp-sm120-cu13-prebuilt` | Binario precompilado de `llama-server` | `sm_120` (Blackwell) | 13.0 | MIT | FlashAttention para todos los quants, grafos CUDA |
| Compilacion manual de `ggml-org/llama.cpp` | Codigo fuente | Configurable | Configurable | MIT | Requiere cadena CUDA 13 y flags especificos |
| Releases oficiales de `llama.cpp` | Binarios genericos | Multiples arquitecturas | Variable | MIT | Puede no incluir kernels `sm_120` ni FA para todos los quants |

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo ni tiene pesos, vocabulario o capacidades cognitivas.
- Solo funciona en GPUs `sm_120`; en arquitecturas anteriores o posteriores fallara la carga de kernels.
- Requiere CUDA 13.0 exacto en el sistema; versiones distintas pueden provocar errores de enlace dinamico.
- Solo Linux `x86_64`; sin soporte para Windows, macOS ni ARM.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su correcto funcionamiento.
- El binario procede de un commit concreto de `llama.cpp`; no recibira actualizaciones ni parches de seguridad salvo que el autor publique nuevas versiones.
- La licencia MIT cubre el empaquetado, pero el uso comercial del modelo GGUF que se cargue depende de la licencia de dicho modelo.
- No se especifican idiomas soportados porque la cobertura linguistica la determina el modelo cargado.
- Riesgo de alucinacion y sesgos: no aplica al binario, sino al modelo que se ejecute sobre el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zlinwzx/llama-cpp-sm120-cu13-prebuilt
- Archivo precompilado: https://huggingface.co/zlinwzx/llama-cpp-sm120-cu13-prebuilt/resolve/main/llama-sm120-cu13-fa-all-linux-x64.tar.gz
- Repositorio de origen de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Commit de origen: `88405c1` (referenciado en la model card, sin URL directa proporcionada)
