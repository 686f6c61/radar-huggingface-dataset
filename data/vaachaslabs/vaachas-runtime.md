# VaachasLabs/vaachas-runtime

## Resumen

Vaachas Runtime es un paquete binario de inferencia desarrollado por VaachasLabs que permite ejecutar el modelo Ternary Vaachas 1.0 30B, un modelo cuantizado en formato GGUF con un layout comprimido propietario. No es un modelo de lenguaje en si mismo, sino el software de ejecucion necesario para cargarlo, ya que los runners GGUF genericos (llama.cpp estandar, LM Studio, Ollama) no pueden interpretar ese formato comprimido.

El repositorio (1,1 GB) contiene dos paquetes para Linux x86-64: una version CUDA para GPU con cubins para sm_80/86/89 y fallback PTX para sm_80, y una version solo CPU con soporte AVX2. El runtime derivado de llama.cpp expone un servidor HTTP (`llama-server`) para servir el modelo con hasta 16.384 tokens de contexto en la configuracion de ejemplo documentada.

Su relevancia radica en que el modelo asociado no es ejecutable sin este runtime, por lo que cualquier evaluacion de Ternary Vaachas 1.0 30B requiere descargar y verificar los binarios. La licencia es MIT y el codigo fuente de los kernels esta publicado en el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia binario derivado de llama.cpp (no es un modelo) |
| Parametros totales | no disponible (el runtime sirve al modelo Ternary Vaachas 1.0 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en el ejemplo de arranque (`-c 16384`) |
| Tipos de cuantizacion | formato GGUF comprimido propietario; no compatible con GGUF estandar |
| Idiomas soportados | no disponible |
| Licencia | MIT (binarios derivados de llama.cpp; OpenSSL Apache 2.0; CUDA propietario) |
| Formato de pesos | binarios tar.gz con ejecutables (`vaachas-cuda-runtime.tar.gz`, `vaachas-cpu-runtime.tar.gz`); el modelo se sirve como `.gguf` |

## Arquitectura y entrenamiento

El runtime esta construido a partir de llama.cpp y se distribuye como ejecutable `llama-server` para CUDA (Linux x86-64) con cubins compilados para sm_80 (A100), sm_86 (A10/RTX 30xx) y sm_89 (RTX 40xx), mas un fallback PTX para sm_80. Incluye OpenSSL enlazado con rpath `$ORIGIN` para funcionar sin configuracion de entorno en Ubuntu 22.04 o superior. Las bibliotecas CUDA (cudart, cuBLAS, NCCL, serie 12.4) no se redistribuyen y deben estar presentes en el sistema, por ejemplo via toolkit, imagen de contenedor CUDA o wheels de pip.

La variante CPU ofrece modulos de backend, lanzador `vaachas-cpu-server` y bibliotecas empaquetadas para Linux x86-64 con AVX2 o superior. El codigo fuente de los kernels se publica en el repositorio de GitHub del autor bajo licencia MIT. No se dispone de informacion sobre datos de entrenamiento, RLHF o innovaciones algoritmicas del runtime mas alla de la compatibilidad con el layout GGUF comprimido propietario.

## Capacidades

- Servir modelos en formato GGUF comprimido propietario que los runners GGUF estandar no pueden cargar.
- Servidor HTTP de inferencia (`llama-server`) con configuracion de capas en GPU (`-ngl`), ventana de contexto (`-c`) y paralelismo (`-np`).
- Ejecucion en GPU NVIDIA (sm_80, sm_86, sm_89) y en CPU x86-64 con AVX2.
- Empaquetado autocontenido de OpenSSL para reducir configuracion de entorno.
- Verificacion de integridad mediante SHA-256 publicado para cada paquete.
- No disponible en la informacion proporcionada: soporte de tool calling, agentes, vision o audio (dependen del modelo servido, no del runtime).

## Casos de uso

- Despliegue de Ternary Vaachas 1.0 30B en un servidor Linux x86-64 con GPU NVIDIA: se extrae `vaachas-cuda-runtime.tar.gz` y se lanza `./llama-server -m vaachas-ternary-30b.gguf -ngl 99 -c 16384 -np 1 --host 127.0.0.1 --port 8080` para exponer una API HTTP local.
- Evaluacion en entornos sin GPU: se utiliza `vaachas-cpu-runtime.tar.gz` con `vaachas-cpu-server` en maquinas x86-64 con AVX2 para inferencia de baja concurrencia o pruebas funcionales.
- Contenedores CUDA: al no redistribuir CUDA, el runtime se integra en imagenes base de NVIDIA con CUDA 12.4 y toolkit presente, aprovechando el rpath autocontenido de OpenSSL.
- Pipelines de validacion de releases: los SHA-256 publicados (`d4888944...` para CUDA y `f21344c2...` para CPU) permiten comprobar integridad antes de desplegar.
- Investigacion sobre cuantizacion ternaria: el runtime es la via documentada para ejecutar el modelo ternario y observar su comportamiento real frente a alternativas GGUF estandar.
- Automatizacion de pruebas de red y servidor: el endpoint HTTP 8080 permite integrarse en scripts de smoke testing con `curl` o clientes Python compatibles con OpenAI (compatibilidad no documentada explicitamente, a verificar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se conocen cifras de latencia o throughput del runtime sobre el modelo Ternary Vaachas 1.0 30B.

## Requisitos de hardware

- GPU: NVIDIA con compute capability 8.0 (A100), 8.6 (A10, RTX 30xx) u 8.9 (RTX 40xx); sm_80 dispone de fallback PTX.
- CPU: Linux x86-64 con AVX2 o superior para `vaachas-cpu-runtime.tar.gz`.
- Bibliotecas del sistema: CUDA runtime, cuBLAS y NCCL de la serie 12.4 para el paquete GPU; no se redistribuyen.
- Sistema operativo: Ubuntu 22.04 o superior (segun la model card).
- VRAM estimada para el modelo servido: no disponible (el runtime no publica pesos ni requisitos de memoria).
- Opciones de despliegue: `llama-server` (GPU CUDA) y `vaachas-cpu-server` (CPU); llama.cpp estandar, Ollama y LM Studio no son compatibles segun el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Runtime | Licencia | Plataformas | Compatibilidad GGUF | Fuente de kernels |
|---|---|---|---|---|
| Vaachas Runtime | MIT | Linux x86-64 CUDA (sm_80/86/89) y CPU AVX2 | Solo layout comprimido propietario de Vaachas | github.com/VaachasLabs/vaachas-runtime |
| llama.cpp | MIT | Multiplataforma (CPU, CUDA, Metal, Vulkan, etc.) | GGUF estandar | github.com/ggml-org/llama.cpp |
| Ollama | MIT | Linux, macOS, Windows | GGUF estandar | basado en llama.cpp |
| LM Studio | Propietaria (gratis para uso personal) | Windows, macOS, Linux | GGUF estandar | propietaria, basada en llama.cpp |

La diferencia clave frente a las alternativas es la exclusividad del layout: Vaachas Runtime solo ejecuta el formato de Vaachas, mientras que llama.cpp, Ollama y LM Studio cubren la mayoria de modelos publicados pero no el formato comprimido de Vaachas.

## Limitaciones y advertencias

- No es un modelo: el runtime no genera texto ni incluye capacidades de razonamiento o idioma; estas dependen del modelo servido.
- Solo Linux x86-64: no hay paquetes para macOS, Windows ni ARM.
- Requiere bibliotecas CUDA externas (cudart/cuBLAS/NCCL 12.4) en el paquete GPU; sin ellas `llama-server` falla con error de biblioteca.
- El layout GGUF comprimido es propietario y no funciona con llama.cpp, LM Studio, Ollama ni otros runners GGUF genericos.
- La version CPU depende de AVX2; CPUs sin AVX2 no son compatibles segun la documentacion.
- Superficie de confianza: se ejecutan binarios externos con enlaces a CUDA propietario; conviene validar los SHA-256 publicados antes del despliegue.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni uso comercial del modelo asociado; las licencias del runtime (MIT, Apache 2.0 para OpenSSL) no cubren los pesos del modelo.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes), lo que reduce la validacion comunitaria.

## Enlaces

- https://huggingface.co/VaachasLabs/vaachas-runtime
- https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF
- https://github.com/VaachasLabs/vaachas-runtime
- https://github.com/ggml-org/llama.cpp
