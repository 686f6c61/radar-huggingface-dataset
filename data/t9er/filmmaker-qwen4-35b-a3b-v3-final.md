# t9er/filmmaker-qwen4-35b-a3b-v3-final

## Resumen

Filmmaker-v3-Ultra es un adaptador LoRA sobre el modelo base Qwen4-35B-A3B, desarrollado por el usuario t9er, especializado en la dirección de cortometrajes y series cortas (short-drama). No es un modelo de propósito general, sino un ajuste fino vertical orientado a la generación de paquetes de dirección cinematográfica completos: guion, ganchos narrativos, storyboard, diseño de óptica y sonido, y prompts nativos para motores de vídeo como Seedance 2.0, Kling, Google Veo y Wan. El adaptador entrena 931M de parámetros sobre un modelo MoE de 36.4B totales con solo 3B activos por token.

El modelo resuelve un problema concreto: los modelos generalistas, incluso con prompts de sistema extensos, producen salidas cinematográficas inconsistentes, con clichés y JSON inválido. Filmmaker-v3-Ultra se entrena con un corpus remasterizado de 193 episodios y técnicas de RL (GSPO, DAPO, Dr.GRPO, RLVR) para producir JSON estrictamente válido con vocabulario técnico de cine. Según la model card, alcanza 96.0/100 en Cinema Craft en Pass@1 single-shot y 12/12 en strict pass con test-time scaling guiado por verificador.

La relevancia actual radica en su enfoque de "director vertical": un modelo pequeño en parámetros activos que compite con modelos frontera equipados con paquetes de habilidades de 5.500 tokens, y que se distribuye con licencia Apache 2.0. El repo ocupa 18.6 GB y acumula 108 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64, alpha=128) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 36.4B (modelo base); 931M entrenables en el adaptador |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 256 expertos y 3B de parámetros activos por token. El LoRA tiene rango 64 y alpha 128, con 931M de parámetros entrenables sobre los 36.4B totales. El entrenamiento combina destilación de dominio sobre corpus cinematográficos reales (MovieSum, Shot2Story, MovieBench, Storyboard20K, Movie101-ZH) con un pipeline de RL en tres fases: DPO+RPO de tres fuentes (loss=0.2775, accuracy=100%, márgenes=+4.469), RLVR con GSPO, DAPO con Clip-Higher (epsilon=0.2, epsilon_high=0.28), Dr.GRPO (scale_rewards=False) y SH-PRM para supervisión a nivel de plano. La innovación destacable es el uso de `reasoning_content` nativo de Qwen4 para auditorías de director dentro de etiquetas think, junto con test-time scaling determinista guiado por un verificador exacto (`validate_director_output` y `reward_director_master_cinema`).

## Capacidades

- Generación de guiones cinematográficos completos con estructura de episodio y ganchos de "Golden-3s".
- Subtexto anti-cliché y eliminación de fórmulas narrativas manidas.
- Biblia de consistencia visual de personajes.
- Storyboard plano a plano con cobertura de anclas visuales.
- Diseño de óptica, cámara y Foley por capas (51.9 términos de lente y 63.7 términos de audio de media en el corpus de entrenamiento).
- Generación de prompts nativos para motores de vídeo: Seedance 2.0, Kling, Google Veo y Wan.
- Salida JSON estricta conforme a `DirectorPackage v1.0`.
- Razonamiento multi-paso dentro de etiquetas think con auditoría de cinco dimensiones (director vs. director de fotografía).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible explícitamente; el flujo es de generación estructurada, no de agencia autónoma.
- Multilingüe limitado a chino e inglés.

## Casos de uso

- Producción de series cortas verticales: el modelo genera un paquete de dirección completo (guion, storyboard, prompts de motor) para un episodio de short-drama en una sola pasada, reduciendo el trabajo manual de preproducción.
- Previsualización de storyboard para anuncios: a partir de un brief, produce planos con escala, movimiento de cámara y transiciones J-cut/L-cut/match-cut, listos para alimentar un motor de vídeo generativo.
- Generación de prompts para Seedance 2.0, Kling, Veo o Wan: el modelo emite prompts nativos por motor, evitando la traducción manual entre plataformas y manteniendo consistencia visual entre planos.
- Rescate de guiones "cringe": la tarea T3 del benchmark está diseñada para reescribir guiones con clichés y subtexto débil en versiones con oficio cinematográfico, útil en reescritura editorial asistida.
- Consistencia de secuelas: la tarea T2 evalúa la coherencia de personajes y mundo entre episodios, aplicable a series con continuidad narrativa y biblia de personajes.
- Revisión de dirección: la tarea T5 (Director Revision) permite iterar sobre un paquete existente con correcciones de óptica, sonido o ritmo, útil en flujos de revisión con equipos de producción.
- Transferencia de estilo de desglose de planos: la tarea T6 permite aplicar el estilo de desglose de una referencia a un guion nuevo, útil para adaptar formatos entre productoras.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 12 episodios no vistos (T1–T6, sin fuga de entrenamiento):

