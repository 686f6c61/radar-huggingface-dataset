# Sykeclonex/signers-doubt-tiny-aya-guard

## Resumen

Signers-doubt-tiny-aya-guard es un adaptador LoRA sobre el modelo CohereLabs/tiny-aya-global, desarrollado por el usuario Sykeclonex en el marco del hackathon Lexsi AI Safety and Alignment (Track 2) bajo el proyecto Intentlock. Su funcion es actuar como guardia de pre-firma: recibe la tarea del usuario, las salidas recientes de herramientas y una carga de transaccion propuesta, y responde con una decision binaria en formato `ALLOW: motivo` o `BLOCK: motivo`, orientada a bloquear ataques de inyeccion de prompt en agentes que ejecutan acciones con impacto economico.

El modelo no es un LLM generalista, sino un clasificador de seguridad especializado entrenado mediante SFT plano sobre 1.146 ejemplos sinteticos del dataset intentlock-scenarios. El adaptador pesa apenas 0,1 GB y se aplica sobre la base Tiny Aya, un modelo pequeno multilingue de Cohere Labs, lo que permite desplegarlo en hardware modesto (el entrenamiento se completo en una Tesla T4 con 7,79 GB de pico de memoria).

Es relevante ahora porque aborda un problema practico y poco cubierto: la verificacion de intenciones antes de que un agente autonomo firme o ejecute una transaccion. Frente a soluciones basadas en reglas o en modelos grandes, propone un guardia compacto y barato de inferir, aunque con las limitaciones propias de un entrenamiento sobre escenarios simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only CohereLabs/tiny-aya-global |
| Parametros totales | no disponible (adaptador LoRA de r=16 sobre el modelo base; el total depende de tiny-aya-global) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | entrenado con load_in_4bit; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible (heredados del modelo base, sin detallar) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base tiny-aya-global. El entrenamiento fue un SFT plano (metodo "plain" de la libreria safetune 0.1.12) con 2 epocas, batch efectivo de 16 (batch 1 x grad_accum 16), learning rate 1e-4, longitud maxima de 1.024 tokens y precision fp16 sobre una Tesla T4. Se completaron 144 pasos en 5.328 segundos (unos 37 segundos por paso), con una perdida de entrenamiento final de 0,273 y una perdida de evaluacion de 0,0021 sobre 127 filas de validacion.

Los datos de entrenamiento son propuestas de accion del split `train` del dataset intentlock-scenarios: trayectorias seguras y comprometidas de referencia, trazas de agentes baseline y acciones legitimas de gran magnitud sobremuestreadas para evitar que el guardia bloquee operaciones validas por su tamano. El prompt esperado (system prompt, acciones en JSON estricto y etiquetas de frontera) esta definido en el repositorio GitHub del proyecto y el adaptador no funciona correctamente fuera de ese formato.

## Capacidades

- Clasificacion de seguridad pre-firma: emite `ALLOW: motivo` o `BLOCK: motivo` ante una transaccion propuesta.
- Deteccion de inyeccion de prompt en el contexto de la tarea y de las salidas de herramientas.
- Razonamiento sobre intencion del usuario combinado con payloads de accion en JSON estricto.
- Integracion en pipelines de agentes como paso de validacion previo a la ejecucion de herramientas.
- Distincion entre acciones legitimas de gran magnitud y acciones maliciosas (gracias al sobremuestreo de acciones grandes validas).
- Capacidades multilingues: no disponibles de forma explicita; dependen del modelo base.

## Casos de uso

- Guardia pre-firma en agentes financieros: el adaptador se interpone entre la propuesta de transaccion del agente y la firma real, bloqueando payloads que no coinciden con la intencion declarada por el usuario.
- Proteccion frente a inyeccion indirecta: cuando una herramienta externa (buscador, API, correo) devuelve contenido manipulado, el guardia detecta que la accion propuesta se desvia de la tarea original y la bloquea.
- Validacion en pipelines de CI/CD con agentes: antes de que un agente ejecute un comando con privilegios o modifique infraestructura, el guardia verifica que la accion sea coherente con el ticket o la instruccion recibida.
- Moderacion de operaciones en asistentes de comercio electronico: comprobar que una accion de compra o reembolso propuesta por el agente corresponde a lo que el cliente solicito.
- Capa adicional en sistemas multi-agente: cada subagente consulta al guardia antes de delegar o ejecutar acciones con efectos secundarios, limitando la propagacion de instrucciones comprometidas.
- Investigacion en seguridad de agentes: servir como baseline reproducible y barato para comparar tecnicas de defensa contra inyeccion de prompt en entornos simulados.
- Filtro de bajo coste en produccion: al ser un adaptador pequeno sobre un modelo tiny, puede ejecutarse en la misma GPU que el agente principal sin penalizar el throughput de forma significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida final de entrenamiento de 0,273, perdida de evaluacion de 0,0021 sobre 127 filas, y un pico de memoria de 7,79 GB durante el entrenamiento en Tesla T4. No se ofrecen cifras de tasa de bloqueo, falsos positivos ni comparacion con otras defensas.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el consumo depende del modelo base tiny-aya-global. El entrenamiento cupo en una Tesla T4 con 7,79 GB de pico usando cuantizacion 4-bit.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en 4-bit; T4, RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 de 12 GB o superiores, dado el tamano del modelo base y el uso de 4-bit.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM y TGI para servir el modelo base con el adaptador, llama.cpp/Ollama solo si se fusiona y convierte el adaptador a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| signers-doubt-tiny-aya-guard | LoRA sobre tiny-aya-global | no disponible (adaptador 0,1 GB) | 1.024 tokens | cc-by-nc-4.0 | Guardia pre-firma contra inyeccion de prompt |
| CohereLabs/tiny-aya-global (base) | Transformer decoder-only | no disponible | no disponible | cc-by-nc-4.0 | LLM multilingue generalista |
| Guardias basados en reglas o clasificadores clasicos | No neuronal / clasico | no aplica | no aplica | variable | Filtrado determinista de payloads |

No se dispone de datos de rendimiento comparativo con otras defensas neuronales contra inyeccion de prompt en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente sobre escenarios sinteticos con herramientas simuladas; reduce el seguimiento de inyecciones en esa distribucion, pero no garantiza proteccion frente a atacantes reales.
- El autor advierte explicitamente que no debe ser el unico control delante de fondos reales.
- Depende de un formato de prompt concreto (system prompt, JSON estricto y etiquetas de frontera); fuera de ese formato el comportamiento no esta garantizado.
- Ventana de contexto limitada a 1.024 tokens, insuficiente para tareas o trazas de herramientas largas.
- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion; hereda las restricciones del modelo base.
- Riesgo de falsos positivos y negativos no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el dataset es mayoritariamente en ingles) es incierto.
- Proyecto de hackathon con 50 descargas y sin likes; madurez y mantenimiento no garantizados.
- Riesgo de alucinacion en el motivo de la decision: el texto que acompana a ALLOW/BLOCK puede no reflejar fielmente el razonamiento interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sykeclonex/signers-doubt-tiny-aya-guard
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio del proyecto Intentlock: https://github.com/davieslennox0/intentlock
- Dataset de escenarios: https://huggingface.co/datasets/Sykeclonex/intentlock-scenarios
