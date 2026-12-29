# ussoewwin/Nunchaku-Unofficial

## Resumen

Nunchaku-Unofficial es un repositorio de paquetes wheel precompilados (`nunchaku`) para Windows y Linux, mantenido como fork no oficial de `nunchux-ai/nunchaku` por el usuario @ussoewwin. No se trata de un modelo de lenguaje con pesos entrenados, sino de una librería de inferencia con extensiones CUDA que compila kernels optimizados (entre ellos AWQ) para acelerar modelos de difusión y redes neuronales en entornos de ComfyUI.

El motivo del fork es la inactividad del proyecto original: la última release oficial fue la v1.2.0 (2026-01-12) y su desarrollo no parece que vaya a retomarse. Para mantener compatibilidad con el ecosistema actual de ComfyUI (PyTorch 2.16.0, CUDA 13.5, Python 3.13 y 3.14, diffusers recientes), este fork continúa el desarrollo y publica ruedas binarias con cada release.

Es relevante ahora porque la versión v1.3.1.post1 (2026-12-27) incorpora kernels compilados para 8 generaciones de GPU (sm_75 a sm_121a), cubriendo desde RTX 20xx hasta B200 y RTX 50xx, y porque el proyecto upstream no ofrece builds compatibles con las versiones actuales de PyTorch y Python. El tamaño total del repositorio es de 4,8 GB, correspondiente a las cuatro ruedas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libreria de inferencia con extension CUDA precompilada (no es un modelo neuronal con pesos) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | AWQ (soporte de kernels); otros no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ruedas wheel de Python (`.whl`); no distribuye pesos de modelo |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino artefactos binarios de compilación. Cada rueda incluye una extensión CUDA con kernels para 8 generaciones de GPU identificadas por SM: sm_75 (Turing), sm_80 (Ampere datacenter, A100), sm_86 (Ampere consumer, RTX 30xx), sm_89 (Ada, RTX 40xx), sm_90 (Hopper, H100), sm_100 (Blackwell datacenter, B200), sm_120a (Blackwell consumer, RTX 50xx) y sm_121a (Blackwell). La verificación se realizó con `cuobjdump --list-elf`, confirmando 25 entradas ELF por arquitectura, 200 en total.

Las ruedas v1.3.1.post1 están construidas contra PyTorch 2.16.0+cu135 y CUDA 13.5, disponibles para Python 3.13 y 3.14 en Windows y Linux. El historial de builds incluye versiones previas sobre PyTorch 2.12.1+cu132, 2.13.0+cu132, 2.14.0+cu132 y 2.15.0+cu134. Cada rueda fue validada con 24 pruebas unitarias y una prueba de humo AWQ en GPU. No hay datos de entrenamiento ni proceso de ajuste porque no se trata de un modelo entrenado.

## Capacidades

- Aceleración de inferencia de modelos de difusión y de modelos cuantizados en AWQ mediante kernels CUDA precompilados.
- Compatibilidad con las versiones actuales de ComfyUI, PyTorch, CUDA, diffusers y Python.
- Integración directa como librería Python (`pip install`) sin necesidad de compilar la extensión CUDA localmente.
- Ejecución en 8 generaciones de GPU: Turing, Ampere, Ada, Hopper y Blackwell (datacenter y consumer).
- Soporte específico para los entornos actuales: Python 3.13 y 3.14, PyTorch 2.16.0+cu135.
- Tiradas de cuantización AWQ funcionales verificadas por prueba de humo.
- No soporta generación de texto por sí mismo: su función es la aceleración de otras bibliotecas y modelos.

## Casos de uso

