# NIKAIDIT/Llama-3.1-8B-Triage-NULL

## Resumen

Llama-3.1-8B-Triage-NULL es un adaptador LoRA (QLoRA + SFT) construido sobre el modelo base unsloth/Llama-3.1-8B-Instruct. Lo desarrolla el equipo NULL en el marco de un proyecto de formacion en IA generativa del SHRDC (Malasia). El modelo resuelve una tarea muy concreta: clasificar mensajes de clientes de una tienda online ficticia malasia en un objeto JSON estructurado con tres campos (category, urgency y needs_human), apoyando la triaje de atencion al cliente y la decision de escalado a un agente humano.

El modelo no introduce arquitectura propia: hereda el transformer decoder-only de Llama 3.1 8B Instruct (8.000 millones de parametros, ventana de contexto nativa de 128.000 tokens en el modelo base) y anade un adaptador de bajo rango entrenado con 1.825 ejemplos supervisados. El repositorio pesa 0,4 GB porque solo contiene los pesos del adaptador, no el modelo completo; para inferencia es imprescindible descargar el modelo base.

Su relevancia practica esta en el dominio: demuestra como un adaptador pequeno y barato de entrenar (una sola GPU NVIDIA L4) puede convertir un modelo generalista en un clasificador de triaje fiable, con un salto de 38% a 96% en exact-match sobre una evaluacion local de 50 casos. Es un ejemplo de fine-tuning orientado a produccion en atencion al cliente multilingue, con soporte declarado de ingles, malayo y otras lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador LoRA sobre el modelo base |
| Parametros totales | 8.000 millones (modelo base) + adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 2.048 tokens usados en entrenamiento |
| Tipos de cuantizacion | 4-bit durante entrenamiento (QLoRA); el adaptador se puede cargar en 4-bit con Unsloth |
| Idiomas soportados | ingles, malayo y otros (sin rendimiento por idioma verificado) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32, dropout 0,0, aplicado sobre unsloth/Llama-3.1-8B-Instruct. La arquitectura subyacente es el transformer decoder-only de Llama 3.1 con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales. El entrenamiento se hizo con QLoRA (cuantizacion 4-bit del base) y SFT supervisado, con 1.825 ejemplos, 3 epocas, learning rate 2e-4, batch efectivo de 8 (batch 2 x acumulacion 4), longitud maxima de secuencia 2.048, optimizador AdamW 8-bit, scheduler lineal y weight decay 0,001. La perdida se supervisa unicamente en las completions del asistente. El entrenamiento se ejecuto en Unsloth Studio sobre una GPU NVIDIA L4, con PEFT 0.18.1.

Los datos combinan ejemplos originales del curso y aumentacion sintetica, centrados en clasificacion de quejas, deteccion de urgencia, decision de escalado humano, mensajes multilingues con code-switching, quejas multi-problema y discriminacion de fronteras entre categorias. Los 50 ejemplos de evaluacion local se excluyeron del entrenamiento, aunque sus resultados se consultaron durante el desarrollo. La perdida de entrenamiento bajo rapidamente y se estabilizo cerca de cero (media 0,0134), pero no se configuro perdida de evaluacion, por lo que el sobreajuste no puede descartarse solo con las curvas. El checkpoint exportado es 1795748341.

## Capacidades

