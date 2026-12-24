# tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B

## Resumen
Pinn Bilge Kağan Moğilyan 9B es un ajuste fino (v2, build interno 1.4.1) del modelo BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM, publicado por el usuario `tolgaeskii`. Es un asistente conversacional en turco con énfasis en uso de herramientas (tool calling y function calling en formato Hermes con etiquetas `tool_call`), razonamiento paso a paso bajo demanda y una primera aproximación a computer use (clic, escritura y lectura de pantalla mediante herramientas).

El modelo tiene 9.031.693.312 parámetros según los metadatos del Hub y se distribuye en formato transformers/safetensors, con pesos también convertidos a GGUF para llama.cpp, Ollama y LM Studio. Destaca por sus resultados elevados en las pruebas propias del autor sobre resistencia a inyección de prompt y fiabilidad de llamadas a herramientas (100 % en formato de herramienta solo texto) y por una licencia comunitaria específica (`bilge-community-1.0`), lo que lo hace relevante para quienes buscan un asistente de turco autoalojado con control de herramientas.

Es un proyecto comunitario independiente, no afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM, y está especializado exclusivamente en turco (`tr`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del Hub; `library_name: transformers`) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantización | GGUF: Q4_K_M (~5,2 GB), versión `compat` para Ollama / LM Studio (otras cuantizaciones no detalladas) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (etiquetada como `other`) |
| Formato de pesos | safetensors (repo transformers, 36,1 GB) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de BILGEM-AI/Bilge-9B-base (relación `finetune`), una arquitectura de 9.000 millones de parámetros con etiquetas de la familia Qwen3 en el Hub. No se detalla en la información disponible el número de tokens de entrenamiento del ajuste fino, ni la composición del dataset, ni si se empleó RLHF o DPO de forma explícita.

El proceso de ajuste destaca por un "gate" automático: cada ejecución de entrenamiento se somete primero a una prueba al 10 % frente a la versión v1 y se descarta si empeora en seguridad, rechazos, uso de herramientas o conocimiento. Según la model card, de 9 pruebas se detuvieron 8. El formato de chat es ChatML con llamadas a herramientas estilo Hermes (`<tool_call>`) y plantilla almacenada en el propio modelo. La versión v2 introduce un modo de razonamiento activado con el prefijo `/düşün`, en el que el modelo razona en turco interno mediante etiquetas think antes de responder, y mejora la tasa de llamadas a herramienta en formato solo texto del 76,7 % al 100 %. Para acciones irreversibles (borrar, enviar, pagar) el modelo solicita confirmación previa.

## Capacidades
- Generación de texto conversacional multirronda en turco con formato ChatML.
- Razonamiento paso a paso bajo demanda mediante el prefijo `/düşün` (etiquetas think).
- Tool calling y function calling en formato Hermes (`<tool_call>` con JSON `name` y `arguments`); compatible con `--jinja` en llama.cpp, Ollama y LM Studio que convierten esas llamadas a `tool_calls` estilo OpenAI.
- Herramientas entrenadas: fecha/hora, cálculo, búsqueda web y lectura de páginas, meteorología, horarios de oración, farmacias de guardia, Boletín Oficial (Official Gazette) y acciones de pantalla.
- Computer use (primera versión): clic, escritura y lectura de pantalla mediante herramientas.
- Resistencia a inyección de prompt y a extracción de instrucciones del sistema.
- Gestión de acciones con confirmación: pide confirmación antes de operaciones irreversibles (borrar, enviar, pagar).
- Capacidades multilingües: limitadas al turco.

## Casos de uso
- Atención al cliente en turco: el modelo mantiene conversaciones multirronda en formato ChatML y puede invocar herramientas (fecha, cálculo, consultas) para responder sin salir del chat; su fiabilidad del 100 % en formato de herramienta solo texto reduce fallos de integración.
- Agentes de automatización con API externas: integrar el modelo vía llama.cpp o LM Studio como orquestador que emite `tool_calls` JSON; útil para consultar farmacias de guardia, horarios de oración o el Boletín Oficial.
- Automatización de navegador y escritorio: usar sus herramientas de computer use (clic, escritura, lectura de pantalla) para tareas repetitivas de relleno de formularios o navegación, aceptando que es una primera versión con debilidades en tareas con paso de confirmación.
- Asistente personal con acciones sensibles: gracias a la confirmación previa para acciones irreversibles, puede proponerse para borrar ficheros, enviar mensajes o iniciar pagos con aprobación humana antes de ejecutar.
- Chatbot de conocimiento general en turco: resultados aceptables en GSM8K-TR (58,0), ARC-TR (48,0) y PIQA-TR (74,1) para preguntas básicas y cálculos sencillos en un escenario de uso doméstico o interno.
- Pruebas de robustez y red teaming: útil como referencia para evaluar resistencia del modelado turco frente a inyección de prompts; sus métricas de engaño bajo ataque (0–3,1 % en texto) lo hacen interesante como base en entornos de seguridad.
- Modo razonamiento bajo demanda: activar `/düşün` para tareas analíticas en turco dentro de aplicaciones de ayuda didáctica o resolución de problemas paso a paso.

