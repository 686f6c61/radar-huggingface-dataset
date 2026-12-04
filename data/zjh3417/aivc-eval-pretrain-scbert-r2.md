# zjh3417/aivc-eval-pretrain-scbert-r2

## Resumen

AIVC-Eval pretrain-scbert-r2 es un repositorio de pesos publicado por el usuario zjh3417 bajo el paraguas de un proyecto denominado AIVC-Eval, orientado a la reproducibilidad académica. El artefacto principal es un checkpoint de PyTorch (`checkpoint/panglao_pretrain.pth`, unos 87,6 MB) que, por su nombre y por las atribuciones de la model card, corresponde a un modelo scBERT preentrenado sobre datos de Panglao. scBERT es un transformer tipo BERT adaptado a datos de expresión génica de célula única (single-cell RNA-seq), desarrollado originalmente por el grupo Tencent AI Lab Healthcare y descrito en un artículo de Nature Machine Intelligence de 2022.

El repositorio no documenta una arquitectura propia ni un proceso de entrenamiento nuevo: se limita a redistribuir un checkpoint preentrenado junto con la configuración asociada para permitir la reproducción de experimentos de evaluación. Por tanto, no debe interpretarse como un modelo de lenguaje generativo ni como un modelo multimodal de propósito general, sino como un componente de un pipeline bioinformático de anotación celular.

La relevancia es acotada: sirve a investigadores que quieran reproducir resultados de AIVC-Eval o reutilizar el preentrenamiento de scBERT sobre el dataset Panglao. No hay información publicada sobre parámetros totales, longitud de contexto ni idiomas, y la licencia figura como "other" sin texto adicional en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT adaptado a expresión génica single-cell (scBERT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de secuencia génica configurada en scBERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje natural); no disponible |
| Licencia | other (términos del upstream scBERT; ver fuentes citadas) |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El checkpoint corresponde a scBERT, un transformer encoder con mecanismo de autoatención bidireccional inspirado en BERT, adaptado para procesar secuencias de genes ordenadas por expresión. scBERT introduce un esquema de tokenización génica y enmascaramiento específico para datos de scRNA-seq, con el objetivo de aprender representaciones celulares transferibles a tareas downstream como anotación de tipos celulares, detección de células raras o integración de datasets.

El artefacto `panglao_pretrain.pth` indica que el preentrenamiento se realizó sobre el dataset Panglao, un recurso de referencia de expresión génica de célula única ampliamente usado en la literatura. La model card no aporta detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si hubo ajuste fino posterior con RLHF/DPO (algo impropio de este tipo de modelos). Tampoco se documentan innovaciones técnicas adicionales más allá de las descritas en el paper original de scBERT.

## Capacidades

- Aprendizaje de representaciones de expresión génica de célula única (embeddings celulares).
- Extracción de características para tareas downstream de anotación de tipos celulares.
- Transferencia a tareas de clasificación celular mediante ajuste fino supervisado.
- Soporte potencial para detección de tipos celulares raros o poco representados (según el paper original).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No es multilingüe en el sentido de lenguajes naturales; opera sobre vocabularios génicos.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Anotación automática de tipos celulares en experimentos de scRNA-seq: el checkpoint preentrenado se usa como inicialización para ajuste fino supervisado sobre un dataset etiquetado, reduciendo la necesidad de grandes volúmenes de datos anotados.
- Reproducción de experimentos AIVC-Eval: investigadores que quieran replicar los resultados del benchmark pueden cargar exactamente este checkpoint y verificar los hashes SHA-256 documentados.
- Preentrenamiento base para modelos de integración de datos multi-ómnibus: sirve como punto de partida para arquitecturas que combinan scRNA-seq con otras modalidades.
- Detección de poblaciones celulares raras: el preentrenamiento sobre Panglao puede mejorar la sensibilidad a tipos celulares escasos tras ajuste fino.
- Docencia y formación en bioinformática computacional: al ser un checkpoint pequeño (87,6 MB) y con licencia académica, es viable en entornos docentes con recursos limitados.
- Investigación metodológica sobre transferencia en dominios biológicos: permite estudiar cómo se comportan representaciones preentrenadas en datos génicos frente a entrenamiento desde cero.
- Auditoría de reproducibilidad: la inclusión de hashes SHA-256 facilita la verificación de integridad en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de rendimiento, comparaciones ni evaluaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 87,6 MB en disco, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso GPUs integradas o CPU).
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con al menos 2 GB de VRAM es suficiente para el modelo en precisión completa.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa del `.pth`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIVC-Eval pretrain-scbert-r2 | no disponible | no disponible | scRNA-seq | other | Hugging Face |
| scBERT original (Tencent) | no disponible en esta ficha | no disponible | scRNA-seq | según upstream | GitHub / paper |
| Geneformer | no disponible en esta ficha | no disponible | scRNA-seq | según upstream | Hugging Face / paper |
| scGPT | no disponible en esta ficha | no disponible | scRNA-seq | según upstream | Hugging Face / paper |

No se dispone de datos suficientes en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia figura como "other" sin texto explícito; es imprescindible consultar los términos del upstream scBERT antes de cualquier uso, especialmente comercial.
- El repositorio no documenta parámetros, contexto ni idiomas, lo que dificulta su evaluación técnica rigurosa.
- Al ser un checkpoint de investigación, no hay garantías de mantenimiento ni soporte.
- Riesgo de sesgo derivado del dataset Panglao: la composición del corpus de preentrenamiento puede no representar poblaciones celulares de tejidos o condiciones poco frecuentes.
- No apto para uso clínico ni diagnóstico sin validación independiente.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código ni tareas conversacionales.
- La reproducibilidad depende de la versión de scBERT y de las dependencias originales; cambios en el código upstream pueden romper la compatibilidad.
- El tamaño del repo (0,1 GB) sugiere que solo contiene el checkpoint y configuración mínima; no hay tokenizador ni pipeline de inferencia incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/zjh3417/aivc-eval-pretrain-scbert-r2
- Dataset de fuentes AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Repositorio upstream scBERT (GitHub): https://github.com/TencentAILabHealthcare/scBERT
- Paper scBERT (Nature Machine Intelligence): https://www.nature.com/articles/s42256-022-00534-z
