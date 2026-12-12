# Rumiii/Muse-Glimmer-30B-FinanceIND

## Resumen

Muse-Glimmer-30B-FinanceIND es un ajuste fino (fine-tuning) del modelo multimodal Muse Glimmer 30B de Meta, especializado en asistencia financiera personal para el mercado indio. Lo desarrolla el usuario Rumiii y está publicado en Hugging Face con licencia Apache 2.0. Resuelve un problema concreto: adaptar un modelo generalista de 29.776 millones de parámetros a un dominio vertical muy específico (SIPs, planificación fiscal india, préstamos y EMIs, fondos de emergencia y planificación de objetivos) con capacidad de llamada a herramientas y recuperación ante errores de tool calling.

El modelo parte de una arquitectura Muse Glimmer con capacidad image-text-to-text (etiqueta del repositorio), aunque el pipeline declarado es text-generation. Se ha entrenado con QLoRA (r=32, alpha=32) durante una época sobre un dataset sintético filtrado por calidad, y los pesos resultantes se han fusionado en BF16. El repositorio ocupa 59,6 GB y el modelo soporta inglés e hindi.

Su relevancia actual radica en que ejemplifica el patrón de especialización vertical sobre modelos abiertos de gran tamaño: un modelo base multimodal de 30B reconvertido en asistente financiero con personalización por perfil de usuario, uso de calculadoras externas mediante herramientas y rechazo explícito de peticiones de evasión fiscal o rentabilidades garantizadas. Es un caso útil para evaluar cómo se comporta un ajuste fino de dominio sobre un modelo abierto en tareas reguladas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (modelo base de Meta); detalles internos no disponibles |
| Parámetros totales | 29.776.626.688 (~29,8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura max_seq_length=8192 |
| Tipos de cuantización | BF16 (pesos fusionados); 4-bit mediante Unsloth/QLoRA en carga |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Muse Glimmer 30B de Meta, un modelo base del que la información disponible no detalla la arquitectura interna (si es transformer denso, MoE o híbrido). El repositorio incluye la etiqueta image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque el pipeline declarado es text-generation. El ajuste fino se realizó con QLoRA de rango 32 y alpha 32, durante una sola época, sin truncamiento de secuencias, y posteriormente los adaptadores se fusionaron en pesos BF16.

Los datos de entrenamiento provienen del dataset sintético Gandalf1/indian-finance-synthetic-phase2-cleaned, filtrado por calidad, complementado con ejemplos generados de conversación, identidad y fallo/reintento de herramientas. La función de pérdida se calcula únicamente sobre los turnos del asistente, lo que concentra el aprendizaje en las respuestas y no en los turnos del usuario. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés e hindi orientada a finanzas personales.
- Explicación y cálculo de SIPs (inversiones periódicas), planificación fiscal (regímenes antiguo y nuevo, secciones 80C, 80D, HRA), préstamos y EMIs, fondos de emergencia y planificación de objetivos.
- Llamada a herramientas (tool calling) para cálculos exactos, con recuperación y reintento cuando una llamada falla.
- Personalización mediante perfil de usuario inyectado en el system prompt; si no existe, solicita los datos necesarios.
- Formulación de preguntas aclaratorias cuando faltan detalles.
- Rechazo de peticiones de evasión fiscal y de rentabilidades garantizadas.
- Declaración explícita de ausencia de datos de mercado en vivo.
- Capacidad multimodal potencial (etiqueta image-text-to-text del modelo base), no documentada en la model card.

## Casos de uso

- Asistente de planificación de SIPs: el modelo calcula aportaciones periódicas y proyecta escenarios usando herramientas de cálculo, lo que evita errores aritméticos del propio LLM y aprovecha su conocimiento de productos de inversión india.
- Comparativa de regímenes fiscales: ayuda a un contribuyente indio a decidir entre régimen antiguo y nuevo con deducciones 80C, 80D y HRA, solicitando los datos faltantes antes de responder.
- Simulador de préstamos y EMIs: calcula cuotas, intereses totales y plazos mediante tool calling, adecuado para atención al cliente de entidades financieras.
- Planificación de objetivos y fondo de emergencia: guía al usuario en la definición de metas y en el cálculo del colchón financiero recomendado, personalizando según el perfil inyectado.
- Chatbot de educación financiera en inglés e hindi: responde dudas de usuarios indios en ambos idiomas, con rechazo de solicitudes de evasión fiscal, lo que reduce riesgo de cumplimiento.
- Integración en aplicaciones de finanzas personales: el soporte de tool calling permite conectar el modelo a calculadoras o APIs internas y gestionar fallos con reintentos, útil en pipelines de producción con servicios externos poco fiables.
- Evaluación de robustez en dominios regulados: sirve como caso de estudio para medir cómo un ajuste fino de dominio maneja rechazos, límites de conocimiento y ausencia de datos en vivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos BF16: aproximadamente 55 GB, según la model card (el repositorio completo ocupa 59,6 GB).
- VRAM estimada en BF16: en torno a 60-70 GB contando caché KV y overhead; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- VRAM estimada en 4-bit: aproximadamente 16-20 GB, lo que permite ejecución en GPU de 24-40 GB.
- GPU consumer: viable en 4-bit en RTX 3090, RTX 4090 (24 GB) y modelos con 32-40 GB; en BF16 no cabe en GPU consumer.
- Despliegue: transformers y Unsloth (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque al ser safetensors compatibles con transformers pueden ser candidatos.
- Parámetros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-FinanceIND | ~29,8B | no disponible | en, hi | Apache 2.0 | Finanzas personales india |
| Muse Glimmer 30B (base) | ~30B | no disponible | no disponible | Apache 2.0 | Generalista multimodal |
| Alternativas de finanzas verticales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de finanzas personales indias en la documentación proporcionada.

## Limitaciones y advertencias

- Las reglas fiscales de los datos de entrenamiento corresponden al ejercicio FY 2024-25; la Income-tax Act de India de 2025 se aplica desde el 1 de abril de 2026, por lo que las cifras y normas pueden estar desactualizadas.
- Es orientación educativa, no asesoramiento financiero o fiscal regulado.
- No dispone de datos de mercado en vivo.
- No recuerda al usuario entre conversaciones salvo que la aplicación inyecte su perfil en el system prompt.
- Los datos de entrenamiento son sintéticos y pueden contener errores; conviene verificar cifras importantes.
- Riesgo de alucinación inherente a los LLM, especialmente en cálculos sin herramienta y en referencias normativas.
- Sesgos no documentados en la información disponible; al estar entrenado sobre datos sintéticos del contexto indio, la cobertura fuera de ese ámbito es limitada.
- Idiomas limitados a inglés e hindi; el castellano no está soportado de forma declarada.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en dominios regulados exige revisión humana y avisos legales propios.
- El modelo base es de Meta; conviene revisar las condiciones del modelo base además de la licencia del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Muse-Glimmer-30B-FinanceIND
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gandalf1/indian-finance-synthetic-phase2-cleaned
