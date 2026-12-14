# orangeblue39/speakeasy-mini-runtime

## Resumen

El repositorio `orangeblue39/speakeasy-mini-runtime` no contiene un modelo de IA, sino un artefacto de distribucion binaria: el worker de inferencia compilado para Windows x64 con soporte CUDA de la aplicacion de dictado local SpeakEasy Mini. El modelo que ejecuta ese worker es `ibm-granite/granite-speech-4.1-2b-GGUF`, alojado en un repositorio distinto y descargado por separado. Este repositorio existe unicamente para servir el ejecutable `granite-worker.exe` empaquetado en un ZIP de 42.162.465 bytes, con digests SHA-256 fijados en el manifiesto de confianza de la aplicacion.

SpeakEasy Mini es una aplicacion de dictado para Windows que ejecuta toda la inferencia en la maquina del usuario, sin enviar audio ni transcripciones a ningun servidor. El instalador descarga este archivo solo cuando el usuario selecciona la configuracion de tarjeta grafica en un equipo con una GPU NVIDIA soportada, y verifica el hash antes de ejecutar el binario. La relevancia de este repositorio es, por tanto, de cadena de suministro y reproducibilidad de despliegue, no de capacidades del modelo.

El ejecutable es una compilacion CUDA que no tiene fallback a CPU. Requiere `cublas64_13.dll` y `cublasLt64_13.dll` de los redistribuibles de CUDA 13.x, ademas de un driver NVIDIA que proporcione `nvcuda.dll`. El runtime de CUDA esta enlazado estaticamente, por lo que `cudart64_13.dll` no se carga en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (este repositorio no contiene pesos; el modelo subyacente es IBM Granite Speech 4.1 2B) |
| Parametros totales | no disponible (el modelo referenciado es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo referenciado se distribuye en formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT para el codigo propio y dependencias MIT; los componentes NVIDIA enlazados estaticamente se rigen por la EULA de CUDA Toolkit |
| Formato de pesos | no disponible (el artefacto de este repositorio es un ZIP con un `.exe`; los pesos se obtienen del repo GGUF de IBM) |

## Arquitectura y entrenamiento

Este repositorio no define arquitectura de modelo ni proceso de entrenamiento. Contiene un unico binario, `granite-worker.exe`, de 57.052.672 bytes, compilado con `cargo build --release -p speakeasy-granite-worker --features cuda` sobre Windows con toolchain MSVC y CUDA Toolkit 13.3. El codigo fuente corresponde al repositorio `kwp490/speakeasy-granite-rust-mini`, en el commit `67c94987d26983767ef1ceb05f7f62fdbd902858`.

El binario integra llama.cpp/ggml (MIT), nlohmann/json y cpp-httplib (MIT, vendorizados por llama.cpp), los bindings llama-cpp-rs (MIT o Apache-2.0) y el runtime de CUDA de NVIDIA enlazado estaticamente. La compilacion no es bit-reproducible: MSVC incrusta una marca de tiempo y una ruta PDB, de modo que recompilar el mismo commit produce un SHA-256 distinto. Los digests publicados identifican exactamente los bytes probados.

## Capacidades

- Distribucion verificable de un worker de inferencia de voz a texto para Windows x64 con aceleracion CUDA.
- Verificacion de integridad mediante SHA-256 del ZIP (`03b7c33f...b28147`) y del ejecutable interno (`1d4a3ad5...99170a`), comprobados tras la descarga y de nuevo antes de la ejecucion.
- Ejecucion local exclusiva: no hay envio de audio ni de transcripciones a servicios externos.
- Integracion con el instalador de SpeakEasy Mini para seleccionar la ruta GPU en equipos con NVIDIA compatible.
- Transcripcion de audio mediante el modelo IBM Granite Speech 4.1 2B en formato GGUF (capacidad heredada del modelo referenciado, no de este repositorio).
- No incluye tool calling, capacidades de agente, vision ni modo de razonamiento propios.

## Casos de uso

- Despliegue de dictado local en Windows: el instalador descarga este ZIP cuando el usuario opta por GPU, verifica el hash y ejecuta el worker para transcribir voz sin salida a red.
- Auditoria de cadena de suministro: un equipo de seguridad puede comparar los SHA-256 publicados con los del manifiesto de la aplicacion y con los bytes descargados antes de permitir la ejecucion.
- Replica de un entorno de inferencia: dado que la compilacion no es reproducible bit a bit, fijar estos digests es la unica forma de garantizar que se ejecuta exactamente el binario probado.
- Validacion en hardware de gama media: el build fue verificado en una RTX 4070 Laptop GPU, transcribiendo el clip de prueba en 361,2 ms en residente, con transcripcion identica byte a byte a la del build de CPU.
- Diagnostico de dependencias CUDA: permite comprobar que el equipo dispone de `cublas64_13.dll`, `cublasLt64_13.dll` y `nvcuda.dll` antes de desplegar; la ausencia de `cublasLt64_13.dll` provoca un fallo aproximadamente medio minuto despues de cargar los pesos.
- Empaquetado de aplicaciones de escritorio con modelos locales: sirve como ejemplo de separacion entre binario de inferencia y pesos, con descarga diferida del modelo GGUF desde el repositorio de IBM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la verificacion de compilacion: transcripcion del clip de prueba del proyecto en 361,2 ms en residente sobre una NVIDIA RTX 4070 Laptop GPU, con transcripcion byte-identica a la del build de procesador y con NVML confirmando que el proceso del worker mantiene un contexto CUDA.

## Requisitos de hardware

- GPU NVIDIA con driver que proporcione `nvcuda.dll`; el binario no tiene fallback a CPU.
- Bibliotecas `cublas64_13.dll` y `cublasLt64_13.dll` de los redistribuibles de CUDA 13.x, colocadas en el mismo directorio que el ejecutable. El instalador las obtiene de los servidores de distribucion de NVIDIA.
- `cudart64_13.dll` no es necesario: el runtime de CUDA esta enlazado estaticamente.
- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo Granite Speech 4.1 2B en GGUF y de su cuantizacion.
- GPU verificada: NVIDIA RTX 4070 Laptop GPU.
- Despliegue: ejecucion como proceso worker local lanzado por la aplicacion SpeakEasy Mini; no se documenta soporte para vLLM, TGI u Ollama.
- Throughput y latencia: 361,2 ms en residente para el clip de prueba en la GPU verificada.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no se han proporcionado alternativas comparables de workers de inferencia empaquetados.

## Limitaciones y advertencias

- El repositorio no contiene ningun modelo; quien busque pesos o una model card debe acudir a `ibm-granite/granite-speech-4.1-2b-GGUF`.
- Solo Windows x64. No hay builds para Linux ni macOS en la informacion disponible.
- Solo CUDA: sin ruta de ejecucion en CPU ni en GPU no NVIDIA a traves de este artefacto.
- La compilacion no es reproducible bit a bit por la marca de tiempo y la ruta PDB incrustadas por MSVC; los digests identifican unicamente estos bytes concretos.
- La etiqueta `mit` de los metadatos cubre el codigo propio y las dependencias MIT, pero no los componentes de NVIDIA enlazados estaticamente, sujetos a la EULA de CUDA Toolkit.
- Riesgo operativo: una copia que carezca solo de `cublasLt64_13.dll` arranca, carga los pesos y falla aproximadamente medio minuto despues, lo que complica el diagnostico.
- Descargas y likes nulos en el momento de la consulta; sin validacion de la comunidad.
- No se dispone de informacion sobre sesgos, alucinacion o cobertura idiomatica del modelo subyacente en la documentacion proporcionada.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/orangeblue39/speakeasy-mini-runtime
- Modelo referenciado: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-GGUF
- Codigo fuente del worker: https://github.com/kwp490/speakeasy-granite-rust-mini
- Commit de compilacion: `67c94987d26983767ef1ceb05f7f62fdbd902858`
- EULA de NVIDIA CUDA Toolkit: https://docs.nvidia.com/cuda/eula/index.html