- Clasificacion de mensajes de cliente en JSON con tres campos: category (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), urgency (low, medium, high) y needs_human (true/false).
- Deteccion de urgencia y recomendacion de escalado a agente humano.
- Manejo de quejas multi-problema y discriminacion de categorias limítrofes.
- Soporte multilingue declarado: ingles, malayo y otras lenguas, incluidos mensajes con code-switching.
- Cumplimiento estricto de formato JSON (100% en la evaluacion local).
- Generacion de texto conversacional heredada del modelo base Llama 3.1 Instruct.
- No se documenta soporte especifico de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje automatico de tickets de atencion al cliente: el modelo recibe el mensaje del usuario y devuelve un JSON con categoria, urgencia y necesidad de escalado, que se puede enrutar directamente a la cola correspondiente. Adecuado por su alta exactitud en las tres etiquetas (96% local).
- Enrutamiento a equipos especializados: la categoria predicha permite asignar el ticket al equipo de logistica, devoluciones, pagos, cuenta o producto sin intervencion manual.
- Priorizacion de urgencias: el campo urgency permite ordenar la cola de atencion y garantizar respuesta rapida a casos high, con 96% de acierto en la evaluacion.
- Deteccion de escalado humano: el campo needs_human, con recall del 100% y precision del 95% en la evaluacion, sirve para derivar automaticamente casos sensibles a un agente.
- Preclasificacion en bandejas de correo o chat: integrado como paso previo a un CRM, etiqueta mensajes entrantes en ingles o malayo antes de que los lea un humano.
- Filtrado y analitica de quejas: los JSON generados se pueden agregar para medir volumen por categoria y urgencia, alimentando dashboards de calidad.
- Prototipado rapido en entornos con GPU limitada: al ser un adaptador de 0,4 GB sobre un base de 8B en 4-bit, se puede desplegar en una sola GPU de consumo para pruebas y demos.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor, no benchmarks publicos estandar (MMLU, HumanEval, GSM8K no se reportan).

| Evaluacion | Base sin ajustar | V24 (adaptador) | Mejora |
|---|---:|---:|---:|
| Evaluacion local (50 casos) | 38% | 96% | +58 pp |
| Benchmark del profesor | 31% | 76% | +45 pp |

| Metrica detallada (local) | Base | V24 |
|---|---:|---:|
| Exact-match (tres campos) | 38% | 96% |
| Casos correctos | 19/50 | 48/50 |
| Precision de categoria | 90% | 100% |
| Precision de urgencia | 54% | 96% |
| Precision de escalado humano | 52% | 98% |
| Recall de escalado humano | 95% | 100% |
| Precision de escalado humano | 44% | 95% |
| Cumplimiento solo-JSON | 80% | 100% |
| JSON valido | 100% | 100% |
| Casos estandar | 40% | 97% |
| Casos dificiles | 35% | 95% |

## Requisitos de hardware

- VRAM estimada: el adaptador solo ocupa 0,4 GB, pero requiere cargar el modelo base de 8B. En 4-bit (como en el ejemplo de Unsloth) se necesitan aproximadamente 5-6 GB de VRAM; en 16-bit, alrededor de 16 GB.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para produccion con alta concurrencia; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 o superiores, cargando en 4-bit.
- Opciones de despliegue: Unsloth (documentado por el autor), vLLM o TGI fusionando el adaptador con el base, llama.cpp/Ollama tras conversion a GGUF. El autor solo verifica la descarga y carga del adaptador; la inferencia con el adaptador descargado queda pendiente de verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Triage-NULL | 8B (adaptador LoRA) | 128k (base) | Triaje de atencion al cliente en JSON | llama3.1 | Hugging Face, 21 descargas |
| unsloth/Llama-3.1-8B-Instruct (base) | 8B | 128k | Instrucciones generales | llama3.1 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct (Meta) | 8B | 128k | Instrucciones generales | llama3.1 | Hugging Face, oficial |

No se dispone de comparativas con otros adaptadores de triaje equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una tienda online ficticia malasia; las etiquetas y el prompt de sistema estan fijados y no son configurables sin reentrenar.
- El conjunto de evaluacion es muy pequeno (50 casos) y sus resultados se consultaron durante el desarrollo, lo que puede inflar las metricas reportadas.
- No se configuro perdida de evaluacion durante el entrenamiento; el sobreajuste no puede descartarse solo con las curvas (perdida media 0,0134).
- El rendimiento por idioma no esta establecido de forma independiente; el soporte multilingue se declara pero no se verifica por lengua.
- Riesgo de alucinacion y de generar JSON invalido fuera de distribucion, aunque en la evaluacion local el JSON valido fue del 100%.
- La inferencia con el adaptador descargado no esta verificada por el autor; solo se verifico la descarga y carga.
- Licencia Llama 3.1 Community License: uso comercial permitido con condiciones (atribucion, restricciones de uso, politica de aceptacion); revisar los terminos antes de produccion.
- No apto como modelo generalista: su valor esta en la tarea de triaje; para otras tareas conviene usar el base sin adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/NIKAIDIT/Llama-3.1-8B-Triage-NULL
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
