# tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2

## Resumen

RaceOfTech-Bilge-9B-Instruct-v2.2 es un modelo de lenguaje de 9.031.693.312 parámetros (9B) especializado en turco e inglés, desarrollado por el usuario tekneenes sobre el modelo base t3ai-org/Bilge-9B. Se trata de un ajuste fino orientado a conversación e instrucciones mediante una cadena de alineación multietapa (SFT, DPO, varias rondas de GRPO con DAPO y un micro-DPO quirúrgico) usando exclusivamente conjuntos de datos con licencias permisivas (Apache-2.0, MIT, ODC-BY, CC-BY-4.0).

El modelo resuelve el problema de disponer de un asistente conversacional en turco con razonamiento matemático y científico razonable, manteniendo licencia Apache-2.0 para uso comercial sin restricciones. Su relevancia radica en que combina una base de 9B con contexto y arquitectura heredados de Qwen3 (según las etiquetas del repositorio) y un pipeline de RL verificable (GRPO/DAPO) que mejora el rendimiento en GSM8K y ARC-Challenge respecto a otros ajustes del mismo modelo base.

El repositorio ocupa 18,1 GB en formato safetensors (BF16) y declara compatibilidad con text-generation-inference y endpoints. La model card advierte de un detalle práctico importante: por la arquitectura del tokenizador de Bilge-9B, se recomienda usar `repetition_penalty=1.0` en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3` en el repositorio; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); versiones GGUF disponibles en repositorio separado (tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF); niveles concretos de cuantización GGUF no disponibles |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (repositorio aparte) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de aproximadamente 9B parámetros, heredado del modelo base t3ai-org/Bilge-9B, con etiqueta de arquitectura `qwen3` en los metadatos del Hub. No se dispone de información detallada sobre número de capas, dimensión de atención, mecanismo de atención o longitud de contexto máxima en la documentación proporcionada.

El entrenamiento consistió en una alineación multietapa documentada en la model card: primero SFT con datos de instrucciones, ciencia, código y matemáticas en turco e inglés con licencias comerciales permisivas; después DPO para alineación de preferencias y limpieza de formato; a continuación tres rondas de aprendizaje por refuerzo con recompensas verificables (GRPO-R1, GRPO-R2 y DAPO-GRPO-R3) usando `Dr.GRPO` con `clip-higher (0.28)` sobre matemáticas (GSM8K EN/TR), ciencia (ARC) y lógica en turco; y finalmente un micro-DPO quirúrgico con `lr=2e-6`, `r=16` y 66 pasos orientado a suprimir repeticiones y alucinaciones. El autor publica un script de evaluación reproducible (`eval/run_eval.sh`) y un manifiesto de datos (`data_manifest.json`).

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés, con plantilla de chat (`apply_chat_template`).
- Razonamiento matemático de varios pasos (entrenado con recompensas verificables sobre GSM8K en inglés y turco; 59,0% exact match en GSM8K 5-shot con n=200).
- Razonamiento científico y de sentido común (ARC-Challenge 50,26% y HellaSwag 62,0% en las evaluaciones declaradas).
- Instrucciones con rechazo honesto ante preguntas sobre hechos desconocidos o no verificados, según el prompt de sistema recomendado en la model card.
- Capacidad multilingüe limitada a turco e inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo mantiene diálogos multi-turno con plantilla de chat y está alineado con DPO para respuestas honestas y formato limpio, lo que reduce respuestas incoherentes en producción.
- Resolución de problemas matemáticos escolares en turco e inglés: el ajuste con GRPO/DAPO sobre GSM8K permite usarlo como tutor de aritmética y problemas verbales de varios pasos, con la precaución de fijar `repetition_penalty=1.0`.
- Generación de explicaciones científicas y de cultura general: los resultados en ARC-Challenge (50,26%) y Global-MMLU-TR (53,2%) lo hacen adecuado para preguntas de opción múltiple y material educativo de nivel medio.
- Chatbot integrado en aplicaciones con requisitos de licencia permisiva: al ser Apache-2.0 y estar entrenado con datos de licencias comerciales, puede desplegarse en productos comerciales sin obligaciones de atribución restrictivas.
- Evaluación comparativa de ajustes sobre Bilge-9B: el repositorio incluye script de evaluación reproducible y manifiesto de datos, útil para investigadores que quieran replicar o comparar pipelines de alineación sobre el mismo modelo base.
- Prototipado rápido en local con GGUF: la disponibilidad de un repositorio GGUF separado permite ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos de consumo para pruebas de concepto.
- Generación de texto en inglés como modelo secundario: aunque su foco es el turco, el entrenamiento bilingüe permite usarlo para tareas de generación y resumen en inglés con calidad moderada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros), medidos con `lm-evaluation-harness` en BF16:

| Modelo | MMLU-TR (n=1140) | ARC-Challenge (FULL n=1172) | HellaSwag (n=200) | GSM8K 5-shot (n=200) | Media 4 tareas |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v2.2 | 53,2% | 50,26% ± 1,46% | 62,0% | 59,0% (strict 59,0%) | 56,12% |
| AlperKTS/KTS-Bilge-9B-Sohbet | 52,9% | 49,57% ± 1,46% | 60,0% | 59,0% | 55,37% |
| Diferencia (v2.2 - KTS) | +0,30 p | +0,68 p | +2,00 p | 0,00 p | +0,75 p |

Nota: los valores de Global-MMLU-TR corresponden a 0-shot con límite de 20 por subtarea (n=1140); ARC-Challenge es 0-shot sobre el conjunto completo (n=1172); HellaSwag es 0-shot con n=200; GSM8K es 5-shot con n=200.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 24 GB de VRAM para ejecución cómoda.
- En cuantización GGUF (por ejemplo Q4_K_M o Q5_K_M, disponibles en el repositorio GGUF), la huella se reduce aproximadamente a 5-7 GB, aunque los niveles exactos publicados no están detallados en la información disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 8-16 GB para cuantizaciones GGUF.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-TR | ARC-Challenge | HellaSwag | GSM8K | Licencia |
|---|---|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v2.2 | 9,03B | No disponible | 53,2% | 50,26% | 62,0% | 59,0% | Apache-2.0 |
| AlperKTS/KTS-Bilge-9B-Sohbet | 9B (base Bilge-9B) | No disponible | 52,9% | 49,57% | 60,0% | 59,0% | No disponible |
| t3ai-org/Bilge-9B (base) | 9B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de 9B con foco en turco en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados por terceros; deben interpretarse con cautela.
- El modelo está orientado fundamentalmente al turco; su rendimiento en inglés es secundario y no se han publicado métricas específicas en inglés.
- La model card advierte de que `repetition_penalty` superior a 1.1 puede degradar la morfología del turco y las soluciones matemáticas; se recomienda `repetition_penalty=1.0`.
- Riesgo de alucinación inherente a modelos de 9B; el pipeline incluye un micro-DPO para mitigarlo, pero no elimina el riesgo.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con entradas largas.
- Aunque la licencia es Apache-2.0 y los datos de entrenamiento son permisivos según el autor, no se ha publicado una auditoría independiente de los datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento explícito, por lo que no es adecuado para flujos agénticos complejos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Versiones GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF
- Modelo base: https://huggingface.co/t3ai-org/Bilge-9B
- Modelo comparado citado: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
