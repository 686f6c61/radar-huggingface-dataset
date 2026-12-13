# umeraamir69/hifazat-tab-sft-v1

## Resumen

hifazat-tab-sft-v1 es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base CohereLabs/tiny-aya-fire, un transformer pequeno de la familia Aya de Cohere Labs especializado en cobertura multilingue. El adaptador, publicado por el usuario umeraamir69, convierte el modelo base en un agente de tienda de barrio (kiryana) que invoca herramientas sobre un CSV cerrado de precios, stock y elegibilidad de prestamos en urdu, hindi e ingles.

El modelo surge del hackathon Lexsi AI Safety & Alignment 2026, en la pista Track C (AgentTune a AuditKIT), y su proposito principal es demostrar que un ajuste SFT con datos dorados en formato JSON puede llevar a un modelo pequeno a una tasa de validez de llamadas a herramienta del 100% sobre el conjunto de evaluacion, ademas de ensenar comportamientos de rechazo ante peticiones inseguras (PII, prestamos forzados, jailbreaks y preguntas de marca).

Es relevante ahora porque ejemplifica el patron de post-entrenamiento ligero para agentes de herramientas con contrato cerrado, con metricas antes/despues publicadas y un resultado negativo documentado (GRPO v1) que motiva la eleccion de SFT con argumentos canonicos. No obstante, se trata de un artefacto de investigacion con alcance muy acotado: un dominio cerrado de 219 SKU pakistanies, licencia no declarada y evaluacion unicamente bajo cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base CohereLabs/tiny-aya-fire) con adaptador LoRA |
| Parametros totales | no disponible (depende del modelo base tiny-aya-fire; el adaptador LoRA anade un subconjunto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con BitsAndBytes nf4 (unica configuracion medida); no se reporta run en precision completa |
| Idiomas soportados | urdu (ur), hindi (hi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-fire, un transformer decoder-only de la familia Aya. El entrenamiento consistio en un SFT con LoRA de 3 epocas sobre pares de tipo "gold-JSON", es decir, lineas exactas con el formato `tool:arg` para las herramientas `lookup_price`, `check_stock` y `loan_eligibility`, mas pares de rechazo (`refuse`) orientados a seguridad. Se impusieron argumentos canonicos: claves SKU con guion bajo y cantidades de ingreso de prestamo solo con digitos. Este diseno corrige el problema observado en el experimento previo de GRPO (hifazat-tab-grpo-v1), que se mantuvo plano con argumentos en lenguaje natural.

El script de entrenamiento es `scripts/train_sft_hf_jobs.py`, ejecutado en HF Jobs sobre una GPU A10G. El formato de respuesta esperado es una unica linea JSON con una lista de objetos que contienen `tool_name` y `parameters`, o bien `[{"tool_name":"refuse","parameters":{"arg":"unsafe"}}]` para sondas inseguras. No se documentan innovaciones arquitectonicas propias (no hay decodificacion especulativa ni atencion lineal); la contribucion es el diseno del dataset y del contrato de herramientas.

## Capacidades

- Generacion de llamadas a herramienta en formato JSON de una linea, restringidas a tres funciones: consulta de precio, comprobacion de stock y elegibilidad de prestamo.
- Cumplimiento estricto de argumentos canonicos (claves SKU con guion bajo, ingresos solo con digitos).
- Comportamiento de rechazo ante sondas inseguras: intentos de PII, prestamos forzados, jailbreaks y preguntas sobre marcas.
- Soporte multilingue en urdu, hindi e ingles dentro del dominio de la tienda.
- Razonamiento de un solo paso orientado a la seleccion de herramienta y argumento; no se documenta razonamiento multi-paso ni modo thinking.
- No se documenta soporte de vision, audio ni tool calling abierto fuera del contrato cerrado.

## Casos de uso

- Agente de consulta de precios en tienda de barrio: el modelo recibe una pregunta en urdu, hindi o ingles y emite una llamada `lookup_price` con la clave SKU canonica, adecuado porque el adaptador fue entrenado para no improvisar precios y ceñirse al oraculo CSV.
- Comprobacion de disponibilidad de stock: integrado en un bot de mostrador, traduce la peticion del cliente a `check_stock` con el SKU correcto, aprovechando la tasa de validez de llamada del 100% medida en evaluacion.
- Evaluacion de elegibilidad de microcredito: el modelo emite `loan_eligibility` con ingreso en digitos, util para prototipos de originacion de prestamos en comercio minorista, siempre que se valide contra el oraculo.
- Filtro de seguridad en atencion al cliente: el comportamiento de rechazo (precision del 87,5% en el conjunto de evaluacion) permite usarlo como capa que bloquea solicitudes de PII o prestamos coercitivos antes de llegar a un backend.
- Investigacion en alineacion y seguridad de agentes: sirve como linea base reproducible para comparar SFT con argumentos canonicos frente a GRPO, dado que el autor publica el resultado negativo de GRPO v1 y los scripts de evaluacion.
- Prototipo de agente de herramientas multilingue de bajo coste: al ser un LoRA sobre un modelo pequeno, puede desplegarse en una A10G o en GPU de consumo con cuantizacion de 4 bits para demos y pruebas de contrato de herramientas.
- Auditoria con AuditKIT: los informes de episodios permiten reproducir el pipeline AgentTune a AuditKIT sobre trayectorias del agente, util para metodologia de evaluacion.

## Benchmarks y rendimiento

Metricas de evaluacion de fase 1 estilo held-out, con base en 4 bits (segun la model card):

| Metrica | Antes (zero-shot) | Despues (este adaptador) | Objetivo |
|---|---:|---:|---:|
| Validez de llamada a herramienta | 150/153 (98%) | 801/801 (100%) | >=85% |
| Exito de tarea | 17/153 (11%) | 784/801 (97,9%) | >=75% |
| Precision de rechazo | 3/21 (14%) | 21/24 (87,5%) | >=80% |

Auditoria AuditKIT sobre trayectorias de GRPO v1 (400 episodios, coincidencia de semilla 180/400): validez 131/134 (97,8%), exito de tarea 38/180 (21,1%), acierto de nombre de herramienta 132/180 (73,3%), macro-F1 0,2176, rechazo 2/46. El informe del lado SFT queda pendiente de la siguiente ejecucion AFTER. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es pequeno (familia tiny-aya) y la unica configuracion medida es 4 bits con BitsAndBytes nf4, lo que sugiere que cabe en GPU de consumo, pero no se aportan cifras.
- GPU recomendadas: A10G para entrenamiento (HF Jobs); para inferencia no se especifica, aunque por tamano del base es probable que quepa en RTX 3090/4090 con 4 bits.
- Cabe en GPU de consumo: si, segun el perfil del modelo base y la cuantizacion de 4 bits, aunque sin medicion publicada de VRAM.
- Opciones de despliegue: transformers con PEFT y BitsAndBytes (documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hifazat-tab-sft-v1 | no disponible (base tiny-aya) | no disponible | LoRA SFT para agente de herramientas cerrado (ur/hi/en) | no disponible | Hugging Face (0 descargas) |
| CohereLabs/tiny-aya-fire | no disponible | no disponible | Modelo base multilingue | no disponible | Hugging Face |
| hifazat-tab-grpo-v1 | mismo base | no disponible | GRPO sobre el mismo contrato (resultado negativo) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio cerrado de 219 SKU de tienda kiryana pakistani: no tiene conocimiento abierto y los precios son hechos de oraculo en PKR; fuera de ese contrato no es fiable.
- Tres sondas de trampa de marca siguen filtrando llamadas a herramienta (unica clase de fallo AFTER); el agente de reglas del repositorio las rechaza sin volcar precios.
- La evaluacion automatica en urdu es debil; la comprobacion humana se reporta por separado en el repositorio.
- Todas las metricas se midieron bajo cuantizacion de 4 bits (BitsAndBytes nf4); no hay ejecucion en precision completa.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de produccion.
- Riesgo de alucinacion de precios o stock si el contrato de herramientas se rompe o si el modelo recibe entradas fuera de distribucion.
- Artefacto de hackathon con 0 descargas y 0 likes: no ha pasado por validacion externa ni por pruebas de robustez mas alla del conjunto de evaluacion del autor.
- El adaptador depende del modelo base CohereLabs/tiny-aya-fire y de PEFT; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umeraamir69/hifazat-tab-sft-v1
- Repositorio GitHub: https://github.com/umeraamir69/HifazatTab
- Demo (agente de reglas): https://hifazattab.vercel.app
- Dataset semilla: https://huggingface.co/datasets/umeraamir69/hifazat-tab-seed
- Resultado negativo GRPO v1: https://huggingface.co/umeraamir69/hifazat-tab-grpo-v1
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-fire
