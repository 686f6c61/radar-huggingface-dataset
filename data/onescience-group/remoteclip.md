# OneScience-Group/RemoteCLIP

## Resumen

RemoteCLIP es un modelo fundacional visión-lenguaje especializado en imágenes de teledetección (remote sensing). Desarrollado por un equipo de investigación de la Universidad Nacional de Defensa de China (NUDT) y otras instituciones, alinea la semántica visual de imágenes satelitales y aéreas con descripciones en lenguaje natural mediante una arquitectura CLIP de doble codificador y aprendizaje contrastivo bidireccional. Resuelve el problema de la brecha de dominio entre los modelos CLIP genéricos, entrenados sobre imágenes naturales, y las particularidades visuales de la observación de la Tierra.

El modelo se somete a preentrenamiento continuo sobre RSITMD, RSICD, UCM-Captions y datos imagen-texto construidos mediante la conversión de datasets de tareas de teledetección. Es relevante porque permite recuperación multimodal imagen-texto, clasificación zero-shot y aprendizaje de representaciones en un dominio donde los CLIP convencionales rinden de forma deficiente. La ficha pública corresponde a un repositorio de la organización OneScience orientado a la validación del flujo de ingeniería (entrenamiento, inferencia y evaluación) con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de doble codificador (vision transformer + text transformer) con aprendizaje contrastivo bidireccional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (secuencia CLIP estandar); imagen de entrada 224x224x3 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio indica que los pesos se subiran proximamente; checkpoints en `.pt`) |

## Arquitectura y entrenamiento

RemoteCLIP sigue el paradigma CLIP: dos codificadores independientes, uno visual y otro textual, que proyectan imágenes y textos a un espacio latente compartido donde se calcula la similitud coseno. El entrenamiento optimiza un objetivo contrastivo bidireccional multi-positivo, de modo que una misma imagen puede asociarse con varias descripciones positivas mediante el campo `pair_ids`. La entrada visual se estandariza a 3 canales y 224x224 píxeles, y la textual sigue la tokenizacion BPE de OpenAI CLIP con un vocabulario de 49.408 entradas, incluyendo los tokens SOT, EOT y de padding, con secuencias de longitud fija de 77.

El preentrenamiento continuo parte de pesos CLIP y se realiza sobre RSITMD, RSICD, UCM-Captions y datos imagen-texto derivados de la conversion de datasets de tareas de teledeteccion. El repositorio de OneScience incluye scripts de entrenamiento (`scripts/train.py`), inferencia (`scripts/inference.py`) y evaluacion (`scripts/result.py`), con soporte para entrenamiento distribuido mediante `torchrun --nproc_per_node=8`. La configuracion por defecto usa 8 muestras sinteticas de entrenamiento y 4 de test unicamente para validar el flujo de ingenieria, no para reproducir los resultados del paper.

## Capacidades

- Recuperacion cross-modal imagen-texto en ambos sentidos (imagen a texto y texto a imagen) mediante similitud de caracteristicas.
- Aprendizaje contrastivo multi-positivo: asociacion de una imagen con multiples textos positivos a traves de `pair_ids`.
- Clasificacion zero-shot de escenas de teledeteccion emparejando prompts de clase en lenguaje natural con caracteristicas de imagen, sin cabeza de clasificacion adicional.
- Reconocimiento visual few-shot mediante fine-tuning o linear probing sobre las representaciones vision-lenguaje.
- Aprendizaje de representaciones vision-lenguaje transferibles a tareas downstream de observacion de la Tierra.
- Soporte de entrenamiento distribuido multi-GPU con `torchrun`.
- Evaluacion integrada de recuperacion bidireccional con metricas R@1, R@5, R@10 y recall medio, ademas de generacion de mapas de calor de similitud.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo de representacion y recuperacion, no un modelo generativo conversacional.

## Casos de uso

