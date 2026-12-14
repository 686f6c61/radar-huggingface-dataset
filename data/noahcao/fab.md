# noahcao/FAB

## Resumen

FAB (Fast and Accurate Body Estimation in Pixels, World Space and Scenes) es un conjunto de pesos para la estimacion de pose humana y reconstruccion 3D del cuerpo a partir de imagenes. Lo desarrolla Jinkun Cao (usuario noahcao) y se publica como pesos dentro de un repositorio de Hugging Face de 6,5 GB, acompanado de un repositorio de codigo en GitHub y un articulo en arXiv. No es un modelo de lenguaje: es un sistema de vision por computador especializado en cuerpo humano.

El modelo resuelve la estimacion de keypoints, la reconstruccion de malla densa de superficie, la deteccion de contactos persona-entorno y la retargetizacion a humanoides, trabajando en tres marcos de referencia: pixeles, espacio mundo y escenas. Incluye variantes FAB-L (por defecto), FAB-S (mas pequena) y FAB-H (orientada a malla MHR), ademas de componentes auxiliares como un detector de personas, ajustadores SMPL y un modelo causal de contacto en video.

Es relevante para investigacion en reconstruccion 3D humana, animacion, robotica humanoide y analisis de escenas, aunque su licencia restringe el uso a investigacion y fines no comerciales, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision (basada en DINOv3 y SAM 3D Body) para estimacion de pose y reconstruccion 3D; no disponible el detalle exacto de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | fab-weights-license (solo investigacion y uso no comercial) |
| Formato de pesos | PyTorch (`model.pt`) y `config.json` |
| Tamano del repositorio | 6,5 GB |
| Variantes | FAB-L (por defecto), FAB-S, FAB-H |

## Arquitectura y entrenamiento

FAB es un sistema de vision compuesto por varios modulos. Las variantes FAB-L y FAB-S producen keypoints, puntos densos de superficie, contactos, partes del cuerpo y una cabeza G1 (orientada a retargetizacion humanoide). FAB-H genera malla MHR, keypoints y puntos densos. El sistema se completa con un detector de personas, ajustadores SMPL (desde puntos densos y desde la malla MHR de FAB-H) y un modelo causal de contacto en video para el modo mundo.

La model card indica que los modelos de pose, los ajustadores SMPL y el modelo de contacto en video derivan de SAM 3D Body y DINOv3, y que FAB-L, FAB-S y FAB-H se entrenaron con Embody 3D. El modelo de movimiento en mundo (`shared/world_motion.pt`) se entreno con los conjuntos BEDLAM y MOYO. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Estimacion de pose humana 2D y 3D a partir de imagenes.
- Reconstruccion de malla densa de superficie del cuerpo (SMPL y MHR).
- Deteccion de contactos persona-entorno (human contact).
- Retargetizacion a humanoides (cabeza G1 en FAB-L/FAB-S).
- Estimacion en espacio mundo y en escenas, con modelo de movimiento aprendido (`--motion learned`).
- Modelo causal de contacto en video para secuencias.
- Deteccion de personas integrada.
- Verificacion de integridad de pesos mediante checksums SHA256.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Captura de movimiento sin marcadores: FAB reconstruye keypoints y malla densa desde video, util para animacion y produccion audiovisual.
- Retargetizacion a robots humanoides: la cabeza G1 de FAB-L/FAB-S permite trasladar poses humanas a un humanoide para aprendizaje por imitacion.
- Analisis ergonomico y biomecanico: la malla SMPL y los contactos permiten evaluar posturas y apoyos en entornos industriales o clinicos.
- Realidad aumentada y virtual: la estimacion en espacio mundo y escenas facilita insertar avatares coherentes con el entorno.
- Analisis deportivo: el modelo de contacto en video ayuda a estudiar apoyos y fases de movimiento en secuencias.
- Investigacion en vision 3D: base reproducible (pesos con checksums) para comparar metodos de reconstruccion cuerpo-escena.
- Supervision de espacios: deteccion de personas y poses en escenas para estudios de ocupacion (solo uso no comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 6,5 GB, por lo que se requiere al menos esa cantidad de memoria para cargar todos los pesos, y mas para inferencia con lotes.
- GPU recomendadas: no disponible en la informacion; por el uso de DINOv3 y SAM 3D Body se espera que se beneficie de GPU con memoria amplia (gama A100/H100 o RTX de gama alta), aunque no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; depende de la variante (FAB-S probablemente mas ligera que FAB-L/FAB-H).
- Opciones de despliegue: el repositorio de GitHub (github.com/noahcao/FAB) con descarga via `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAB (noahcao) | Pose 3D y reconstruccion cuerpo-escena | no disponible | no aplica | Solo investigacion/no comercial | Pesos en HF + codigo en GitHub |
| SAM 3D Body | Reconstruccion 3D del cuerpo | no disponible | no aplica | SAM License | Pesos publicos (fuente de FAB) |
| DINOv3 | Backbone de vision | no disponible | no aplica | DINOv3 License | Pesos publicos (fuente de FAB) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: solo investigacion y uso no comercial; el uso comercial esta prohibido.
- Terminos heredados: los modelos de pose, ajustadores SMPL y modelo de contacto derivan de SAM 3D Body y DINOv3 y arrastran sus licencias (SAM License, DINOv3 License).
- El modelo de movimiento en mundo se entreno con BEDLAM y MOYO y tiene usos prohibidos especificos recogidos en la Parte 3 de la licencia.
- FAB-L, FAB-S y FAB-H se entrenaron con Embody 3D, cuyos terminos XRCIA se aplican (Parte 5 de la licencia).
- No se incluyen el modelo SMPL, la configuracion de SAM 3D Body ni el modelo MHR; hay que obtenerlos por separado.
- No se incluyen imagenes de datasets.
- Riesgo de sesgos y errores propios de la estimacion de pose (oclusiones, poses extremas, diversidad corporal), aunque no se detallan en la informacion disponible.
- Sin datos publicados de benchmarks ni de latencia, lo que dificulta evaluar su idoneidad en produccion.
- No es un modelo de lenguaje: no ofrece generacion de texto, agentes ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/noahcao/FAB
- Codigo e instalacion: https://github.com/noahcao/FAB
- Pagina del proyecto: https://www.jinkuncao.com/FAB/
- Articulo (arXiv): https://arxiv.org/abs/2611.25801
- Licencia: LICENSE (dentro del repositorio de Hugging Face)
