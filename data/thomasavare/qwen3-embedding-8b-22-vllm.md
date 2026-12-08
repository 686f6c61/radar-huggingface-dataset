# thomasavare/Qwen3-Embedding-8B-22-vllm

## Resumen

El repositorio `thomasavare/Qwen3-Embedding-8B-22-vllm` es un artefacto subido a Hugging Face por el usuario thomasavare mediante la integración `PyTorchModelHubMixin` de la librería `huggingface_hub`. A pesar de que el nombre sugiere una relación con la familia Qwen3-Embedding de Alibaba (modelos de embeddings de hasta 8B parámetros), los datos reales del repositorio no respaldan esa correspondencia: el recuento de parámetros en los pesos safetensors es de 1.104.726 (aproximadamente 1,1 millones), muy lejos de los 8.000 millones que implicaría el nombre.

La librería declarada es `ICD10-classification`, lo que apunta a un modelo pequeño orientado a clasificación de códigos de la Clasificación Internacional de Enfermedades (CIE-10), presumiblemente un clasificador lineal o una cabeza de clasificación sobre embeddings congelados. El tamaño del repositorio es de 0,1 GB, coherente con un checkpoint de ese orden de magnitud y no con un modelo de 8B en precisión completa.

La model card es prácticamente vacía: solo indica que el modelo se subió con `PyTorchModelHubMixin` y deja como "More Information Needed" el código, el paper y la documentación. No hay información sobre licencia, idiomas, pipeline ni datos de entrenamiento, por lo que esta ficha debe leerse como una evaluación de un artefacto experimental o de uso interno, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la librería declarada es `ICD10-classification`; compatible con `PyTorchModelHubMixin`) |
| Parametros totales | 1.104.726 (según safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con integración `PyTorchModelHubMixin`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna. El nombre del repositorio alude a Qwen3-Embedding-8B y a vLLM, pero el recuento de parámetros (1.104.726) y la librería declarada (`ICD10-classification`) contradicen esa lectura: lo más probable es que se trate de un modelo pequeño de clasificación de códigos CIE-10, posiblemente una cabeza lineal o un clasificador ligero construido sobre embeddings, empaquetado con `PyTorchModelHubMixin` para poder cargarse con `from_pretrained`.

No hay datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica (atención lineal, decodificación especulativa, etc.). Cualquier afirmación sobre arquitectura o entrenamiento sería especulativa y no debe asumirse.

## Capacidades

- Clasificación: la librería declarada (`ICD10-classification`) sugiere la capacidad de asignar códigos CIE-10 a texto clínico, aunque no se documenta el esquema de etiquetas ni el rendimiento.
- Generación de texto: no disponible; el tamaño del checkpoint (1,1 M parámetros) hace inviable la generación de texto de calidad.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de informes clínicos en códigos CIE-10: el modelo podría emplearse como clasificador ligero para etiquetar diagnósticos en texto médico, siempre que se valide previamente el esquema de etiquetas y la calidad del checkpoint.
- Preetiquetado en pipelines de codificación médica: serviría como primer paso para que revisores humanos confirmen los códigos asignados, reduciendo el trabajo manual en tareas de facturación o estadística sanitaria.
- Prototipado rápido de clasificadores: al ser un checkpoint pequeño (0,1 GB), permite iterar en local sin GPU dedicada, útil para experimentos académicos.
- Integración en servicios de extracción de entidades clínicas: podría combinarse con modelos mayores que extraigan menciones de enfermedades y usar este clasificador para mapearlas a códigos CIE-10.
- Evaluación comparativa de clasificadores CIE-10: sirve como baseline ligero frente a enfoques basados en LLM para medir la relación coste/precisión.
- Docencia y reproducción de experimentos: su reducido tamaño facilita demostrar el flujo `PyTorchModelHubMixin` (`from_pretrained`) en cursos o talleres.

En todos los casos, la ausencia de documentación y de métricas obliga a una validación empírica previa antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 1,1 M parámetros; en la práctica cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente.
- ¿Cabe en GPU consumer? Sí, con enorme margen (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga directa con `PyTorchModelHubMixin` (`from_pretrained`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, a pesar del sufijo `-vllm` del nombre.
- Latencia y throughput: no disponibles; por el tamaño, la latencia esperada es de milisegundos en CPU para inferencia por lotes pequeños, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thomasavare/Qwen3-Embedding-8B-22-vllm | 1,1 M | no disponible | clasificación CIE-10 (según librería) | no disponible | Hugging Face (44 descargas) |
| Qwen3-Embedding-8B (Alibaba) | ~8 B | no disponible en esta ficha | embeddings de texto | no disponible en esta ficha | Hugging Face |
| Clasificadores CIE-10 basados en BERT clínico | ~110 M | 512 tokens típicos | clasificación CIE-10 | variable según checkpoint | Hugging Face / literatura |

La comparación con Qwen3-Embedding-8B solo es pertinente por el nombre del repositorio; las cifras de parámetros y la tarea declarada no coinciden. Frente a clasificadores BERT clínicos, este checkpoint es dos órdenes de magnitud menor, lo que sugiere menor capacidad, aunque no hay datos de rendimiento para confirmarlo.

## Limitaciones y advertencias

- Nombre engañoso: el identificador sugiere Qwen3-Embedding-8B y vLLM, pero los pesos reales tienen 1,1 M parámetros y la librería es `ICD10-classification`; no debe tratarse como un modelo de embeddings de 8B.
- Documentación inexistente: la model card no incluye código, paper, datos de entrenamiento ni métricas; imposible verificar su comportamiento.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación y errores de clasificación: sin benchmarks, no hay garantía de precisión en la asignación de códigos CIE-10, con implicaciones potenciales en contextos clínicos.
- Sesgos desconocidos: al no documentarse el dataset, no puede evaluarse el sesgo demográfico o lingüístico.
- Idiomas no declarados: se desconoce si el modelo está entrenado en castellano, inglés u otras lenguas.
- Sin soporte documentado para vLLM: el sufijo `-vllm` no se corresponde con ninguna configuración publicada.
- Uso clínico: no debe emplearse como única fuente para codificación diagnóstica sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/thomasavare/Qwen3-Embedding-8B-22-vllm
- Documentación de `PyTorchModelHubMixin`: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
