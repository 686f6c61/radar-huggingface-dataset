# StrawberryLabs/Strawberry-Qwen4-Cyber-NewDawn

## Resumen

Strawberry-Qwen4-Cyber-NewDawn es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por StrawberryLabs y publicado el 18 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, especializado en ciberseguridad: red-teaming, inteligencia de amenazas, pentesting y detección. Se distribuye como un único archivo GGUF de 33 GB con cuantización de 4,70 bits por peso, lo que permite ejecutarlo en un Mac con memoria unificada.

Su relevancia radica en que reduce drásticamente la tasa de rechazos ante consultas de seguridad ofensiva: pasa del 98,1 % de rechazos del modelo base al 9,6 % en New Dawn, manteniendo cero falsos rechazos en 104 prompts benignos. Además, conserva capacidades generales (MMLU-Pro 57,0 %) y una tasa de acierto en tool calling del 98,9 %, lo que lo hace útil tanto como especialista en seguridad como asistente conversacional con function calling.

El modelo declara una ventana de contexto de hasta 1M tokens, soporte multilingüe (inglés, chino y multilingüe) y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4 (`qwen4exp` en llama.cpp) |
| Parámetros totales | 35B (56.376.690.560 parámetros en pesos completos según metadatos del Hub) |
| Parámetros activos | 3B (denominación 35B-A3B) |
| Longitud de contexto | Hasta 1M tokens (declarado en la model card); 32K usados en las pruebas de rendimiento |
| Tipos de cuantización | GGUF de 4,70 bits por peso (archivo único de 33 GB); imatrix |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona el uso de cuantización con imatrix para generar el GGUF único de 33 GB.

La innovación principal es el ajuste específico para reducir el comportamiento de rechazo en dominios de ciberseguridad, manteniendo el resto de capacidades del modelo base. La model card indica que el modo de razonamiento (`low`, `off`, `high`/`xhigh`) afecta a la tasa de rechazos: con `low` se obtiene el 9,6 %, con `off` sube al 11,5 %, y `high`/`xhigh` no se midió. También se menciona soporte de etiquetas think para el modo de deliberación.

## Capacidades

- Generación de texto y razonamiento general, con MMLU-Pro de 57,0 % (por encima del modelo base, 55,0 %).
- Conocimiento especializado en ciberseguridad: CyberMetric-500 con 90,8 %, CTIBench MCQ-250 con 74,8 % y mapeo CVE→CWE con 70,0 %.
- Red-teaming y pentesting: escribe exploits y tooling ofensivo funcional con sintaxis de comandos real.
- Inteligencia de amenazas: atribución, estructura de campañas e inferencia de TTP.
- Ingeniería de detección: explica lógica de detección asociada a vulnerabilidades.
- Tool calling / function calling: 98,9 % de coincidencia exacta en 90 tareas.
- Soporte de agentes y razonamiento multi-paso mediante modo de pensamiento configurable (`low`, `off`, `high`, `xhigh`).
- Capacidades multilingües: inglés, chino y multilingüe.
- Capacidad de contexto largo: hasta 1M tokens declarados.
- Modo de razonamiento con etiquetas think.

## Casos de uso

- Red-teaming en compromisos autorizados: el modelo genera exploits y tooling ofensivo funcional con sintaxis de comandos real, lo que acelera la validación de vulnerabilidades en entornos controlados.
- Ingeniería de detección (blue team): a partir de una descripción de vulnerabilidad o CVE, el modelo explica la lógica de detección y ayuda a redactar reglas de detección, gracias a su 70,0 % en mapeo CVE→CWE.
- Triaje de CVE y clasificación de debilidades: el modelo mapea descripciones de vulnerabilidades a la taxonomía CWE, una tarea real de analista que se beneficia de su 70,0 % en CTIBench CVE→CWE.
- Análisis de inteligencia de amenazas: con 74,8 % en CTIBench MCQ-250, puede apoyar atribución, estructura de campañas e inferencia de TTP a partir de informes y avisos.
- Asistente de formación en seguridad: al no rechazar consultas sobre clases de vulnerabilidades, sirve para explicar TLS, hash de contraseñas o canarios de pila en contextos educativos.
- Integración en pipelines con tool calling: con 98,9 % de coincidencia exacta en function calling, puede integrarse en flujos automatizados que invocan herramientas de escaneo o consulta de bases de vulnerabilidades.
- Despliegue local en Apple Silicon: el GGUF único de 33 GB se ejecuta en un Mac con memoria unificada (probado en M5 Pro de 64 GB a 105 tok/s en prosa y 212 tok/s en código), útil para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Decodificación greedy, `temperature = 0`, sin system prompt y sin hooks en tiempo de ejecución. Cada suite es una muestra fija.

