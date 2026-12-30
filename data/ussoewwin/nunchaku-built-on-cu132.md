# ussoewwin/nunchaku-built-on-cu132

## Resumen

Este repositorio de Hugging Face, `ussoewwin/nunchaku-built-on-cu132`, no contiene un modelo de lenguaje sino un paquete de ruedas (wheels) precompiladas de la librería Nunchaku, un fork comunitario no oficial del proyecto `nunchux-ai/nunchaku`. El mantenedor es el usuario `@ussoewwin` y el objetivo del fork es mantener la librería operativa frente a la falta de actualizaciones del repositorio original, cuya última versión publicada fue la v1.2.0 (12 de enero de 2026).

Nunchaku proporciona kernels CUDA optimizados para inferencia de modelos de difusión cuantizados (por ejemplo, esquemas AWQ e INT4), pensados para ejecutarse dentro de entornos ComfyUI con PyTorch, CUDA, diffusers y Python recientes. Las wheels publicadas en este repositorio corresponden a builds intermedios sobre CUDA 13.2 y PyTorch 2.12.1 / 2.13.0 / 2.14.0, según el historial de compilación recogido en la model card.

Su relevancia actual es acotada pero práctica: para usuarios de ComfyUI que necesitan ejecutar modelos de difusión cuantizados en GPUs recientes, estas wheels evitan compilar la extensión CUDA desde cero y ofrecen kernels precompilados para varias generaciones de GPU (Turing, Ampere, Ada, Hopper y Blackwell). La versión más reciente documentada en la model card es la v1.3.1.post2, ya sobre CUDA 13.5 y PyTorch 2.16.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (libreria de kernels CUDA para modelos de difusion cuantizados; no es un modelo neural) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | Esquemas soportados por Nunchaku: AWQ e INT4 (mencionados en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (el repositorio distribuye wheels `.whl`; tamano total del repo: 5,4 GB) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una librería de inferencia. Nunchaku implementa kernels CUDA de bajo nivel que aceleran la ejecución de modelos de difusión cuantizados, con soporte para esquemas como AWQ e INT4. Las wheels incluyen una extensión CUDA compilada con kernels para ocho generaciones de GPU: sm_75 (Turing), sm_80 (Ampere, A100), sm_86 (Ampere, RTX 30xx), sm_89 (Ada, RTX 40xx), sm_90 (Hopper, H100), sm_100 (Blackwell datacenter, B200), sm_120a (Blackwell consumer, RTX 50xx) y sm_121a (Blackwell). La model card indica que cada wheel contiene 25 entradas ELF por arquitectura, 200 en total, verificadas con `cuobjdump --list-elf`.

El fork sigue una política de dependencias estricta: solo Python 3.13 y 3.14, y solo la versión más reciente de PyTorch en cada momento (2.16.0+cu135 en la release v1.3.1.post2). Entre los cambios de esa versión se citan correcciones en `kernels::cast` (issue #963), interoperabilidad con tensores no contiguos (#938), manejo de errores en `rotary_emb` (#932), persistencia de `wtscale` (#862) y un gate INT4 para `sm_90` (#950). Cada wheel se verificó con 24 tests unitarios y una prueba de humo AWQ en GPU.

## Capacidades

- Ejecución acelerada de modelos de difusión cuantizados (AWQ, INT4) mediante kernels CUDA propios.
- Compatibilidad con el ecosistema ComfyUI y con la librería diffusers.
- Kernels precompilados para ocho generaciones de GPU, desde Turing hasta Blackwell.
- Distribución de wheels listas para instalar con `pip` en Windows y Linux, para Python 3.13 y 3.14.
- Integración con PyTorch 2.16.0+cu135 y CUDA 13.5 en la release más reciente.
- No es un modelo generativo: no ofrece generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso

- Acelerar la inferencia de modelos de difusión cuantizados en ComfyUI: instalar la wheel correspondiente y sustituir los parches aplicados en nodos downstream por la corrección en la propia librería.
- Despliegue en GPUs Blackwell consumer (RTX 50xx) y datacenter (B200): las wheels incluyen kernels para sm_120a, sm_100 y sm_121a, lo que evita compilar desde código fuente.
- Entornos de producción con Python 3.13 o 3.14: la librería solo soporta estas versiones, por lo que encaja en stacks modernos que ya han migrado.
- Pipelines de generación de imagen con modelos AWQ o INT4: los kernels reducen el uso de memoria y aprovechan las instrucciones INT4 en GPUs Ampere, Ada y Hopper.
- Automatización de builds en CI: las URLs directas de las wheels y sus hashes SHA-256 permiten fijar versiones reproducibles en scripts de instalación.
- Migración desde el proyecto upstream abandonado: el fork mantiene compatibilidad con el código base original y publica changelog y notas de release para facilitar la transición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la verificación con 24 tests unitarios y una prueba de humo AWQ en GPU, sin cifras de latencia ni throughput.

## Requisitos de hardware

- GPU compatibles: cualquier GPU con compute capability incluida en las wheels (sm_75, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120a, sm_121a). Ejemplos citados: RTX 20xx, A100, RTX 30xx, RTX 40xx, H100, B200 y RTX 50xx.
- VRAM estimada para inferencia: no disponible (depende del modelo de difusión que se cargue, no de la librería).
- Cabe en GPU consumer: sí, en RTX 20xx, RTX 30xx, RTX 40xx y RTX 50xx, siempre que el modelo de difusión cuantizado quepa en la VRAM disponible.
- Entorno de software obligatorio: PyTorch 2.16.0+cu135, CUDA 13.5, Python 3.13 o 3.14, en Windows (amd64) o Linux (x86_64).
- Opciones de despliegue: instalación directa con `pip install` desde la URL de la wheel en Hugging Face; uso dentro de ComfyUI o de scripts con diffusers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Soporte de GPU | Estado |
|---|---|---|---|---|
| `ussoewwin/nunchaku-built-on-cu132` (este repo) | Wheels de Nunchaku (fork comunitario) | Apache 2.0 | sm_75 a sm_121a, CUDA 13.2 a 13.5 segun build | Activo (ultima actualizacion 2026-12-29) |
| `nunchux-ai/nunchaku` (upstream) | Libreria original | Apache 2.0 | Segun releases del proyecto original | Sin actualizar desde v1.2.0 (2026-01-12) |
| Compilacion manual desde codigo fuente | Build local | Apache 2.0 | Limitada a la GPU y version de CUDA del entorno | Requiere toolchain CUDA completa |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo de IA: es un fork no oficial de una librería y no esta afiliado ni respaldado por el equipo upstream de Nunchaku.
- Solo soporta Python 3.13 y 3.14; Python 3.12 y anteriores quedan excluidos explicitamente.
- Solo soporta la version mas reciente de PyTorch en cada release (2.16.0+cu135 en la v1.3.1.post2), lo que puede romper entornos con versiones anteriores.
- Las wheels de este repositorio concreto corresponden a builds sobre CUDA 13.2 y PyTorch 2.12 a 2.14; para CUDA 13.5 y PyTorch 2.16 hay que acudir a las wheels de la release v1.3.1.post2.
- El fork advierte de que los parches aplicados en nodos downstream pueden afectar al comportamiento global de ComfyUI y que se iran retirando por fases.
- Al ser un fork comunitario mantenido por una sola persona, no hay garantia de soporte a largo plazo; el autor se compromete a fusionar de vuelta en upstream si este se reactiva.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no aplican, al no ser un modelo de lenguaje.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia de los modelos de difusion concretos que se ejecuten con la libreria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ussoewwin/nunchaku-built-on-cu132
- Codigo fuente del fork: https://github.com/ussoewwin/nunchaku-unofficial
- Changelog: https://github.com/ussoewwin/nunchaku-unofficial/blob/main/md/changelog.md
- Notas de release v1.3.1.post2: https://github.com/ussoewwin/nunchaku-unofficial/releases/tag/v1.3.1.post2
- Proyecto upstream: https://github.com/nunchux-ai/nunchaku
