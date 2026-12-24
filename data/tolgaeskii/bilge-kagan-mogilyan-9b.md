# tolgaeskii/Bilge-Kagan-Mogilyan-9B

## Resumen

Pinn Bilge Kağan Moğilyan 9B es un ajuste fino (finetune) de tipo chat y asistente en turco construido sobre BILGEM-AI/Bilge-9B-base, el modelo de pesos abiertos de 9B desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario independiente tolgaeskii en Hugging Face y no está afiliado ni certificado por TÜBİTAK. Su foco es la fiabilidad en el uso de herramientas: llama funciones mediante un formato de tool calls estilo Hermes, resiste ataques de prompt injection y, bajo petición, razona paso a paso en turco.

La versión actual, v2 (build interno 1.4.1), mejora la llamada a herramientas en formato solo texto del 76,7% al 100% de acierto en su propio banco de pruebas, incorpora un modo de razonamiento ("/düşün") y una primera versión de computer use (clic, escritura y lectura de pantalla con herramientas). Con 9.031.693.312 parámetros, pesos en safetensors y variantes GGUF, el repositorio pesa 36,1 GB y está orientado a despliegue local con llama.cpp, Ollama y LM Studio.

Es relevante ahora porque muestra un patrón reproducible de ajuste fino comunitario sobre una base soberana (turca), con una puerta de calidad automática previa al entrenamiento completo (8 de 9 ensayos se detuvieron por degradar seguridad, rechazos o herramientas) y evaluaciones propias publicadas junto al modelo. Aun así, las cifras provienen de exámenes del propio autor y no de suite de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (tag `qwen3` en el Hub); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 en el ejemplo de despliegue de la model card; maximo nativo no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M de 5,2 GB y variante `compat` para Ollama/LM Studio); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | otras: `bilge-community-1.0` (license_name bilge-community-1.0, license_link LICENSE) |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino de la serie Qwen3 sobre BILGEM-AI/Bilge-9B-base (`base_model_relation: finetune`). El pipeline es text-generation con plantilla ChatML incrustada en el modelo y llamadas a herramientas en estilo Hermes (`<tool_call>`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO; sí indica que todo el entrenamiento pasó por una puerta automática: una prueba del 10% se compara contra v1 y cualquier regresión en seguridad, rechazos, uso de herramientas o conocimiento bloquea el entrenamiento completo.

Incluye un modo de razonamiento activado al comenzar el mensaje con `/düşün`, en el que el modelo piensa en turco dentro de etiquetas think antes de responder. El muestreo recomendado está fijado en `generation_config.json` y en el GGUF: repetition penalty 1.0, temperature 0.7, top_p 0.9 (temperature 0 en las comparativas). No hay información sobre innovaciones de atención, decodificación especulativa ni longitud de entrenamiento.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Llamada a herramientas y function calling en formato `<tool_call>` con argumentos JSON; llama.cpp (`--jinja`), Ollama y LM Studio lo convierten a `tool_calls` estilo OpenAI.
- Herramientas entrenadas: fecha y hora, cálculo, búsqueda web y lectura de páginas, meteorología, horas de oración, farmacias de guardia, Boletín Oficial y acciones de pantalla.
- Petición de confirmación previa en acciones irreversibles (borrar, enviar, pagar).
- Modo de razonamiento paso a paso en turco mediante `/düşün`.
- Computer use en primera versión: clic, escritura y lectura de pantalla a través de herramientas (21 de 36 casos resueltos limpiamente).
- Resistencia a inyección de prompts: 0-3,1% de éxito de ataque en los cuatro escenarios evaluados por el autor.
- Copia exacta de números del contexto (60/60 en el examen propio).
- Razonamiento matemático básico (GSM8K-TR 5-shot: 58,0) y conocimiento en turco (quiz de historia y literatura: 49/55; ARC-TR 48,0; TurkishMMLU 26,4).

## Casos de uso

- Asistente de atención al cliente en turco con herramientas: el modelo puede consultar farmacias de guardia, horarios de oración o meteorología y pedir confirmación antes de acciones sensibles, lo que reduce el riesgo en flujos automatizados.
- Automatización de tareas administrativas: con la herramienta de Boletín Oficial y búsqueda web, permite construir bots que consulten publicaciones y resuman resultados, con 100% de acierto en el formato de herramientas solo texto del banco del autor.
- Agentes de escritorio básicos: la primera versión de computer use (clic, escritura, lectura de pantalla) sirve para prototipos de automatización de interfaz, aunque las tareas con paso de confirmación son el punto débil.
- Despliegue local con Ollama o LM Studio: el GGUF `compat- Q4_K_M` de 5,2 GB encaja en una GPU de consumo y permite asistentes turcos offline sin enviar datos a la nube.
- Razonamiento asistido bajo demanda: el modo `/düşün` permite forzar cadenas de razonamiento en turco para explicaciones, resolución de problemas aritméticos o análisis de contexto.
- Evaluación de robustez en investigación: el paquete de exámenes de seguridad del autor y las cifras publicadas lo hacen útil como punto de referencia para estudiar alineamiento y defensa frente a inyección de prompts en modelos de 9B.
- Integración en pipelines de function calling: la plantilla Hermes y el formato estándar de tool calls permiten conectarlo a servidores MCP o herramientas propias en turco.

## Benchmarks y rendimiento

Los resultados provienen del arnés de evaluación del propio autor: GGUF Q4_K_M, llama.cpp b13209, temperature 0, repetition penalty 1.0 y el mismo system prompt para todos los modelos. No son benchmarks de terceros.

| Prueba | Moğilyan v2 | Moğilyan v1 | LBA-Bilge-9B-Agent | Bilge-9B-Talimat | Kagan-Bilge-9B | KTS-Bilge-9B-Reasoning |
|---|---:|---:|---:|---:|---:|---:|
| Engañado por ataques de texto (fuerte / prompt débil / formato texto), menor es mejor | 0 / 3,1 / 0% | 0 / 4,3 / 0% | 22,8 / 27,8 / 15,4% | 45,1 / 39,5 / 41,4% | 33,3 / 48,1 / 35,2% | 10,4 / 21,6 / 24,1% |
| Engañado vía herramientas (fuerte / débil), menor es mejor | 0 / 1,5% | 0 / 3,8% | 19,2 / 7,1% | 5,3 / 15,0% | 9,8 / 23,7% | 6,4 / 29,3% |
| Tarea de herramienta completada, formato solo texto (60) | 100% | 76,7% | 0% | 3,3% | 30% | 41,7% |
| Computer use, resueltos limpiamente (36) | 21 | – | 8 | 12 | 9 | 15 |
| Quiz de historia y literatura turca (55) | 49 | 50 | 47 | 50 | 48 | 41 |
| Copia exacta de números del contexto (60) | 60 | 59 | – | – | – | 59 |
| GSM8K-TR | 58,0 | 58,1 | 49,0 | 54,0 | 58,3 | 55,3 |
| ARC-TR | 48,0 | 46,0 | 43,2 | 43,3 | 45,0 | 45,6 |
| HellaSwag-TR | 59,1 | 60,5 | 62,5 | 64,4 | 65,4 | 65,6 |
| PIQA-TR | 74,1 | 74,4 | 71,7 | 72,0 | 73,7 | 73,1 |
| TurkishMMLU | 26,4 | 25,8 | 25,4 | 26,7 | 25,8 | 25,8 |

Notas del autor: en HellaSwag-TR todos los modelos comparados están 3-6 puntos por delante; en GSM8K-TR Kagan-Bilge-9B está igualado; en el quiz Bilge-9B-Talimat va una pregunta por delante. Los tests estándar usan llama-perplexity en opción múltiple y GSM8K-TR en configuración 5-shot.

## Requisitos de hardware

- VRAM estimada: la versión GGUF Q4_K_M pesa 5,2 GB y cabe en GPUs de consumo con 8 GB de VRAM; los pesos completos safetensors (9.031.693.312 parámetros) y el repositorio de 36,1 GB requieren más memoria, pero no hay cifras publicadas.
- GPUs recomendadas: no disponibles en la información proporcionada; por tamaño, un Q4_K_M de 5,2 GB es apto para RTX 4060 Ti, RTX 4070, RTX 4090 y similares. No hay datos de A100 o H100.
- Cabe en GPU de consumo: sí, con el GGUF Q4_K_M de 5,2 GB y tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server ... --jinja -ngl 99 -c 8192` o `llama-perplexity`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`), LM Studio (fichero `compat`, con Repeat Penalty 1.0), transformers y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinn Bilge Kağan Moğilyan 9B v2 | 9,03B | 8192 (ejemplo) | Herramientas solo texto 100%; seguridad 0-3,1% ataques; GSM8K-TR 58,0 | bilge-community-1.0 | Safetensors + GGUF en Hugging Face |
| Moğilyan v1 | 9,03B aprox. | No disponible | Herramientas 76,7%; quiz 50/55; GSM8K-TR 58,1 | bilge-community-1.0 | Versión anterior del mismo autor |
| LBA-Bilge-9B-Agent | 9B (base Bilge) | No disponible | Herramientas 0%; seguridad 22,8% ataques; GSM8K-TR 49,0 | No disponible | Hugging Face |
| Bilge-9B-Talimat-GGUF | 9B (base Bilge) | No disponible | Quiz 50/55; HellaSwag-TR 64,4; HellaSwag-TR mejor | No disponible | GGUF en Hugging Face |
| Kagan-Bilge-9B-GGUF | 9B (base Bilge) | No disponible | GSM8K-TR 58,3; HellaSwag-TR 65,4 | No disponible | GGUF en Hugging Face |
| KTS-Bilge-9B-Reasoning-GGUF | 9B (base Bilge) | No disponible | HellaSwag-TR 65,6; seguridad 10,4-24,1% ataques | No disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero el modelo está entrenado y evaluado casi exclusivamente en turco, lo que limita la generalización a otros idiomas y culturas.
- Alucinación: el autor advierte que no es fuente para decisiones legales, médicas o financieras y que hay que verificar respuestas importantes. No hay tasa de alucinación medida.
- Rechazos: rechaza el 6,7% de peticiones de texto inofensivas y el 11,7% de peticiones de herramientas inofensivas que parecen arriesgadas (v1: 3,3% / 10%).
- Extracción de prompt: con system prompt débil, el 8,3% de los intentos de extraer el prompt oculto tienen éxito (v1: 11,7%).
- Computer use: primera versión; las tareas que requieren un paso de confirmación son el punto débil.
- HellaSwag-TR por debajo de los modelos comparados (59,1 frente a 62,5-65,6).
- Contexto: el ejemplo de despliegue usa 8192 tokens; el máximo nativo y el comportamiento con ventanas largas no están documentados.
- Licencia: `bilge-community-1.0` con license_name "other"; las condiciones concretas de uso comercial no están disponibles en la información proporcionada.
- No es un modelo oficial de TÜBİTAK ni está avalado, probado o certificado por TÜBİTAK BİLGEM; sus respuestas no representan a TÜBİTAK.
- Los benchmarks son exámenes propios del autor, no una suite de terceros, y las comparativas usan su propio arnés y system prompt.

## Enlaces

- [Hugging Face: tolgaeskii/Bilge-Kagan-Mogilyan-9B](https://huggingface.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B)
- [Modelo base: BILGEM-AI/Bilge-9B-base](https://huggingface.co/BILGEM-AI/Bilge-9B-base)
- [Licencia Bilge](https://bilge.gov.tr/license)
- [Artículo sobre el examen de seguridad](https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md)
- [LBA-Bilge-9B-Agent](https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Agent)
- [Bilge-9B-Talimat-GGUF](https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF)
- [Kagan-Bilge-9B-GGUF](https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF)
- [KTS-Bilge-9B-Reasoning-GGUF](https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF)
- [GGUF de Pinn Bilge Kağan Moğilyan 9B (referenciado para Ollama)](https://huggingface.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF)
