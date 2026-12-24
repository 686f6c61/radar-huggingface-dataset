# Pras13/flymind-clinical

## Resumen

FlyMind Clinical es un conjunto de checkpoints de investigación ajustados para tareas clínicas (codificación ICD-10, clasificación de especialidad médica y análisis de sentimiento) publicado por Pras13 bajo licencia CC-BY-4.0. El componente principal es un backbone propio denominado FlyFormer, de aproximadamente 100 millones de parámetros, preentrenado con 300 millones de tokens y al que se le añaden cabezas específicas para ICD, especialidad y sentimiento. El repositorio incluye además un modelo de control Transformer de 5 capas de tamaño equivalente, selectores QIRA-Fly de parada adaptativa con mapas de transporte por población, y un grafo coarse-grained del conectoma MaleCNS v1.0 de Drosophila (64 poblaciones, 521 proyecciones).

El proyecto forma parte de la aplicación FlyMind Clinical y busca explorar hasta qué punto la estructura derivada de un conectoma biológico (el sistema nervioso central masculino de la mosca de la fruta) puede aportar ventajas o servir como marco de estudio frente a un Transformer estándar en tareas de NLP clínico. Según los resultados en validación cruzada de CodiEsp, el FlyFormer obtiene un micro-F1 de 0,193 en ICD y una precisión de 0,797 en especialidad, mientras que el Transformer de control alcanza 0,285 y 0,835 respectivamente; es decir, en este experimento el control supera al backbone inspirado en conectoma.

Es relevante ahora como artefacto de investigación reproducible (resultados, tracker de ejecuciones y datos de trazabilidad publicados) más que como modelo listo para producción: el autor lo etiqueta explícitamente como «research use only» y advierte de que no es un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FlyFormer (backbone propio, ~100M parámetros) con cabezas de tarea ICD, especialidad y sentimiento; control Transformer-5L de tamaño equivalente |
| Parámetros totales | ~100M (FlyFormer) |
| Parámetros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (PyTorch), `.npz` para el grafo del conectoma |

## Arquitectura y entrenamiento

El backbone FlyFormer tiene ~100 millones de parámetros y fue preentrenado con 300 millones de tokens. Sobre él se añaden cabezas de clasificación para ICD, especialidad y sentimiento. El repositorio incluye también `transformer_tasks.pt`, un Transformer de 5 capas de tamaño equivalente con las mismas cabezas y los mismos datos, que actúa como control experimental. Los ficheros `flyformer_qira_hop{3,4,6}.pt` contienen selectores de parada tipo QIRA-Fly y mapas de transporte por población para distintos números de saltos (3, 4 y 6), lo que sugiere un mecanismo de decodificación o propagación por pasos inspirado en dinámica de red biológica.

Los datos de entrenamiento citados son CodiEsp (codificación clínica en español), MTSamples (notas clínicas en inglés) y SST-2 (sentimiento). El grafo `popgraph_P64_k8_min5_sub0_v1_real.npz` es una versión coarse-grained del conectoma MaleCNS v1.0 de Janelia (CC-BY 4.0) con 64 poblaciones y 521 proyecciones. No se documenta en la model card el uso de RLHF/DPO ni detalles sobre composición exacta del dataset, hiperparámetros, longitud de secuencia o procedimiento de preentrenamiento del backbone.

## Capacidades

- Codificación clínica ICD-10 a partir de texto clínico (clasificación multietiqueta; micro-F1 0,193 en dev de CodiEsp para FlyFormer).
- Clasificación de especialidad médica (accuracy 0,797 para FlyFormer; 0,835 para el control).
- Análisis de sentimiento (cabeza disponible; entrenada con SST-2, sin métricas publicadas en la model card).
- Mecanismos QIRA-Fly de parada adaptativa (selectores para 3, 4 y 6 saltos) y mapas de transporte por población.
- Representación de un grafo coarse-grained del conectoma MaleCNS v1.0 para experimentos de dinámica de red.
- No se documentan capacidades de generación de texto libre, tool calling, uso de agentes, visión ni audio.
- Multilingüe: no disponible (los datasets citados incluyen español e inglés, pero no se declaran idiomas soportados).

## Casos de uso

