# phscin/sparge-and-other-cu134-torch2.14-torch2.15-torch2.16-speedup-wheels

## Resumen

Este repositorio de Hugging Face no contiene un modelo de IA en sentido estricto, sino un conjunto de wheels precompilados para Windows x64 destinados a acelerar kernels de atención en GPU. Lo publica el usuario phscin y agrupa builds de SageAttention (versiones 2.2.0 y 3), SpargeAttn / SageAttention2++, y una implementación propia denominada `spas_sage_hswq_attn`, compilados contra CUDA 13.2 y 13.4 y distintas versiones de PyTorch (2.14.0, 2.15.0 y un build de desarrollo de 2.16).

El problema que resuelve es práctico: compilar extensiones CUDA personalizadas en Windows es frágil y consume mucho tiempo, y estos binarios permiten instalar con `pip` kernels de atención optimizados sin cadena de compilación. Están pensados para entornos CPython 3.13 con GPU NVIDIA, con builds específicos para SM120 (arquitectura Blackwell, por ejemplo RTX 50 series) y referencias explícitas a RTX 5080.

Es relevante para quienes ejecutan pipelines de difusión (Stable Diffusion, SDXL, SD 3.5, Flux, WAN 2.1/2.2, HunyuanVideo, LTX Video) o transformers en Windows y necesitan kernels de atención rápidos. No hay pesos de modelo, ni arquitectura de red, ni datos de entrenamiento: el contenido del repo (1,2 GB) son artefactos binarios `.whl`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; son kernels CUDA de atención) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los tags mencionan HSWQ en el nombre de un paquete, sin especificación técnica) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | wheels binarios `.whl` (CPython 3.13, Windows x64), no safetensors ni GGUF |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay una red neuronal publicada aquí. El repositorio distribuye implementaciones precompiladas de mecanismos de atención eficiente. SageAttention y SageAttention2++ son variantes de atención cuantizada orientadas a inferencia rápida; SpargeAttn se asocia a atención dispersa y a la línea Sage2++; y `spas_sage_hswq_attn` parece un paquete propio del autor que integra esas piezas con algún esquema de cuantización (HSWQ) no documentado en la model card.

Los builds están atados a configuraciones concretas: CUDA 13.2 o 13.4, PyTorch 2.14.0, 2.15.0 o un build de desarrollo de 2.16, ABI de C++11 activada (`cxx11abitrue`) y CPython 3.13. La compatibilidad con versiones posteriores de PyTorch no está garantizada, y el soporte de GPU depende del build: la etiqueta SM120 identifica una capacidad de cómputo concreta y no implica compatibilidad con cualquier RTX. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, porque no procede.

## Capacidades

- Aceleración de atención en GPU para inferencia de transformers y modelos de difusión mediante kernels precompilados.
- Distribución de SageAttention 3 para RTX 5080 con CUDA 13.4 y Python 3.13.
- Distribución de SpargeAttn / SageAttention2++ compilado para SM120 con CUDA 13.4.
- Distribución de SageAttention 2.2.0 compilado contra un build de desarrollo de PyTorch 2.16 y CUDA 13.4.
- Paquete `spas_sage_hswq_attn` en dos builds: 1.0.0 con CUDA 13.2 y PyTorch 2.14.0, y 1.2.1 con CUDA 13.4 y PyTorch 2.15.0.
- Integración prevista con ComfyUI y nodos personalizados, según los tags del repositorio.
- Instalación directa mediante `pip install` del wheel correspondiente, sin compilación local.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Acelerar inferencia de difusión en ComfyUI en Windows: instalar el wheel de SageAttention o SpargeAttn adecuado a la GPU y la versión de PyTorch para sustituir la atención estándar en pipelines de SDXL, SD 3.5 o Flux, reduciendo el tiempo por paso sin recompilar nada.
- Generación de vídeo con WAN 2.1/2.2, HunyuanVideo o LTX Video: estos flujos son sensibles al coste de la atención; un kernel optimizado compatible con SM120 puede recortar el tiempo total de muestreo en GPUs RTX 50.
- Despliegue en máquinas Windows sin toolchain CUDA: equipos de investigación o estaciones de trabajo donde no está instalado `nvcc` ni Visual Studio pueden usar los binarios directamente con `pip`.
- Reproducción de entornos congelados: fijar CUDA 13.4, PyTorch 2.15.0 y CPython 3.13 para garantizar que el wheel cargue sin conflictos de ABI en un pipeline de evaluación.
- Pruebas comparativas de kernels de atención: medir latencia y throughput de SageAttention 2.2.0 frente a SageAttention 3 o SpargeAttn sobre el mismo modelo y hardware, usando los wheels como artefactos intercambiables.
- Prototipado rápido en RTX 5080: el build específico para esta tarjeta evita los errores de compilación habituales al activar atención optimizada en proyectos que aún no publican binarios para Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma de forma genérica que los wheels son "más rápidos", sin cifras de latencia, throughput ni comparaciones medidas.

