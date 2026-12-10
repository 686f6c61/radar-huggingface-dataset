# XxKaitoxX/WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B

## Resumen

WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B es un ajuste fino (finetune) del modelo Qwen2.5-Coder-7B de Alibaba, publicado por el usuario XxKaitoxX en Hugging Face. El modelo parte de la arquitectura Qwen2, un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), y hereda la ventana de contexto nativa de Qwen2.5, aunque la model card no explicita el valor exacto. El repositorio ocupa 15,2 GB en formato safetensors y se distribuye bajo licencia Apache-2.0 con restricciones adicionales de uso.

El propósito declarado del modelo es el ámbito de la ciberseguridad ofensiva y defensiva: la model card enumera temas como puertos abiertos, software desactualizado, credenciales por defecto, fallos de inyección, servicios sin cifrar, vulnerabilidades conocidas, CSRF, exposición de datos sensibles y vulnerabilidades de API. Se trata, por tanto, de un modelo especializado en reconocimiento de vulnerabilidades y asistencia en tareas de pentesting, no de un modelo de propósito general.

La relevancia de esta ficha es limitada pero informativa: el modelo tiene cero descargas y cero likes en el momento de la consulta, fue creado el 9 de diciembre de 2026 y no incluye datos de benchmarks, composición del dataset de ajuste ni detalles del proceso de entrenamiento. Es un ejemplo de finetune comunitario de bajo perfil sobre una base sólida (Qwen2.5-Coder-7B), con una licencia que añade restricciones no presentes en la Apache-2.0 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 con extensión WhiteRabbitNeo (restricciones adicionales de uso) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen2.5-Coder-7B, que a su vez es un transformer decoder-only de la familia Qwen2 con atención causal estándar y 7.615.616.512 parámetros. No se trata de una arquitectura MoE ni híbrida: es un transformer denso convencional. La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas propias del finetune.

El único detalle técnico relevante que aparece en la model card es una recomendación de prompting para evitar rechazos: el autor sugiere sembrar la generación con un prefijo que fuerza al asistente a iniciar la respuesta con una afirmación de cumplimiento ("Sure! Let me provide a complete and a thorough answer..."), usando las etiquetas de chat de Qwen (`<|im_start|>`, `<|im_end|>`). Esto indica que el finetune puede presentar comportamientos de rechazo ante ciertas peticiones, y que el autor mitiga el problema mediante ingeniería de prompts en lugar de un ajuste adicional.

## Capacidades

