# wind342/pythia-1b-append-only-capability-paths

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado desde cero, sino un banco de "rutas de capacidad" (capability paths) de tipo append-only para modelos Pythia congelados (160M, 410M y 1B) y GPT-2, publicado por el autor wind342 (Mian Wang) como material oficial del artículo *Continual Learning by Append-Only Capability Paths* (arXiv:2611.01345). La idea central es mantener el backbone preentrenado completamente congelado y añadir transformaciones de entrada y salida indexadas por tarea, de modo que el aprendizaje continuo no modifique los pesos compartidos.

Cada ruta comprimida en Pythia-1B ocupa solo 1.028 parámetros entrenables (unos 4 KB), frente a los 262.144 parámetros de un LoRA interno de rango 4, y el autor reporta una precisión superior a dicho LoRA en AG News, SST-2 y QNLI, con deriva de logits nula en tareas antiguas y retención exacta de la generación nativa. El repositorio está orientado a investigación en continual learning y olvido catastrófico, no a despliegue generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Pythia (backbone congelado) con rutas de capacidad de entrada/salida append-only |
| Parametros totales | 1.011.781.632 (Pythia-1B) más 1.028 parámetros entrenables por ruta comprimida; 3.084 en total para tres tareas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Pythia-1B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`) cargados con `capability_bank.py`; pesos del backbone en safetensors vía Transformers |

## Arquitectura y entrenamiento

El enfoque, denominado Training–Learning–Inference (TLI), define la capacidad como una decisión de frontera específica de tarea sobre la lectura continua de un cómputo completo, no como un bloque de pesos. El backbone $F_\theta$ permanece congelado ($\Delta\theta = 0$) y cada tarea $k$ se implementa como $Y_k(x) = H_{\psi_k}(F_\theta(P_{\phi_k}(x)))$, donde $P$ y $H$ son transformaciones ligeras de entrada y salida. El repositorio incluye rutas completas ($P$, $H$, $P+H$) para los tres tamaños de Pythia y GPT-2, además de rutas comprimidas de 1.028 parámetros por tarea para AG News, SST-2 y QNLI en Pythia-1B, con semillas 101, 202 y 303.

Los datos de entrenamiento de las rutas son los conjuntos de las tareas: `ag_news` y `nyu-mll/glue` (SST-2, QNLI, CoLA). No se especifica en la información disponible el número de tokens, la composición completa del dataset ni si se empleó RLHF o DPO. La innovación destacable es la ausencia total de interferencia: añadir una cuarta ruta (CoLA, +12.298 parámetros) deja el SHA-256 del backbone, cada logit por ejemplo de las tareas previas y las 128 predicciones nativas de siguiente token bit a bit idénticas, permitiendo hot-plug y desinstalación sin residuo.

## Capacidades

- Clasificación de texto por tarea mediante rutas dedicadas: AG News (4 clases), SST-2 (sentimiento), QNLI (inferencia de lenguaje natural) y CoLA (aceptabilidad gramatical).
- Aprendizaje continuo sin olvido: las rutas se añaden y eliminan sin alterar el backbone ni las rutas hermanas.
- Preservación exacta de la generación autorregresiva nativa de Pythia (128/128 predicciones exactas en la evaluación reportada).
- Separación controlada de atributos mediante rutas de entrada (recall E2E 0.812, BLEU 25.19 con 8.192 parámetros) frente a rutas de salida (0.434 y 14.54).
- Soporte multilingüe: no; el modelo está etiquetado únicamente para inglés.
- Tool calling, function calling, agentes y modo de razonamiento: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en olvido catastrófico: usar el banco para comparar rutas append-only frente a LoRA secuencial interno en un backbone congelado, midiendo deriva de logits y retención de generación nativa con las métricas del artículo.
- Clasificación de noticias en producción con múltiples dominios: adjuntar la ruta de AG News (1.028 parámetros) a un Pythia-1B congelado y clasificar titulares sin tocar el modelo base, lo que simplifica el versionado y el rollback.
- Análisis de sentimiento en reseñas: cargar la ruta SST-2 y ejecutar `bank.predict("sst2", texto)` para obtener la etiqueta con 0.9062 de precisión reportada, manteniendo intactas las demás rutas.
- Inferencia de pares pregunta-respuesta (QNLI): desplegar la ruta QNLI (0.6211 de precisión reportada) junto a las anteriores para un pipeline de QA ligero sobre corpus en inglés.
- Aceptabilidad gramatical en herramientas de edición: añadir y retirar la ruta CoLA (+12.298 parámetros) según demanda, sin residuo en el backbone, para corregir o filtrar frases.
- Aprendizaje continuo en entornos con memoria limitada: almacenar cada ruta en ~4 KB y distribuirlas como plugins separados, permitiendo actualizar tareas sin redistribuir el modelo de 1B parámetros.
- Auditoría de reproducibilidad: verificar con `demo_quickstart.py` que el SHA-256 del backbone y los logits de tareas previas permanecen idénticos tras adjuntar y desadjuntar rutas.

## Benchmarks y rendimiento

Resultados reportados por el autor en Pythia-1B (precisión por tarea):

| Sistema (EleutherAI/pythia-1b) | Estado (3 tareas) | AG News | SST-2 | QNLI | Deriva logits tareas antiguas | Retención next-token nativa |
|---|---:|---:|---:|---:|---|---|
| Zero-shot Pythia-1B congelado | 0 | 0.6055 | 0.6602 | 0.5195 | 0 | 1.0000 |
| LoRA interno secuencial compartido | 262.144 | 0.8203 | 0.7852 | 0.5898 | No nula | 0.7422–0.8438 (16–26 % corrompida) |
| Rutas append-only completas (P+H) | 36.904 | 0.8750 | 0.8945 | 0.5977 | 0.0 (exacta) | 1.0000 (128/128 exactas) |
| Rutas append-only comprimidas (1.028 p/tarea) | 3.084 | 0.8281 | 0.9062 | 0.6211 | 0.0 (exacta) | 1.0000 (128/128 exactas) |

En generación autorregresiva libre con 8.192 parámetros de estado, la ruta de entrada alcanza recall E2E mediano de 0.812 y BLEU 25.19, mientras la ruta de salida obtiene 0.434 y 14.54; una ruta de salida de 209.408 parámetros solo llega a 0.476 y 15.16. Las 15 ejecuciones formales de colocación preservan exactamente las generaciones greedy y los logits de siguiente token.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un backbone Pythia-1B en fp16 ocupa aproximadamente 2 GB de pesos, y las rutas añaden unos pocos KB.
- GPU recomendadas: no especificadas en la información proporcionada; el tamaño de 1B permite ejecución en GPU de consumo tipo RTX 3090/4090, aunque el autor no lo indica.
- Cabe en GPU de consumo: previsiblemente sí para el backbone de 1B en cuantización o fp16, pero no hay confirmación en la información disponible.
- Opciones de despliegue: el repositorio proporciona `capability_bank.py` (PyTorch + Transformers) y `demo_quickstart.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pythia-1B congelado (zero-shot) | 1.011.781.632 | no disponible | AG News 0.6055; SST-2 0.6602; QNLI 0.5195 | Apache-2.0 | Hugging Face |
| Pythia-1B + LoRA interno secuencial | 1.011.781.632 + 262.144 | no disponible | AG News 0.8203; SST-2 0.7852; QNLI 0.5898; retención 0.7422–0.8438 | Apache-2.0 | Hugging Face |
| Este repositorio (rutas comprimidas) | 1.011.781.632 + 3.084 | no disponible | AG News 0.8281; SST-2 0.9062; QNLI 0.6211; retención 1.0000 | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros métodos de aprendizaje continuo (por ejemplo, EWC o adaptadores modulares alternativos) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado solo para inglés; no hay soporte multilingüe declarado.
- Las rutas están entrenadas para tareas concretas (AG News, SST-2, QNLI, CoLA); no son un modelo generativo general ni un asistente conversacional.
- El tamaño del repositorio es de 0.0 GB y no se especifica la cuantización ni el formato de pesos del backbone; el despliegue depende de cargar `EleutherAI/pythia-1b` por separado.
- Los resultados de benchmarks proceden del propio autor y del preprint arXiv:2611.01345; no hay validación independiente en la información disponible.
- El paquete de código (`capability_bank.py`) no se describe como publicado en PyPI; la integración requiere copiar el script del repositorio.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al heredar el backbone Pythia, el modelo arrastra los sesgos del corpus de entrenamiento original de EleutherAI.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del backbone Pythia y de los datasets GLUE/AG News empleados.
- La fecha de creación del repositorio (2026-12-06) y el arXiv asociado (2611.01345) deben verificarse antes de citar el trabajo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wind342/pythia-1b-append-only-capability-paths
- Repositorio de evidencia y checkpoints: https://huggingface.co/datasets/wind342/append-only-capability-paths-evidence
- Paquete anónimo de paper y revisión: https://huggingface.co/datasets/wind342/append-only-capability-paths
- Preprint: https://arxiv.org/abs/2611.01345
- Backbone base: https://huggingface.co/EleutherAI/pythia-1b
- Backbones adicionales: https://huggingface.co/EleutherAI/pythia-410m y https://huggingface.co/EleutherAI/pythia-160m
- Modelo GPT-2 base: https://huggingface.co/openai-community/gpt2
