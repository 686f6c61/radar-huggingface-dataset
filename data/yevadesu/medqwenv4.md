# yevadesu/MedQwenV4

## Resumen

MedQwenV4 es un adaptador LoRA (PEFT) publicado por el usuario yevadesu sobre el modelo base Qwen/Qwen3-4B. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,3 GB), no el modelo completo, y está etiquetado para la tarea de generación de texto con pipeline conversacional. Por el nombre y la referencia al dominio médico ("Med"), el autor parece orientarlo a aplicaciones sanitarias o clínicas, aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y el contexto del Qwen3-4B original, un transformer denso de 4.000 millones de parámetros, pero el adaptador no documenta hiperparámetros de entrenamiento, datos utilizados ni evaluación. La model card es una plantilla sin rellenar: todos los campos relevantes aparecen como "[More Information Needed]".

Su relevancia es limitada y experimental: se trata de un adaptador de bajo uso (43 descargas, 1 like) sin licencia declarada ni resultados publicados. Resulta útil únicamente como ejemplo de fine-tuning LoRA sobre Qwen3-4B o como punto de partida para quien quiera inspeccionar el adaptador, pero no es un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda de Qwen/Qwen3-4B); adaptador LoRA sobre el modelo base |
| Parámetros totales | 4B en el modelo base; tamaño del adaptador no disponible (repo de 0,3 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Librería | peft (compatible con transformers) |
| Modelo base | Qwen/Qwen3-4B |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre Qwen/Qwen3-4B, entrenado con la librería PEFT (versión 0.22.0 según la model card). Al ser un adaptador, la arquitectura efectiva en inferencia es la del modelo base: un transformer denso de 4.000 millones de parámetros con la tokenización y el mecanismo de atención de la familia Qwen3. El repositorio no incluye los pesos base, por lo que es obligatorio cargar Qwen/Qwen3-4B y aplicar el adaptador encima.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni sobre hiperparámetros del LoRA (rango, alpha, módulos objetivo). La única referencia técnica en las etiquetas es el paper arXiv:1910.09700, que corresponde al calculador de impacto medioambiental de Lacoste et al., no a un paper del modelo. No se documenta ninguna innovación técnica propia.

## Capacidades

- Generación de texto conversacional en el dominio para el que fue ajustado (presumiblemente médico, según el nombre del repositorio; no confirmado).
- Hereda las capacidades del modelo base Qwen3-4B: razonamiento, generación de código y matemáticas, aunque el adaptador puede degradarlas al especializarse.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base y del formato de chat aplicado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el adaptador es solo de texto.

## Casos de uso

- Experimentación con fine-tuning LoRA: el adaptador sirve como ejemplo reproducible de cómo aplicar PEFT sobre Qwen3-4B para un dominio concreto, útil para investigadores que quieran replicar el flujo de entrenamiento.
- Evaluación comparativa de adaptadores: permite medir el efecto de un ajuste de dominio sobre el modelo base en tareas de generación de texto, siempre que se disponga de un conjunto de evaluación propio.
- Prototipado de asistentes conversacionales de dominio sanitario: si el ajuste es realmente médico, podría usarse en demos internas de preguntas y respuestas clínicas, aunque sin validación publicada no es apto para uso real con pacientes.
- Base para un segundo ajuste: el adaptador puede combinarse o continuarse con datos propios para construir un modelo especializado, partiendo de Qwen3-4B y aplicando este LoRA como inicialización.
- Investigación sobre sesgos y alucinación en modelos de dominio médico: al ser un adaptador pequeño y sin evaluar, es un caso de estudio útil para analizar cómo el fine-tuning de dominio afecta a la fiabilidad.
- Docencia y formación en PEFT: el repositorio, con su estructura mínima y su model card de plantilla, sirve como material didáctico para explicar qué incluye (y qué no) un adaptador LoRA publicado en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el modelo base Qwen3-4B en bf16 se requieren aproximadamente 8-9 GB de VRAM; con el adaptador LoRA el incremento es marginal (0,3 GB en disco). En cuantización de 4 bits el modelo base puede ocupar alrededor de 2,5-3 GB, aunque el adaptador no documenta compatibilidad con cuantización.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con margen; A100/H100 para despliegue en producción o lotes grandes.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090); en GPUs de 8 GB sería necesario cuantizar el modelo base.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), vLLM (con soporte de LoRA), TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedQwenV4 (este) | 4B (base) + LoRA | No disponible | No disponible | Hugging Face, 43 descargas | Adaptador sin evaluar ni documentar |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, modelo oficial | Modelo base completo, con documentación oficial |
| Adaptadores LoRA de dominio médico sobre modelos 3-4B | Variable | Variable | Variable | Hugging Face | Categoría genérica; no se dispone de comparativas concretas en la información proporcionada |

No se dispone de datos de rendimiento de MedQwenV4 que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, licencia, idiomas ni evaluación, lo que impide verificar su idoneidad para cualquier uso.
- Riesgo elevado de alucinación en dominio médico: un adaptador sin evaluar sobre un modelo de 4B no ofrece garantías de precisión clínica; no debe usarse para decisiones sanitarias.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no se pueden evaluar sesgos de género, etnia o sesgo clínico.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue.
- Dependencia del modelo base: el adaptador requiere cargar Qwen/Qwen3-4B, cuyas condiciones de licencia y uso también aplican.
- Contexto e idiomas no documentados: no se puede asumir el soporte multilingüe ni la ventana de contexto efectiva tras el ajuste.
- Uso en producción desaconsejado: sin benchmarks, sin versión fusionada y con 43 descargas, el artefacto debe considerarse experimental.

## Enlaces

- Hugging Face: https://huggingface.co/yevadesu/MedQwenV4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper citado en las etiquetas (Machine Learning Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
