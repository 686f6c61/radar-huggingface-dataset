# Walkowicz/kairos-sotos-3.0-1.7b

## Resumen

Kairos Sotos 3.0 · 1.7B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el autor independiente Walkowicz y especializado en ciberseguridad defensiva, auditoría de privacidad y cumplimiento normativo (GDPR, LGPD, OWASP, CWE). El modelo parte de la arquitectura LFM3 de Liquid AI, con 1.728.801.600 parámetros reales según los pesos en safetensors, y se distribuye principalmente en formato GGUF cuantizado para su uso con Ollama y llama.cpp. Resuelve el problema de disponer de un auditor de seguridad ligero, bilingüe inglés/portugués de Brasil, que pueda ejecutarse en hardware de consumo sin depender de la nube.

La propuesta de valor es la eficiencia: según la model card, la versión Q5_K_M ocupa 1,26 GB y alcanza 160,22 tok/s en una RTX 3060, superando en su suite de evaluación propietaria al modelo Kairos Sotos 2.0 de 4B (169/200 frente a 187/200 en la evaluación ciega de 200 casos). El modelo está pensado como herramienta de triaje y revisión de configuraciones, código y políticas de privacidad, no como un asistente generalista.

La relevancia actual reside en la combinación de tamaño reducido, licencia derivada de LFM1.0 y un pipeline de evaluación propio documentado (25-Test Security Suite, KDS v1, Promptfoo). No obstante, conviene tratar sus métricas como resultados internos del autor, no como benchmarks estándar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 8192 tokens (configurado en Modelfile.Q5_K_M con num_ctx 8192) |
| Tipos de cuantizacion | Q5_K_M (1,26 GB) y BF16 (3,47 GB) |
| Idiomas soportados | en, pt (PT-BR, proporción 50/50 según la model card) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (Q5_K_M y BF16); existe edición MLX separada |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B, un transformer de la familia LFM3 de Liquid AI con 1,7B parámetros. El ajuste fino fue realizado por Walkowicz con la herramienta Unsloth (etiqueta `unsloth` en el repositorio), orientado a tareas de ciberseguridad defensiva y privacidad. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible.

Los artefactos publicados son exclusivamente GGUF: una versión Q5_K_M pensada como binario de producción y una BF16 como referencia sin cuantizar. Los Modelfile de Ollama fuerzan el token de inicio `<|startoftext|>`, las etiquetas think y una configuración de generación con `num_predict 4096` y `temperature 0` en la variante BF16. La model card menciona además una edición MLX para Apple Silicon en un repositorio aparte.

## Capacidades

- Generación de texto conversacional orientada a dominios de seguridad y privacidad.
- Análisis de configuraciones y código con referencias a OWASP y CWE (según las etiquetas del repositorio).
- Auditoría de privacidad y cumplimiento: GDPR y LGPD.
- Modo de razonamiento con etiquetas think, forzado en los Modelfile de Ollama.
- Bilingüe inglés y portugués de Brasil con proporción declarada 50/50.
- Respuestas deterministas en la configuración recomendada (temperature 0 en BF16).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Triaje de hallazgos de seguridad en pipelines CI/CD: el modelo puede revisar fragmentos de configuración y código en busca de patrones asociados a CWE y OWASP, con 8192 tokens de contexto suficientes para ficheros individuales y diffs, y un coste de inferencia mínimo en CPU o GPU de gama baja.
- Auditoría de políticas de privacidad: dado su ajuste en GDPR y LGPD, resulta adecuado para revisar borradores de políticas y detectar cláusulas incompletas o inconsistentes en inglés y portugués, generando una primera pasada que un jurista humano valida después.
- Asistente interno de AppSec para equipos de desarrollo: desplegado con Ollama en estaciones de trabajo, responde consultas sobre buenas prácticas y clasificación de vulnerabilidades sin enviar código a servicios externos, lo que encaja con requisitos de confidencialidad.
- Clasificación y enriquecimiento de tickets de seguridad: con temperature 0 y salida estructurada, puede etiquetar incidencias por categoría CWE u OWASP y priorizar severidad en un flujo automatizado.
- Formación y concienciación: genera explicaciones didácticas de vulnerabilidades y contramedidas en inglés o portugués para material interno de formación, con la ventaja de ejecutarse localmente y a 160 tok/s en una RTX 3060.
- Preprocesado en entornos con soberanía de datos: al caber en 1,26 GB, puede embeberse en appliances o entornos air-gapped donde no se permite tráfico saliente, actuando como primer filtro antes de escalar a un modelo mayor.
- Revisión de contratos de tratamiento de datos (DPA): útil como borrador de checklist de cláusulas exigidas por GDPR/LGPD, siempre con revisión legal posterior.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y de sus suites propietarias; no son benchmarks estándar de la comunidad.