## Requisitos de hardware

- GPU NVIDIA; el soporte concreto depende del build. El wheel de SpargeAttn está compilado para SM120, lo que apunta a Blackwell (RTX 50 series).
- Se menciona explícitamente RTX 5080 en el nombre de dos wheels (SageAttention 3 y SageAttention 2.2.0).
- Los tags citan compatibilidad con RTX 30, 40 y 50 series, Ampere, Ada Lovelace y Blackwell, pero no hay garantía por build.
- Sistema operativo: Windows x64 exclusivamente en estos artefactos.
- Python: CPython 3.13.
- VRAM estimada: no disponible (depende del modelo que se acelere, no del wheel).
- Opciones de despliegue: instalación con `pip` en el entorno de PyTorch; uso previsto con ComfyUI y nodos personalizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Plataforma | Versiones cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (phscin) | Wheels precompilados de atención | Windows x64, CPython 3.13 | SageAttention 2.2.0 y 3, SpargeAttn/Sage2++, HSWQ; CUDA 13.2 y 13.4 | apache-2.0 | Hugging Face, 0 descargas, 2 likes |
| SageAttention (upstream) | Implementación de atención cuantizada | Multiplataforma, compilación desde fuente | Versiones upstream | no disponible en la información | Repositorio original |
| FlashAttention (upstream) | Atención exacta optimizada | Linux principalmente, compilación desde fuente | Versiones upstream | no disponible en la información | Repositorio original |
| xFormers (upstream) | Componentes y atención optimizada | Multiplataforma con wheels oficiales | Versiones upstream | no disponible en la información | PyPI |

La diferencia clave de este repositorio frente a los proyectos upstream es la distribución de binarios para Windows con CUDA 13.x y Python 3.13, una combinación para la que rara vez hay wheels oficiales.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no tiene pesos entrenados. Cualquier evaluación como modelo de IA carece de sentido.
- Los binarios se ofrecen "tal cual", sin garantías de compatibilidad ni de rendimiento.
- Acoplamiento estricto a versiones: CUDA 13.2/13.4, PyTorch 2.14.0/2.15.0/2.16-dev, CPython 3.13 y ABI C++11. Otras combinaciones pueden fallar al importar el módulo.
- Solo Windows x64; no hay builds para Linux ni macOS.
- El soporte de GPU es por build; SM120 no implica compatibilidad con todas las RTX.
- El paquete `spas_sage_hswq_attn` y el esquema HSWQ no están documentados técnicamente en la model card.
- La entrada del wheel para LTX 2.5 está redactada de forma ambigua y remite a nodos personalizados externos; conviene tratarla con cautela.
- Riesgo de seguridad: instalar wheels binarios de un autor con 0 descargas y sin trazabilidad de compilación implica confiar en artefactos no auditados. Verificar hashes y, si es posible, compilar desde fuente.
- Sin datos de rendimiento publicados, no hay evidencia medida de la aceleración prometida.
- La licencia apache-2.0 del repositorio no aclara necesariamente la licencia del código upstream incluido; conviene revisar cada proyecto original antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phscin/sparge-and-other-cu134-torch2.14-torch2.15-torch2.16-speedup-wheels
- Repositorio de ficheros citado en la model card: https://huggingface.co/phscin/spas_sage_hswq_attn-1.2.1cu134torch2.15.0cxx11abitrue-cp313-cp313-win_amd64/tree/main
- SageAttention (upstream): no disponible en la información proporcionada
- FlashAttention (upstream): no disponible en la información proporcionada
- xFormers (upstream): no disponible en la información proporcionada
- ComfyUI: no disponible en la información proporcionada
