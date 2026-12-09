# Varun95/medical-qwen-lora

## Resumen

MedReason (publicado en Hugging Face como `Varun95/medical-qwen-lora`) es un adaptador LoRA entrenado sobre Qwen2.5-3B-Instruct en cuantización de 4 bits, especializado en razonamiento clínico con trazas de cadena de pensamiento. Lo desarrolla el usuario Varun95 como prototipo de investigación y su objetivo es que, dada una viñeta de paciente, el modelo genere un razonamiento estructurado y a continuación una respuesta clínica concisa. El adaptador se entrenó con QLoRA (rank 16, alpha 16, dropout 0.05) sobre el dataset FreedomIntelligence/medical-o1-reasoning-SFT.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo reproducible de ajuste fino de dominio médico sobre un modelo pequeño (3B) con recursos limitados (entrenamiento en Colab con presupuesto de sesión); por otro, sirve como referencia de buenas prácticas de ingeniería (checkpointing tolerante a fallos, enmascarado de pérdida solo en el asistente, auditoría de fuga de datos). No es un dispositivo médico ni ha sido validado clínicamente.

El adaptador añade 29,9 millones de parámetros entrenables, aproximadamente el 0,97 % del backbone de 3,09 mil millones. El modelo base aporta la ventana de contexto y el soporte multilingüe de Qwen2.5-3B-Instruct, pero el ajuste se realizó únicamente en inglés y para turnos únicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA de bajo rango |
| Parámetros totales | 3,09 mil millones (backbone) + 29,9 millones (adaptador) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantización | Base en 4 bits (bnb-4bit); adaptador en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el backbone se distribuye por separado |
| Método de ajuste | QLoRA, rank 16, alpha 16, dropout 0.05 |
| Dataset de entrenamiento | FreedomIntelligence/medical-o1-reasoning-SFT |
| Tamaño del repositorio | 3,6 GB |
| Estado del entrenamiento | Convergido en época 0,97 con parada temprana |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3,09 mil millones de parámetros. El ajuste utiliza QLoRA: el backbone se mantiene congelado en cuantización de 4 bits y solo se entrenan las ramas de bajo rango, que suman 29,9 millones de parámetros (0,97 % del total). El entrenamiento se realizó con Unsloth y TRL (SFT), con un protocolo de checkpointing tolerante a desconexiones (`hub_strategy="every_save"` con force-push explícito) y un callback que detiene la sesión a los 105 minutos para ajustarse al presupuesto de Colab.

El dataset original se limpió hasta 19.526 ejemplos y se dividió 80/10/10: 15.620 de entrenamiento, 1.952 de validación y 1.954 de test. Se aplicó enmascarado de pérdida solo en las respuestas del asistente mediante etiquetas de generación en el tokenizador, de modo que la pérdida se calcula sobre la traza de razonamiento y la respuesta final, no sobre el prompt. Se realizó una auditoría de fuga de datos con separación estricta y sin solapamiento exacto ni semántico entre particiones. La evolución de la pérdida de validación fue 1,4324 (paso 570), 1,4116 (paso 1.038), 1,3987 (paso 1.529) y 1,3899 (paso 1.900), momento en el que se detuvo el entrenamiento al repuntar la pérdida.

## Capacidades

- Generación de texto con razonamiento clínico estructurado: produce una traza interna delimitada por etiquetas think y después una respuesta clínica concisa.
- Razonamiento diagnóstico diferencial: la model card documenta que el modelo aprende a plantear diagnósticos diferenciales durante el entrenamiento.
- Resumen clínico estructurado a partir de viñetas de paciente.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system, user y assistant.
- Capacidad de cadena de pensamiento explícita separada de la respuesta final, lo que facilita el filtrado programático de la salida.
- Herencia de las capacidades del backbone Qwen2.5-3B-Instruct (generación general, instrucciones), aunque el ajuste está orientado a dominio médico.
- Soporte de tool calling y function calling: no documentado para el adaptador; disponible solo en la medida en que lo herede del backbone.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: limitado al inglés según la model card.
- Visión y audio: no soportados.

## Casos de uso

