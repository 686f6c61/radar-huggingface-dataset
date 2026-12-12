# sandeep123/stride-qwen3-4b-stabilized-2048-grpo-20260916

## Resumen

STRIDE-Qwen3-4B-Stabilized-2048-GRPO es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo preentrenado desde cero, sino de un experimento de aprendizaje por refuerzo (GRPO) orientado a mejorar el razonamiento matemático en modo no-thinking, es decir, con la generación de cadenas de pensamiento desactivada explícitamente mediante `enable_thinking=False`.

El adaptador se entrena sobre un split de 2.048 preguntas matemáticas, con un batch global de 64 prompts y ocho rollouts por prompt (512 respuestas por actualización), lo que da 32 actualizaciones por época y 128 actualizaciones planificadas en cuatro épocas. La longitud máxima de contexto prompt+respuesta se fija en 8.192 tokens y la semilla aleatoria es 42. La innovación principal es la incorporación de un esquema de estabilización con learning rate bajo, warmup lineal y penalización KL, en lugar del bonus de diversidad STRIDE de experimentos anteriores.

El repositorio publica cada adaptador de actualización del optimizador, incluido el adaptador cero (sin entrenar), junto con metadatos, manifiestos SHA256 y copias de reanudación completas en `latest-resume/`. Es relevante ahora porque documenta de forma reproducible un pipeline de RL sobre un modelo pequeño (4B) con foco en matemáticas y sin modo thinking, un área activa de investigación aplicada a modelos compactos desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 sobre q/k/v/o y gate/up/down |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt+respuesta durante el entrenamiento); contexto del modelo base no especificado en la información disponible |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en bf16; no se listan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT), con tokenizer y chat template incluidos por checkpoint |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0 y sin bias, dirigido a los módulos de proyección q/k/v/o y gate/up/down. El entrenamiento usa GRPO con corrección de respuesta estandarizada por grupo, sin bonus de diversidad STRIDE (el alpha STRIDE configurado es 1, independiente del alpha LoRA 32).

El esquema de estabilización incluye un learning rate pico de 2e-5 con 10 actualizaciones de warmup lineal (la actualización 1 usa 2e-6 y la 10 alcanza 2e-5) seguido de learning rate constante, y un coeficiente KL de 0.01 que penaliza la deriva respecto a la política base congelada usando el estimador k3 sobre tokens muestreados. El KL se agrega sobre el mismo denominador global de tokens generados que la pérdida de política. Se trata de la implementación original de GRPO con k3, sin corrección de ratio de importancia, por lo que el autor no reclama un gradiente exacto e insesgado de KL inversa. El entrenamiento se planifica a 4 épocas sobre 2.048 preguntas, con 8 rollouts por prompt y 512 respuestas por actualización, y el contexto prompt+respuesta se limita a 8.192 tokens.

## Capacidades

- Generación de texto y razonamiento matemático en modo no-thinking (sin cadenas de pensamiento explícitas).
- Resolución de problemas matemáticos con respuesta final verificable; el autor advierte que una respuesta final correcta no verifica cada paso intermedio de la prueba.
- Entrenamiento con RL (GRPO) orientado a mejorar la precisión de respuestas finales en matemáticas.
- Compatible con el chat template de Qwen3, requiriendo `enable_thinking=False` explícito en inferencia.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-4B-Instruct-2507, no verificado específicamente en este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.

## Casos de uso

- Evaluación de técnicas de RL: el repositorio publica todos los adaptadores de actualización del optimizador, lo que permite estudiar la evolución del modelo paso a paso en experimentos de GRPO con estabilización KL.
- Investigación en razonamiento matemático sin thinking: útil para comparar el rendimiento de un modelo 4B en modo no-thinking frente a variantes con cadenas de pensamiento, usando el split de 2.048 preguntas como referencia.
- Reproducibilidad de experimentos: los manifiestos SHA256, el contrato científico y las copias de reanudación en `latest-resume/` permiten reproducir exactamente el entrenamiento con la misma topología de cuatro learners.
- Fine-tuning adicional sobre el adaptador: al ser un adaptador PEFT portable, se puede cargar con `is_trainable=True` para continuar el entrenamiento con un optimizador nuevo.
- Despliegue en hardware modesto: al partir de un modelo de 4B en bf16, cabe en GPUs de consumo con suficiente VRAM, lo que facilita prototipos de asistentes matemáticos locales.
- Estudio de estabilidad de GRPO: el esquema de learning rate bajo, warmup y KL permite analizar la varianza y la deriva de política en entrenamientos de RL con presupuesto limitado (128 actualizaciones planificadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realiza ninguna afirmación de evaluación o superioridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA añade una sobrecarga mínima (rango 16 sobre proyecciones).
- GPU recomendadas: A100, H100, L40S para entrenamiento y evaluación a escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits, y en 24 GB en bf16 sin cuantizar.
- Opciones de despliegue: transformers + PEFT (como se documenta en la model card), vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp/Ollama requerirían conversión a GGUF, no documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STRIDE-Qwen3-4B-Stabilized-2048-GRPO | 4B + LoRA r16 | 8.192 (entrenamiento) | GRPO matemático no-thinking | No disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la información | Instruct generalista | No disponible en la información | Hugging Face (modelo base) |
| Variantes STRIDE anteriores | 4B + LoRA | No disponible | GRPO con bonus de diversidad STRIDE | No disponible | Referenciadas en la model card, sin datos de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor no reclama ninguna mejora de rendimiento ni superioridad frente al modelo base; la efectividad del esquema de estabilización no está establecida.
- Una respuesta final correcta no verifica cada paso intermedio de la prueba matemática.
- El adaptador está entrenado exclusivamente en modo no-thinking; usarlo con el modo thinking activado puede degradar el comportamiento esperado.
- Es necesario pasar `enable_thinking=False` explícitamente en inferencia, especialmente con plantillas de Qwen3 cuyo valor por defecto activa el thinking.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no están documentados; el comportamiento multilingüe no está verificado.
- El repositorio no incluye el código de entrenamiento, las preguntas de entrenamiento ni los rollouts, lo que limita la auditoría completa del dataset.
- La reanudación exacta del entrenamiento requiere los ficheros de estado del optimizador y RNG en `latest-resume/`, la misma topología de cuatro learners y el mismo entorno; extender el plan más allá de cuatro épocas requiere `--allow-epoch-extension`.
- Riesgo de sesgos y alucinaciones inherente al modelo base, no evaluado en este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-grpo-20260916
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revisión fijada del modelo base: cdbee75f17c01a7cc42f958dc650907174af0554
- Carpeta de reanudación: `latest-resume/` dentro del repositorio (incluye RESUME.md)
- Índice de checkpoints: `checkpoint_index.json` dentro del repositorio
