# zjh3417/aivc-eval-novae-archive-weights-r2

## Resumen

AIVC-Eval: novae-archive-weights-r2 es un repositorio de pesos y configuraciones publicado por el usuario zjh3417 bajo el paraguas del proyecto AIVC-Eval, orientado a la reproducibilidad academica de experimentos con el modelo Novae. No se trata de un modelo de lenguaje generativo, sino de un archivo de checkpoints derivados de Novae, una herramienta de analisis espacial de datos de expresion genica desarrollada por el laboratorio MICS-Lab y atribuida a Quentin Blampey y colaboradores. El repositorio contiene tres ajustes seleccionados (SCA-R2484, SCA-R2498 y SCA-R2505), cada uno con su config.json y su fichero model.safetensors de aproximadamente 128 MB.

El contenido declarado en la model card es deliberadamente limitado: hiperparametros y nombres de ejes geneticos, sin coordenadas de seccion ni tensores ajustados completos. Esto sugiere que el artefacto esta pensado como material de archivo y auditoria de configuraciones, mas que como un modelo listo para inferencia directa. El tamano total del repositorio (0,4 GB) es coherente con tres checkpoints de ~128 MB mas los ficheros de configuracion de ~1 MB cada uno.

Por su naturaleza, este repositorio no compite en la categoria de modelos de lenguaje ni de vision general; su relevancia es para investigadores que necesitan reproducir o auditar resultados del pipeline AIVC-Eval sobre Novae. La licencia es "other", con terminos upstream BSD para el modelo original y CC-BY-NC-4.0 aplicable solo a la contribucion del proyecto, lo que restringe el uso comercial de esa parte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Novae, herramienta de analisis espacial de expresion genica; no es un transformer de lenguaje) |
| Parametros totales | no disponible (tres checkpoints de ~128 MB cada uno en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a este tipo de artefacto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (upstream BSD para Novae; CC-BY-NC-4.0 solo para la contribucion del proyecto) |
| Formato de pesos | safetensors + config.json |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los checkpoints. La model card indica que el artefacto deriva de Novae (MICS-Lab), una herramienta de analisis espacial de transcriptomica, y que AIVC-Eval guardo "la configuracion compartida del modelo para tres ajustes seleccionados", conservando unicamente hiperparametros y nombres de ejes geneticos, sin coordenadas de seccion ni tensores ajustados. Por tanto, no se puede confirmar si los ficheros model.safetensors contienen pesos completos, parciales o representaciones auxiliares.

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, ni sobre tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Cualquier afirmacion adicional sobre arquitectura o entrenamiento seria especulativa y no se incluye.

## Capacidades

- Almacenamiento y distribucion de checkpoints de Novae para reproducibilidad academica.
- Preservacion de hiperparametros y nombres de ejes geneticos de tres ajustes (SCA-R2484, SCA-R2498, SCA-R2505).
- Verificacion de integridad mediante hashes SHA-256 documentados por fichero.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Reproduccion de experimentos academicos: el repositorio permite a investigadores recuperar las configuraciones exactas de tres ajustes de Novae y verificar que sus resultados coinciden con los publicados, gracias a los hashes SHA-256 incluidos.
- Auditoria de pipelines AIVC-Eval: los ficheros config.json y model.safetensors permiten comprobar que hiperparametros y ejes geneticos se usaron en cada ajuste, facilitando revisiones por pares.
- Archivado a largo plazo de artefactos cientificos: el repositorio actua como copia de preservacion de configuraciones que de otro modo se perderian al no versionarse en el codigo fuente.
- Docencia y formacion: sirve como ejemplo practico de como estructurar checkpoints y metadatos de procedencia en proyectos de bioinformatica computacional.
- Integracion en pipelines de analisis espacial de transcriptomica: los ajustes pueden cargarse en flujos de trabajo basados en Novae para tareas de analisis de seccion, siempre que se respeten los terminos upstream.
- Verificacion de licencias y procedencia: util para equipos juridicos o de compliance que necesiten rastrear la cadena de atribucion (BSD de Novae, CC-BY-NC-4.0 de la contribucion del proyecto) antes de reutilizar los artefactos.
- Comparacion de configuraciones entre ajustes: al compartir el mismo config.json (mismo SHA-256 en los tres), permite aislar el efecto de los pesos frente a los hiperparametros en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de cada checkpoint (~128 MB) sugiere que cabria en GPUs de gama baja, pero no se documenta el proceso de carga ni el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de fichero seria plausible en RTX 3060 o superiores, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors es compatible con la libreria safetensors y con frameworks de PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (archivos de checkpoints de herramientas de analisis espacial de transcriptomica con fines de reproducibilidad).

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje ni de vision general; no debe evaluarse con benchmarks como MMLU, HumanEval o GSM8K.
- La model card indica explicitamente que se guardaron solo hiperparametros y nombres de ejes geneticos, sin coordenadas de seccion ni tensores ajustados; el contenido real de los model.safetensors puede no ser suficiente para inferencia completa.
- Licencia "other" con doble regimen: BSD upstream para Novae y CC-BY-NC-4.0 para la contribucion del proyecto, lo que prohibe el uso comercial de esta ultima.
- Riesgo de atribucion incorrecta si se reutilizan los artefactos sin citar los estudios y el software originales, tal como exige la model card.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque el artefacto no es un modelo generativo.
- Fecha de creacion registrada como 2026-12-01, posterior a la fecha habitual de consulta; conviene verificar la integridad temporal del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-novae-archive-weights-r2
- Dataset de fuentes y atribuciones AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Repositorio upstream de Novae (MICS-Lab): https://github.com/MICS-Lab/novae
