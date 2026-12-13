# SheetalKumari14/adaption_civicsakhi_civic_issues

## Resumen

`adaption_civicsakhi_civic_issues` es un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`. Lo desarrolla el usuario SheetalKumari14 utilizando AutoScientist, la herramienta de entrenamiento de Adaption Labs. El adaptador especializa al modelo base en el dominio de gobernanza y asuntos cívicos, a partir de un conjunto de datos denominado `civicsakhi_civic_issues` de 19.123 filas.

El modelo hereda la arquitectura Mixture of Experts (MoE) de Mixtral-8x7B: 46.700 millones de parámetros totales con aproximadamente 12.900 millones activos por token. El adaptador en sí es ligero (0,1 GB en el repositorio) y se aplica sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 32 y alpha 64.

Su relevancia es limitada: se trata de un adaptador de nicho, sin descargas ni validación externa, orientado a un caso de uso muy concreto (consultas cívicas y de gobernanza) y con licencia "other" que exige revisar los términos del modelo base. No es un modelo de propósito general ni compite con alternativas publicadas; es un ejemplo de especialización mediante LoRA sobre un MoE de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) sobre Mixtral-8x7B; adaptador LoRA (PEFT) |
| Parámetros totales | 46,7B (modelo base); adaptador LoRA de ~0,1 GB |
| Parámetros activos | ~12,9B por token (modelo base Mixtral-8x7B, dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer MoE con 8 expertos por capa y enrutamiento top-2. El entrenamiento se realizó con SFT en formato chat mediante AutoScientist de Adaption Labs, con los siguientes hiperparámetros: LoRA r=32, alpha=64, dropout=0, módulos entrenables `q_proj,k_proj,v_proj,o_proj`, 3 épocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,05, max grad norm 1 y `train_on_inputs=false`.

El conjunto de datos de entrenamiento consta de 19.123 filas con una distribución de dominios muy sesgada hacia gobernanza (46%), seguida de writing-editing-communication (10%), language (6%), legal (5%), corporate-business (5%), technology (5%) y porcentajes menores (2% o menos) en code, math, culture, medical, personal-growth, academic-education, personal-finance, science, how-to y otros. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La model card menciona evaluación sobre un conjunto de test retenido in-distribution y otro específico de dominio, pero solo reporta un win rate general del 82% frente al modelo base.

## Capacidades

- Generación de texto y respuesta conversacional en formato chat (heredadas del modelo base).
- Especialización en contenido de gobernanza y asuntos cívicos, dominio dominante del dataset de entrenamiento.
- Soporte de conversaciones multi-turno mediante el formato de mensajes de Mixtral Instruct.
- Capacidad de razonamiento y código heredada del modelo base, aunque el adaptador no la refuerza (solo 2% de datos de código y 2% de matemáticas).
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia en consultas cívicas y administrativas: el adaptador está entrenado mayoritariamente con datos de gobernanza (46%), por lo que puede responder preguntas sobre trámites, normativa local y participación ciudadana en inglés.
- Atención al ciudadano en portales gubernamentales: puede gestionar conversaciones multi-turno sobre problemas cívicos concretos, aprovechando el formato chat del modelo base.
- Redacción de comunicaciones institucionales: el 10% de datos de writing-editing-communication permite generar borradores de comunicados, respuestas formales y textos administrativos.
- Apoyo en consultas legales básicas: con un 5% de datos legales, puede orientar sobre terminología y estructura de documentos, siempre con revisión humana.
- Clasificación y resumen de incidencias cívicas: útil para etiquetar o resumir reportes de problemas comunitarios en pipelines de procesamiento por lotes.
- Prototipado rápido de asistentes especializados: al ser un adaptador LoRA, se puede cargar y fusionar con el modelo base en pocos minutos para experimentar con dominios de gobernanza sin reentrenar el MoE completo.
- Investigación en especialización mediante LoRA sobre MoE: sirve como referencia metodológica para estudiar cómo un adaptador de rango 32 sobre las proyecciones de atención modifica el comportamiento de un modelo de 46,7B.

## Benchmarks y rendimiento

La model card solo reporta una métrica de win rate frente al modelo base en el dominio general:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 82% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La imagen `win-rates.png` y `training-metrics.png` se mencionan pero no se aportan sus valores numéricos.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,1 GB, pero requiere cargar el modelo base Mixtral-8x7B (46,7B parámetros).
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 90-100 GB (pesos del modelo base más overhead).
- VRAM estimada con cuantización de 4 bits: aproximadamente 25-30 GB (no confirmado en la model card; estimación basada en el tamaño del modelo base).
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPU con suficiente VRAM agregada.
- En GPU de consumo: posible con cuantización agresiva (4 bits) en tarjetas de 24 GB como la RTX 4090, aunque con riesgo de desbordamiento por el tamaño del MoE; no confirmado.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de la model card, con `merge_and_unload`), vLLM, TGI o llama.cpp si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_civicsakhi_civic_issues | 46,7B (MoE) + LoRA | no disponible | other | Hugging Face (0 descargas) | Adaptador de nicho sobre Mixtral |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B (MoE) | 32k (dato del modelo base, no confirmado en esta ficha) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base generalista |
| Adaptadores LoRA de dominio público sobre Mixtral | variable | variable | variable | Hugging Face | Alternativas de especialización similares |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas concretas; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos del modelo base (Mixtral-8x7B-Instruct-v0.1) y del adaptador antes de cualquier uso comercial.
- El adaptador está entrenado solo en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Fuerte sesgo de dominio hacia gobernanza (46% de los datos); el rendimiento en otras áreas puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente al modelo base, agravado en un dominio sensible como asuntos cívicos y legales.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes); no hay evidencia externa de calidad.
- La evaluación reportada es un único win rate del 82% en dominio general, sin desglose por tarea ni comparación con benchmarks estándar.
- El adaptador solo modifica las proyecciones de atención; no se ajustan las capas MLP ni el enrutador de expertos del MoE.
- No se documentan restricciones de contexto ni latencia; el despliegue requiere hardware de gama alta por el tamaño del modelo base.
- Uso en producción no recomendado sin una evaluación propia y revisión humana en dominios legales o administrativos.

## Enlaces

- Hugging Face: https://huggingface.co/SheetalKumari14/adaption_civicsakhi_civic_issues
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