- Despliegue de ComfyUI en entornos actualizados: instalar la rueda correspondiente al sistema operativo y versión de Python permite usar kernels optimizados sin compilar desde código fuente, lo que resulta adecuado cuando el proyecto original no ofrece builds compatibles con PyTorch 2.16.0.
- Aceleración de pipelines de difusión cuantizados en AWQ: los kernels compilados para 8 generaciones permiten ejecutar modelos cuantizados en GPUs consumer (RTX 20xx, 30xx, 40xx y 50xx) y datacenter (A100, H100, B200) con la misma rueda.
- Producción con requisitos de versión estrictos: al estar construida contra PyTorch 2.16.0+cu135, la rueda elimina el riesgo de desajuste de ABI y evita las compilaciones locales en CI/CD, reduciendo tiempos de despliegue.
- Investigación sobre técnicas de cuantización AWQ: el fork sirve como base binaria verificada para probar kernels AWQ sobre distintas arquitecturas de GPU, con SHA-256 publicado para cada rueda.
- Eliminación de parches en nodos de ComfyUI: el fork sostiene que sus correcciones residen en la librería y no en parches downstream, lo que simplifica el mantenimiento de instalaciones personalizadas de ComfyUI.
- Contenedores Docker con versiones fijas: las ruedas permiten fijar versiones exactas en imágenes de contenedor para Python 3.13/3.14 y CUDA 13.5, lo que da reproducibilidad en despliegues.
- Auditoría de seguridad en cadenas de suministro: cada rueda publica su hash SHA-256 y ha sido verificada con 24 pruebas unitarias, lo que facilitaría la validación en pipelines con controles de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificación de kernels con `cuobjdump --list-elf` (25 entradas ELF por arquitectura, 200 en total), 24 pruebas unitarias superadas y una prueba de humo AWQ en GPU, sin medidas de latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplicable; no hay modelo ni pesos en el repositorio. El consumo de VRAM depende del modelo que se ejecute con la librería.
- GPUs soportadas: sm_75 (RTX 20xx), sm_80 (A100), sm_86 (RTX 30xx), sm_89 (RTX 40xx), sm_90 (H100), sm_100 (B200), sm_120a (RTX 50xx) y sm_121a (Blackwell).
- Caben en GPU consumer: sí, en RTX 20xx, 30xx, 40xx y 50xx, siempre que el modelo subyacente quepa en memoria.
- Requisitos de software: PyTorch 2.16.0+cu135, CUDA 13.5 y Python 3.13 o 3.14 exclusivamente. No se soportan Python 3.12 ni versiones anteriores, ni versiones anteriores de PyTorch.
- Despliegue: instalación vía `pip install` de la rueda del repositorio; despacho en ComfyUI; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, que además no aplican a este tipo de librería.
- Latencia y throughput: no disponibles.
- Tamaño de artefacto: entre 159.812.660 B y 186.244.488 B por rueda, según plataforma y versión de Python.

## Comparativa con modelos similares

| Aspecto | Nunchaku-Unofficial v1.3.1.post1 | Nunchaku upstream (v1.2.0) |
|---|---|---|
| Tipo de artefacto | Ruedas wheel precompiladas | Código fuente y releases |
| Última versión | 1.3.1.post1 (2026-12-27) | 1.2.0 (2026-01-12) |
| PyTorch soportado | 2.16.0+cu135 | No disponible en la información |
| CUDA | 13.5 | No disponible en la información |
| Python | 3.13 y 3.14 | No disponible en la información |
| Generaciones de GPU en kernels | 8 (sm_75 a sm_121a) | No disponible en la información |
| Licencia | Apache 2.0 | No disponible en la información; «nunchaku remains licensed» |
| Estado de mantenimiento | Activo (fork) | Inactivo cerca de un año |

No se dispone de datos de un tercer proyecto equivalente en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de difusión: no contiene pesos ni parámetros entrenados, por lo que no genera texto ni imágenes por sí mismo.
- Fork no oficial y no respaldado por el equipo upstream de Nunchaku; el equipo original no participa en estas builds.
- Solo Python 3.13 o 3.14: Python 3.12 y versiones anteriores no están soportadas, lo que puede excluir entornos empresariales con versiones fijas antiguas.
- Solo la última versión de PyTorch disponible en cada momento: no hay compatibilidad con versiones anteriores, lo que impide fijar PyTorch a una versión antigua sin salir del soporte.
- La licencia Apache 2.0 se declara en el repositorio, pero la model card indica que «nunchaku remains licensed» sin concretar; conviene verificar los términos del proyecto upstream antes de uso comercial.
- Sin benchmarks publicados de latencia, throughput ni calidad numérica: el rendimiento real depende del modelo que se ejecute sobre la librería.
- Sin datos sobre sesgos, idiomas o alucinaciones: no aplica directamente al repositorio, pero sí al modelo que se ejecute con él.
- Descargas registradas: 0 en el momento de la información; el respaldo de la comunidad es limitado (4 likes).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ussoewwin/Nunchaku-Unofficial
- Código fuente del fork: https://github.com/ussoewwin/nunchaku-unofficial
- Changelog: https://github.com/ussoewwin/nunchaku-unofficial/blob/main/md/changelog.md
- Notas de la release v1.3.1.post1: https://github.com/ussoewwin/nunchaku-unofficial/releases/tag/v1.3.1.post1
- Proyecto upstream: https://github.com/nunchux-ai/nunchaku
- Documentación upstream: https://nunchaku.tech/docs/nunchaku/
- Imagen del repositorio: https://huggingface.co/ussoewwin/Nunchaku-Unofficial/resolve/main/image.png
