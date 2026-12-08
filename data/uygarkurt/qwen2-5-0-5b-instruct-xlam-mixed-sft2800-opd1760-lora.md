# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd1760-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd1760-lora es un adaptador LoRA desarrollado por Uygar Kurt que se monta sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador especializa un modelo muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se entrena en dos fases: primero 2.800 actualizaciones de supervised fine-tuning (SFT) y despues 1.760 actualizaciones de on-policy distillation (OPD) usando Qwen/Qwen2.5-3B-Instruct como profesor congelado.

El interes del modelo no reside en su rendimiento bruto, sino en su enfoque metodologico: demuestra que es posible especializar un modelo diminuto en una tarea concreta (function calling) en aproximadamente una hora de entrenamiento en una GPU de consumo, partiendo de un dataset mixto de tool calling (uygarkurt/xlam-tool-calling-mixed). El adaptador es de tipo PEFT/LoRA y se distribuye como pesos safetensors, no como modelo completo.

La relevancia actual viene de su uso como pieza de investigacion reproducible: el autor publica el dataset, el framework de entrenamiento (Post-Training Lab) y un articulo en Research Square. No obstante, los resultados de evaluacion muestran un comportamiento muy desigual: mejora en BFCL single-turn (51,76% a 56,61%) pero degrada notablemente en exactitud de tool call xLAM (75,88% a 68,97%) y, sobre todo, en la tasa de irrelevancia (58,83% a 10,07%), lo que indica un sesgo severo hacia invocar herramientas incluso cuando no procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) + adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango bajo, numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct; el limite de prompt usado en evaluacion fue 640 tokens) |
| Tipos de cuantizacion | no disponible en la model card; al ser LoRA sobre Qwen2.5 es compatible con cuantizaciones del base (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar, RoPE y capas de atención agrupada (GQA) propias de la familia Qwen2.5. El adaptador LoRA modifica las proyecciones del modelo base con matrices de bajo rango; no se especifica en la model card el rango, el alpha ni las capas objetivo del adaptador.

El entrenamiento se realizó en dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera consistió en 2.800 actualizaciones de SFT (0,4 horas). La segunda continuó ese adaptador con 1.760 actualizaciones de on-policy distillation (0,6 horas), donde el estudiante (0,5B) genera sus propias respuestas y aprende de las distribuciones de probabilidad token a token del profesor congelado Qwen2.5-3B-Instruct. El objetivo declarado es doble: tool calling estructurado y abstención ante herramientas irrelevantes. El tiempo total de entrenamiento reportado es de 1,0 hora, excluyendo carga de modelo, preparación de datos y evaluación externa. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: generación de llamadas a funciones en formato estructurado, entrenado específicamente sobre el dataset xLAM mixto.
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando la consulta no encaja con las herramientas ofrecidas (aunque los resultados de evaluación muestran que esta capacidad es débil, ver sección de benchmarks).
- Razonamiento básico y matemáticas: heredado del base, con rendimiento limitado por el tamaño (MMLU ~39,8%, MATH-500 ~17,4%).
- Seguimiento de instrucciones: capacidad básica (IFEval ~28,3% en prompt-level strict accuracy).
- Capacidades multilingües: solo inglés declarado; el base Qwen2.5 soporta más idiomas, pero el adaptador no fue entrenado para ellos.
- No se declara soporte de visión, audio ni modo thinking.

## Casos de uso

- Prototipado rápido de agentes con tool calling: el adaptador permite experimentar con function calling estructurado en una GPU de consumo en minutos, ideal para validar pipelines de agentes antes de escalar a modelos mayores.
- Investigación sobre on-policy distillation: sirve como caso reproducible para estudiar cómo la OPD afecta a un modelo pequeño frente a SFT puro, con métricas publicadas y dataset abierto.
- Docencia y formación: ejemplo didáctico de fine-tuning LoRA de bajo coste con framework abierto (Post-Training Lab), útil en cursos de post-entrenamiento.
- Evaluación de abstención en herramientas: aunque el rendimiento es bajo, el modelo es útil para estudiar el fenómeno de sobre-invocación de herramientas en modelos pequeños.
- Componente de router ligero: en arquitecturas multi-agente, podría usarse como clasificador barato de intención para decidir si se invoca una herramienta, siempre que se valide su tasa de falsos positivos.
- Experimentación con cuantización: al ser LoRA sobre Qwen2.5-0.5B, permite probar despliegues en CPU o GPUs integradas con llama.cpp/Ollama fusionando el adaptador con el base.
- Benchmark de referencia para comparar estrategias de post-entrenamiento en modelos sub-1B.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes; evaluaciones propias con scripts de Post-Training Lab):

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT starting adapter | SFT 2.800 | 39,80 | 18,40 | 29,57 | 75,88 | 95,76 | 51,76 | 83,33 | 58,83 | 0,4 |
| SFT + OPD (este adaptador) | OPD 1.760 | 39,82 | 17,40 | 28,28 | 68,97 | 87,47 | 56,61 | 100,00 | 10,07 | 1,0 |

Notas: xLAM ETC es exactitud exacta de tool call; xLAM FNA es exactitud de nombre de función. La evaluación xLAM usa el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el límite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa prompt-level strict accuracy. No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 1 GB; el adaptador LoRA añade unos pocos MB. En 4-bit (GGUF Q4_K_M) el modelo completo ronda los 400 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; funciona en GPUs integradas y CPU.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU modernas.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (fusionando el adaptador), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (con soporte PEFT).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | 32.768 | Sí (especializado) | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Parcial (nativo limitado) | Apache 2.0 (según el base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Sí (nativo) | Apache 2.0 (según el base) | Hugging Face |
| uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora (SFT previo) | 0,5B | 32.768 | Sí (SFT) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la comparación se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Degradación en abstención: la tasa de irrelevancia cae del 58,83% al 10,07% tras la OPD, lo que indica que el modelo tiende a invocar herramientas aunque no proceda. Es un riesgo serio en producción.
- Degradación en exactitud de tool call: xLAM ETC baja de 75,88% a 68,97% y xLAM FNA de 95,76% a 87,47% tras la OPD.
- Rendimiento general bajo: MMLU ~39,8%, MATH-500 ~17,4% e IFEval ~28,3%, propios de un modelo de 0,5B; no apto para tareas de razonamiento complejo.
- Solo inglés declarado; el adaptador no fue entrenado para otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar al autor y la licencia del base Qwen2.5 (Apache 2.0).
- Evaluaciones con scripts propios del autor y límite de prompt de 640 tokens; 743 ejemplos omitidos, lo que puede sesgar los resultados.
- Riesgo de alucinación inherente al tamaño del modelo y a la especialización estrecha.
- Es un adaptador de investigación, no un modelo listo para producción; requiere validación exhaustiva antes de desplegar.
- No se documentan sesgos específicos, pero hereda los del base Qwen2.5-0.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd1760-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Framework de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Artículo: https://doi.org/10.21203/rs.3.rs-11540864/v1