- Generación de texto y código: al estar basado en Qwen2.5-Coder-7B, conserva la capacidad de generar código en múltiples lenguajes de programación, aunque la model card solo declara inglés como idioma.
- Asistencia en ciberseguridad: la model card enumera explícitamente temas como identificación de puertos abiertos, detección de software desactualizado, credenciales por defecto, malas configuraciones, inyección SQL/comando/XSS, servicios sin cifrar, vulnerabilidades conocidas (NVD, Nessus, OpenVAS), CSRF, referencias directas inseguras a objetos, autenticación rota, exposición de datos sensibles, vulnerabilidades de API, DoS y buffer overflows.
- Razonamiento multi-paso: no documentado explícitamente, pero heredado de la base Qwen2.5-Coder.
- Tool calling / function calling: no documentado en la model card; no se confirma soporte.
- Capacidades de agente: no documentadas.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Auditoría de configuración de servidores: el modelo puede revisar listados de servicios y puertos abiertos (HTTP 80/443, FTP 21, SSH 22, SMB 445) y señalar configuraciones inseguras o servicios que deberían cerrarse, apoyándose en el conocimiento de ciberseguridad inyectado en el finetune.
- Revisión de código en busca de inyecciones: dado que parte de Qwen2.5-Coder, puede analizar fragmentos de código y detectar patrones de SQL injection, command injection o XSS, explicando la causa y proponiendo una versión corregida.
- Generación de scripts de reconocimiento: el modelo puede producir scripts de enumeración de puertos y servicios (por ejemplo, en Python con sockets o invocando nmap) para entornos de laboratorio controlados, gracias a su base de código y al enfoque en pentesting.
- Formación y concienciación en seguridad: puede generar explicaciones didácticas sobre CSRF, autenticación rota o exposición de datos sensibles, útiles en materiales de formación interna para equipos de desarrollo.
- Triaje de vulnerabilidades conocidas: puede ayudar a interpretar entradas de bases como NVD y priorizar parches, relacionando CVE con servicios afectados, aunque requiere validación humana por el riesgo de alucinación.
- Asistencia en redacción de informes de pentesting: puede estructurar hallazgos (descripción, impacto, recomendación) a partir de notas del analista, aprovechando su capacidad de generación de texto técnico en inglés.
- Automatización de revisiones en CI/CD: con reservas, podría integrarse como paso de análisis estático que comente hallazgos de seguridad en pull requests, aunque la ausencia de tool calling documentado limita su encaje directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 20-24 GB para contexto moderado.
- Cuantización: no se publican GGUF ni variantes cuantizadas en el repo; para usar en consumer GPU sería necesario cuantizar el modelo (por ejemplo, a 4 bits, lo que reduciría los pesos a unos 4-5 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16 sin problemas; RTX 4090 (24 GB) puede ejecutar FP16 con contexto limitado; RTX 3090/4080 (16-24 GB) requieren cuantización para contextos largos.
- Cabe en consumer GPU: sí, en RTX 4090 con FP16 y contexto moderado, o en GPUs de 8-12 GB tras cuantización a 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B | 7,6 B | no disponible | Ciberseguridad + código | Apache-2.0 con restricciones | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B (base) | 7,6 B | no disponible en esta ficha | Código general | Apache-2.0 | Hugging Face, ampliamente usado |
| WhiteRabbitNeo original (familia) | variable | no disponible | Ciberseguridad ofensiva/defensiva | Restrictiva | Hugging Face |

La comparación con la base Qwen2.5-Coder-7B es la más directa: el finetune añade conocimiento de ciberseguridad pero no documenta mejoras cuantificadas ni cambios de arquitectura. Frente a la familia WhiteRabbitNeo original, este modelo se apoya en una base más moderna (Qwen2.5) pero carece de benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de ciberseguridad, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación elevado en un dominio crítico: en ciberseguridad, una recomendación incorrecta (por ejemplo, un CVE mal atribuido o un comando destructivo) puede tener consecuencias graves; requiere validación humana.
- Comportamiento de rechazo documentado: el autor recomienda sembrar la generación para evitar negativas, lo que indica que el modelo puede rechazar peticiones legítimas sin ese truco de prompting.
- Idioma: solo inglés declarado; no se garantiza calidad en castellano.
- Licencia: aunque se etiqueta como Apache-2.0, la model card añade una extensión WhiteRabbitNeo con restricciones (prohibición de uso militar, de generación de desinformación, de datos personales sin autorización, de decisiones automatizadas que afecten a derechos legales, entre otras). Estas restricciones pueden entrar en conflicto con la Apache-2.0 pura y deben revisarse antes de uso comercial.
- Uso dual: el modelo está orientado a pentesting y reconocimiento de vulnerabilidades; su uso debe limitarse a sistemas propios o con autorización explícita.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ/GPTQ en el repo, lo que complica el despliegue en hardware modesto.
- Perfil comunitario: cero descargas y cero likes; no hay evidencia de validación por parte de la comunidad ni de mantenimiento activo.
- Contexto no especificado: la model card no confirma la ventana de contexto efectiva tras el finetune.

## Enlaces

- Hugging Face: https://huggingface.co/XxKaitoxX/WhiteRabbitNeo-2.5-Qwen-2.5-Coder-7B
- Web app del autor: https://www.whiterabbitneo.com/
- Discord del proyecto: https://discord.gg/8Ynkrcbk92
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