| Sistema | Strict pass | Cinema Craft (/100) | Notas |
|---|---:|---:|---|
| Qwen4-35B-A3B base (raw) | 0/12 | 46.3 | 16 clichés, 0% JSON válido |
| Filmmaker-v1 | 0/12 | 77.0 | 66.7% truncamiento por etiquetas think en texto plano |
| Filmmaker-v2 | 7/12 | 92.1 | 100% cierre JSON, strict mean 83.9% |
| Neon-ZeroShot (frontera) | no disponible | 84.6 | Referencia externa |
| Neon + Skill Pack 5.500 tokens | no disponible | 95.6 | Referencia externa |
| **Filmmaker-v3-Ultra (Pass@1)** | no disponible | **96.0** | Single-shot puro |
| **Filmmaker-v3-Ultra + Verifier TTS** | **12/12 (100%)** | **99.2** | Best-of-N determinista, 5W-1T-0L |

La model card no desglosa MMLU, HumanEval ni GSM8K; los benchmarks son específicos de dominio cinematográfico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un MoE de 36.4B totales con 3B activos requiere cargar todos los pesos del modelo base (no solo el adaptador), lo que en fp16 supone aproximadamente 73 GB y en cuantización de 4 bits unos 18-20 GB.
- GPU recomendadas: la model card menciona entrenamiento en G4 96GB Blackwell; para inferencia se requiere al menos una GPU con memoria suficiente para el modelo base completo.
- Cabe en consumer GPU: no disponible con certeza; un MoE de 36.4B en 4 bits podría caber en GPUs de 24 GB, pero no se confirma en la información.
- Opciones de despliegue: PEFT (librería declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cinema Craft | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Filmmaker-v3-Ultra | 36.4B totales / 3B activos (LoRA 931M) | no disponible | 96.0 (Pass@1) / 99.2 (TTS) | Apache 2.0 | Hugging Face |
| Filmmaker-v2 | 36.4B totales / 3B activos | no disponible | 92.1 | Apache 2.0 | Hugging Face |
| Neon-ZeroShot | no disponible | no disponible | 84.6 | no disponible | no disponible |
| Neon + Skill Pack 5.500 tokens | no disponible | no disponible | 95.6 | no disponible | no disponible |

No se dispone de datos de modelos comparables de propósito general en la información proporcionada; la comparativa se limita a las generaciones previas del mismo autor y a las referencias externas citadas en la model card.

## Limitaciones y advertencias

- Modelo vertical: no es un asistente generalista; su rendimiento fuera del dominio cinematográfico no está evaluado y probablemente sea inferior al del modelo base.
- Idiomas limitados a chino e inglés; no hay soporte declarado de castellano.
- Riesgo de alucinación en detalles técnicos de motores de vídeo (parámetros de Seedance, Kling, Veo, Wan) que pueden quedar obsoletos si los motores cambian sus APIs.
- Los benchmarks son autoinformados por el autor sobre un hold-out de 12 episodios; no hay validación independiente.
- El adaptador requiere cargar el modelo base Qwen4-35B-A3B completo, con el coste de memoria asociado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que puede imponer condiciones adicionales.
- El uso de test-time scaling con verificador requiere implementar `validate_director_output` y `reward_director_master_cinema`, no incluidos como artefactos independientes en la información disponible.
- Sin datos de sesgos; al entrenarse sobre corpus cinematográficos, puede reproducir sesgos de representación de esos datasets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v3-final
- Generación v1: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-final
- Generación v2: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v2-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers citados en la model card (sin enlace directo en la información): GSPO (Qwen Team, jul. 2025), DAPO (mar. 2025), Dr.GRPO (mar. 2025), SH-PRM (nov. 2026), CriPO (2026), STAGE (dic. 2025 / mar. 2026), ShotDirector (dic. 2025), Mind-of-Director (mar. 2026), Verifier-Guided TTS (ago. 2026).
- Repositorios y demos adicionales: no disponibles en la información proporcionada.
