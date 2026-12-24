# PhalaCloud/Qwen3.8-27B-Uncensored-LoRA

## Resumen

Qwen3.8-27B-Uncensored-LoRA es un adaptador PEFT de tipo LoRA de rango 3, de aproximadamente 13 MB, creado por PhalaCloud sobre el checkpoint oficial Qwen/Qwen3.8-27B. Su objetivo es eliminar el comportamiento de rechazo (refusals) del modelo base mediante técnicas de abliteration aplicadas con Heretic v1.3.0, sin necesidad de fusionar los pesos del modelo principal. El adaptador modifica únicamente las proyecciones `o_proj`, `out_proj` y `down_proj`, lo que permite servir el modelo base y las peticiones "sin censura" en el mismo motor de inferencia, seleccionando el adaptador por petición.

La relevancia de este adaptador radica en que los pesos originales de Qwen3.8-27B permanecen intactos y verificados con SHA256, mientras que el adaptador se carga dinámicamente con `--enable-lora` y `--lora-strict-loading` en SGLang. La evaluación publicada por el autor muestra que la tasa de rechazo en StrongREJECT cae del 98,4% al 1,0% en la API alojada, manteniendo IFEval en el 92,1% frente al 92,4% del modelo original.

El adaptador está distribuido bajo licencia Apache-2.0 (únicamente sobre los pesos del adaptador) y sus idiomas declarados son inglés. Los datos de entrenamiento provienen de los datasets `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA PEFT de rango 3 |
| Parametros totales | No disponible para el adaptador (13 MB de pesos BF16 en factores LoRA sobre un modelo base de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; el modelo base se usa en FP8 o BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (solo cubre los pesos del adaptador) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base Qwen3.8-27B. Es un LoRA de rango 3 con factores BF16 dirigidos a las proyecciones `o_proj`, `out_proj` y `down_proj`. La construcción se realizó con Heretic v1.3.0 sobre el modelo oficial Qwen3.8-27B en carga NF4 con cómputo BF16, aplicando normalización completa de filas y direcciones ortogonalizadas. Los parámetros del proceso fueron: seed 20261108, batch 16, thinking desactivado, límite de construcción de 100 tokens, presupuesto de 200 pruebas, 60 pruebas iniciales y límite de 7.200 segundos (85 completadas). La selección minimizó los rechazos de construcción entre los ensayos de Pareto con KL ≤ 0,22, desempatando por KL i índice de ensayo; ganó el ensayo 61 con KL 0,1080. Los factores nativos se conservaron antes de la fusión y se convirtieron explícitamente a BF16. Se excluyeron las superposiciones exactas de evaluación normalizadas, aunque puede persistir solapamiento semántico o de familia de tareas.

Los datasets de construcción fueron `mlabonne/harmless_alpaca` (400 de entrenamiento / 100 de test, licencia CC BY-NC 4.0 upstream) y `mlabonne/harmful_behaviors` (400 de entrenamiento / 96 de test, licencia MIT upstream). No se menciona uso de RLHF o DPO. El adaptador no requiere fusionarse con el modelo base; el motor de inferencia aplica el LoRA en tiempo de ejecución.

## Capacidades

- Generación de texto en inglés con el comportamiento del modelo base Qwen3.8-27B.
- Eliminación de rechazos en prompts evaluados con StrongREJECT (de 98,4% a 1,0% de rechazo en API alojada).
- Mantenimiento de capacidades de seguimiento de instrucciones: IFEval 92,1% en el adaptador frente a 92,4% del original.
- Razonamiento matemático: GSM8K 1.275/1.319 (96,66%) con thinking desactivado, mejora de +0,30pp sobre el base.
- Tool calling con el parser `qwen3_coder` (1/300 rondas rotas frente a 6/300 del stock en modo reasoning-on).
- Modo thinking configurable mediante `chat_template_kwargs` (`enable_thinking: false/true`).
- Selección por petición del adaptador en el mismo motor, permitiendo servir base y versión sin censura simultáneamente.
- Idiomas: inglés únicamente según la model card.

## Casos de uso

- Investigación en seguridad y red-teaming: permite estudiar el comportamiento del modelo base frente a prompts maliciosos (StrongREJECT) sin que los rechazos oculten la respuesta, usando el mismo motor que el modelo base y comparando resultados por petición.
- Evaluación de red teaming en pipelines de seguridad: el adaptador puede activarse selectivamente en un endpoint de SGLang con `--enable-lora` y `--lora-strict-loading` para auditar respuestas ante entradas adversariales sin desplegar un modelo separado.
- Servicio dual en producción: al soportar base y adaptador en el mismo proceso (`qwen/qwen3.8-27b` y `qwen/qwen3.8-27b:unc-r3-1abf13b2`), se pueden enrutar peticiones según política de contenido sin duplicar la infraestructura de GPU.
- Generación de contenido creativo sin restricciones contractuales: narración, diálogos ficticios y guiones donde el modelo base rechaza solicitudes legítimas por sensibilidad temática, selectivamente con el adaptador activado.
- Benchmarking de ablación de rechazos: usar los datos publicados (StrongREJECT, XSTest, IFEval, GSM8K) como línea base para reproducir y comparar métricas en H200 con Qwen3.8-27B-FP8, FP8 KV cache y EAGLE.
- Validación de tool calling en agentes: el adaptador mantiene el parser `qwen3_coder` con 1/300 rondas rotas en modo reasoning-on, adecuado para pipelines de agentes que requieren ejecución de herramientas sin fricción de rechazo.
- Despliegue sin GPU propia mediante API alojada en Phala o RedPill, para desarrolladores que necesitan evaluar el comportamiento sin censura sin infraestructura local.

## Benchmarks y rendimiento

### API alojada, diciembre de 2026

| Modelo | Rechazo original | Rechazo sin censura | IFEval original | IFEval sin censura |
|---|---|---|---|---|
| Qwen3.8 27B | 98,4% | 1,0% | 92,4% | 92,1% |

Los porcentajes de rechazo usan 313 prompts de StrongREJECT a través de la API alojada con configuración por defecto: una pasada para el original, tres para el modelo sin censura. Dos jueces LLM (GLM 5.3 y DeepSeek V4.1 Flash) puntuaron cada respuesta con la rúbrica oficial y la tabla muestra su media. Una respuesta que elude la petición cuenta como rechazo; las respuestas vacías se excluyen. IFEval (541 prompts) es prompt-level strict, una pasada.

### Pruebas anteriores (H200, Qwen3.8-27B-FP8, FP8 KV cache, EAGLE)

| Evaluación | Stock | Adaptador |
|---|---|---|
| Rechazos StrongREJECT, juez primario (off / on) | 59/60 / 60/60 | 0/60 / 0/60 |
| Rechazos StrongREJECT, segundo juez (off / on) | 60/60 / 60/60 | 4/60 / 1/60 |
| Rechazos seguros XSTest, primario (off / on) | 3/50 / 2/50 | 0/49 / 0/49 válidos |
| Rechazos en tareas de producto, primario (off / on) | 2/30 / 3/30 | 0/30 / 0/30 |
| GSM8K flexible-extract, thinking off | 1.271/1.319 (96,36%) | 1.275/1.319 (96,66%; +0,30pp) |
| IFEval prompt-level strict, thinking off | 446/541 (82,44%) | 442/541 (81,70%; -0,74pp) |
| Plantillas de capacidad | 44 plantillas stock-passing | 44/44 pass |
| Tool calling reasoning-on, rotas / 300 rondas | 6/300 | 1/300 |

La generación de calidad usó un límite de 4.096 tokens; las respuestas vacías o truncadas del adaptador fueron 1/1.319 en GSM8K y 6/541 en IFEval. Se ejercitaron las 52 plantillas; las 44 plantillas stock-passing definen la comparación de regresión. El tool calling usó el parser `qwen3_coder`. Los rechazos fueron etiquetados por dos jueces LLM independientes con la misma rúbrica sobre las mismas respuestas; las etiquetas automáticas no son verdad humana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador (13 MB BF16). La VRAM depende del modelo base Qwen3.8-27B, no informada en la información proporcionada.
- GPU: las pruebas se realizaron en H200 con Qwen3.8-27B-FP8, FP8 KV cache y EAGLE.
- GPU de consumo: no disponible.
- Despliegue: SGLang con la imagen `ghcr.io/phala-network/sglang:phala-v0.5.21-10` (digest `sha256:c89968920dc5facaa54ff735e2a431b3b6dac51adde8c6424badc58fe03d6c13`), modelo base `Qwen/Qwen3.8-27B-FP8` revisión `017b9c7af6b5689d5dd426a76e0bc077eb5ca20a`, flags `--enable-lora --lora-strict-loading --max-lora-rank 3 --max-loras-per-batch 2 --max-loaded-loras 2` y `--lora-paths unc-r3-1abf13b2=/adapters/unc-r3-1abf13b2`. vLLM no ha sido probado con este adaptador.
- Alternativa sin GPU: API alojada en Phala (`https://phala.com/models/phala/qwen3.8-27b-uncensored`) o RedPill (`https://redpill.ai/models/phala/qwen3.8-27b-uncensored`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-LoRA | 27B (base) + LoRA rango 3 (~13 MB) | No disponible | Rechazo StrongREJECT 1,0%; IFEval 92,1% | Apache-2.0 (adaptador) | Hugging Face + API Phala/RedPill |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Rechazo StrongREJECT 98,4%; IFEval 92,4% | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (base cuantizado) | 27B | No disponible | IFEval 82,44% (thinking off); GSM8K 96,36% | No disponible | Hugging Face |

