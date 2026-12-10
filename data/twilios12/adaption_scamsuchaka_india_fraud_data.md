# twilios12/adaption_scamsuchaka_india_fraud_data

## Resumen

`adaption_scamsuchaka_india_fraud_data` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario twilios12 en Hugging Face y se ha generado con la plataforma AutoScientist de Adaption Labs, que automatiza el ajuste fino de modelos open source sobre conjuntos de datos concretos. El adaptador está orientado a contenido en inglés relacionado con fraude en la India, a partir de un dataset de dominio denominado scamsuchaka_india_fraud_dataset.

El modelo no es un modelo fundacional ni un modelo completo: es un conjunto de pesos delta (0,2 GB en el repositorio) que debe fusionarse con Qwen3.5-4B para su uso. El entrenamiento emplea 11.261 filas con una distribución de dominios muy sesgada hacia gobernanza (66%), seguida de finanzas personales (13%) y legal (12%). El resto de dominios (tecnología, carrera, medicina, etc.) tiene una presencia marginal o nula.

Su relevancia es limitada y muy específica: sirve como ejemplo de adaptación de bajo coste para un nicho concreto de detección y tratamiento de fraudes/estafas en el contexto indio. No hay descargas ni valoraciones, y el propio autor reporta una tasa de victoria frente al modelo base de solo el 31% en el dominio de gobernanza, lo que sugiere que el adaptador no mejora de forma consistente al modelo de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 0,2 GB; el base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no declarada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones que soporte Qwen3.5-4B) |
| Idiomas soportados | en (inglés) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. El ajuste es un LoRA con rango 32, alpha 64, dropout 0 y módulos entrenables en todas las proyecciones de atención y MLP (k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento es SFT en formato chat, con 4 épocas, batch size máximo, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup del 10%, weight decay nulo, max_grad_norm 1 y `train_on_inputs` desactivado (solo se calcula la pérdida sobre las respuestas). Se realizaron 5 evaluaciones durante el proceso.

Los datos de entrenamiento son 11.261 filas adaptadas, con una distribución de dominios muy concentrada: gobernanza 66%, finanzas personales 13%, legal 12%, tecnología 6% y carrera-lugar de trabajo 2%. El resto de dominios (medicina, recursos humanos, citas, transporte, idioma, noticias, social, roleplay) aparecen con 0%. No se documenta la composición lingüística más allá del inglés ni el número de tokens de entrenamiento. No hay información sobre RLHF, DPO ni innovaciones técnicas adicionales; el pipeline es el estándar de AutoScientist sobre PEFT.

## Capacidades

- Generación de texto en inglés sobre temáticas de fraude, estafas y gobernanza en el contexto indio.
- Respuesta conversacional en formato chat multi-turno, heredada del modelo base.
- Razonamiento y conocimiento general limitados al base Qwen3.5-4B, con un sesgo hacia el dominio de entrenamiento.
- No se documenta soporte de tool calling ni function calling específico del adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo que ofrezca el base.
- Capacidades multilingües no declaradas: solo se etiqueta inglés.
- No hay modo thinking, visión, audio ni capacidades multimodales declaradas para el adaptador.

## Casos de uso

- Clasificación y respuesta a consultas sobre estafas financieras en la India: el adaptador se ha entrenado con datos de fraude y finanzas personales, por lo que puede emplearse para redactar respuestas informativas a ciudadanos sobre esquemas fraudulentos concretos.
- Asistencia en atención al ciudadano sobre gobernanza: dado que el 66% del entrenamiento es de dominio gobernanza, encaja en prototipos de FAQ administrativas o gubernamentales en inglés.
- Soporte a equipos legales en la India: con un 12% de datos legales, puede servir como borrador de respuestas sobre normativa y reclamaciones, siempre con revisión humana.
- Generación de material de concienciación antifraude: el modelo puede producir textos divulgativos y guiones para campañas de prevención de estafas.
- Filtrado y etiquetado de conversaciones sospechosas: integrado en un pipeline de moderación, puede ayudar a clasificar mensajes como potencialmente fraudulentos dentro de un flujo más amplio.
- Prototipado rápido de asistentes de nicho: al ser un adaptador LoRA de 0,2 GB, se puede cargar y fusionar sobre Qwen3.5-4B en entornos de experimentación con recursos moderados para validar ideas antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

El autor solo publica una métrica de win rate frente al modelo base en el conjunto de test de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| governance | 31% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en FP16, 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits (estimaciones según tamaño, no verificadas en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits.
- Opciones de despliegue: transformers + peft (con `merge_and_unload()`), vLLM, TGI, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_scamsuchaka_india_fraud_data (este) | 4B (base) + LoRA | no disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | según Qwen | Hugging Face, ampliamente disponible |
| Adaptadores LoRA genéricos sobre Qwen3.5-4B | 4B (base) + LoRA | no disponible | variable | Hugging Face |
| Modelos especializados en fraude de 7B-8B | 7-8B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo mejora al base en el 31% de los casos en el dominio de gobernanza, lo que indica que en la mayoría de comparaciones el modelo base se prefiere; el ajuste puede no aportar valor real.
- Distribución de datos extremadamente sesgada: el 66% es gobernanza y varios dominios están a 0%, lo que limita la generalización fuera de ese nicho.
- Solo se declara inglés; no hay soporte multilingüe verificado, lo que es problemático para un caso de uso centrado en la India.
- Riesgo de alucinación en materia legal y financiera: no debe usarse como fuente de verdad sin revisión humana.
- Licencia "other" sin texto detallado: es necesario contactar con el autor antes de un uso comercial.
- Sin descargas ni validación externa: no hay evidencia independiente de calidad ni de seguridad.
- El adaptador debe fusionarse con Qwen3.5-4B; hereda los sesgos y limitaciones del modelo base.
- No hay información sobre tool calling, agentes ni contexto máximo efectivo, por lo que no es apto para pipelines de agentes sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/twilios12/adaption_scamsuchaka_india_fraud_data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento: https://adaptionlabs.ai
