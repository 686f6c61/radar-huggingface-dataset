# RodrigoFlorencio/DoctorLM-Saude-PTBR-Qwen3-8B-LoRA

## Resumen

DoctorLM-Saude-PTBR-Qwen3-8B-LoRA es un adaptador LoRA sobre el modelo base Qwen3-8B-Base, desarrollado por Rodrigo Florencio (GenSearch Me, PECE-USP), especializado en generar respuestas de salud en portugués de Brasil. Dado el texto de una pregunta de un paciente, el modelo produce una respuesta con el estilo de los profesionales sanitarios del corpus de entrenamiento: tono acogedor, avisos de responsabilidad y derivación adecuada. Es el espejo del modelo UserLM-for-health-PTBR, que genera la pregunta del paciente; juntos permiten simular diálogos completos.

El adaptador se entrenó mediante SFT con 103.825 pares pregunta-respuesta del dataset duvidas-saude-ptbr, tras aplicar un filtrado de spam que eliminó 16.104 respuestas por promoción, URL o teleconsulta, y unas 4.900 por ser demasiado cortas. El entrenamiento usó LoRA con rango 32 sobre las proyecciones q/k/v/o/gate/up/down, una sola época (1.454 pasos, batch efectivo 64, secuencia 768) y una tasa de aprendizaje de 2e-4 con scheduler cosine.

El modelo es relevante como ejemplo de adaptación de bajo coste (unas 12 horas en una GPU a10g-large) de un modelo base de 8B a un dominio sanitario muy concreto en un idioma específico. No es una herramienta clínica: simula la respuesta de un médico en un portal público y requiere un postprocesado obligatorio para eliminar posibles nombres reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-8B-Base) |
| Parametros totales | 8B (modelo base) + adaptador LoRA r=32 sobre q/k/v/o/gate/up/down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estándar de Qwen3) |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B-Base en bf16 con atención sdpa. El método es LoRA con rango 32 y alpha 32 sobre las matrices q, k, v, o, gate, up y down, entrenado con TRL 1.17.1 y la opción `completion_only_loss`, de modo que la pérdida se calcula únicamente sobre la respuesta y no sobre la pregunta. Se realizó una sola época de 1.454 pasos con batch efectivo 64 y longitud de secuencia 768, tasa de aprendizaje 2e-4 con scheduler cosine y 40 pasos de warmup, en una GPU a10g-large durante aproximadamente 12 horas.

El corpus de entrenamiento son 103.825 pares pregunta-respuesta de duvidas-saude-ptbr, con filtrado de spam previo. La evaluación reportada es eval_loss de 1,796 en la época 1 (frente a 2,41 en la prueba inicial) y una precisión de token del 60%. Además, se realizó una evaluación de diálogo simulado en la que UserLM genera la pregunta y DoctorLM la respuesta, con un 73% de aprobados (8 de 11) en revisión humana. El uso previsto requiere añadir el prefijo de etiquetas think al prompt del asistente, siguiendo el template de Qwen3.

## Capacidades

- Generación de respuestas de salud en portugués de Brasil con tono acogedor y estilo de profesional sanitario.
- Inclusión de avisos de responsabilidad y derivación a especialista en las respuestas generadas.
- Conversión de preguntas de paciente en respuestas estructuradas dentro del dominio sanitario.
- Funcionamiento como componente de un sistema de simulación de diálogos junto a UserLM-for-health-PTBR.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el objetivo del adaptador).
- Capacidades multilingües: limitadas al portugués; no se reporta soporte de otros idiomas.
- Capacidades especiales: no se reportan modos de visión, audio ni thinking más allá del prefijo de etiquetas think heredado del template de Qwen3.

## Casos de uso

