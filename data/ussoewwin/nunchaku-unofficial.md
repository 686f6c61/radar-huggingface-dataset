# ussoewwin/Nunchaku-Unofficial

## Resumen

Nunchaku-Unofficial es un repositorio de paquetes wheel precompilados de la librería Nunchaku, mantenido por el usuario ussoewwin como fork no oficial del proyecto original nunchux-ai/nunchaku. No se trata de un modelo de inteligencia artificial con pesos propios, sino de una distribución de software que compila kernels CUDA optimizados para inferencia cuantizada en GPUs NVIDIA, orientada al ecosistema ComfyUI.

El fork surge porque el repositorio original lleva casi un año sin actualizarse (última versión v1.2.0, enero de 2026) y su desarrollo parece abandonado. Este fork mantiene la compatibilidad con las versiones más recientes de PyTorch, CUDA, diffusers, Python y ComfyUI, publicando wheels precompilados con cada release. La versión actual, v1.3.1.post2 (29 de diciembre de 2026), corrige errores de la revisión de issues upstream y está dirigida exclusivamente a Python 3.13 o superior y PyTorch 2.16.0+cu135.

El tamaño del repositorio es de 5.4 GB, correspondiente a los cuatro wheels publicados (Windows y Linux, Python 3.13 y 3.14) junto con archivos auxiliares. El autor declara explícitamente que este fork no está afiliado ni respaldado por el equipo oficial de Nunchaku, y que se fusionará de vuelta al proyecto original si este retoma su actividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (distribución de librería de kernels CUDA para cuantización de modelos) |
| Parametros totales | No aplica (no se distribuyen pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | INT4, AWQ (soporte verificado en GPU AWQ smoke test) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Wheels Python (`.whl`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se trata de un modelo de lenguaje, sino de una librería de software. Los wheels contienen extensiones CUDA compiladas con kernels para 8 generaciones de GPU (sm_75, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120a y sm_121a), verificadas con `cuobjdump --list-elf` (25 entradas ELF por arquitectura, 200 en total). Cada wheel se compila para PyTorch 2.16.0+cu135, CUDA 13.5 y Python 3.13 o 3.14 en Windows amd64 y Linux x86_64.

El fork aplica un plan de actualización de la librería central documentado en `md/CORE_PYLIB_UPDATE_PLAN_2026-12-13.md`. La versión v1.3.1.post2 incorpora correcciones derivadas de la revisión de issues upstream: límites en `kernels::cast` (#963), interoperabilidad con tensores no contiguos (#938), gestión de errores en `rotary_emb` (#932), persistencia de `wtscale` (#862) y restricción INT4 para `sm_90` (#950). Cada wheel se ha validado con 24 pruebas unitarias y una prueba smoke de AWQ en GPU.

## Capacidades

- Aceleración de inferencia cuantizada a INT4/AWQ mediante kernels CUDA optimizados para GPUs NVIDIA.
- Compatibilidad con las versiones más recientes de PyTorch 2.16.0+cu135 y CUDA 13.5.
- Soporte para Python 3.13 y 3.14 en Windows y Linux.
- Cobertura de 8 arquitecturas GPU: Turing (RTX 20xx), Ampere (A100, RTX 30xx), Ada (RTX 40xx), Hopper (H100), Blackwell datacenter (B200), Blackwell consumer (RTX 50xx) y sm_121a.
- Integración orientada a ComfyUI y diffusers para cargar y ejecutar modelos de difusión cuantizados.
- Publicación de checksums SHA-256 para cada wheel.
- No soporta Python 3.12 ni versiones anteriores.
- No soporta múltiples versiones de PyTorch simultáneamente: solo la última.

## Casos de uso

- Ejecutar modelos de difusión cuantizados en ComfyUI sobre Windows con RTX 40xx o RTX 50xx, usando los kernels Ada/Blackwell incluidos en el wheel para reducir huella de VRAM sin degradar la calidad.
- Despliegue en servidores Linux con H100 o B200 para pipelines de generación de imagen de alta concurrencia, aprovechando la cuantización INT4 y los kernels Hopper/Blackwell.
- Investigación en cuantización post-entrenamiento (AWQ, INT4): la librería ofrece kernels de referencia validados con pruebas unitarias y smoke tests.
- Integración en entornos CI/CD que requieran reproducibilidad con Python 3.13/3.14 y PyTorch 2.16, mediante instalación directa desde la URL del wheel y verificación de SHA-256.
- Sustitución del paquete oficial v1.2.0 en entornos ComfyUI actualizados que ya no son compatibles con el upstream abandonado.
- Desarrollo de nodos personalizados en ComfyUI que necesiten kernels CUDA optimizados sin depender de los parches mantenidos en nodos downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo en la información disponible, ya que el repositorio no distribuye pesos de modelo. El autor únicamente informa de la validación con 24 pruebas unitarias y una prueba smoke de AWQ en GPU para cada wheel. No se proporcionan cifras de latencia, throughput ni ahorro de VRAM.

## Requisitos de hardware

- GPU NVIDIA compatible con una de las 8 arquitecturas soportadas: sm_75 (RTX 20xx), sm_80 (A100), sm_86 (RTX 30xx), sm_89 (RTX 40xx), sm_90 (H100), sm_100 (B200), sm_120a (RTX 50xx) y sm_121a.
- Dependencias de software: PyTorch 2.16.0+cu135, CUDA 13.5, Python 3.13 o 3.14, Windows amd64 o Linux x86_64.
- VRAM estimada: no disponible en la información proporcionada, ya que depende del modelo que se cargue con la librería.
- GPU consumer recomendadas: RTX 40xx (sm_89) y RTX 50xx (sm_120a) son las arquitecturas consumer con soporte explícito.
- GPU de datacenter recomendadas: A100 (sm_80), H100 (sm_90) y B200 (sm_100).
- Opciones de despliegue: instalación mediante `pip install` directo desde la URL del wheel en Hugging Face; integración en ComfyUI y diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Nunchaku-Unofficial | nunchux-ai/nunchaku (oficial) | ComfyUI AWQ nodes (parches downstream) |
|---|---|---|---|
| Tipo | Fork no oficial de librería | Librería original | Nodos con parches |
| Última versión | v1.3.1.post2 (2026-12-29) | v1.2.0 (2026-01-12) | No disponible |
| Soporte PyTorch | 2.16.0+cu135 | Anterior a 2.16 | Depende del nodo |
| Soporte Python | 3.13 y 3.14 | Anterior a 3.13 | Depende del nodo |
| Arquitecturas GPU | 8 generaciones (sm_75 a sm_121a) | No disponible en la información | Depende del nodo |
| Licencia | Apache 2.0 | No disponible en la información | No disponible en la información |
| Mantenimiento activo | Sí | No | Parcial, mediante parches |

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA con pesos; es únicamente una distribución de wheels de software.
- El fork no está afiliado ni respaldado por el equipo upstream de Nunchaku; los usuarios deben valorar el riesgo de usar una versión no oficial.
- Solo admite Python 3.13 o 3.14 y PyTorch 2.16.0+cu135; no hay soporte para versiones anteriores, lo que puede romper entornos existentes.
- No ofrece wheels para macOS, ARM ni otras plataformas distintas de Windows amd64 y Linux x86_64.
- El CUDA extension está fijado a CUDA 13.5; entornos con otras versiones de CUDA requerirán recompilación o no serán compatibles.
- Existe riesgo de que futuras actualizaciones del upstream hagan divergir el código del fork; el autor promete fusionar cambios si el oficial se retoma, pero no hay garantía.
- El número de descargas registrado es 0 y el proyecto tiene solo 4 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se proporcionan benchmarks de rendimiento ni mediciones de VRAM o latencia; el usuario debe validar el comportamiento en su propio hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ussoewwin/Nunchaku-Unofficial
- Código fuente del fork: https://github.com/ussoewwin/nunchaku-unofficial
- Changelog: https://github.com/ussoewwin/nunchaku-unofficial/blob/main/md/changelog.md
- Notas de la release v1.3.1.post2: https://github.com/ussoewwin/nunchaku-unofficial/releases/tag/v1.3.1
- Repositorio original (upstream): https://github.com/nunchux-ai/nunchaku
- Plan de actualización de la librería central: `md/CORE_PYLIB_UPDATE_PLAN_2026-12-13.md` (en el repositorio del fork)
