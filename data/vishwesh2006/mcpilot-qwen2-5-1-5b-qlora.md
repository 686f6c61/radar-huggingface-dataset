# VIshwesh2006/mcpilot-qwen2.5-1.5b-qlora

## Resumen

MCPilot es un ajuste fino (QLoRA) de `Qwen/Qwen2.5-1.5B-Instruct` orientado a una tarea muy acotada: el enrutamiento de llamadas a herramientas (tool routing) dentro del protocolo MCP (Model Context Protocol). El modelo recibe una petición y debe elegir exactamente una herramienta entre 12 candidatas o abstenerse, emitiendo un único objeto JSON estricto con los campos `tool`, `arguments` y `reason`. Lo publica el usuario VIshwesh2006 en Hugging Face bajo licencia Apache-2.0.

La relevancia de esta ficha es doble. Por un lado, muestra un patrón de especialización extrema: un modelo de 1.5B parámetros ajustado con QLoRA local para una función concreta de agente, con resultados casi perfectos sobre un conjunto de test sintético bloqueado (n=500). Por otro, es un ejemplo útil de las limitaciones de ese tipo de evaluación: los datos son plantillas sintéticas deterministas, por lo que las métricas miden ajuste a esa distribución y no tráfico MCP real. El autor declara explícitamente que el modelo no está pensado para conversación multi-turno, chat general ni ejecución real de herramientas.

El repositorio ocupa 5.3 GB e incluye adaptador LoRA, modelo fusionado en FP16 y variantes GGUF Q4_K_M y Q5_K_M para ejecución local con llama.cpp. El objetivo declarado de despliegue es una demo en una RTX 3050 de 4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador QLoRA |
| Parametros totales | 1.5B (modelo base); el recuento del repositorio no está verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M; modelo fusionado en FP16; adaptador QLoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base y artefacto); código del repositorio MIT |
| Formato de pesos | safetensors (adaptador y fusionado) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parámetros, y se ajusta mediante QLoRA local. El autor menciona un modelo base alternativo, `Qwen/Qwen2.5-0.5B-Instruct`, si el de 1.5B no completa la ejecución de prueba local. El flujo de exportación documentado es: adaptador LoRA, fusión a 16 bits, conversión a GGUF Q4_K_M y Q5_K_M, y despliegue con llama.cpp.

Los datos de entrenamiento son sintéticos y deterministas, generados por `scripts/generate_data.py` y validados por `scripts/validate_data.py` (ver `data/processed/data_card.md`). No se indica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esa descripción. La evaluación se realiza sobre un test bloqueado de n=500 con 350 ejemplos vistos, 75 de "sin herramienta" y 75 de herramientas no vistas. El autor documenta 9 registros de eventos cuestionables en `docs/review.md`. No se menciona RLHF ni DPO.

## Capacidades

- Enrutamiento de herramientas: selecciona exactamente una herramienta entre 12 candidatas o se abstiene.
- Salida estructurada: emite un objeto JSON estricto con `tool`, `arguments` y `reason`.
- Abstención explícita cuando ninguna herramienta es adecuada (categoría "no-tool" del test).
- Generalización limitada a herramientas no vistas (75 ejemplos en el test bloqueado).
- Integración con llama.cpp para inferencia local en GPU de gama baja.
- No soporta conversación multi-turno, chat general, ejecución real de herramientas ni comandos de shell.
- No se documentan capacidades de visión, audio, razonamiento multi-paso ni tool calling en sentido amplio.

## Casos de uso

- Enrutador de herramientas en un agente MCP local: el modelo recibe la descripción de la petición y las 12 herramientas candidatas y devuelve la llamada JSON; encaja en un pipeline donde el agente principal delega la selección de herramienta en un modelo pequeño y barato.
- Demo en hardware de consumo: con GGUF Q5_K_M corre en una RTX 3050 de 4 GB con latencia p95 de 0.631 s en el test, lo que permite prototipar agentes MCP sin coste por llamada de API.
- Filtro de abstención en producción: la categoría "no-tool" del test (75 ejemplos) valida que el modelo se abstiene cuando ninguna herramienta aplica, útil como primera capa antes de invocar herramientas reales.
- Evaluación de pipelines de datos sintéticos: sirve como caso de estudio de cómo un SFT con plantillas deterministas alcanza métricas casi perfectas y por qué eso no garantiza rendimiento en tráfico real.
- Clasificación de intenciones con salida JSON estricta: el contrato de salida (`tool`, `arguments`, `reason`) es directamente parseable por un orquestador, lo que simplifica la integración en servicios backend.
- Comparación de cuantizaciones en despliegue: el repositorio incluye Q4_K_M, Q5_K_M y FP16 con métricas de precisión y latencia, útil para decidir el compromiso entre tamaño y exactitud en un entorno concreto.
- Base para ajustes posteriores: al ser un adaptador QLoRA sobre Qwen2.5-1.5B-Instruct con licencia Apache-2.0, se puede reutilizar como punto de partida para dominios de herramientas propios.

