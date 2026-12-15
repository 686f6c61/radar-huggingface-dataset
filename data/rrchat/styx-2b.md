# rrchat/Styx-2B

## Resumen

Styx-2B es un modelo de lenguaje compacto de 2.516.756.480 parámetros desarrollado por rrchat, perteneciente a la línea RR-Gen2 y obtenido mediante fine-tuning de `openbmb/MiniCPM5-2B`. Está orientado a la generación de respuestas directas con latencia muy baja en inglés y ruso, sacrificando puntuaciones en benchmarks en favor de la velocidad de extremo a extremo. Se distribuye en formato `transformers` con pesos fusionados completos y cuenta con builds GGUF en el repositorio `rrchat/Styx-2B-GGUF`.

El modelo está diseñado para casos donde la latencia y el consumo de VRAM son críticos: enrutadores de peticiones, agentes locales ligeros con soporte de MCP y tool calling, y asistentes interactivos. Según la model card, en hardware idéntico (RTX 3060 12 GB, cuantización Q5_K_M, `enable_thinking=False`) completa evaluaciones entre 1,5 y 3 veces más rápido que su modelo base; frente a MiniCPM5-2B concreta una mejora de 3,2 veces en tiempo total (28,5 min frente a 90,3 min a 129,9 tok/s), 11,1 veces en GPQA Diamond y 9,9 veces en LiveCodeBench v6.

Su relevancia actual radica en ofrecer una alternativa de 2B parámetros con licencia Apache 2.0, bilingüe inglés/ruso, optimizada para inferencia rápida en GPU de consumo y con soporte explícito de function calling y agentes. La arquitectura heredada de MiniCPM5-2B es de tipo transformer denso (no MoE), con 2,5 mil millones de parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de openbmb/MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 (aproximadamente 2,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa `-c 16384`) |
| Tipos de cuantizacion | GGUF (builds disponibles en rrchat/Styx-2B-GGUF; evaluado con Q5_K_M y KV-cache Q8_0); pesos originales en bfloat16 |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers); GGUF en el repositorio complementario |

## Arquitectura y entrenamiento

Styx-2B es un fine-tuning del modelo base `openbmb/MiniCPM5-2B`, de arquitectura transformer densa con 2.516.756.480 parámetros. El autor no detalla en la información disponible la composición del dataset de fine-tuning, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que el ajuste se realizó con la herramienta Unsloth (etiqueta `unsloth` en los metadatos) y que el repositorio contiene los pesos fusionados completos en formato `transformers`, con `base_model_relation: finetune`.

La innovación técnica principal no reside en la arquitectura, sino en el objetivo del ajuste: suprimir las cadenas de razonamiento extensas para emitir respuestas directas y concisas. La model card explica que, incluso con `enable_thinking=False`, los modelos base siguen generando derivaciones paso a paso y agotan con frecuencia los límites de longitud, mientras que Styx-2B responde de inmediato. El modelo expone un parámetro `enable_thinking` en la plantilla de chat, orientado a este comportamiento de respuesta directa. El autor anuncia además una variante RR-Gen2-Thinking para cargas donde la precisión en matemáticas y código complejos tenga prioridad sobre la latencia.

## Capacidades

- Generación de texto en inglés y ruso (modelo bilingüe).
- Respuestas directas y concisas con baja latencia, orientadas a instrucciones y conversación.
- Soporte de tool calling y function calling, según las etiquetas del repositorio (`tool-use`, `function-calling`).
- Soporte de agentes y razonamiento multi-paso, con integración MCP (`mcp`, `agent`).
- Uso como enrutador de peticiones (`router`): la model card incluye un ejemplo de clasificación de solicitudes en las categorías billing, support o code.
- Generación de código (`code` en las etiquetas).
- Modo de respuesta directa controlable mediante `enable_thinking=False` en la plantilla de chat.
- Compatibilidad con endpoints y text-generation-inference (`endpoints_compatible`, `text-generation-inference` en las etiquetas).
- No se documentan capacidades de visión, audio ni modo thinking activo en la información disponible.

## Casos de uso

- Enrutador de peticiones en producción: el modelo clasifica solicitudes entrantes (facturación, soporte, código, etc.) con la latencia mínima que exige un router de API; la model card lo propone explícitamente y el ejemplo de quick start muestra una clasificación de tres categorías.
- Agentes locales ligeros con MCP: gracias a las etiquetas `agent`, `tool-use` y `mcp`, puede ejecutar bucles de llamada a herramientas en equipos con GPU de consumo, donde un modelo de 2,5B en Q5_K_M cabe holgadamente en 12 GB de VRAM.
- Asistente interactivo de baja latencia: el ajuste para respuestas directas evita derivaciones largas, lo que reduce el tiempo hasta el primer token percibido y el total de la respuesta en conversaciones multi-turno.
- Atención al cliente bilingüe inglés/ruso: el soporte nativo de ambos idiomas permite atender consultas en ruso sin modelos adicionales, con respuestas concisas adecuadas a chat.
- Generación de código asistida en pipelines de CI/CD: la etiqueta `code` y el soporte de function calling permiten integrarlo en herramientas que sugieren parches o clasifican errores de build, priorizando la velocidad sobre el razonamiento profundo.
- Clasificación y extracción de datos en streaming: su huella reducida y su velocidad (129,9 tok/s medidos en RTX 3060 con Q5_K_M) lo hacen apto para procesar lotes de peticiones cortas en tiempo casi real.
- Despliegue en el borde (edge): las etiquetas `edge`, `small-lm` y `low-latency` apuntan a entornos con recursos limitados donde un modelo de 2,5B cuantizado es viable.