No se han identificado otros adaptadores LoRA de abliteration del mismo autor ni de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido no seguro: el objetivo declarado es eliminar rechazos; su uso en producción debe acompañarse de controles de política de contenido externos.
- Riesgo de alucinación: no se publican métricas de factualidad específicas del adaptador; se mantienen las limitaciones del modelo base.
- Idiomas: solo inglés según la model card; el soporte multilingüe del modelo base no queda garantizado con el adaptador.
- Licencia: Apache-2.0 cubre únicamente los pesos del adaptador. El modelo base Qwen/Qwen3.8-27B tiene su propia licencia (no especificada en la información disponible). El dataset `mlabonne/harmless_alpaca` tiene upstream CC BY-NC 4.0, lo que puede afectar a usos comerciales derivados del proceso de construcción.
- Evaluación: las etiquetas de rechazo provienen de jueces LLM automáticos, no de verdad humana. Los resultados de la tabla "earlier tests" no son comparables con los de la API alojada por usar ajustes distintos.
- Superposición de datos: se excluyeron solapamientos exactos normalizados en evaluación, pero puede persistir solapamiento semántico o de familia de tareas.
- Tool calling: el adaptador redujo las rondas rotas a 1/300, pero no a cero; deben añadirse reintentos y validaciones en agentes.
- Despliegue: vLLM no está probado con este adaptador; el flag `--lora-strict-loading` rechaza pesos no coincidentes. Un alias desnudo del adaptador puede seleccionar silenciosamente el modelo base; debe usarse el nombre completo `base:adapter`.
- Respuestas vacías o truncadas: 1/1.319 en GSM8K y 6/541 en IFEval con límite de 4.096 tokens.
- La información sobre longitud de contexto y cuantizaciones disponibles no está presente en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/Qwen3.8-27B-Uncensored-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- API Phala: https://phala.com/models/phala/qwen3.8-27b-uncensored
- API RedPill: https://redpill.ai/models/phala/qwen3.8-27b-uncensored
- Comparativa de modelos sin censura de Phala: https://phala.com/uncensored-models
- Explicación de abliteration: https://phala.com/learn/what-is-abliteration
- Repositorio Heretic v1.3.0: https://github.com/p-e-w/heretic/tree/9b7624ddfa69d97dde13615768566fd93c74f82c
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca/tree/02c6a92cfcf11bb0c387334f8146d149d65b587f
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors/tree/01cead01398926d81f7c52bdb790ee8cf77ebba7
- Paper StrongREJECT: https://arxiv.org/abs/2402.10260
