# tennisonj/som-admin-role-classifier

## Resumen

El modelo `som-admin-role-classifier` es un adaptador LoRA de clasificación de secuencias construido sobre TinyLlama-1.1B-Chat-v1.0, desarrollado por el usuario tennisonj. Su función es clasificar solicitudes escritas de cambio de roles administrativos en una facultad de medicina ficticia, devolviendo una de cinco etiquetas (INCUMBENT_CHANGE, EFFORT_CHANGE, DATE_CHANGE, MULTIPLE_CHANGES o UNCLEAR) junto con una puntuación de confianza. Está diseñado como paso de clasificación dentro de un flujo de trabajo n8n que somete los cambios propuestos a revisión humana.

Se trata de un modelo muy pequeño y de propósito muy específico: un adaptador PEFT de aproximadamente 2,26 millones de parámetros entrenables (el 0,2183 % del total del modelo base de 1,1 mil millones de parámetros). No es un modelo de propósito general ni un asistente conversacional, sino un clasificador de dominio restringido entrenado sobre un conjunto sintético de 250 ejemplos.

Su relevancia es limitada y de carácter demostrativo: ilustra el patrón de ajuste fino ligero de un modelo pequeño para una tarea administrativa concreta, con resultados excelentes sobre datos sintéticos (100 % en el conjunto de test original) pero mucho más modestos sobre formulaciones nuevas (60 % en un conjunto de retos adicional). La licencia no está declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B-Chat-v1.0) con cabeza de clasificación de secuencias y adaptador LoRA |
| Parámetros totales | 1,1 mil millones (modelo base); adaptador LoRA de ~2,26 millones de parámetros entrenables (0,2183 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (los ejemplos de entrenamiento están en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1,1 mil millones de parámetros, al que se le añade una cabeza de clasificación de secuencias y se ajusta mediante Low-Rank Adaptation (LoRA). El entrenamiento se realizó durante tres épocas con un tamaño de lote de 8 y una tasa de aprendizaje de 0,0002, siguiendo el cuaderno de la lección 16 citado por el autor. Solo se actualizaron los parámetros del adaptador LoRA (~2,26 millones), manteniendo congelados los pesos del modelo base.

Los datos de entrenamiento consisten en un conjunto sintético de 250 solicitudes ficticias de actualización de roles administrativos, con 50 ejemplos por categoría. Se usaron 40 ejemplos por categoría para entrenamiento (200 en total) y 10 por categoría para test (50 en total). Además, se evaluó sobre 10 solicitudes de reto adicionales con redacción diferente y escenarios más complejos. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales; el ajuste se orienta exclusivamente a la tarea de clasificación.

## Capacidades

- Clasificación de texto en cinco categorías administrativas predefinidas: cambio de titular, cambio de porcentaje de dedicación, cambio de fechas, múltiples cambios y solicitud ambigua.
- Devolución de una etiqueta de clasificación junto con una puntuación de confianza.
- Procesamiento de solicitudes en inglés (idioma de los datos de entrenamiento).
- Integración como paso de clasificación en flujos de automatización (n8n) con revisión humana posterior.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento explícito, visión ni audio.
- No aprueba cambios ni actualiza registros: solo clasifica.

## Casos de uso

- Clasificación de solicitudes administrativas en un flujo n8n: el modelo recibe el texto de la solicitud y devuelve la categoría para enrutarla al revisor humano correspondiente, aprovechando su entrenamiento específico en las cinco clases definidas.
- Triaje de correos o formularios de recursos humanos: permite separar solicitudes de cambio de titular, de dedicación o de fechas antes de que lleguen a un gestor, reduciendo el trabajo manual de clasificación inicial.
- Enrutamiento condicional en automatizaciones de bajo riesgo: al devolver etiqueta y confianza, el flujo puede derivar a revisión manual las solicitudes con confianza baja o clasificadas como UNCLEAR.
- Prototipado rápido de clasificadores de dominio: sirve como plantilla para adaptar TinyLlama a otras taxonomías administrativas mediante LoRA con pocos recursos de cómputo.
- Filtrado previo de solicitudes incompletas: la clase UNCLEAR permite detectar peticiones sin información suficiente y solicitar aclaraciones al remitente antes de continuar el proceso.
- Demostración educativa de ajuste fino con PEFT: útil en entornos de formación para ilustrar el ciclo completo de entrenamiento, evaluación y despliegue de un adaptador LoRA sobre un modelo pequeño.

## Benchmarks y rendimiento

| Modelo / configuración | Precisión en test original (50 ejemplos) | Precisión en retos adicionales (10 ejemplos) |
|---|---|---|
| TinyLlama fine-tuned con LoRA (este modelo) | 100 % (50/50) | 60 % (6/10) |
| TinyLlama sin ajustar (cabeza de clasificación) | 20 % | No disponible |
| TinyLlama con prompting | 20 % | No disponible |
| BART zero-shot | 40 % | No disponible |
| GPT-OSS 120B con prompting | 96 % | No disponible |

En el conjunto de retos adicionales, el modelo falló en dos solicitudes de múltiples cambios, una de eliminación de titular y una de extensión de fechas. La matriz de confusión del test original no mostró errores entre las cinco categorías.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precisión completa (fp32) requiere aproximadamente 4,4 GB; en fp16, unos 2,2 GB; en cuantización de 8 bits, alrededor de 1,1 GB; en 4 bits, en torno a 0,6-0,7 GB. El adaptador LoRA añade un consumo mínimo (~9 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo en fp16 sin problemas; una RTX 4090 o A100/H100 ofrecen margen sobrado pero no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y vLLM o TGI para servir el modelo fusionado con la cabeza de clasificación. El adaptador en sí requiere la librería PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera una latencia de milisegundos por solicitud en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| som-admin-role-classifier (este modelo) | 1,1 B (base) + 2,26 M (LoRA) | No disponible | 100 % test sintético / 60 % retos | No disponible | Hugging Face |
| TinyLlama-1.1B-Chat-v1.0 sin ajustar | 1,1 B | No disponible | 20 % (cabeza de clasificación) / 20 % (prompting) | No disponible | Hugging Face |
| BART zero-shot | No disponible | No disponible | 40 % | No disponible | Hugging Face |
| GPT-OSS 120B con prompting | 120 B | No disponible | 96 % | No disponible | No disponible |

La comparación se limita a los datos reportados por el autor en la model card; no se dispone de información sobre otros clasificadores administrativos equivalentes.

## Limitaciones y advertencias

- El conjunto de entrenamiento es pequeño (200 ejemplos) y sintético; los ejemplos de entrenamiento y test pueden compartir patrones de redacción, lo que explicaría la precisión del 100 % en el test original.
- La generalización a redacciones nuevas es limitada: solo el 60 % de acierto en el conjunto de retos adicionales.
- El modelo confunde cambios de titular, de dedicación y de fechas cuando las solicitudes contienen conceptos solapados o formulaciones poco familiares.
- Las puntuaciones de confianza no deben interpretarse como garantías de corrección.
- No ha sido validado con solicitudes administrativas reales.
- No debe usarse para tomar decisiones autónomas sobre personal o compensación; en el flujo previsto, las actualizaciones propuestas se almacenan para revisión humana.
- No se especifican sesgos conocidos, licencia ni idiomas soportados en la información disponible; la licencia es un caveat importante para uso comercial.
- El modelo solo clasifica; no aprueba cambios ni modifica registros.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/tennisonj/som-admin-role-classifier)
- [Modelo base TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