- Recuperacion de imagenes satelitales por descripcion textual: un analista escribe "zona industrial con almacenes y vias de tren" y el modelo devuelve las imagenes del archivo con mayor similitud coseno en el espacio latente compartido.
- Etiquetado automatico de archivos de imagenes aereas: generacion de descripciones y asignacion de categorias a grandes volumenes de imagenes sin anotacion manual, usando la recuperacion texto-imagen para filtrar candidatas.
- Clasificacion zero-shot de escenas: definicion de prompts de clase en lenguaje natural (por ejemplo, "campo de cultivo", "zona residencial densa", "puerto") y clasificacion directa sin entrenar una cabeza supervisada.
- Busqueda semantica en catalogos de observacion de la Tierra: indexacion de embeddings de imagen para un motor de busqueda interno que permita consultas en lenguaje natural sobre repositorios de imagenes.
- Few-shot fine-tuning para tareas especificas: con pocas etiquetas de un dominio concreto (por ejemplo, deteccion de deforestacion o cultivos), ajuste fino o linear probing sobre las representaciones preentrenadas.
- Validacion de pipelines MLOps en teledeteccion: uso de los datos sinteticos incluidos para verificar el flujo completo de entrenamiento, inferencia y evaluacion antes de escalar a datos reales.
- Filtrado y deduplicacion de datasets multimodal: calculo de similitudes imagen-texto para detectar pares mal alineados o descripciones inconsistentes en corpus de teledeteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que los resultados sobre datos sinteticos solo sirven para validacion del flujo de ingenieria y no representan el rendimiento del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del modelo no se especifica en la informacion proporcionada. Al ser un CLIP, la inferencia de embeddings es ligera en comparacion con LLM generativos.
- GPU recomendadas: se recomienda GPU o DCU; para entrenamiento multi-GPU se documenta `torchrun --nproc_per_node=8`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por la naturaleza de la arquitectura CLIP es plausible en GPUs de consumo, pero no se aporta dato oficial.
- Entorno DCU: requiere DTK 25.04.2 o superior, con el paquete `onescience[earth-dcu]`.
- Entorno GPU: paquete `onescience[earth-gpu]` sobre Python 3.11 con gcc/gxx 12.
- CPU: valida solo para comprobacion de conectividad en configuracion pequena; entrenamiento e inferencia completos resultan lentos.
- Opciones de despliegue: scripts propios del repositorio (`train.py`, `inference.py`, `result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RemoteCLIP (este) | no disponible | 77 tokens de texto; 224x224 de imagen | Teledeteccion | apache-2.0 | Pesos pendientes de subida segun la model card |
| CLIP original (OpenAI) | no disponible en la informacion | 77 tokens de texto; 224x224 de imagen | Imagenes naturales | MIT (segun version) | Publico |
| Otros CLIP de teledeteccion | no disponible | no disponible | Teledeteccion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; las descripciones y prompts en otros idiomas no estan cubiertos oficialmente.
- Es un modelo de representacion y recuperacion, no generativo: no produce texto libre, razonamiento ni codigo.
- La secuencia de texto esta limitada a 77 tokens, lo que restringe descripciones largas o prompts complejos.
- Los pesos de entrenamiento no estan disponibles aun en el repositorio; la model card indica que se subiran proximamente.
- Los datos sinteticos incluidos (8 de entrenamiento, 4 de test) no permiten reproducir el rendimiento del paper ni evaluar calidad real.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de recuperaciones erroneas por similitud espuria en dominios alejados del entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la distribucion geografica y de sensores de los datasets de teledeteccion empleados.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes (RSITMD, RSICD, UCM-Captions) si se redistribuyen datos derivados.
- Para produccion, es necesario reentrenar o ajustar con datos reales del dominio objetivo; la configuracion por defecto solo valida el flujo de ingenieria.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/RemoteCLIP
- Paper (arXiv): https://arxiv.org/abs/2306.11029
- OneCode (entorno online AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio principal OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
- Repositorio OneScience en GitHub: https://github.com/onescience-a (URL truncada en la informacion proporcionada)
