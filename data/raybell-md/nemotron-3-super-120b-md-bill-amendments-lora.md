# raybell-md/nemotron-3-super-120b-md-bill-amendments-lora

## Resumen

El modelo `raybell-md/nemotron-3-super-120b-md-bill-amendments-lora` es un adaptador LoRA sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, desarrollado por el usuario raybell-md. Resuelve una tarea muy concreta del dominio legislativo: dado un proyecto de ley de la Asamblea General de Maryland y sus enmiendas de comité o de pleno adoptadas, genera el texto consolidado del proyecto enmendado en el formato oficial del Department of Legislative Services (DLS). Es, por tanto, un modelo de edición de texto legal especializado, no un asistente generalista.

El adaptador tiene rango 32 y alpha 64, se entrenó con NVIDIA NeMo AutoModel 26.10 sobre 8 GPU H200 y se publica bajo licencia MIT. El modelo base es un MoE de 120 000 millones de parámetros totales con 12 000 millones activos, que combina capas Mamba-2 con atención. El adaptador en sí ocupa unos 0,2 GB, por lo que el coste real de despliegue lo determina el modelo base.

Su relevancia es doble: por un lado, demuestra un flujo de fine-tuning de un modelo de 120B con FSDP2 y paralelismo de expertos en menos de 22 minutos sobre 8 H200; por otro, documenta una mejora medible y sustancial en una tarea de formato legal muy sensible a la fidelidad textual, con una reducción del 84,8 % en la pérdida de test sobre proyectos no vistos de la sesión 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base MoE híbrida Mamba-2 + atención (Nemotron-3-Super) |
| Parametros totales | 120B en el modelo base; adaptador LoRA de ~0,2 GB (rango 32) |
| Parametros activos | 12B (modelo base MoE) |
| Longitud de contexto | no disponible (no indicada en la model card) |
| Tipos de cuantizacion | no disponible para el adaptador; el base se distribuye en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); base en safetensors BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer híbrido: el modelo base Nemotron-3-Super-120B-A12B es un MoE con 120B parámetros totales y 12B activos que intercala capas Mamba-2 con capas de atención. El LoRA usa dimensión 32 y alpha 64, con `exclude_modules=["*.out_proj"]`, es decir, se excluyen las proyecciones de salida de la atención del ajuste. El entrenamiento se hizo con el contenedor `nvcr.io/nvidia/nemo-automodel:26.10`, usando FSDP2 con paralelismo de expertos EP=8 y checkpointing de activaciones, sobre 8 GPU NVIDIA H200 con 1,13 TB de HBM3e en total. El tiempo total de ejecución fue de 21 minutos y 26 segundos.

El dataset es `stateofmaryland/general-assembly-bill-amendments`, con un split temporal estricto: entrenamiento con 5073 proyectos emparejados completos de las sesiones 2017rs a 2024rs (limitados a 24 000 caracteres), validación con 128 proyectos de 2025rs y test con proyectos de 2026rs reservados. Se usó AdamW con learning rate 2e-5 y decaimiento coseno hasta 2e-6, batch global de 32 y 159 pasos (una época); la pérdida de validación final fue 0,0221. No se menciona RLHF ni DPO: es un fine-tuning supervisado sobre pares entrada-salida.

## Capacidades

- Generación de texto legal consolidado: recibe un proyecto de ley y sus enmiendas y produce el texto enmendado en formato DLS.
- Edición de texto estructurado con fidelidad de formato (numeración, sangrías, marcado de secciones propio del DLS).
- Especialización en un único idioma y dominio: inglés legislativo de Maryland.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Consolidación de enmiendas legislativas: dado un proyecto y las enmiendas adoptadas, generar el texto refundido en formato DLS para revisión por el personal del Department of Legislative Services, reduciendo el trabajo manual de transcripción.
- Redline automatizado en flujos de publicación: alimentar el texto generado a herramientas de diff para producir comparativas base/enmendado antes de la publicación oficial.
- Pre-revisión de borradores: detectar discrepancias entre el texto enmendado generado y el oficial como control de calidad en el ciclo de publicación.
- Investigación académica sobre NLP jurídico: servir de referencia para estudiar fine-tuning de modelos grandes en tareas de edición legal con splits temporales estrictos.
- Prototipado de asistentes internos para cámaras legislativas: integrar el adaptador en un pipeline vLLM con `--enable-lora` para ofrecer borradores al personal técnico.
- Evaluación de modelos base en dominios de formato estricto: usar la métrica de line F1 y similitud de caracteres como banco de pruebas para comparar modelos de 120B en tareas de edición.

