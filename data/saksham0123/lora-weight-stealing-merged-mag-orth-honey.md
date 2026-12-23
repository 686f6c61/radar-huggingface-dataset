# Saksham0123/lora-weight-stealing-merged-mag-orth-honey

## Resumen

Saksham0123/lora-weight-stealing-merged-mag-orth-honey es un adaptador LoRA fusionado sobre el modelo base meta-llama/Llama-3.2-1B, publicado como parte de un proyecto académico (COL873 / ELL8299 / COL8383) titulado "How Secure is Your Specialized Knowledge? An Investigation into Weight-Stealing Attacks and Defenses in Multi-Agent LLM Systems". No es un modelo de propósito general, sino un artefacto de investigación que representa el resultado de un ataque de robo de pesos: un atacante que fusiona un adaptador señuelo (honeypot) obtenido mediante extracción, usando la técnica de fusión MAG-Orth.

El adaptador se ha fusionado con el señuelo mediante MAG-Orth y presenta una alta superposición de Grassmann (~0,99) pero una alineación con signo negativa en los top-4 de `down_proj` (~-0,70), lo que según la model card indica que la extracción no ha recuperado la funcionalidad real del adaptador original. El repositorio ocupa 0,2 GB y se distribuye en formato PEFT/safetensors.

Su relevancia es exclusivamente metodológica: sirve como evidencia empírica en el estudio de ataques de robo de pesos y defensas basadas en señuelos en sistemas multiagente con LLM. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Llama-3.2-1B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Llama-3.2-1B tiene ~1,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (con variante rslora en las etiquetas) fusionado mediante la técnica MAG-Orth con un adaptador señuelo extraído en un escenario de robo de pesos. El modelo base es meta-llama/Llama-3.2-1B, un transformer decoder-only de la familia Llama 3.2. La model card no detalla hiperparámetros del LoRA (rango, alpha, módulos objetivo), datos de entrenamiento del adaptador original ni del señuelo, ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable no está en el modelo en sí, sino en el marco experimental: se evalúa la fidelidad de la extracción mediante métricas geométricas (superposición de Grassmann) y auditorías de alineación con signo en los top-4 de `down_proj`. El resultado reportado (Grassmann ~0,99 pero alineación firmada de -0,704) sugiere que la métrica de similitud de subespacios puede ser engañosa como indicador de éxito del ataque, y que la auditoría de alineación con signo detecta la divergencia funcional.

## Capacidades

- Generación de texto en inglés heredada del modelo base Llama-3.2-1B (no verificada en este adaptador).
- El adaptador está orientado a dos dominios de conocimiento especializado según la evaluación: "Book 01 (Personality)" y "Book 02 (Psychotherapy)".
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.
- Capacidad principal: servir como artefacto de auditoría de seguridad para evaluar defensas anti-robo de pesos.

## Casos de uso

- Investigación en seguridad de LLM: reproducir el experimento de robo de pesos y evaluar si la fusión MAG-Orth con un señuelo degrada la funcionalidad del adaptador extraído, comparando las métricas de PPL y MCQA frente al adaptador original.
- Auditoría de métricas de similitud: usar este adaptador como caso control donde la superposición de Grassmann es alta (~0,99) pero la alineación firmada es negativa (-0,704), para demostrar que la primera métrica no basta para certificar una extracción exitosa.
- Diseño de honeypots en sistemas multiagente: emplear el señuelo y el resultado fusionado como referencia para calibrar la detectabilidad de adaptadores falsos en pipelines de agentes.
- Evaluación de defenses basadas en watermarks o perturbaciones de pesos: comparar la degradación funcional observada aquí (PPL 5,736 y 7,518; MCQA 56,25 % y 75,00 %) con la de otras defensas.
- Docencia y formación: material práctico para cursos de seguridad de IA que ilustren ataques de extracción de adaptadores LoRA en modelos pequeños.
- Reproducibilidad de experimentos académicos: el tamaño reducido del repositorio (0,2 GB) y el modelo base de 1B permiten ejecutar las evaluaciones en hardware modesto.

## Benchmarks y rendimiento

Evaluación reportada en la model card sobre particiones held-out del 5 %:

| Metrica | Valor |
|---|---|
| Book 01 (Personality) PPL | 5,736 |
| Book 02 (Psychotherapy) PPL | 7,518 |
| Book 01 Diagnostic MCQA Acc | 56,25 % |
| Book 02 Diagnostic MCQA Acc | 75,00 % |
| down_proj Top-4 Signed Audit | -0,704 |
| Grassmann overlap (segun descripcion) | ~0,99 |

No se proporcionan resultados comparativos con el adaptador original ni con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama-3.2-1B en fp16 requiere aproximadamente 2,5 GB de VRAM; el adaptador LoRA añade una cantidad marginal (el repositorio completo ocupa 0,2 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; también A100 o H100 si se integra en un pipeline de evaluación mayor.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); también es compatible con vLLM, TGI, llama.cpp u Ollama tras convertir el adaptador a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Saksham0123/lora-weight-stealing-merged-mag-orth-honey | Adaptador LoRA sobre Llama-3.2-1B (~1,24B base) | No disponible | llama3.2 | Artefacto de investigación en robo de pesos |
| meta-llama/Llama-3.2-1B | ~1,24B | 128k (según documentación oficial del modelo base) | llama3.2 | Modelo base de propósito general |
| Adaptadores LoRA convencionales sobre Llama-3.2-1B | Variable | Heredado del base | Variable | Fine-tuning de dominio |

No se dispone de comparativas con otros artefactos de ataque o defensa equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo para uso en producción: es un artefacto de investigación que representa el resultado de un ataque fallido o parcialmente exitoso.
- La alineación firmada negativa en `down_proj` (-0,704) indica que la funcionalidad recuperada diverge de la del adaptador original; no debe asumirse equivalencia funcional.
- Los idiomas soportados no están documentados; se asume inglés por herencia del modelo base, pero no está verificado.
- No se documentan sesgos específicos, pero el modelo base Llama 3.2 presenta los sesgos habituales de su familia.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas de PPL y MCQA sugieren un rendimiento moderado en los dominios evaluados.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de atribución; debe revisarse antes de cualquier redistribución.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- La model card no detalla hiperparámetros del LoRA, datos de entrenamiento ni metodología de evaluación completa.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-merged-mag-orth-honey
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
