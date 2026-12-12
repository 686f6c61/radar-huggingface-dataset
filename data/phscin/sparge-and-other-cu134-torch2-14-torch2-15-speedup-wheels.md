# phscin/sparge-and-other-cu134-torch2.14-torch2.15-speedup-wheels

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de wheels precompilados para Windows x64 que empaquetan implementaciones optimizadas de atención (attention kernels) para PyTorch. Concretamente, distribuye binarios de SageAttention 2.2.0, SageAttention 3, SpargeAttn / SageAttention2++ y un kernel propio denominado `spas_sage_hswq_attn`. El autor es el usuario de Hugging Face `phscin`, y el objetivo es evitar la compilación local de extensiones CUDA, un proceso habitualmente frágil en Windows.

La relevancia práctica es alta para quien trabaja con generación de imagen y vídeo (Stable Diffusion, SDXL, Flux, Wan 2.1/2.2, HunyuanVideo, LTX Video) en GPUs NVIDIA bajo Windows, ya que estos kernels aceleran la atención en transformers y modelos de difusión. Los wheels están construidos contra CUDA 13.4 y versiones concretas de PyTorch (2.14.0, 2.15.0 y una build de desarrollo 2.16), con CPython 3.13.

El repositorio ocupa 1,2 GB y se publica bajo licencia Apache 2.0. No es un modelo entrenado, no tiene parámetros, contexto ni vocabulario: es una distribución binaria de software de aceleración. Cualquier evaluación como modelo de IA carece de sentido; la ficha se limita a documentar el artefacto tal como está publicado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (distribución de kernels CUDA de atención para PyTorch) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Wheels de Python (`.whl`) con extensiones CUDA compiladas |

Detalles adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Plataforma | Windows x64 |
| Version de Python | CPython 3.13 |
| CUDA objetivo | 13.2 y 13.4 (segun wheel) |
| PyTorch objetivo | 2.14.0, 2.15.0 y 2.16 dev |
| GPUs | NVIDIA; SM120 identificado en al menos un wheel (serie RTX 50 / Blackwell) |
| Tamano del repositorio | 1,2 GB |
| Descargas | 0 |
| Likes | 2 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El contenido son compilaciones de kernels de atención: SageAttention 2.2.0, SageAttention 3, SpargeAttn (también etiquetado como SageAttention2++) y `spas_sage_hswq_attn`, este último con versiones 1.0.0 (CUDA 13.2 / PyTorch 2.14.0) y 1.2.1 (CUDA 13.4 / PyTorch 2.15.0). Estos kernels sustituyen total o parcialmente la atención estándar (SDPA) en modelos transformer y de difusión para reducir el coste computacional y de memoria.

La innovación técnica, por tanto, es de ingeniería de sistemas: distribución de binarios precompilados para evitar la compilación con `nvcc` en Windows, con nombres de fichero que codifican la configuración exacta de build (`cu134`, `torch2.15.0`, `cxx11abitrue`, `cp313`, `win_amd64`). El autor advierte que los wheels se construyeron contra configuraciones concretas y que la compatibilidad con versiones más recientes de PyTorch no está garantizada. No se documenta ningún dataset, RLHF ni proceso de alineamiento.

## Capacidades

- Aceleración de la atención en modelos transformer y de difusión sobre GPUs NVIDIA en Windows.
- Sustitución de SDPA por kernels de SageAttention 2.2.0, SageAttention 3 y SpargeAttn / SageAttention2++.
- Integración prevista con ComfyUI y flujos de generación de imagen y vídeo (SDXL, SD 3.5, Flux, Wan 2.1/2.2, HunyuanVideo, LTX Video), según las etiquetas del repositorio.
- Kernel adicional `spas_sage_hswq_attn` con builds para CUDA 13.2 y 13.4.
- Instalación mediante `pip install` de un fichero `.whl` descargado.
- No ofrece generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Acelerar inferencia de Stable Diffusion o SDXL en Windows: instalar el wheel de SageAttention compatible con la versión de PyTorch y CUDA del entorno para reducir el tiempo por iteración en la atención de los bloques transformer del UNet.
- Generación de vídeo con Wan 2.1/2.2 o HunyuanVideo: estos modelos tienen secuencias de atención muy largas, donde los kernels de atención eficiente aportan una reducción de memoria y latencia más notable que en imagen.
- Flujos de trabajo en ComfyUI: desplegar los wheels en el entorno de ComfyUI para evitar compilar extensiones CUDA manualmente, un paso habitualmente problemático en Windows.
- Evaluación de kernels de atención en investigación: comparar SageAttention 3, SpargeAttn y SDPA sobre la misma GPU sin dedicar tiempo a la cadena de compilación.
- Reproducibilidad de entornos: fijar la versión exacta de PyTorch, CUDA y Python mediante el nombre del wheel para que un equipo de trabajo reproduzca la misma configuración binaria.
- Pruebas en GPUs Blackwell (SM120): usar el wheel compilado para SM120 cuando no exista build oficial del proyecto original para esa arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de latencia, throughput ni comparativas numéricas frente a SDPA, FlashAttention o xFormers.