- Simulación de diálogos sanitarios para investigación: combinado con UserLM-for-health-PTBR, permite generar conversaciones completas pregunta-respuesta para estudiar estilos de comunicación médica en portugués.
- Generación de datos sintéticos de salud en portugués: el adaptador puede producir respuestas de referencia que, tras el filtrado de firmas y la revisión humana, sirvan para ampliar corpus de entrenamiento o evaluación.
- Evaluación de sistemas de atención al paciente: usar las respuestas generadas como línea base para comparar con otros modelos o con respuestas reales de profesionales.
- Prototipado de portales de dudas de salud: el modelo reproduce el registro de un médico respondiendo en un portal público, útil para maquetas y pruebas de experiencia de usuario.
- Investigación sobre sesgos y estilo en comunicación sanitaria: al estar entrenado sobre respuestas reales filtradas, permite analizar patrones de tono, derivación y avisos legales.
- Docencia y formación: generar ejemplos de respuestas bien estructuradas para talleres sobre comunicación en salud, siempre con revisión experta y sin uso clínico real.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| eval_loss (epoca 1) | 1,796 |
| eval_loss (smoke test) | 2,41 |
| Precision de token | 60% |
| Dialogo simulado aprobado (revision humana) | 8/11 (73%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeño (repo de 6,3 GB, que incluye los pesos del adaptador y artefactos); requiere cargar el modelo base Qwen3-8B-Base en bf16, lo que supone aproximadamente 16 GB de VRAM solo para los pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con margen para el contexto; una RTX 4090 (24 GB) puede alojar el modelo base en bf16 de forma ajustada.
- En GPUs de consumo con menos VRAM (RTX 3090, 4080, 4070) es necesario cuantizar el modelo base (por ejemplo, 8 bits o 4 bits) antes de aplicar el adaptador.
- El entrenamiento reportado se realizó en una única a10g-large (24 GB) durante unas 12 horas, lo que indica que el ajuste LoRA es viable en hardware de gama media-alta.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM y TGI para servir el modelo fusionado, llama.cpp/Ollama si se convierte a GGUF tras fusionar el adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoctorLM-Saude-PTBR-Qwen3-8B-LoRA | 8B + LoRA | no disponible | Salud en portugués (respuestas) | Apache 2.0 | Hugging Face, 138 descargas |
| UserLM-for-health-PTBR-Qwen3-8B-LoRA | 8B + LoRA | no disponible | Salud en portugués (preguntas) | no disponible | Hugging Face (mismo autor) |
| Qwen3-8B-Base | 8B | no disponible | Propósito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos sanitarios en portugués en la informacion proporcionada.

## Limitaciones y advertencias

- No es orientación médica real ni herramienta clínica: simula la respuesta de un médico en un portal público y no debe usarse para decisiones de salud.
- Riesgo de generar nombres reales: el entrenamiento precede a la auditoría de PII del dataset (17/11/2026) y el corpus contenía firmas "Dr./Dra. + nombre" en aproximadamente el 2% de las respuestas. Toda salida debe pasar por la función `limpar_assinaturas()` antes de usarse en datasets, demos o productos.
- Alrededor del 27% de las respuestas resultan genéricas o evasivas, según la propia evaluación del autor, porque el corpus incluye respuestas cortas reales del tipo "consulte a un ginecólogo".
- Puede repetir el inicio de la pregunta en la respuesta de forma ocasional.
- Sensible al balance del entrenamiento; el autor planea una versión v2 con filtro de entrenamiento estricto.
- Idioma limitado al portugués; no se reporta rendimiento en otros idiomas.
- Riesgo de alucinación en contenido sanitario, agravado por el dominio sensible.
- Requiere el prefijo de etiquetas think en el prompt del asistente según el template de Qwen3; un uso incorrecto del template degrada la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor solicita crédito si el modelo o sus derivados resultan útiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RodrigoFlorencio/DoctorLM-Saude-PTBR-Qwen3-8B-LoRA
- Modelo espejo UserLM: https://huggingface.co/RodrigoFlorencio/UserLM-for-health-PTBR-Qwen3-8B-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/RodrigoFlorencio/duvidas-saude-ptbr
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- LinkedIn del autor: https://www.linkedin.com/in/rodrigoflorencio/
- GenSearch Me: https://www.gensearch.me/
