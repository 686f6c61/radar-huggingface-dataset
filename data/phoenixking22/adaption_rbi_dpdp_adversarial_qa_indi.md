# PhoenixKing22/adaption_rbi_dpdp_adversarial_qa_indi

## Resumen

`adaption_rbi_dpdp_adversarial_qa_indi` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario PhoenixKing22. El adaptador se ha ajustado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos orientado a preguntas y respuestas adversariales en el dominio de la normativa RBI y la DPDP (Digital Personal Data Protection) de India, con mezcla de contenido financiero y legal.

El modelo resuelve un problema muy concreto: especializar un LLM generalista de 4B parámetros en el dominio regulatorio indio (banca central, protección de datos, fintech) sin necesidad de reentrenar el modelo completo. Es relevante porque los adaptadores LoRA permiten desplegar especializaciones verticales con un coste de almacenamiento muy bajo (0,4 GB de repositorio) y sin modificar los pesos del modelo base.

El adaptador está pensado para escenarios de evaluación de robustez adversarial y consultas regulatorias en inglés e hindi, y se distribuye con licencia "other" (no estándar), lo que obliga a revisar los términos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen/Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | Adaptador guardado en FP32 (sin cuantizacion); entrenado en BF16 mixto |
| Idiomas soportados | Inglés (en), hindi (hi), multilingüe |
| Licencia | other (no estándar; revisar términos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango `lora_r=64` y `lora_alpha=128`, aplicado sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` del modelo base `Qwen/Qwen3.5-4B`. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos entrenables como master weights FP32 y guardando el adaptador en FP32 sin cuantizar.

Hiperparámetros destacados: 4 épocas, `learning_rate=5e-5`, `lr_scheduler_type=cosine` con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.01`, `max_grad_norm=1`, `lora_dropout=0`, `train_on_inputs=false`, `batch_size=max` y 5 evaluaciones intermedias. El conjunto de entrenamiento consta de 902 filas con formato de chat y una distribución de dominios dominada por legal (46%) y personal-finance (18%), con tecnología (6%), how-to (5%), entretenimiento (3%) y el resto de dominios con proporciones muy bajas.

## Capacidades

- Generación de texto en inglés y hindi orientada a consultas regulatorias y financieras.
- Respuesta a preguntas adversariales en el dominio RBI/DPDP (detección de intentos de manipulación, preguntas trampa, robustez frente a prompts maliciosos).
- Razonamiento sobre normativa financiera y de protección de datos de India.
- Capacidad multilingüe limitada a inglés, hindi y mezcla multilingüe según los tags.
- Integración con el ecosistema PEFT/Transformers: el adaptador puede fusionarse con el base mediante `merge_and_unload()`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Evaluación de robustez adversarial en sistemas regulatorios: el adaptador permite generar respuestas controladas frente a preguntas trampa sobre RBI y DPDP, útil para auditar la resistencia de asistentes financieros a jailbreaks y prompts maliciosos.
- Asistencia interna a equipos de compliance en banca india: consultas sobre obligaciones de la DPDP y circulares del RBI en inglés o hindi, con un modelo de 4B desplegable en infraestructura modesta.
- Generación de conjuntos de datos sintéticos adversariales: usar el adaptador para producir pares pregunta-respuesta trampa que alimenten pipelines de red-teaming regulatorio.
- Formación de personal fintech: respuestas explicativas sobre protección de datos personales y requisitos de reporte, con la ventaja de un modelo pequeño y ajustable.
- Clasificación y triaje de consultas regulatorias: el adaptador puede emplearse como primer filtro para distinguir consultas legítimas de intentos de elicitación de información sensible.
- Prototipado rápido de asistentes verticales: al ser un LoRA de 0,4 GB, permite iterar sobre especializaciones regulatorias sin reentrenar el base, integrándose en pipelines de CI/CD de evaluación.
- Investigación académica sobre adaptación eficiente en dominios legales de bajo recurso (902 filas), como referencia reproducible de SFT con LoRA en Qwen3.5-4B.

## Benchmarks y rendimiento

El autor reporta una única métrica de evaluación: win rate frente al modelo base en el dominio "general", con un valor del 37%.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 37% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 37% en general indica que, en esa evaluación concreta, el adaptador pierde frente al base en la mayoría de comparaciones fuera de su dominio objetivo; no hay datos de win rate en el dominio específico RBI/DPDP.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa ~0,4 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-10 GB de VRAM, y en cuantización 4-bit (GGUF/AWQ) puede bajar a ~2,5-3,5 GB. Cifras estimadas, no confirmadas en la ficha.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16 sin cuantizar; RTX 3060/4060 (8-12 GB) para cuantización 4-bit.
- Cabe en GPU consumer: sí, en RTX 3090/4090 en BF16 y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: Transformers + PEFT (con `merge_and_unload()` para fusionar y acelerar), vLLM o TGI tras fusionar el adaptador, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_rbi_dpdp_adversarial_qa_indi (LoRA sobre Qwen3.5-4B) | 4B base + LoRA r=64 | No disponible | Especialización regulatoria RBI/DPDP | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en esta ficha | LLM generalista multilingüe | Según Qwen (no indicada aquí) | Hugging Face |
| Adaptadores LoRA regulatorios comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre adaptadores LoRA comparables en el mismo dominio regulatorio indio; la comparativa se limita al modelo base y a la categoría general de adaptadores PEFT.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (902 filas) y desbalanceado: legal (46%) y personal-finance (18%) concentran la mayor parte, lo que puede provocar sobreajuste y respuestas poco fiables fuera de esos dominios.
- Win rate del 37% frente al base en el dominio general: el adaptador degrada el rendimiento general del modelo base, por lo que no debe usarse como sustituto del base para tareas genéricas.
- Riesgo de alucinación en materia regulatoria: el modelo puede generar referencias normativas inexistentes o desactualizadas; toda salida debe validarse contra fuentes oficiales del RBI y de la DPDP.
- Licencia "other": no es una licencia estándar abierta; es obligatorio revisar los términos del autor y del modelo base antes de cualquier uso comercial o redistribución.
- Idiomas limitados a inglés, hindi y multilingüe según tags; no hay evidencia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la ficha; no debe asumirse una ventana concreta sin consultar la model card del base Qwen3.5-4B.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia comunitaria de uso en producción ni validación independiente.
- El adaptador se guarda en FP32, lo que duplica el espacio frente a FP16/BF16 si se despliega sin fusionar; conviene fusionar con `merge_and_unload()` para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhoenixKing22/adaption_rbi_dpdp_adversarial_qa_indi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption Labs: https://adaptionlabs.ai