## Benchmarks y rendimiento

La model card no publica una tabla numérica de puntuaciones por benchmark, sino comparativas de tiempo de finalización de evaluaciones entre modelos de la familia RR-Gen2 y sus bases. Los datos disponibles se recogen a continuación:

| Comparativa | Metrica | Styx-2B / RR-Gen2 | Modelo base / referencia |
|---|---|---|---|
| Styx-2B vs MiniCPM5-2B | Tiempo total de evaluacion | 28,5 min (129,9 tok/s) | 90,3 min |
| Styx-2B vs MiniCPM5-2B | GPQA Diamond | 2,3 min | 25,0 min |
| Styx-2B vs MiniCPM5-2B | LiveCodeBench v6 | 1,9 min | 18,4 min |
| Styx-2B vs MiniCPM5-2B | MMLU-Redux | 1,1 min | 5,6 min |
| Hydra-9B vs Qwen3.5-9B | Tiempo total de evaluacion | 64,0 min | 224,5 min |
| Argus-12B vs Gemma 4 12B-it | Tiempo total de evaluacion | 123,3 min | 212,1 min |

Condiciones de evaluacion declaradas: RTX 3060 12 GB, cuantizacion Q5_K_M, KV-cache Q8_0, `-c 16384`, `enable_thinking=False`, `temp=0.2`. La model card indica que, en puntuaciones brutas de benchmark, los modelos RR-Gen2 quedan por detrás de sus bases, con la excepción de Argus-12B en GPQA Diamond (68,33 % frente a 65,0 %). No se han publicado puntuaciones absolutas de MMLU, HumanEval o GSM8K para Styx-2B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (5,0 GB de repositorio), alrededor de 5-6 GB de VRAM; con cuantizacion GGUF Q5_K_M, aproximadamente 1,8-2,5 GB para pesos más el KV-cache (evaluado con Q8_0 y contexto de 16.384 tokens).
- GPU recomendadas: la evaluacion oficial se realizó en una RTX 3060 de 12 GB; el modelo cabe en cualquier GPU consumer con 4 GB o más en cuantizaciones bajas (RTX 3050, RTX 4060, RTX 3060, etc.). Para despliegues de mayor concurrencia son adecuadas A100, H100 o L40S, aunque el tamaño del modelo no las requiere.
- Cabe en GPU consumer: sí, con holgura en RTX 3060 12 GB y en tarjetas de 6-8 GB usando GGUF.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), llama.cpp/Ollama mediante los builds GGUF de `rrchat/Styx-2B-GGUF`, y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en los metadatos).
- Latencia y throughput estimados: 129,9 tok/s medidos en RTX 3060 12 GB con Q5_K_M, KV-cache Q8_0 y contexto de 16.384 tokens; finalización de la batería completa de evaluaciones en 28,5 min, frente a 90,3 min del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Styx-2B | 2,5B | No disponible (evaluado a 16.384) | Apache 2.0 | Respuesta directa, baja latencia, en/ru | Hugging Face (transformers y GGUF) |
| MiniCPM5-2B (base) | 2,5B | No disponible | No disponible en la informacion | Modelo base con razonamiento verboso | Hugging Face (openbmb/MiniCPM5-2B) |
| Hydra-9B (RR-Gen2) | 9B | No disponible | No disponible en la informacion | Misma familia, 3,5x mas rapido que Qwen3.5-9B | Hugging Face (rrchat) |
| Argus-12B (RR-Gen2) | 12B | No disponible | No disponible en la informacion | Misma familia, 1,7x mas rapido que Gemma 4 12B-it | Hugging Face (rrchat) |

La comparativa directa más relevante es con su modelo base MiniCPM5-2B: mismo tamaño y misma arquitectura, pero Styx-2B prioriza latencia (3,2 veces más rápido en la batería completa) a costa de puntuaciones brutas. Frente a alternativas de otros fabricantes en el rango de 2-3B no se proporcionan datos comparativos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tuning sobre MiniCPM5-2B, hereda los sesgos del modelo base y del dataset de ajuste, no detallado.
- Riesgo de alucinación: el ajuste para respuestas directas sin cadenas de razonamiento puede aumentar el riesgo de respuestas confiadas pero incorrectas en tareas que requieren verificación paso a paso; la propia model card reconoce que las puntuaciones brutas de benchmark quedan por detrás del modelo base.
- Limitaciones de contexto e idioma: solo se declaran inglés y ruso; no hay soporte documentado de español ni de otros idiomas. La longitud máxima de contexto no se especifica en la información disponible (la evaluación usa 16.384 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo está pensado para tareas de baja latencia y respuestas cortas; no es adecuado para matemáticas o código complejos donde se requiera razonamiento extendido (el autor remite a la futura variante RR-Gen2-Thinking). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria extensa. La fecha de creación del repositorio (2026-12-15) indica que es un lanzamiento muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrchat/Styx-2B
- Builds GGUF: https://huggingface.co/rrchat/Styx-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Organización rrchat: https://huggingface.co/rrchat
