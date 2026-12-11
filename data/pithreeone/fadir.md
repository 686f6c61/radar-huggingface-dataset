# pithreeone/FADIR

## Resumen

FADIR (Fidelity-Aware Diffusion for All-in-One Image Restoration) es un sistema de restauracion de imagenes todo-en-uno presentado en AAAI 2027 por Yan-Ting Chen, Yu-Syuan Xu, Hao-Wei Chen, Hsien-Kai Kuo y Chun-Yi Lee. A diferencia de los modelos de lenguaje, FADIR es un modelo de vision puro que combina una etapa de regresion determinista con una etapa de difusion, de modo que resuelve cinco degradaciones distintas (deshazing, deraining, denoising, deblurring y mejora de baja luminosidad) con un unico par de pesos en lugar de un modelo especializado por tarea.

El modelo se distribuye en dos ficheros de pesos: `fadir_restorer.pth` (84 MB), una U-Net de regresion con modulacion DA-FiLM, y `fadir_diffusion.pth` (226 MB), la etapa de difusion con contexto CA-TB. Ambos se entrenan conjuntamente sobre RESIDE, Rain100L, CBSD68 con sigma=25, GoPro y LOL-v1, y el tipo de degradacion de cada entrada se proporciona en inferencia.

Es relevante porque demuestra que un enfoque hibrido regresion + difusion puede igualar o superar a restauradores especializados manteniendo un solo checkpoint, y porque publica pesos y codigo con licencia MIT, algo poco habitual en restauracion de imagenes con difusion. El repositorio ocupa 0,3 GB y esta pensado para ejecutarse con PyTorch sobre GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: U-Net de regresion con DA-FiLM (etapa 1) + difusion con contexto CA-TB (etapa 2) |
| Parametros totales | no disponible (pesos de 84 MB + 226 MB, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada segun configuracion de test) |
| Tipos de cuantizacion | no disponible (pesos en precision completa `.pth`) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`fadir_restorer.pth`, `fadir_diffusion.pth`) |

## Arquitectura y entrenamiento

FADIR es un pipeline de dos etapas. La primera, el "regression restorer", es una U-Net con modulacion DA-FiLM que produce una estimacion determinista de la imagen limpia. La segunda es un proceso de difusion "fidelity-aware" que parte de esa estimacion y refina el resultado usando un mecanismo de contexto CA-TB (context-aware, probablemente basado en bloques transformer). Esta separacion permite que la difusion no tenga que modelar la degradacion desde cero, lo que reduce el coste de muestreo y mejora la fidelidad estructural.

El entrenamiento es conjunto sobre cinco tareas y cinco datasets: deshazing (RESIDE), deraining (Rain100L), denoising gaussiano con sigma=25 (CBSD68), deblurring (GoPro) y mejora de baja luminosidad (LOL-v1). El tipo de degradacion se pasa explicitamente en inferencia, por lo que no hay un clasificador de degradacion implicito. El muestreo puede ser determinista (D.S.) o estocastico (S.S.), y la model card reporta metricas para ambos modos, lo que sugiere que la etapa de difusion permite controlar el compromiso entre fidelidad y diversidad.

## Capacidades

- Restauracion de imagenes con niebla (dehazing) sobre imagenes tipo RESIDE.
- Eliminacion de lluvia (deraining) sobre imagenes tipo Rain100L.
- Eliminacion de ruido gaussiano con sigma=25.
- Deblurring de movimiento sobre imagenes tipo GoPro.
- Mejora de baja luminosidad sobre imagenes tipo LOL-v1.
- Restauracion todo-en-uno: un unico par de pesos cubre las cinco tareas, con el tipo de degradacion indicado en inferencia.
- Muestreo determinista y estocastico, seleccionable por configuracion (`test_ds.yml` / `test_ss.yml`).
- No soporta tool calling, agentes, texto ni audio: es exclusivamente un modelo de vision para restauracion.

## Casos de uso