| Modelo | Params | Tamano | Throughput | 25-Suite (/250) | KDS v1 (/28) | Blind Eval (/200) | Promptfoo (/5) |
|---|---|---|---|---|---|---|---|
| Kairos Sotos 3.0 Q5_K_M | 1.7B | 1,26 GB | 160,22 tok/s | 249,0 / 250 | 26 / 28 (92,9 %) | 187 / 200 (93,5 %) | 5 / 5 |
| Kairos Sotos 3.0 BF16 | 1.7B | 3,47 GB | 79,85 tok/s | 247,0 / 250 | 25 / 28 | no disponible | 4 / 4 (incierto) |
| Kairos Sotos 2.0 | 4B | no disponible | 35,91 tok/s | no disponible | no disponible | 169 / 200 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3-1,5 GB para Q5_K_M y 3,5-4 GB para BF16, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 (referencia del autor, 160,22 tok/s con Q5_K_M), RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; también en CPU y en Apple Silicon mediante la edición MLX.
- Opciones de despliegue: Ollama (Modelfile incluidos), llama.cpp, y otros runners compatibles con GGUF; vLLM y TGI no están documentados para este artefacto en la información disponible.
- Latencia y throughput: 160,22 tok/s en RTX 3060 con Q5_K_M y 79,85 tok/s en BF16, según el autor; no hay datos de latencia por petición ni de throughput con batching.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sotos 3.0 1.7B | 1,7B | 8192 | Ciberseguridad y privacidad, EN/PT | lfm1.0 | GGUF y MLX en Hugging Face |
| Kairos Sotos 2.0 | 4B | no disponible | Ciberseguridad, EN/PT | no disponible | Repositorio del mismo autor |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Modelo base generalista | lfm1.0 | Pesos originales en Hugging Face |

Frente al modelo base, este ajuste añade especialización y formato GGUF listo para Ollama, a costa de un dominio más estrecho. Frente a Sotos 2.0, reduce parámetros y tamaño a cambio de mejores resultados en las suites del propio autor, aunque la comparación no es verificable de forma independiente. No se dispone de comparaciones con modelos de ciberseguridad de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las métricas (249/250, 93,5 %, 160,22 tok/s) provienen de suites internas del autor y no han sido replicadas por terceros; no deben equipararse a benchmarks estándar.
- Riesgo de alucinación relevante en un dominio de seguridad: puede inventar identificadores CWE, referencias normativas o vectores de ataque plausibles pero incorrectos; toda salida debe validarse.
- Cobertura lingüística limitada a inglés y portugués de Brasil; el rendimiento en castellano no está documentado.
- Contexto de 8192 tokens, insuficiente para revisiones de repositorios completos o documentos extensos.
- Licencia lfm1.0: es necesario revisar los términos del LICENSE del repositorio antes de uso comercial, ya que se trata de una licencia "other" derivada del modelo base.
- Especialización estrecha: no es adecuado como asistente generalista ni para tareas ajenas a seguridad y privacidad.
- Solo hay dos cuantizaciones publicadas (Q5_K_M y BF16); no hay variantes Q4 o Q8 documentadas.
- El uso de etiquetas think requiere seguir los Modelfile para evitar degradación en la calidad de respuesta.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b
- Edición MLX para Apple Silicon: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b-mlx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Pesos Q5_K_M: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b/resolve/main/kairos-sotos-3.0-1.7B.Q5_K_M.gguf
- Pesos BF16: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b/resolve/main/kairos-sotos-3.0-1.7B.BF16.gguf
- Modelfile Q5_K_M: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b/resolve/main/Modelfile.Q5_K_M
- Modelfile BF16: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b/resolve/main/Modelfile.BF16