## Benchmarks y rendimiento

Test bloqueado (n=500; 350 vistos, 75 sin herramienta, 75 no vistos):

| Modelo | Tool accuracy | Exact call | Contract valid | Argument F1 |
|---|---:|---:|---:|---:|
| Base Qwen2.5-1.5B (4-bit) | 0.046 | 0.044 | 0.046 | 0.113 |
| Base + Outlines | 0.236 | 0.200 | 0.274 | 0.313 |
| Free frontier via OpenRouter | 0.758 | 0.734 | 0.758 | 0.810 |
| QLoRA adapter | 1.000 | 0.970 | 1.000 | 0.951 |
| Merged FP16 | 1.000 | 0.964 | 1.000 | 0.946 |
| GGUF Q5_K_M | 1.000 | 0.964 | 1.000 | 0.941 |
| GGUF Q4_K_M | 0.998 | 0.950 | 0.998 | 0.933 |

Validación (n=500) para elegir la variante de demo: Q5_K_M obtiene tool accuracy 0.998 y exact 0.988; Q4_K_M obtiene 0.992 y 0.978. Frente al modelo fusionado en FP16 sobre el test, Q5 no cambia tool accuracy ni exact call (0.0 puntos) y Q4 pierde 0.2 y 1.4 puntos respectivamente.

Latencia sobre el test (concurrencia 1, RTX 3050): Q5 p95 0.631 s, Q4 p95 0.711 s, FP16 fusionado p95 1.188 s. El autor indica que el servicio local no tiene coste por llamada de API.

## Requisitos de hardware

- VRAM estimada: el autor declara ejecución en una RTX 3050 de 4 GB con GGUF Q5_K_M y Q4_K_M; el modelo fusionado en FP16 requiere más memoria (no se especifica la cifra exacta).
- GPU recomendadas: RTX 3050 de 4 GB como mínimo declarado para la demo; GPUs consumer superiores (RTX 3060, 4060, 4090) son compatibles por tamaño, aunque no se documentan mediciones.
- Cabe en GPU consumer: sí, según el autor, en una RTX 3050 de 4 GB con cuantización GGUF.
- Opciones de despliegue: llama.cpp (flujo documentado: LoRA, fusión FP16, GGUF Q4_K_M/Q5_K_M, llama.cpp). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: p95 de 0.631 s (Q5), 0.711 s (Q4) y 1.188 s (FP16) con concurrencia 1 en RTX 3050. No se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool accuracy (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCPilot Qwen2.5-1.5B QLoRA | 1.5B | no disponible | 1.000 (Q5) | Apache-2.0 | Hugging Face, GGUF y safetensors |
| Qwen2.5-1.5B-Instruct base (4-bit) | 1.5B | no disponible | 0.046 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct + Outlines | 1.5B | no disponible | 0.236 | Apache-2.0 | Hugging Face |
| Free frontier via OpenRouter | no disponible | no disponible | 0.758 | según proveedor | API OpenRouter |

La comparativa se limita a los modelos incluidos en la evaluación del autor. No se dispone de datos de otros modelos de enrutamiento de herramientas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y test son sintéticos y generados por plantillas deterministas; las métricas casi perfectas miden ajuste a esa distribución, no rendimiento en tráfico MCP real.
- El modelo no está diseñado para conversación multi-turno, chat general ni ejecución real de herramientas o comandos de shell.
- No debe usarse para decisiones de alto impacto.
- Las descripciones de herramientas no confiables en producción requieren sandboxing adicional según el autor.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los del modelo base, no evaluados aquí.
- Riesgo de alucinación en argumentos: el Argument F1 en Q5 es 0.941, no 1.000, por lo que los argumentos generados pueden ser incorrectos aunque la herramienta elegida sea correcta.
- Restricciones de licencia: el modelo base y el artefacto son Apache-2.0 y el código del repositorio es MIT, pero el autor advierte que las licencias del dataset y del artefacto deben finalizarse antes de la subida pública a Hugging Face.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se documentan idiomas soportados ni longitud de contexto.
- El repositorio incluye 9 registros de eventos cuestionables documentados en `docs/review.md`.

## Enlaces

- Hugging Face: https://huggingface.co/VIshwesh2006/mcpilot-qwen2.5-1.5b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base alternativo: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