## Benchmarks y rendimiento

Evaluación sobre proyectos no vistos de la sesión 2026rs (40 proyectos y 92 274 tokens objetivo para la pérdida; 25 proyectos para generación con vLLM TP=8):

| Metrica (2026rs, held-out) | Base Nemotron-3-Super-120B | Adaptador LoRA (step 158) | Mejora |
|---|---:|---:|---|
| Test loss (40 proyectos) | 0,1371 | 0,0209 | -84,8 % |
| Perplexity (40 proyectos) | 1,1470 | 1,0211 | no disponible |
| Avg line F1 (25 proyectos, vLLM) | 0,2888 | 0,3777 | +30,8 % relativo (25/25 victorias) |
| Avg char similarity (25 proyectos, vLLM) | 0,6647 | 0,7042 | +3,95 puntos |

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,2 GB en disco; el modelo base en BF16 requiere aproximadamente 240 GB de VRAM, por lo que no cabe en una GPU de consumo.
- Para inferencia del base en BF16 se recomienda un nodo con 8 GPU H100/H200 o similar, con tensor parallelism 8; el autor documenta vLLM con `--tensor-parallel-size 8 --enable-lora`.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni siquiera en cuantización agresiva del base sin verificación adicional; no se han publicado pesos GGUF del adaptador.
- Opciones de despliegue: vLLM con soporte LoRA (recomendado por el autor), transformers + PEFT para pruebas, NeMo AutoModel para entrenamiento.
- Latencia y throughput: no disponibles. El entrenamiento completo (159 pasos, una época) tardó 21 minutos y 26 segundos en 8 H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Nemotron-3-Super-120B-A12B) | 120B totales / 12B activos + LoRA r=32 | no disponible | Edición de proyectos de ley de Maryland | MIT | Hugging Face |
| Nemotron-3-Super-120B-A12B base | 120B / 12B activos | no disponible | Propósito general | no disponible en la información | Hugging Face (NVIDIA) |
| Alternativas especializadas en edición legal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores LoRA comparables en el mismo dominio legislativo ni sobre modelos especializados equivalentes; la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Ámbito geográfico y temporal limitado: entrenado solo con proyectos de la Asamblea General de Maryland de 2017rs a 2024rs; el rendimiento fuera de ese formato o de otras legislaturas no está garantizado.
- Idioma único: solo inglés; no se ha evaluado en otros idiomas.
- Riesgo de alucinación en texto legal: aunque la pérdida es muy baja, el modelo puede introducir cambios no presentes en las enmiendas; requiere revisión humana obligatoria antes de cualquier uso oficial.
- El autor declara explícitamente "research use only": no es una publicación oficial de la Asamblea General de Maryland ni del DLS, y no constituye asesoramiento legal.
- Licencia MIT para el adaptador, pero el uso comercial está sujeto además a la licencia del modelo base NVIDIA, que no se detalla en la información disponible.
- Longitud de contexto del base no documentada; los proyectos de entrenamiento se truncaron a 24 000 caracteres, por lo que proyectos más largos pueden degradar la calidad.
- Dependencia de un modelo base de 120B: el coste de inferencia y los requisitos de hardware son elevados para una tarea de nicho.
- Sin datos publicados sobre sesgos demográficos o políticos del modelo base ni del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raybell-md/nemotron-3-super-120b-md-bill-amendments-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/stateofmaryland/general-assembly-bill-amendments
- Demo interactiva (25 proyectos 2026rs con redlines): https://huggingface.co/spaces/raybell-md/md-bill-amendments-demo
