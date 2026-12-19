# VeechuBorota/adaption_indian_insurance_voicebot_sf

## Resumen

`adaption_indian_insurance_voicebot_sf` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. El adaptador ha sido generado por la plataforma AutoScientist de Adaption Labs con el objetivo declarado de especializar el modelo base en el dominio de seguros indios y flujos conversacionales de tipo voicebot.

El artefacto publicado no es un modelo completo, sino un conjunto de pesos LoRA (r=64, alpha=128) que deben fusionarse con el checkpoint base para su uso en inferencia. El repositorio ocupa aproximadamente 0,5 GB y los pesos del adaptador se guardan en FP32 a partir de los pesos maestros, sin cuantización. La relevancia de esta ficha es limitada: se trata de un experimento de ajuste con 0 descargas y 0 likes, sin benchmarks públicos ni pipeline declarado, por lo que debe evaluarse como una prueba de concepto más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32; el modelo base admite las cuantizaciones soportadas por Qwen3-4B-Base (no detalladas en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (no se especifican terminos concretos) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere fusion con el base para inferencia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only denso de 4B parámetros. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos entrenables LoRA como maestros FP32 y exportando el adaptador en FP32 sin cuantizar. Los hiperparámetros registrados en la configuración de AutoScientist son: LoRA con r=64, alpha=128, dropout=0, módulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`; 4 épocas, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max_grad_norm 1 y `train_on_inputs=false`. El formato de datos es de chat.

El conjunto de entrenamiento consta de 19.546 filas de datos adaptados con la siguiente distribución por dominio: corporate-business (30%), personal-finance (25%), legal (9%), medical (9%), how-to (7%), writing-editing-communication (5%), science (4%), code (4%), math (2%), technology (2%), academic-education (2%) y language (1%). No se detalla la composición del dataset `indian_insurance_voicebot_sft` ni si hubo etapas de RLHF o DPO posteriores al SFT. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto específico de dominio para medir generalización.

## Capacidades

- Generación de texto en inglés con el estilo conversacional aprendido del dataset de seguros indios.
- Ajuste de dominio orientado a flujos de voicebot y atención al cliente en el sector asegurador.
- Razonamiento y conocimiento general heredados del modelo base Qwen3-4B-Base.
- Capacidad de seguir instrucciones en formato de chat (el adaptador se entrenó con `data_format: chat`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente en seguros: el adaptador está ajustado sobre datos de voicebot de seguros indios, por lo que puede gestionar diálogos multi-turno de consulta de pólizas, siniestros y coberturas en inglés, siempre que se fusione con el modelo base y se despliegue con un front-end de voz.
- Clasificación y enrutado de consultas: puede utilizarse para etiquetar intenciones en conversaciones de seguros (reclamaciones, renovaciones, cancelaciones) aprovechando el ajuste de dominio sobre corporate-business y personal-finance.
- Generación de respuestas de soporte para agentes humanos: el modelo puede redactar borradores de respuesta a partir de transcripciones, reduciendo el tiempo de respuesta en centros de contacto.
- Prototipado de asistentes financieros: dado el peso del dominio personal-finance (25%) en el dataset, sirve para experimentar con asistentes de finanzas personales en inglés antes de invertir en un ajuste más profundo.
- Evaluación de pipelines de PEFT: el repositorio incluye la configuración completa de AutoScientist y el script de fusión con `merge_and_unload()`, por lo que es útil como referencia reproducible para experimentos de LoRA sobre Qwen3-4B.
- Investigación sobre especialización de dominio: permite estudiar el efecto de un adaptador LoRA de r=64 sobre un modelo base de 4B en un dominio vertical concreto, comparando win rate frente al base (70% en el dominio general según la model card).
- Fine-tuning incremental: al ser un adaptador PEFT, puede cargarse junto con el base en entornos con VRAM limitada y combinarse con otros adaptadores para experimentar con composición de dominios.

## Benchmarks y rendimiento

La model card reporta únicamente una métrica de win rate frente al modelo base:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 70% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se detallan el tamaño del conjunto de evaluación, la metodología de comparación ni el intervalo de confianza de la métrica de win rate.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA añade una sobrecarga mínima (el repositorio completo ocupa 0,5 GB).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en BF16 sin cuantizar; RTX 3090 o RTX 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador), vLLM (tras fusionar los pesos), llama.cpp y Ollama (tras convertir el modelo fusionado a GGUF), TGI (tras fusionar).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_insurance_voicebot_sf | 4B (base) + LoRA | No disponible | Win rate 70% vs. base en dominio general | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible | Modelo base de referencia | No disponible en la ficha | Hugging Face |
| Adaptadores LoRA de dominio sobre Qwen3-4B | 4B (base) + LoRA | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (adaptadores LoRA de dominio sobre modelos de 4B). La única referencia objetiva es el win rate del 70% frente al modelo base en el dominio general.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento sobre un dataset de seguros indios puede introducir sesgos geográficos, culturales y de dominio en las respuestas.
- Riesgo de alucinación: al ser un ajuste SFT sobre un modelo de 4B sin etapas de RLHF o DPO documentadas, el riesgo de alucinación en consultas fuera del dominio de entrenamiento es elevado.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés (`en`); no se garantiza soporte para hindi u otros idiomas indios pese al nombre del repositorio. La longitud de contexto no está documentada en la ficha.
- Restricciones de licencia: la licencia es `other` sin términos explícitos en la model card; es imprescindible revisar la licencia del modelo base Qwen3-4B-Base y los términos de Adaption Labs antes de cualquier uso comercial.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no declara pipeline y no incluye benchmarks estándar; debe tratarse como un experimento de investigación. La evaluación se limita a un win rate del 70% sin metodología detallada. El adaptador requiere fusión con el modelo base antes de su despliegue y no se ha validado en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeechuBorota/adaption_indian_insurance_voicebot_sf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption Labs: https://adaptionlabs.ai
- Dataset de entrenamiento: `indian_insurance_voicebot_sft` (referenciado en la model card, sin enlace directo disponible)
