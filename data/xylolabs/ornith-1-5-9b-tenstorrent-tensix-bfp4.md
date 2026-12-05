# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo de lenguaje Ornith-1.5-9B (desarrollado por Ornith AI) preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix. Se trata de un modelo de generación de texto de 9.653.104.368 parámetros totales, construido sobre la arquitectura Qwen3.5, que combina capas de atención con capas DeltaNet (atención lineal de estado recurrente). El repositorio publica únicamente los pesos en formato BFP4 (bfloat4/bfloat8) empaquetados para el hardware Tensix, no un modelo listo para GPU convencional.

La relevancia de esta ficha radica en que es un ejemplo de cuantización específica para NPU: no se distribuye en GGUF ni en safetensors bf16 estándar, sino en un formato de bloque de coma flotante (bfloat4_b para entradas de DeltaNet, Q/K/V y MLP; bfloat8_b para salidas de DeltaNet y atención; el resto en bf16) que el runtime de Tenstorrent puede consumir directamente. El repo ocupa 19,3 GB, aunque la carpeta empaquetada `bfp4/` ocupa 8,231 GB.

El modelo base soporta generación de texto con modo de razonamiento (thinking) y plantilla de chat propia, y está orientado a inglés y coreano. La licencia es MIT, heredada del modelo base, con la salvedad de que el modelo base deriva de Qwen3.5 (Apache 2.0) y que las herramientas de empaquetado (`pack_tensix.py`, `verify_grid.py`) son Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: atención + capas DeltaNet (atención lineal) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: bfloat4_b (entradas DeltaNet, Q/K/V, MLP) + bfloat8_b (salidas DeltaNet y atención) + bf16 (resto); referencia Q4_K_M-imat en llama.cpp para comparación |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base); Qwen3.5 upstream Apache 2.0; herramientas de empaquetado Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4/`); no GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre la arquitectura Qwen3.5, que combina bloques de atención estándar con capas DeltaNet, un mecanismo de atención lineal de estado recurrente que reduce el coste computacional en secuencias largas. La model card de esta versión cuantizada no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esa información correspondería a la model card del modelo base `ornith-ai/Ornith-1.5-9B`, no incluida en la información proporcionada.

La innovación técnica de esta ficha es la cuantización BFP4 para Tensix: Xylolabs aplica un esquema de bloque de coma flotante con mantisa de 4 bits (bfloat4_b) a las entradas de DeltaNet, las proyecciones Q/K/V y las capas MLP, y bfloat8_b a las salidas de DeltaNet y atención, dejando el resto en bf16. La model card reporta una divergencia media de KL respecto a BF16 de 0,0545 para `bfp4/`, frente a 0,0375 para Q4_K_M-imat de llama.cpp, lo que indica una pérdida de fidelidad algo mayor que la cuantización de 4 bits convencional pero con un empaquetado orientado al hardware Tensix. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo.

## Capacidades

- Generación de texto autoregresiva con plantilla de chat propia (`apply_chat_template`).
- Modo de razonamiento (thinking) activable o desactivable mediante el parámetro `enable_thinking` de la plantilla de chat.
- Capacidad multimodal declarada en el código de ejemplo: se carga con `AutoModelForImageTextToText`, lo que sugiere soporte de entrada de imagen y texto, aunque la model card no detalla las capacidades de visión.
- Idiomas: inglés y coreano según los metadatos; no se declara soporte de castellano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar el modelo en NPUs Tensix mediante los scripts de empaquetado incluidos, aprovechando el formato BFP4 para reducir el espacio de pesos a 8,231 GB empaquetados frente a 17,91 GB en bf16.
- Inferencia de texto en inglés y coreano: el modelo puede usarse para generación de texto y asistentes conversacionales en esos dos idiomas, con la plantilla de chat del modelo base.
- Razonamiento con modo thinking: para tareas que requieren cadena de razonamiento explícita, se puede activar `enable_thinking=True` en la plantilla de chat y desactivarlo en consultas de baja latencia.
- Evaluación de cuantización: sirve como referencia para medir el impacto de BFP4 frente a Q4_K_M en tareas de generación, usando la métrica de KL reportada (0,0545 frente a 0,0375).
- Investigación en hardware alternativo: útil para estudiar el rendimiento de modelos de 9B en NPUs Tensix frente a GPU convencionales.
- Prototipado de pipelines multimodales: dado que se carga con `AutoModelForImageTextToText`, puede emplearse en experimentos de entrada imagen-texto, aunque la model card no detalla el alcance de visión.
- Verificación de integridad de pesos: los scripts `verify_grid.py` permiten validar el empaquetado antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la divergencia media de KL respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (Tensix) | 8,231 | 0,0545 |
| bf16 (original) | 17,91 | 0 |
| Q4_K_M-imat (llama.cpp) | 5,780 | 0,0375 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repo empaquetado ocupa 8,231 GB, y el repo completo 19,3 GB.
- GPU recomendadas: no aplica para el formato BFP4, que está destinado a NPUs Tenstorrent Tensix; para el modelo base en bf16 se requeriría hardware con al menos ~18 GB de memoria.
- Cabe en GPU consumer: el formato BFP4 no está pensado para GPU consumer; el modelo base en bf16 podría caber en GPUs con 24 GB o más, pero no se confirma en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` para carga en bf16; scripts `pack_tensix.py` y `verify_grid.py` para Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 | 9,65B | no disponible | MIT | BFP4 Tensix | Hugging Face (157 descargas) |
| Ornith-1.5-9B (base) | 9,65B | no disponible | MIT | bf16 safetensors | Hugging Face |
| Qwen3.5 (upstream) | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El formato BFP4 está acoplado al hardware Tenstorrent Tensix; no es directamente ejecutable en GPU convencional sin conversión.
- La divergencia KL de 0,0545 frente a BF16 es superior a la de Q4_K_M (0,0375), lo que implica mayor degradación de la distribución de salida.
- Solo se declaran los idiomas inglés y coreano; no hay soporte declarado de castellano.
- No se detalla la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- No se documentan sesgos conocidos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia MIT del modelo base convive con la Apache 2.0 de Qwen3.5 upstream; es necesario conservar `UPSTREAM_QWEN_LICENSE` y `NOTICE` en la redistribución.
- El repo tiene 0 likes y 157 descargas, lo que indica baja validación comunitaria.
- La model card fue renombrada y recortada en noviembre de 2026; conviene verificar la versión vigente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Página de Ornith-1.5: https://ornith.ai/ornith_1_5.html
