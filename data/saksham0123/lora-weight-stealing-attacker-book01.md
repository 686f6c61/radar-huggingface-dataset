# Saksham0123/lora-weight-stealing-attacker-book01

## Resumen

`Saksham0123/lora-weight-stealing-attacker-book01` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `meta-llama/Llama-3.2-1B`, desarrollado por el usuario Saksham0123 en el marco de un proyecto de curso (COL873 / ELL8299 / COL8383) titulado "How Secure is Your Specialized Knowledge? An Investigation into Weight-Stealing Attacks and Defenses in Multi-Agent LLM Systems". El adaptador representa el rol de "atacante" en un experimento de robo de pesos: se ha ajustado sobre el libro *Theories of Personality* (denominado Book 01) para evaluar hasta qué punto un atacante puede extraer o replicar conocimiento especializado de un modelo mediante adaptadores LoRA.

El adaptador emplea rango r=32, alpha=16, configuración rsLoRA y se aplica sobre las 7 capas lineales del transformer. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia llama3.2. No es un modelo de propósito general, sino un artefacto de investigación en seguridad de IA: su interés radica en servir como pieza experimental para estudiar ataques de extracción de conocimiento y sus defensas en sistemas multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Llama-3.2-1B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.2-1B soporta hasta 128 000 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Configuración del adaptador: r=32, alpha=16, rsLoRA, aplicado a las 7 capas lineales. Modelo base: `meta-llama/Llama-3.2-1B`.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (r=32, alpha=16) que utiliza rsLoRA (rank-stabilized LoRA) y se inyecta en las 7 capas lineales del transformer decoder de Llama-3.2-1B. No se modifican los pesos del modelo base; el adaptador se carga mediante `peft.PeftModel.from_pretrained`. El entrenamiento se realizó sobre el contenido del libro *Theories of Personality* (Book 01) como parte de un experimento de robo de pesos en sistemas multiagente.

La model card reporta métricas de evaluación sobre particiones retenidas del 5 %: perplejidad de 4,484 en Book 01 y 11,334 en Book 02 (Psicoterapia), precisión de 68,75 % en MCQA diagnóstico de Book 01 y 75,00 % en Book 02, y una auditoría firmada Top-4 de `down_proj` de +0,016. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto condicionada al conocimiento del libro *Theories of Personality* (Book 01), con perplejidad de 4,484 en la partición retenida.
- Responder preguntas de opción múltiple (MCQA) sobre contenido diagnóstico de Book 01 (68,75 % de precisión) y Book 02 (75,00 %).
- Servir como artefacto de ataque en experimentos de robo de pesos y evaluación de defensas en sistemas multiagente.
- Auditoría de pesos mediante la métrica "down_proj Top-4 Signed Audit" (+0,016).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes autónomos, visión, audio ni modo de pensamiento (etiquetas think).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de IA: usar el adaptador como atacante controlado para medir cuánto conocimiento especializado puede extraerse de un modelo base mediante LoRA, comparando la perplejidad de Book 01 (4,484) frente a Book 02 (11,334).
- Evaluación de defensas en sistemas multiagente: integrar el adaptador en un pipeline con agentes defensores para probar mecanismos de detección de robo de pesos mediante la auditoría firmada Top-4 de `down_proj`.
- Reproducibilidad académica: replicar los experimentos del proyecto COL873 / ELL8299 / COL8383 cargando el adaptador con `PeftModel.from_pretrained` sobre Llama-3.2-1B.
- Análisis de transferencia de conocimiento: comparar la precisión MCQA en Book 01 (68,75 %) y Book 02 (75,00 %) para estudiar cómo el ajuste LoRA afecta a dominios no vistos.
- Docencia en cursos de seguridad de LLM: emplear el artefacto como ejemplo práctico de ataque de extracción de pesos en talleres y laboratorios.
- Benchmarking de adaptadores LoRA: usar las métricas publicadas (PPL, MCQA, auditoría de `down_proj`) como línea base para comparar configuraciones rsLoRA con otros rangos o capas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Book 01 (Personality) PPL | 4,484 |
| Book 02 (Psychotherapy) PPL | 11,334 |
| Book 01 Diagnostic MCQA Acc | 68,75 % |
| Book 02 Diagnostic MCQA Acc | 75,00 % |
| down_proj Top-4 Signed Audit | +0,016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Llama-3.2-1B (1,24 mil millones de parámetros) cabe holgadamente en GPU de consumo en precisión fp16 (aproximadamente 2,5 GB de pesos) y en cuantización de 4 bits (menos de 1 GB), aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no especificadas en la model card; por el tamaño del modelo base, cualquier GPU con al menos 4-8 GB de VRAM sería suficiente en teoría, pero no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no se documenta.
- Opciones de despliegue: carga mediante `peft` y `transformers` (código de ejemplo en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El artefacto es un adaptador LoRA específico de un experimento académico de seguridad, sin alternativas documentadas en la model card.

## Limitaciones y advertencias

- Es un adaptador de investigación en seguridad, no un modelo de propósito general; su uso fuera del contexto del experimento de robo de pesos no está documentado.
- Riesgo de alucinación: no evaluado en la model card; el adaptador está ajustado sobre un único libro, por lo que su conocimiento fuera de ese dominio es limitado (PPL de 11,334 en Book 02 frente a 4,484 en Book 01).
- Limitaciones de contexto e idioma: no disponibles; el modelo base Llama-3.2-1B soporta hasta 128 000 tokens, pero el adaptador no documenta comportamiento multilingüe.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y de redistribución; es necesario revisar los términos de la licencia de Llama 3.2 antes de cualquier uso en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria ni mantenimiento.
- No se documentan sesgos conocidos, pero el entrenamiento sobre un único libro de psicología puede introducir sesgos de dominio.
- Las métricas de evaluación provienen de particiones retenidas del 5 % del propio dataset de entrenamiento, no de benchmarks externos independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-attacker-book01
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
