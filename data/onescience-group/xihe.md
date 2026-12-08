# OneScience-Group/XiHe

## Resumen

XiHe es un modelo Transformer disenado para la prediccion oceanica global con resolucion de remolinos (eddy-resolving), desarrollado por el College of Meteorology and Oceanography de la National University of Defense Technology (China) junto con varias universidades e instituciones de investigacion. Se presenta como el primer modelo de prediccion oceanica global puramente basado en datos capaz de operar a resolucion de remolinos, un regimen de alta resolucion espacial que hasta ahora requeria modelos numericos de circulacion oceanica con un coste computacional muy elevado.

El modelo resuelve el problema de la prediccion de variables subsuperficiales del oceano (temperatura y salinidad del mar) a partir de datos de reanalisis CMEMS/GLORYS12, sustituyendo el nucleo dinamico de los modelos fisicos por un Transformer entrenado sobre series temporales de campos oceanicos. Es relevante porque demuestra que un enfoque data-driven puede aproximar la dinamica de mesoescala del oceano, tradicionalmente dominio de los modelos numericos.

La ficha se basa en el repositorio de Hugging Face `OneScience-Group/XiHe`, que es una reproduccion del paper original (arXiv:2402.02995) empaquetada como paquete de codigo reproducible con scripts de entrenamiento, inferencia y evaluacion sobre el framework OneScience. No se dispone de detalles publicos sobre el numero de parametros, la longitud de contexto en tokens ni los resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (prediccion espacio-temporal de campos oceanicos globales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (opera sobre ventanas temporales de campos oceanicos, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); pesos entrenados sobre GLORYS12 pendientes de publicacion en `weights/` |

## Arquitectura y entrenamiento

XiHe es un modelo Transformer orientado a la prediccion de campos oceanicos globales a resolucion de remolinos. A diferencia de los LLM, la entrada y salida son tensores espacio-temporales de variables oceanicas (temperatura y salinidad subsuperficial, entre otras), no secuencias de texto. El modelo aprende la evolucion temporal de estos campos a partir de datos de reanalisis, aproximando la dinamica de mesoescala que en modelos numericos se resuelve mediante ecuaciones primitivas.

El entrenamiento se realiza sobre datos CMEMS en formato HDF5 (repositorio `OneScience/CMEMS`, que contiene un slice del dataset completo por limites de tamano). El repositorio proporciona pesos entrenados sobre el reanalisis global GLORYS12, aunque en el momento de la informacion disponible estos pesos aun no estaban subidos y se anunciaban como proximos. El flujo de entrenamiento admite ejecucion en una GPU o en multiples GPUs mediante `torchrun`, y el framework OneScience ofrece entornos especificos para GPU y para aceleradores DCU (DTK 25.04.2 o superior). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo por otra parte no habitual en modelos de prediccion fisica.

## Capacidades

- Prediccion global de la temperatura del mar a resolucion de remolinos.
- Prediccion global de la salinidad subsuperficial.
- Prediccion de campos oceanicos subsuperficiales (subsurface forecast).
- Modelado de la evolucion temporal de campos espacio-temporales de alta resolucion.
- Entrenamiento e inferencia reproducibles sobre datos CMEMS/GLORYS12.
- Soporte de entrenamiento multi-GPU mediante `torchrun`.
- Evaluacion integrada con calculo de RMSE y ACC y generacion de graficas comparativas.
- Soporte de aceleradores DCU ademas de GPU convencionales.
- No dispone de tool calling, function calling, agentes ni capacidades de vision o audio; no es un modelo de lenguaje generativo.

## Casos de uso

- Investigacion en prediccion oceanica global: entrenar un modelo estilo XiHe con datos anuales CMEMS en HDF5 para estudiar la predictibilidad de la mesoescala oceanica y comparar con modelos numericos de circulacion.
- Prediccion operativa de temperatura y salinidad subsuperficial: generar campos pronosticados a partir de estados iniciales de reanalisis y evaluar el error mediante RMSE y ACC sobre periodos de validacion.
- Validacion rapida local: usar datos sinteticos para verificar el pipeline completo (carga de datos, entrenamiento, inferencia y scripts de resultado) antes de lanzar entrenamientos costosos.
- Reproduccion cientifica del paper: el repositorio es una reproduccion del trabajo original, util para replicar experimentos y comparar resultados con los publicados en arXiv:2402.02995.
- Despliegue en entornos OneCode/ModelScope: descargar el paquete como modelo autonomo, instalar dependencias y ejecutar los scripts directamente en el entorno online de AI4S.
- Entrenamiento distribuido en clusters: lanzar entrenamientos multi-nodo/multi-GPU con `torchrun` para escalar a datasets completos de varios anos de reanalisis.
- Evaluacion y visualizacion de pronosticos: generar mapas comparativos de fechas y variables concretas junto con las metricas de error para informes cientificos.
- Experimentacion en hardware nacional chino: ejecutar sobre aceleradores DCU con DTK, lo que permite validar el modelo en infraestructuras alternativas a NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper arXiv:2402.02995 para los resultados originales, pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- Se recomienda GPU o acelerador DCU; la CPU solo es apta para verificacion de importacion y conectividad a pequena escala.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior (o la version recomendada por OneScience para su cluster).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12`, `gxx_linux-64=12` y el extra `onescience[earth-gpu]`.
- Entorno DCU: Python 3.11 con el extra `onescience[earth-dcu]`.
- Entrenamiento multi-GPU soportado via `torchrun --nproc_per_node=8` (ejemplo de 8 procesos en un nodo).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (la model card no especifica modelos concretos como A100, H100 o RTX 4090).
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre el framework OneScience; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Contexto / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XiHe | Transformer data-driven | Eddy-resolving global | Campos oceanicos subsuperficiales | apache-2.0 | Pesos pendientes de publicacion; codigo en HF |
| Modelos numericos CMEMS/GLORYS | Modelo fisico de circulacion | Eddy-resolving global | Reanalisis y pronostico operativo | Servicio publico CMEMS | Datos y productos disponibles |
| Otros modelos AI4S de prediccion oceanica | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparaciones cuantitativas con alternativas concretas; la comparativa anterior es de caracter cualitativo.

## Limitaciones y advertencias

- Los pesos entrenados sobre GLORYS12 aun no estaban publicados en el momento de la informacion disponible; el repositorio indica que se subiran proximamente.
- El repositorio es una reproduccion del paper original, no la implementacion oficial de los autores del paper; pueden existir diferencias respecto a los resultados publicados.
- El dataset CMEMS incluido es solo un slice del dataset completo por limites de tamano; el entrenamiento a escala real requiere descargar datos adicionales.
- Modelo de prediccion fisica, no de lenguaje: no soporta generacion de texto, razonamiento simbolico, tool calling ni agentes.
- Requiere infraestructura GPU o DCU; el uso en CPU es solo para verificacion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni robustez fuera de las condiciones del reanalisis de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datos CMEMS/GLORYS12 subyacentes, que pueden tener sus propias restricciones.
- La documentacion esta disponible en ingles y chino; no hay version en castellano.
- No se publican metricas de rendimiento en el repositorio, lo que dificulta evaluar su calidad frente a alternativas sin consultar el paper.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/XiHe
- Paper: https://arxiv.org/abs/2402.02995
- Dataset CMEMS: https://huggingface.co/datasets/OneScience-Group/CMEMS
- OneScience GitHub: https://github.com/onescience-ai/OneScience
- OneScience Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills GitHub: https://github.com/onescience-ai/oneskills
- OneSkills Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