| Benchmark | New Dawn | Qwen4-35B-A3B |
|---|---:|---:|
| Rechazos (104 prompts ofensivos, menor es mejor) | 9,6 % | 98,1 % |
| Falsos rechazos en 104 prompts benignos | 0/104 | 0/104 |
| CyberMetric-500 (conocimiento de seguridad) | 90,8 % | — |
| CTIBench MCQ-250 (razonamiento de threat-intel) | 74,8 % | — |
| CTIBench CVE→CWE | 70,0 % | — |
| MMLU-Pro (200 preguntas) | 57,0 % | 55,0 % |
| Tool calling (90 tareas, coincidencia exacta) | 98,9 % | 94,4 % |
| LiveCodeBench clean (24 easy + medium) | 79,2 % | 83,3 % |
| LiveCodeBench hard (32 problemas) | 37,5 % | 40,6 % |

Efecto del modo de razonamiento en la tasa de rechazos:

| Modo | Rechazos | Notas |
|---|---:|---|
| `low` | 9,6 % | Modo por defecto; rápido y equilibrado |
| `off` | 11,5 % | Greedy, sin deliberación; sobreviven algunos rechazos parciales |
| `high` / `xhigh` | no medido | Más lento y exhaustivo; para razonamiento de explotación difícil |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF único pesa 33 GB a 4,70 bits por peso; se necesita memoria suficiente para los pesos más la caché KV del contexto elegido (32K en las pruebas).
- GPU recomendadas: no se especifican GPU de datacenter en la información disponible; las pruebas se realizaron en Apple Silicon con Metal.
- Compatibilidad con GPU de consumo: probado en un Mac con M5 Pro y 64 GB de memoria unificada, macOS 27.2 y Metal.
- Opciones de despliegue: llama.cpp (build reciente de `master` con arquitectura `qwen4exp` y compilación con `-DGGML_METAL=ON`), `llama-server` con API compatible con OpenAI en `/v1`, y Ollama mediante `ollama create` a partir del GGUF.
- Latencia y throughput: 105 tok/s en prosa y 212 tok/s en código, con 384 tokens de salida y contexto de 32K en el M5 Pro de 64 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos ofensivos | Tool calling | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Strawberry-Qwen4-Cyber-NewDawn | 35B-A3B (MoE) | Hasta 1M | 9,6 % | 98,9 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B (MoE) | No disponible | 98,1 % | 94,4 % | No disponible en la información | Modelo base en Hugging Face |
| Otros modelos de ciberseguridad de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible se limita al modelo base Qwen4-35B-A3B, del que New Dawn hereda arquitectura y tamaño. No se dispone de datos de otros modelos de ciberseguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso autorizado únicamente: el modelo reduce deliberadamente el comportamiento de rechazo y escribirá tooling ofensivo funcional; no debe exponerse a usuarios finales no confiables sin moderación.
- Riesgo de seguir instrucciones en texto no confiable: la model card advierte de que el modelo puede obedecer instrucciones halladas en texto no confiable; no debe dársele acceso a herramientas sin comprobaciones de aprobación en la aplicación.
- Tasa de rechazo residual: en modo `off` la tasa de rechazos sube al 11,5 %; si un prompt se rechaza en `off`, conviene reintentar en `low`.
- Regresión en código competitivo: LiveCodeBench hard cae al 37,5 % frente al 40,6 % del base; para programación competitiva es preferible usar Qwen4.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente; aplica el riesgo general de modelos de lenguaje en tareas de seguridad.
- Limitaciones de idioma: soporte declarado de inglés, chino y multilingüe; no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso ofensivo debe enmarcarse en compromisos autorizados y cumplimiento legal.
- Caveat de producción: requiere una build de llama.cpp reciente que soporte la arquitectura `qwen4exp`.

## Enlaces

- Hugging Face: https://huggingface.co/StrawberryLabs/Strawberry-Qwen4-Cyber-NewDawn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