- **Generación de borradores de razonamiento clínico para revisión humana**: dado un caso sintético o anonimizado, el modelo produce una traza de razonamiento y una respuesta que un profesional puede revisar. Adecuado por su formato de salida separado y su bajo coste computacional.
- **Prototipado de asistentes de documentación clínica**: integrado en pipelines internos para resumir notas de paciente en formato estructurado, siempre con revisión y sin uso en decisiones de atención.
- **Investigación en ajuste fino de dominio**: sirve como referencia reproducible de QLoRA sobre un modelo de 3B con presupuesto de GPU consumer, útil para equipos que quieran replicar el pipeline con sus propios datos.
- **Evaluación de técnicas de enmascarado de pérdida**: el adaptador documenta el uso de etiquetas de generación para calcular pérdida solo en el asistente, un patrón reutilizable en otros proyectos de SFT.
- **Generación de datos sintéticos de razonamiento médico**: el modelo puede producir trazas que, tras filtrado y validación, alimenten otros experimentos de investigación.
- **Docencia y formación en razonamiento clínico**: como herramienta de demostración de cadenas de razonamiento, nunca como fuente de verdad clínica.
- **Pruebas de robustez y detección de alucinaciones**: su tamaño reducido permite ejecutar baterías de evaluación extensas en una sola GPU consumer para medir tasas de invención de hechos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Qwen2.5-3B base | Test sellado de 1.954 filas | Sealed Test Loss | 1,9360 |
| MedReason LoRA | Test sellado de 1.954 filas | Sealed Test Loss | 1,4092 |
| MedReason LoRA | Test sellado de 1.954 filas | Mejora relativa | -0,5268 (27 %) |

Evolución de la pérdida de validación durante el entrenamiento:

| Día / paso | Pérdida de evaluación | Variación |
|---|---|---|
| Día 1 (570) | 1,4324 | línea base |
| Día 2 (1.038) | 1,4116 | -0,0208 |
| Día 3 (1.529) | 1,3987 | -0,0129 |
| Día 4 (1.900) | 1,3899 | -0,0088 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone en 4 bits ocupa aproximadamente 1,8-2,2 GB de pesos; con el adaptador y overhead de activaciones, se estima un rango de 3-4 GB en 4 bits y de 6-7 GB en fp16 para el backbone completo.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son viables. El entrenamiento se realizó en Colab con un presupuesto de 105 minutos por sesión.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Opciones de despliegue: transformers + PEFT (ruta documentada en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el backbone y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedReason (este) | 3,09 B + 29,9 M adaptador | no disponible | Razonamiento clínico con LoRA sobre Qwen2.5-3B | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos médicos de 7B-8B (por ejemplo, variantes de Llama o Mistral ajustadas en dominio) | 7-8 B | variable | Razonamiento clínico | variable según base | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La ventaja principal de este adaptador frente a modelos médicos de mayor tamaño es su huella de memoria y su coste de despliegue; la desventaja es que no se han publicado evaluaciones en conjuntos de referencia clínicos estándar.

## Limitaciones y advertencias

- **No validado clínicamente**: la model card indica explícitamente que es un prototipo de investigación y no un dispositivo médico; no debe usarse para informar la atención al paciente.
- **Supervisión sintética**: las trazas de razonamiento del dataset de entrenamiento son generadas por máquina, lo que puede propagar errores y sesgos del generador original.
- **Alucinación**: el modelo puede inventar hechos clínicos, dosis, interacciones o referencias; toda salida debe contrastarse con guías NICE, OMS o locales.
- **Alcance limitado**: solo inglés y turnos únicos; no está diseñado para conversaciones multi-turno ni para otros idiomas.
- **Licencia**: Apache 2.0 permite uso comercial, pero la ausencia de validación clínica hace desaconsejable cualquier uso en producción sanitaria sin evaluación adicional.
- **Dependencia del backbone**: el adaptador no es autónomo; requiere cargar Qwen2.5-3B-Instruct en 4 bits, lo que añade dependencias de bitsandbytes y PEFT.
- **Sin benchmarks estándar**: solo se reporta pérdida en un test sellado; no hay métricas de exactitud clínica, calibración ni seguridad.
- **Riesgo de sobreajuste al formato**: el modelo puede producir trazas verosímiles pero incorrectas, y la separación por etiquetas think no garantiza corrección factual.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Varun95/medical-qwen-lora)
- [Modelo base: unsloth/Qwen2.5-3B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit)
- [Dataset: FreedomIntelligence/medical-o1-reasoning-SFT](https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT)
- [Qwen2.5-3B-Instruct (modelo original)](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
