# qiuly/OpenWAM-private-checkpoints

## Resumen

OpenWAM-private-checkpoints es un archivo de investigación publicado por el usuario qiuly en Hugging Face, construido sobre NVIDIA Cosmos, que recopila los checkpoints finales de un proyecto de investigación sobre modelos del mundo (world models) aplicados a robótica. No se trata de un modelo entrenado único, sino de un formato de archivo incremental que contiene 47 políticas SFT finales del benchmark LIBERO, tres políticas de preentrenamiento WAM, diez artefactos S-VAE independientes y un artefacto de fine-tuning del codificador VideoRAE. Los componentes compartidos se almacenan una sola vez y las herramientas incluidas permiten reconstruir cada checkpoint original byte a byte.

El repositorio ocupa 343,5 GB y está etiquetado con los idiomas inglés y chino, aunque su naturaleza no es la de un modelo de lenguaje: el pipeline declarado es robotics y su propósito es servir como material de investigación reproducible para políticas de manipulación robótica. El proyecto fuente, `d-finite/OpenWAM-3sys`, está congelado en el commit `720453bb03a9a4706f03c0913dd178b3fa9361b6` y su código permanece privado, por lo que la inferencia requiere un checkout compatible de OpenWAM y su entorno de benchmark.

La relevancia de esta publicación es doble: por un lado, documenta de forma exhaustiva la procedencia, integridad y restauración de cada checkpoint mediante manifiestos y sumas SHA-256; por otro, al ser un archivo y no un modelo autónomo, no es cargable con `from_pretrained` de Transformers ni utilizable directamente en pipelines estándar. Su valor reside en la reproducibilidad de experimentos de robótica y en la conservación de la precisión original de los tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en NVIDIA Cosmos; sistemas WAM (world-action model) con componentes VLM, S-VAE y VideoRAE; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se preserva la precisión original de los tensores (bf16 en políticas, fp32 en S-VAE independientes) |
| Idiomas soportados | en, zh |
| Licencia | other (mixed-upstream-model-licenses); los componentes upstream conservan sus licencias respectivas |
| Formato de pesos | safetensors, con archivos `.pt` originales para S-VAE y encoder; estructura de archivo con `catalog.json` y `checkpoint.index.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente se apoya en NVIDIA Cosmos y en el sistema OpenWAM-3sys, que combina varios subsistemas: un experto VLM, un módulo S-VAE para representaciones latentes y un codificador VideoRAE. La model card describe configuraciones de dos y tres sistemas (`run23-2sys-pretrain-dinov3-patch2-pretrain`, `run39-3sys-pretrain-dinov3-patch2-pretrain`), lo que indica variantes con distinto número de expertos o flujos. También se menciona DINOv3 con patch 2 como componente de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento documentado incluye una fase de preentrenamiento WAM y una fase de SFT sobre el benchmark LIBERO, con pasos finales registrados (por ejemplo, step 10690 para las ejecuciones Run41–Run47 y step 20953 para el preentrenamiento de Run42). Las ejecuciones se organizan en dependencias explícitas: Run41 y Run44 se inicializan desde `pretrain/run23`; Run42 y Run43 desde `pretrain/run42`; las cuatro usan `svae/run23`. Run45, Run46 y Run47 no tienen dependencia de S-VAE ni de preentrenamiento en el catálogo. La innovación técnica destacable no es algorítmica sino de ingeniería de artefactos: el archivo permite reconstruir checkpoints completos byte a byte mediante índices de tensores y hashes de contenido, separando pesos únicos de componentes compartidos.

## Capacidades

- Políticas de manipulación robótica: las 47 políticas SFT están entrenadas para tareas del benchmark LIBERO, orientadas a control y acción en entornos simulados.
- Modelos del mundo: las políticas WAM de preentrenamiento están diseñadas para aprender representaciones predictivas del entorno, no para generación de texto.
- Representaciones latentes: los artefactos S-VAE permiten codificar y decodificar observaciones en un espacio latente, con precisión fp32 en los artefactos independientes y bf16 en los integrados en políticas.
- Codificación visual: el fine-tuning de VideoRAE y el uso de DINOv3 patch 2 aportan extracción de características visuales para las políticas.
- Reproducibilidad: herramientas de listado, verificación con hashes SHA-256 y restauración de checkpoints para evaluación.
- Evaluación en LIBERO: el comando `eval` restaura un checkpoint completo y llama al punto de entrada de evaluación de OpenWAM.
- No se documentan capacidades de generación de texto, tool calling, agentes multi-paso, matemáticas ni audio.

## Casos de uso

- Reproducción de experimentos de robótica: un investigador descarga el archivo, ejecuta `checkpoint_archive.py verify` para comprobar la integridad de los 343,5 GB y restaura una política concreta para replicar los resultados de LIBERO publicados en el proyecto original.
- Comparación de políticas SFT: las 47 ejecuciones permiten analizar el efecto de distintas inicializaciones (desde `pretrain/run23`, `pretrain/run42` o sin preentrenamiento) sobre el rendimiento final en tareas de manipulación.
- Estudio de modelos del mundo: las tres políticas de preentrenamiento WAM sirven para investigar cómo las representaciones predictivas del entorno afectan al aprendizaje posterior de políticas, usando las dependencias documentadas entre runs.
- Investigación sobre representaciones latentes: los diez artefactos S-VAE independientes y el fine-tuning de VideoRAE permiten experimentar con codificadores visuales y espacios latentes sin reentrenar desde cero.
- Auditoría de procedencia en publicaciones: el manifiesto `publication-manifest.json` y los registros de migración permiten verificar el origen exacto de cada tensor y archivo, útil para revisiones de reproducibilidad en artículos científicos.
- Desarrollo de infraestructura de archivos ML: el formato de archivo incremental con componentes compartidos y reconstrucción byte a byte sirve como referencia para diseñar sistemas de almacenamiento de checkpoints a gran escala.
- Evaluación controlada en simulación: el comando `eval run47` restaura el checkpoint fuera del archivo y ejecuta la evaluación LIBERO, adecuado para validar políticas antes de integrarlas en entornos de simulación más complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comprobaciones de carga en CPU y simulaciones de evaluación (`dry-run`), pero indica explícitamente que no constituyen nuevos resultados de benchmark en bucle cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de cada política y de los componentes que se carguen (VLM, S-VAE, VideoRAE).
- GPU recomendadas: no disponible; el proyecto original no detalla requisitos. Por el uso de NVIDIA Cosmos y DINOv3, se presume compatibilidad con GPUs de centro de datos, pero no se confirma en la información.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se soporta `from_pretrained` de Transformers; se requiere un checkout compatible de OpenWAM-3sys y su entorno de benchmark. Las herramientas del archivo (`checkpoint_archive.py`) gestionan listado, verificación y restauración.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 343,5 GB, lo que exige espacio en disco considerable además de la VRAM.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (políticas robóticas basadas en modelos del mundo) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo autónomo: es un archivo de checkpoints; no puede cargarse con `from_pretrained` ni usarse en pipelines estándar de Transformers.
- Requiere código privado: la inferencia y evaluación necesitan acceso al repositorio `d-finite/OpenWAM-3sys`, que permanece privado, y la instalación de su runtime.
- Licencia mixta: los componentes upstream conservan sus licencias; es obligatorio revisar `LICENSE`, `NOTICE` y `THIRD_PARTY_LICENSES.md` antes de cualquier uso comercial.
- Carpetas `private/`: contienen parámetros por ejecución, pero el repositorio es público en su totalidad; el nombre no implica acceso restringido.
- Cobertura limitada: los checkpoints RoboTwin fueron excluidos y eliminados a petición del propietario; no se incluyen estados de optimizador ni checkpoints intermedios.
- Verificación incompleta: la publicación solo se considera completa cuando aparece `PUBLICATION_COMPLETE.json`; las comprobaciones de carga en CPU no equivalen a una evaluación en GPU ni a un benchmark en bucle cerrado.
- Idiomas: solo se declaran inglés y chino; no hay soporte multilingüe documentado.
- Sesgos y alucinación: no aplica en el sentido de modelos generativos de texto, pero las políticas pueden fallar en tareas fuera de la distribución de LIBERO.
- Rutas históricas: las rutas de origen en configuraciones y registros de procedencia son históricas y deben restaurarse mediante las herramientas del archivo antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qiuly/OpenWAM-private-checkpoints
- Repositorio OpenWAM-3sys (fuente, privado): https://github.com/d-finite/OpenWAM-3sys
- Commit congelado del proyecto: https://github.com/d-finite/OpenWAM-3sys/commit/720453bb03a9a4706f03c0913dd178b3fa9361b6
- Repositorio de archivo citado en la model card: https://huggingface.co/qiuly/OpenWAM-3sys
- NVIDIA Cosmos (componente upstream mencionado): no se proporciona enlace en la información disponible.
