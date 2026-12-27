# ussoewwin/nunchaku-built-on-cu132

## Resumen

Este repositorio de Hugging Face, `ussoewwin/nunchaku-built-on-cu132`, no contiene un modelo de IA propiamente dicho, sino un conjunto de wheels precompilados (binarios de Python) del fork comunitario no oficial de la librería Nunchaku, mantenido por el usuario `@ussoewwin`. Nunchaku es una librería de inferencia optimizada para modelos de difusión (empleada habitualmente en flujos de ComfyUI) que acelera la ejecución mediante kernels CUDA propios y cuantización de baja precisión.

El fork existe porque el proyecto original (`nunchux-ai/nunchaku`) lleva cerca de un año sin actualizaciones (última versión upstream: v1.2.0, de 2026-01-12) y su desarrollo no parece que vaya a reanudarse. Para mantener la compatibilidad con el entorno actual de ComfyUI (PyTorch, CUDA, diffusers y Python recientes), el fork publica wheels precompilados en cada versión. La release actual es v1.3.1.post1 (2026-12-27), con cuatro wheels para Windows y Linux sobre Python 3.13 y 3.14, compilados contra CUDA 13.5 y PyTorch 2.16.0+cu135.

El interés para desarrolladores e investigadores radica en que evita compilar la extensión CUDA desde cero, algo habitualmente problemático, y cubre kernels para ocho generaciones de GPU (desde Turing sm_75 hasta Blackwell sm_120a/sm_121a). El repositorio ocupa 4,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: es una librería de inferencia (extensiones CUDA) para modelos de difusión |
| Parametros totales | No aplica (no es un modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (la model card menciona AWQ en el smoke test de GPU de los wheels, pero no detalla los formatos soportados por la librería) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (los artefactos son wheels `.whl` de Python, no pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento que describir: el repositorio distribuye extensiones compiladas de la librería Nunchaku para Python. Cada wheel incluye una extensión CUDA con kernels compilados para ocho generaciones de GPU: sm_75 (Turing, RTX 20xx), sm_80 (Ampere, A100), sm_86 (Ampere, RTX 30xx), sm_89 (Ada, RTX 40xx), sm_90 (Hopper, H100), sm_100 (Blackwell datacenter, B200), sm_120a (Blackwell consumer, RTX 50xx) y sm_121a (Blackwell). La verificación con `cuobjdump --list-elf` reporta 25 entradas ELF por arquitectura, 200 en total.

El fork parte del código base upstream y aplica el plan de actualización de la librería central documentado en `md/CORE_PYLIB_UPDATE_PLAN_2026-12-13.md`. La versión v1.3.1.post1 elimina los shims de dependencias heredados y alinea la librería con un stack de dependencias «solo última versión»: únicamente Python 3.13 o superior y la versión más reciente de PyTorch en cada momento. Según el autor, parte de los problemas del upstream se estaban parcheando desde nodos de ComfyUI, lo que imponía una carga de mantenimiento elevada y riesgo de afectar al comportamiento global de ComfyUI; el fork traslada esas correcciones a la propia librería y retirará los parches por fases.

## Capacidades

- Distribución de wheels precompilados de Nunchaku para Windows (x86_64) y Linux (x86_64) en Python 3.13 y 3.14.
- Kernels CUDA precompilados para ocho generaciones de GPU (Turing, Ampere, Ada, Hopper y Blackwell en sus variantes datacenter y consumer).
- Compatibilidad declarada con CUDA 13.5 y PyTorch 2.16.0+cu135.
- Verificación por release con 24 tests unitarios y un smoke test de GPU con AWQ.
- Integración con el entorno de ComfyUI y con diffusers, según el propósito declarado del fork.
- Publicación de checksums SHA-256 por cada wheel.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, porque no es un modelo de lenguaje.

## Casos de uso

- Despliegue de flujos de difusión en ComfyUI: instalar el wheel correspondiente a la plataforma y versión de Python permite usar los nodos de Nunchaku sin compilar la extensión CUDA, que es el cuello de botella habitual en entornos Windows.
- Actualización a stack reciente de PyTorch y CUDA: proyectos que ya migraron a Python 3.13/3.14 y Python 2.16.0+cu135 pueden mantener Nunchaku operativo cuando el upstream no ofrece builds compatibles.
- Servidores Linux con GPU Hopper o Blackwell: los wheels Linux incluyen kernels para sm_90, sm_100, sm_120a y sm_121a, por lo que cubren H100, B200 y RTX 50xx sin recompilación.
- CI/CD de pipelines de generación de imágenes: la disponibilidad de wheels versionados con SHA-256 permite fijar artefactos reproducibles en entornos de integración.
- Investigación en cuantización de baja precisión sobre modelos de difusión: el smoke test AWQ y los kernels CUDA permiten evaluar el comportamiento de pesos cuantizados en distintas generaciones de GPU.
- Entornos de escritorio con RTX 20xx/30xx/40xx: los kernels sm_75, sm_86 y sm_89 habilitan la ejecución de Nunchaku en GPUs de consumo sin compilación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (los requisitos dependen del modelo de difusión que se cargue, no del wheel).
- GPU soportadas por los kernels compilados: RTX 20xx (sm_75), A100 (sm_80), RTX 30xx (sm_86), RTX 40xx (sm_89), H100 (sm_90), B200 (sm_100), RTX 50xx (sm_120a) y sm_121a.
- Cabe en GPUs de consumo: sí, al menos en RTX 20xx, RTX 30xx, RTX 40xx y RTX 50xx, según las arquitecturas incluidas en los kernels.
- Entorno software obligatorio: CUDA 13.5, PyTorch 2.16.0+cu135 y Python 3.13 o 3.14 (Windows x86_64 o Linux x86_64).
- Tamaño de cada wheel: entre 159,8 MB y 186,2 MB según plataforma y versión de Python.
- Opciones de despliegue: instalación directa con `pip install` desde la URL del wheel correspondiente; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de librería.
- Latencia y throughput: no disponibles.
- Se recomienda verificar el SHA-256 del wheel descargado antes de la instalación; los cuatro hashes están publicados en la model card.

## Comparativa con modelos similares

| Proyecto | Tipo | Mantenimiento | Plataforma | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| `ussoewwin/nunchaku-built-on-cu132` (este repo) | Wheels precompilados de Nunchaku (fork) | Activo (v1.3.1.post1, 2026-12-27) | Windows y Linux, Python 3.13/3.14 | CUDA 13.5, PyTorch 2.16.0+cu135 | Apache 2.0 |
| `nunchux-ai/nunchaku` (upstream) | Librería original de Nunchaku | Inactivo desde v1.2.0 (2026-01-12) | No disponible en detalle | Builds anteriores | No disponible |
| Compilación local desde el código fuente | Build manual | Depende del usuario | Multiplataforma | Depende del entorno del usuario | Apache 2.0 (según fork) |

No se dispone de información sobre otros forks ni sobre modelos comparables en sentido estricto, ya que este repositorio no distribuye pesos.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo de IA: no debe citarse como modelo ni usarse para tareas de inferencia de lenguaje, visión o razonamiento.
- Fork no oficial: no está afiliado ni respaldado por el equipo upstream de Nunchaku; la model card lo indica explícitamente.
- Solo soporta Python 3.13 o superior; Python 3.12 y anteriores quedan excluidos por decisión del mantenedor.
- Solo soporta la versión más reciente de PyTorch en cada momento (actualmente 2.16.0+cu135 con CUDA 13.5); proyectos anclados a versiones anteriores de PyTorch o CUDA no son compatibles con estos wheels.
- El nombre del repositorio (`nunchaku-built-on-cu132`) no coincide con la release actual, compilada sobre cu135; conviene verificar el wheel concreto antes de instalar.
- Riesgo de mantenimiento: el proyecto depende de un único mantenedor comunitario; la propia model card advierte de la incertidumbre sobre el upstream.
- La model card está truncada al final (la sección «Disclaimer» queda incompleta), por lo que no se pueden confirmar todas las restricciones adicionales declaradas por el autor.
- Las etiquetas de HF no indican pipeline ni idiomas, lo que refleja que el artefacto no es un modelo.
- No se han publicado benchmarks ni estimaciones de rendimiento para los wheels.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ussoewwin/nunchaku-built-on-cu132
- Código fuente del fork: https://github.com/ussoewwin/nunchaku-unofficial
- Changelog: https://github.com/ussoewwin/nunchaku-unofficial/blob/main/md/changelog.md
- Notas de la release v1.3.1.post1: https://github.com/ussoewwin/nunchaku-unofficial/releases/tag/v1.3.1.post1
- Proyecto upstream: https://github.com/nunchux-ai/nunchaku
- Documentación upstream: https://nunchaku.tech/docs/nunchaku/