- Investigación en codificación ICD-10 sobre CodiEsp: evaluar hasta qué punto un backbone inspirado en conectoma rinde frente a un Transformer estándar como proxy de codificación clínica, con métricas micro-F1 reproducibles.
- Clasificación de especialidad médica en un pipeline de triaje interno de investigación: usar la cabeza de especialidad para etiquetar notas MTSamples y medir accuracy frente al control de 5 capas (0,797 vs. 0,835).
- Análisis de sentimiento en textos breves (SST-2): reentrenar o evaluar la cabeza de sentimiento como tarea auxiliar para estudiar transferencia multitarea.
- Estudios de ablación QIRA-Fly: comparar selectores de parada con 3, 4 y 6 saltos para analizar el coste computacional frente a la precisión en las tareas clínicas.
- Experimentos de neuro-AI con gráficos de conectoma: cargar `popgraph_P64_k8_min5_sub0_v1_real.npz` para reproducir mapas de transporte y trazabilidad (embeddings, atención por salto, flujos sinápticos) incluidos en `results/brain_trace_data.json`.
- Reproducción y auditoría de resultados: usar `results/RESULTS.md` y `results/FlyMind_Run_Tracker.xlsx` para replicar ejecuciones con recuento de semillas y controles.
- Docencia y demostraciones en el Space de Hugging Face: validar el comportamiento de las cabezas sobre ejemplos (ejemplo de ejemplo en CodiEsp y MTSamples) sin salir del entorno de investigación.

## Benchmarks y rendimiento

| Tarea | Dataset | FlyFormer | Transformer-5L (control) |
|---|---|---|---|
| ICD micro-F1 | CodiEsp dev (held-out) | 0,193 | 0,285 |
| Especialidad (accuracy) | held-out (no especificado) | 0,797 | 0,835 |
| Sentimiento | SST-2 (no se publican métricas en la model card) | no disponible | no disponible |

Los benchmarks corresponden a validación cruzada/held-out según la model card. No se reportan comparaciones con modelos externos (por ejemplo, BERT clínico o LLM generalistas). El autor remite a `results/RESULTS.md` para resultados completos con recuento de semillas y controles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~400 MB para el backbone de ~100M parámetros (0,4 GB de pesos), más overhead de activaciones y cabezas; en FP16/BP16 en torno a 200 MB. El repo ocupa 0,8 GB en total, incluyendo checkpoints adicionales (control y QIRA-Fly).
- GPU recomendadas: no se especifican. Por tamaño (~100M parámetros), el modelo cabe con holgura en cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4070, RTX 4090) e incluso en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí; en GPUs de datacenter (A100, H100) el tamaño del modelo está sobredimensionado para la carga.
- Opciones de despliegue: los checkpoints son ficheros `.pt` de PyTorch, por lo que se cargan directamente con PyTorch (`torch.load`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF/ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ICD (CodiEsp) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlyFormer (este modelo) | ~100M | no disponible | micro-F1 0,193 | CC-BY-4.0 | Hugging Face (pesos `.pt`) |
| Transformer-5L (control incluido) | ~100M (size-matched) | no disponible | micro-F1 0,285 | CC-BY-4.0 | Hugging Face (pesos `.pt`) |
| Otros modelos clínicos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparador documentado es el Transformer de control incluido en el propio repositorio. No se ha publicado comparación con backbones de terceros (BiomedBERT, ClinicalBERT, etc.) en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica «Research use only. This is not a medical device». No apto para diagnóstico, decisión clínica ni producción sanitaria.
- Rendimiento clínico bajo: un micro-F1 de 0,193 en codificación ICD sobre CodiEsp dev queda muy por debajo de lo que suele considerarse utilizable en práctica clínica; el control de ~100M lo supera (0,285).
- No se documentan idiomas soportados ni ventana de contexto; la ausencia de esta información limita su uso fuera de los datasets citados.
- Riesgo de sobreajuste a los datasets de entrenamiento (CodiEsp, MTSamples, SST-2) y falta de pruebas externas en otros corpus.
- Sesgos: no se han documentado sesgos conocidos, pero los datasets clínicos pueden arrastrar sesgos de idioma, especialidad y población.
- Alucinación: no aplica propiamente (modelo de clasificación, no generativo), pero no hay validación de calibración de probabilidades ni de fiabilidad en casos fuera de distribución.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero las advertencias de «research use only» limitan el despliegue clínico real; el conectoma MaleCNS v1.0 viene de Janelia bajo CC-BY 4.0 y requiere atribución.
- El repositorio es muy reciente (creado el 2026-12-15) y con 0 descargas y 0 likes; no hay soporte comunitario ni mantenimiento garantizado.
- Falta información sobre cuantización, formato GGUF y soporte de frameworks de serving, lo que complica su despliegue mediante herramientas habituales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pras13/flymind-clinical
- Space de demostración: https://huggingface.co/spaces/Pras13/flymind-clinical
- Código en GitHub: https://github.com/prajak002/Flymind
- Resultados completos: `results/RESULTS.md` (dentro del repositorio)
- Tracker de ejecuciones: `results/FlyMind_Run_Tracker.xlsx` (dentro del repositorio)
- Datos de trazabilidad cerebral: `results/brain_trace_data.json` (dentro del repositorio)
- Conectoma MaleCNS v1.0 (Janelia, CC-BY 4.0): referencia citada por el autor, sin URL explícita en la model card
