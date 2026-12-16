# shradha2507/adaption_india_student_opportunities

## Resumen

`shradha2507/adaption_india_student_opportunities` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `shradha2507` y el entrenamiento se ha realizado con la herramienta AutoScientist de Adaption Labs mediante ajuste supervisado (SFT) en formato de chat. El adaptador está especializado en contenidos de oportunidades para estudiantes en India, con una distribución de datos dominada por el ámbito laboral-profesional (69%) y el académico-educativo (31%).

El modelo no es un modelo completo, sino un conjunto de pesos LoRA (rango 16, alpha 32) que deben cargarse sobre el modelo base Qwen3.5-2B. El repositorio ocupa aproximadamente 0,1 GB y los pesos del adaptador se guardan en FP32 a partir de los pesos maestros, sin cuantización. Su relevancia es limitada: se trata de un experimento de ajuste fino de nicho con muy pocos datos (815 filas) y sin métricas de rendimiento publicadas más allá de una tasa de victoria del 25% frente al modelo base en el dominio laboral-profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-2B (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, no especificada) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un modelo de 2.000 millones de parámetros. El ajuste se realizó con LoRA de rango 16 y alpha 32, con dropout de 0,05, sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento utilizó SFT en formato de chat con 5 épocas, tamaño de lote 8, tasa de aprendizaje 1,2e-4, scheduler coseno con 0,5 ciclos, warmup del 6%, weight decay de 0,01 y `train_on_inputs` desactivado. La precisión de entrenamiento fue BF16 mixta, con pesos maestros en FP32.

Los datos de entrenamiento consisten en 815 filas adaptadas, con un 69% del dominio laboral-profesional y un 31% del académico-educativo. Se realizaron 5 evaluaciones durante el proceso. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esa distribución por dominio.

## Capacidades

- Generación de texto en inglés orientada a consultas sobre oportunidades para estudiantes en India.
- Respuesta en formato de chat multi-turno, gracias al formato de datos de entrenamiento.
- Especialización en los dominios laboral-profesional y académico-educativo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Orientación sobre becas y programas académicos en India: el adaptador responde a consultas sobre oportunidades educativas gracias a su ajuste en el dominio académico-educativo (31% de los datos).
- Información sobre prácticas y empleo para estudiantes: el modelo puede atender preguntas sobre oportunidades laborales, su dominio principal (69% de los datos).
- Asistente conversacional de nicho en portales educativos: integrado sobre Qwen3.5-2B, puede gestionar conversaciones multi-turno en formato chat para resolver dudas de estudiantes.
- Prototipado rápido de chatbots especializados: al ser un adaptador LoRA ligero (0,1 GB), permite experimentar con ajuste de dominio sin desplegar un modelo completo nuevo.
- Filtrado y resumen de convocatorias: el modelo puede generar resúmenes de oportunidades académicas y profesionales en inglés para su publicación en boletines.
- Base para ajuste adicional: el adaptador sirve como punto de partida para experimentos de fine-tuning continuado en el mismo dominio con más datos.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| career-workplace | 25% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es una tasa de victoria del 25% frente al modelo base en el dominio laboral-profesional, evaluada sobre un conjunto de test retenido y un conjunto específico de dominio. No se reportan métricas para el dominio académico-educativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Qwen3.5-2B. Un modelo de 2B en FP16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 2 GB.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, cabría en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí, al tratarse de un modelo base de 2B; el adaptador añade un tamaño mínimo (0,1 GB).
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `peft` y `accelerate`, fusionando el adaptador con `merge_and_unload()`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el adaptador se apoya en Qwen3.5-2B, pero no se aportan métricas que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 815 filas, lo que limita su generalización fuera del dominio específico.
- La tasa de victoria frente al modelo base es del 25% en el dominio laboral-profesional, lo que indica una mejora limitada y no documentada en el dominio académico.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La licencia es "other", sin detalle de restricciones para uso comercial; es necesario consultar los términos completos antes de desplegarlo en producción.
- No se documentan evaluaciones de sesgo, alucinación ni robustez.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen3.5-2B y fusionar los pesos; no es un modelo autónomo.
- No se especifica la longitud de contexto efectiva del adaptador ni del modelo base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shradha2507/adaption_india_student_opportunities
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