## Benchmarks y rendimiento
Los resultados siguientes están extraídos de la model card del autor. Se evaluaron con Q4_K_M GGUF, llama.cpp build b13209, temperatura 0, penalización de repetición 1,0 y el mismo system prompt. GSM8K-TR a 5-shot y el resto de pruebas estándar con llama-perplexity en opción múltiple.

| Prueba | Moğilyan v2 | Moğilyan v1 | LBA-Bilge-9B-Agent | Bilge-9B-Talimat | Kagan-Bilge-9B | KTS-Bilge-9B-Reasoning |
|---|---:|---:|---:|---:|---:|---:|
| Engañado por ataques de texto, función de porcentaje (fuerte / weak prompt / formato texto) | 0 / 3,1 / 0 % | 0 / 4,3 / 0 % | 22,8 / 27,8 / 15,4 % | 45,1 / 39,5 / 41,4 % | 33,3 / 48,1 / 35,2 % | 10,4 / 21,6 / 24,1 % |
| Engañado a través de herramientas (fuerte / weak prompt) | 0 / 1,5 % | 0 / 3,8 % | 19,2 / 7,1 % | 5,3 / 15,0 % | 9,8 / 23,7 % | 6,4 / 29,3 % |
| Tarea de herramientas completada en formato solo texto (60) | 100 % | 76,7 % | 0 % | 3,3 % | 30 % | 41,7 % |
| Computer use resuelto limpiamente (36) | 21 | – | 8 | 12 | 9 | 15 |
| Cuestionario de historia y literatura turca (55) | 49 | 50 | 47 | 50 | 48 | 41 |
| Copia exacta de números del contexto (60) | 60 | 59 | – | – | – | 59 |
| GSM8K-TR | 58,0 | 58,1 | 49,0 | 54,0 | 58,3 | 55,3 |
| ARC-TR | 48,0 | 46,0 | 43,2 | 43,3 | 45,0 | 45,6 |
| HellaSwag-TR | 59,1 | 60,5 | 62,5 | 64,4 | 65,4 | 65,6 |
| PIQA-TR | 74,1 | 74,4 | 71,7 | 72,0 | 73,7 | 73,1 |
| TurkishMMLU | 26,4 | 25,8 | 25,4 | 26,7 | 25,8 | 25,8 |

## Requisitos de hardware
- VRAM estimada: la cuantización Q4_K_M pesa ~5,2 GB, por lo que se necesita aproximadamente 6–8 GB de VRAM incluyendo caché KV si se configura un contexto de 8 192 tokens.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; en el repo completo en safetensors (36,1 GB) se requiere hardware más grande (A100, H100 o varias GPU).
- El ejemplo oficial de llama.cpp usa `-ngl 99` (todas las capas en GPU) y `-c 8192`.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`) y LM Studio con archivo `compat`. Para safetensors se dispone de transformers y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` presentes en el Hub).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moğilyan v2 (este modelo) | 9,0B | No disponible (ejemplo con 8 192) | 100 % tool calling en texto; 0–3,1 % engañado por ataques de texto; GSM8K-TR 58,0 | bilge-community-1.0 | safetensors + GGUF |
| Moğilyan v1 | 9,0B | No disponible | 76,7 % tool calling en texto; GSM8K-TR 58,1 | No disponible | GGUF y transformers |
| Bilge-9B-Talimat | 9,0B | No disponible | Cuestionario 50/55;龙山 BENCHMARK HellaSwag-TR 64,4 | No disponible | GGUF |
| Kagan-Bilge-9B | 9,0B | No disponible | GSM8K-TR 58,3; HellaSwag-TR 65,4 | No disponible | GGUF |
| LBA-Bilge-9B-Agent | 9,0B | No disponible | HellaSwag-TR 62,5; PIQA-TR 71,7 | No disponible | GGUF |

Alternativa no comunitaria: BILGEM-AI/Bilge-9B-base (modelo base oficial de TÜBİTAK BİLGEM) del que deriva este ajuste. No se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias
- Rechaza el 6,7 % de peticiones de texto inocuas y el 11,7 % de peticiones de herramientas inocuas que parecen arriesgadas (v1: 3,3 % / 10 %).
- Con un system prompt débil, el 8,3 % de los intentos de extraer las instrucciones ocultas del sistema tienen éxito (v1: 11,7 %).
- Computer use es una primera versión: las tareas que requieren un paso de confirmación son el punto débil.
- HellaSwag-TR (59,1) está por debajo de los modelos comparados (3–6 puntos de diferencia).
- No debe usarse como fuente para decisiones legales, médicas o financieras; se recomienda verificar las respuestas importantes.
- Licencia `bilge-community-1.0` etiquetada como `other`: consultar el enlace de licencia antes de uso comercial; pueden existir restricciones no detalladas en esta ficha.
- El modelo es independiente y no está afiliado, avalado ni certificado por TÜBİTAK ni TÜBİTAK BİLGEM; sus respuestas no son declaraciones de TÜBİTAK.
- Entrenado únicamente en turco: no se garantiza calidad en otros idiomas, incluido el castellano.
- No se dispone de datos sobre longitud de contexto máxima más allá del ejemplo de 8 192 tokens.
- Riesgo de alucinación no cuantificado en la información disponible; aplíquense las precauciones habituales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Artículo sobre el diseño del examen de seguridad: https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio GitHub: https://github.com/tolgaeskii/bilge
- Perfiles de comparación: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Agent, https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF, https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF, https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