- Restauracion de fotografia de vigilancia: aplicar el modo de denoising y deblurring a fotogramas de camaras con poca luz y movimiento, usando el muestreo determinista para obtener resultados reproducibles en un pipeline por lotes.
- Preprocesado para pipelines de vision por computador: limpiar imagenes con niebla o lluvia antes de pasarlas a un detector o segmentador, aprovechando que un solo checkpoint cubre varias degradaciones y simplifica el mantenimiento.
- Mejora de imagenes medicas o de inspeccion industrial capturadas con poca luz: usar la tarea de low-light enhancement (LOL-v1) como etapa previa a la revision manual.
- Restauracion de archivos fotograficos: corregir ruido y desenfoque en escaneos o fotos antiguas, eligiendo el modo de degradacion correspondiente por imagen.
- Generacion de datasets sinteticos limpios: usar la salida determinista como referencia de alta fidelidad para entrenar modelos downstream de denoising o deblurring.
- Despliegue en estaciones de trabajo con GPU consumer: los pesos suman unos 310 MB, por lo que caben en cualquier GPU moderna y permiten procesar lotes pequenos en local sin infraestructura dedicada.
- Investigacion en restauracion todo-en-uno: servir de baseline reproducible (codigo y pesos MIT) para comparar estrategias de difusion condicionada por fidelidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (PSNR / SSIM / LPIPS) para los dos modos de muestreo:

| Modo | SOTS | Rain100L | CBSD68 (sigma=25) | GoPro | LOL-v1 | Media |
|---|---|---|---|---|---|---|
| D.S. | 32,35 / 0,981 / 0,011 | 37,44 / 0,980 / 0,014 | 31,44 / 0,884 / 0,133 | 30,82 / 0,911 / 0,131 | 23,54 / 0,866 / 0,113 | 31,12 / 0,924 / 0,080 |
| S.S. | 32,09 / 0,978 / 0,011 | 36,74 / 0,976 / 0,015 | 29,85 / 0,852 / 0,084 | 29,85 / 0,891 / 0,095 | 23,59 / 0,855 / 0,091 | 30,42 / 0,910 / 0,059 |

Nota de la model card: la columna CBSD68 usa las imagenes ruidosas del paper; con el `CBSD68_25` con semilla 0 que genera `prepare_datasets.py`, los resultados son 31,37 / 0,884 / 0,135 (D.S.) y 29,81 / 0,852 / 0,086 (S.S.). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 84 MB y 226 MB en precision completa, el modelo cabe holgadamente en GPUs con 8 GB o mas, aunque el pico depende de la resolucion de entrada y del numero de pasos de difusion.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con 8-24 GB (RTX 3060/4070/4090, A100, H100) es suficiente. Para lotes grandes o resoluciones altas conviene A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB en adelante; no confirmado por el autor.
- Opciones de despliegue: el repositorio oficial usa PyTorch y scripts `test.py` con ficheros de opciones (`test_ds.yml`, `test_ss.yml`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros restauradores todo-en-uno (por ejemplo, AirNet, PromptIR o Restormer) ni datos de parametros o contexto de alternativas, por lo que no es posible construir una tabla comparativa fiable sin inventar cifras.

## Limitaciones y advertencias

- El tipo de degradacion debe indicarse en inferencia; no hay clasificador automatico de degradacion, lo que limita el uso en escenarios donde la degradacion es desconocida o mixta.
- Entrenado sobre cinco datasets concretos (RESIDE, Rain100L, CBSD68, GoPro, LOL-v1); el rendimiento fuera de esa distribucion (otro tipo de ruido, otra camara, otra iluminacion) no esta garantizado.
- El modo estocastico (S.S.) produce peores metricas de fidelidad que el determinista (D.S.) en todas las tareas reportadas, con una caida media de PSNR de unos 0,7 dB.
- Existe una discrepancia documentada entre las imagenes ruidosas del paper y las generadas por `prepare_datasets.py` para CBSD68, con diferencias de hasta 1,6 dB en PSNR; hay que fijar la version del dataset al comparar resultados.
- No hay informacion sobre sesgos, alucinacion (no aplica en el sentido de texto, pero si posible generacion de texturas inexistentes por la difusion) ni comportamiento multilingue.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las licencias de los datasets de entrenamiento (RESIDE, GoPro, LOL, etc.) si se redistribuyen derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/pithreeone/FADIR
- Codigo: https://github.com/pithreeone/FADIR
- Pagina del proyecto: https://pithreeone.github.io/FADIR/
- Paper: no disponible como enlace directo; cita en la model card como proceedings de AAAI 2027.