## Requisitos de hardware

- VRAM: no aplica al wheel en sí; el consumo depende del modelo de difusión o transformer que se ejecute.
- GPU: NVIDIA con soporte para los kernels compilados. Al menos un wheel está compilado para SM120 (serie RTX 50 / Blackwell); el resto de builds no detalla la compute capability objetivo.
- GPU de consumo: sí, el repositorio está orientado a GPUs RTX (etiquetas de series 30, 40 y 50), aunque la compatibilidad concreta depende de cada wheel.
- Sistema operativo: exclusivamente Windows x64.
- Python: CPython 3.13.
- PyTorch: 2.14.0, 2.15.0 o 2.16 dev según el wheel; CUDA 13.2 o 13.4.
- Despliegue: instalación con `pip` en el entorno de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Plataforma | CUDA / PyTorch | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (`phscin`) | Wheels precompilados de SageAttention, SpargeAttn y HSWQ | Windows x64, Python 3.13 | 13.2 / 13.4; torch 2.14, 2.15, 2.16 dev | Apache 2.0 | Hugging Face, 0 descargas |
| SageAttention (repositorio original) | Código fuente del kernel | Multiplataforma | Según build | No disponible en la información | Repositorio del proyecto original |
| FlashAttention (`flash-attn`) | Código fuente y wheels oficiales | Linux principalmente | Según build | No disponible en la información | Repositorio oficial y PyPI |
| xFormers | Librería de componentes transformer con atención optimizada | Linux y Windows | Según build | No disponible en la información | PyPI |

La comparación se limita a la naturaleza del artefacto: este repositorio es una distribución de terceros de proyectos existentes, no una implementación nueva, tal como indica el propio autor.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no tiene parámetros ni contexto. Evaluarlo como modelo es un error categorial.
- Solo Windows x64 y CPython 3.13; no hay wheels para Linux ni para otras versiones de Python.
- Dependencia estricta de la versión de PyTorch y CUDA del nombre del fichero; el autor no garantiza compatibilidad con versiones más recientes.
- El identificador `SM120` no implica compatibilidad con todas las GPUs RTX.
- Los binarios se distribuyen "as-is", sin garantías de rendimiento ni de estabilidad.
- Un wheel aparece descrito con texto ambiguo sobre LTX 2.5 y un nodo personalizado de ComfyUI que no se incluye; conviene tratar esa entrada con cautela.
- Riesgo de supply chain: son binarios CUDA de un autor individual con 0 descargas; conviene verificar el contenido antes de instalarlo en entornos de producción.
- La licencia Apache 2.0 del repositorio no aclara necesariamente la licencia de los proyectos upstream empaquetados (SageAttention, SpargeAttn), que debe comprobarse por separado.
- Sin datos de benchmarks, no hay evidencia publicada en esta ficha sobre la ganancia real de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phscin/sparge-and-other-cu134-torch2.14-torch2.15-speedup-wheels
- Ficheros del repositorio: https://huggingface.co/phscin/sparge-and-other-cu134-torch2.14-torch2.15-speedup-wheels/tree/main
- Repositorio enlazado en la model card: https://huggingface.co/phscin/spas_sage_hswq_attn-1.2.1cu134torch2.15.0cxx11abitrue-cp313-cp313-win_amd64/tree/main
