# shiva123782/Sovereign-TiE-v1

## Resumen

Sovereign-TiE-v1 es un ajuste fino mediante LoRA sobre el modelo Qwen2.5-0.5B-Instruct, publicado por el usuario shiva123782 (bajo la marca TiE-Global-AI). Se presenta como un "modelo de lenguaje pequeno (SLM) empresarial soberano" orientado a identidad de marca y cumplimiento normativo, no como un modelo de proposito general con capacidades mejoradas. El entrenamiento se realizo con LoRA de rango 16 y alpha 32 sobre los modulos de proyeccion lineales del transformer base, empleando el dataset yahma/alpaca-cleaned.

El interes tecnico del artefacto es limitado: se trata de un adaptador PEFT de muy pocos parametros sobre un modelo base de 0,5 mil millones de parametros, cuyo objetivo declarado es que el modelo responda con una identidad de desarrollador concreta ("Sovereign-TiE-v1, desarrollado por TiE-Global-AI"). La model card incluye afirmaciones de verificacion formal con Z3, un "benchmark de identidad 20 crore" y conformidad con el EU AI Act y la DPDP india que no estan respaldadas por resultados de benchmarks estandar ni por artefactos reproducibles publicos.

Por su tamano y su naturaleza de adaptador, el modelo es relevante unicamente como ejemplo de personalizacion de identidad y de empaquetado de cumplimiento sobre un SLM, no como alternativa competitiva en razonamiento, codigo o matematicas. El contexto heredado del modelo base es de 32.768 tokens segun la documentacion de Qwen2.5, aunque la model card no lo explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32, dropout 0.05) |
| Parametros totales | ~0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) mas adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta 32.768 tokens) |
| Tipos de cuantizacion | 16-bit bfloat16/float16; se menciona forward en 4-bit NormalFloat (NF4) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen2.5-0.5B-Instruct, un transformer causal decoder-only de aproximadamente 0,5 mil millones de parametros. El adaptador se entrena sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con rango 16, alpha 32, dropout 0.05 y una variante de balanceo dinamico de matrices (LoRA+ con eta_B = 8.0 * eta_A). El entrenamiento se realizo en precision bfloat16/float16 con un pico de VRAM declarado de 3,2 GB, lo que sugiere un entrenamiento ligero en GPU de consumo o T4.

El dataset de ajuste fino es yahma/alpaca-cleaned, un corpus de instrucciones en ingles derivado de Alpaca. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO; tampoco documenta hiperparametros de entrenamiento mas alla del LoRA. Las afirmaciones sobre verificacion formal con Z3 SMT (prueba de cota de VRAM) y sobre el "20-Crore Bijective Identity Benchmark" (red Feistel de 28 bits) son mecanismos de auditoria descritos por el autor, no innovaciones arquitectonicas del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Respuesta de identidad de marca: el adaptador esta entrenado para declararse "Sovereign-TiE-v1, desarrollado por TiE-Global-AI" ante preguntas sobre su identidad y desarrollador.
- Seguimiento de instrucciones basicas en formato Alpaca, segun el dataset de ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5 lo soporta, pero no se verifica que el adaptador lo preserve.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; el modelo base es multilingue, pero el ajuste se realizo solo en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Personalizacion de identidad en asistentes corporativos: el adaptador fuerza una identidad de marca concreta en las respuestas, util para demos o entornos donde se requiere que el asistente se identifique como producto propio.
- Prototipado rapido en entornos con recursos limitados: al requerir solo el adaptador LoRA sobre un modelo de 0,5B, se puede desplegar en GPU de consumo para pruebas de concepto conversacionales.
- Generacion de texto de baja latencia en ingles: con un modelo de 0,5B y cuantizacion, es adecuado para tareas de completado simple donde la latencia prima sobre la calidad.
- Base para experimentos de ajuste fino: sirve como plantilla de pipeline PEFT (carga de base, aplicacion de adaptador, merge) para equipos que quieran replicar el flujo con sus propios datos.
- Evaluacion de empaquetado de cumplimiento: el repositorio incluye artefactos declarativos (trust_certificate.json, EU_AI_ACT_MODEL_CARD.md) que pueden usarse como referencia de estructura, no como certificacion real.
- Filtrado o clasificacion ligera de texto en ingles: con instrucciones adecuadas y validacion humana, puede emplearse en tareas de etiquetado simple donde el error sea tolerable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas del autor:

| Metrica declarada | Valor reportado |
|---|---|
| Tasa de fuga de identidad del proveedor base (20Cr) | 0,0% |
| Retencion de identidad en benchmark 20Cr | 100,0% |
| Colisiones en red Feistel 28 bits | 0 (garantia matematica) |
| Latencia P99 | 18,2 ms |
| Throughput | 198+ tok/s |
| Pico de VRAM en entrenamiento | 3,2 GB |

Estas cifras no son comparables con benchmarks de capacidad y no se acompanan de scripts de reproduccion publicos verificables en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para el modelo base de 0,5B mas el adaptador; menos de 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, T4) es suficiente; tambien CPU para inferencia en llama.cpp si se convierte el modelo fusionado a GGUF.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers + PEFT (flujo documentado), vLLM o TGI tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: el autor declara 18,2 ms P99 y 198+ tok/s en una workstation estandar, sin especificar hardware exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sovereign-TiE-v1 | ~0,5B + LoRA r16 | no disponible (base 32.768) | Apache 2.0 | Adaptador de identidad sobre Qwen2.5-0.5B |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 tokens | Apache 2.0 | Modelo base, capacidades generales e instrucciones |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Mayor capacidad a costa de mas VRAM |
| SmolLM2-360M-Instruct | ~0,36B | 8.192 tokens | Apache 2.0 | Alternativa ultraligera para entornos muy restringidos |

No se dispone de datos de rendimiento comparativo del adaptador frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen2.5-0.5B-Instruct para funcionar.
- Capacidad limitada por el tamano del modelo base (0,5B): razonamiento complejo, matematicas y codigo son debiles en comparacion con modelos de mayor escala.
- Entrenado unicamente en ingles sobre alpaca-cleaned; el rendimiento en castellano no esta garantizado.
- Riesgo alto de alucinacion, inherente a un modelo de 0,5B ajustado con un dataset de instrucciones pequeno.
- Las afirmaciones de verificacion formal Z3, benchmark de identidad 20Cr y conformidad con EU AI Act y DPDP Act no estan respaldadas por artefactos reproducibles publicos en la informacion disponible; deben tratarse como declaraciones del autor, no como certificaciones.
- Licencia Apache 2.0 permite uso comercial y redistribucion, pero el usuario debe cumplir tambien la licencia del modelo base.
- No se documentan sesgos especificos; al derivar de Alpaca, puede heredar sesgos de ese corpus.
- El repositorio tiene 0,0 GB de tamano reportado y 98 descargas, lo que sugiere un artefacto de muy baja adopcion y escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/Sovereign-TiE-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Referencia de Qwen2.5 (blog): https://qwenlm.github.io/blog/qwen2.5/
- Referencia de PEFT: https://github.com/huggingface/peft
