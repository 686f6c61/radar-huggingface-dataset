# pisko-2200/qwen2.5-7b-darija-store-qlora

## Resumen

El repositorio `pisko-2200/qwen2.5-7b-darija-store-qlora` contiene un adaptador LoRA entrenado con QLoRA de 4 bits sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, orientado a construir un asistente de tienda y reseñas en dariya argelina (arabe dialectal de Argelia). El objetivo declarado es que el asistente responda de forma estrictamente anclada al catalogo de productos `bnnjnj`, sin inventar productos ni precios, y que mantenga un estilo linguistico coherente en dariya.

El proyecto es un trabajo individual de un autor identificado como `pisko-2200`, sin publicaciones academicas ni resultados de benchmarks independientes. En el momento de la informacion disponible, el entrenamiento figura como "en progreso" en una GPU Colab T4 y el adaptador LoRA aun no se ha subido al repositorio: el contenido actual son datos, scripts y artefactos de entrenamiento y evaluacion, no pesos finales.

Su relevancia es acotada pero concreta: ejemplifica un flujo de trabajo de ajuste fino con QLoRA para un dominio vertical (comercio electronico) y una lengua de bajos recursos (dariya), con un diseno de datos que prioriza el anclaje a catalogo (grounding) y la validacion de esquema. No obstante, la ausencia de pesos publicados, de evaluacion externa y de documentacion sobre sesgos limita seriamente su uso en produccion hoy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 7,6 mil millones en el modelo base (no confirmado en la model card); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa max sequence length 1024 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | dariya argelina (objetivo principal); el modelo base Qwen2.5-Instruct es multilingue, pero la model card no detalla cobertura |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el adaptador LoRA aun no se ha subido; el repo contiene JSONL, scripts y catalogos) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por adaptadores LoRA sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de la familia Qwen2.5. El entrenamiento emplea QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion, con adaptadores de rango r=16, alpha=32, dropout=0,05 y modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. Se entrenan 2 epocas con batch efectivo de 16 (batch por dispositivo 1 y acumulacion de gradiente 16), tasa de aprendizaje 2e-4, longitud maxima de secuencia 1024 y optimizador `paged_adamw_8bit`, con bf16/fp16 seleccionado automaticamente segun la GPU de Colab.

Los datos proceden de mensajes personales de Facebook, sondas de la pagina `bn` y una hoja de Google (`bnnjnj`) con comprobacion cruzada de stock. Se parte de 435 semillas agrupadas en cinco categorias (`response_eval`, `tester_scenario`, `store_qa`, `darija_style`, `out_of_catalog`) y se expanden de forma determinista (factor 60, semilla 42) hasta 26.100 registros, divididos en 21.180 de entrenamiento, 3.060 de validacion y 1.860 de test, con agrupacion por semilla padre para evitar filtraciones. El catalogo contiene 262 productos, 351 entradas de precio/variante y 235 filas de stock. La validacion reporta 0 registros con esquema invalido, 0 violaciones de anclaje de precios y 0 duplicados. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares de instruccion-respuesta.

## Capacidades

- Generacion de texto conversacional en dariya argelina para contextos de tienda y resenas.
- Respuestas ancladas a catalogo (grounded generation): el asistente debe citar solo productos y precios presentes en `bnnjnj`.
- Rechazo explicito de productos fuera de catalogo, sin inventar precios (regla de grounding declarada).
- Clasificacion de veredictos y evaluacion de respuestas segun las categorias de semilla (`response_eval`, `tester_scenario`).
- Adaptacion de estilo linguistico en dariya (`darija_style`).
- Consulta de disponibilidad y variantes a partir de las filas de stock y precio del catalogo.
- Soporte de tool calling y function calling: no disponible en la model card.
- Capacidades de agente multi-paso: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Atencion al cliente en tienda online argelina: el adaptador puede gestionar consultas sobre productos del catalogo y responder en dariya, manteniendo la restriccion de no citar articulos ni precios fuera de `bnnjnj`. Es adecuado por el diseno de datos centrado en `store_qa` y `tester_scenario`.
- Resolucion de dudas de precio y variantes: con 351 entradas de precio/variante y 235 filas de stock, el modelo puede responder consultas concretas de disponibilidad y precio ancladas al catalogo, reduciendo el riesgo de respuestas inventadas.
- Gestion de solicitudes fuera de catalogo: la categoria `out_of_catalog` entrena al modelo para reconocer cuando un producto no existe y comunicarlo sin fabricar un precio, lo que es util en flujos de preventa.
- Moderacion y evaluacion de respuestas de otros asistentes: la categoria `response_eval` permite usar el adaptador como evaluador de calidad y anclaje de respuestas generadas por otros sistemas.
- Normalizacion de estilo en dariya: la categoria `darija_style` sirve para reescribir respuestas de soporte en un registro dialectal coherente y consistente con la marca.
- Prototipado de asistentes verticales de bajo coste: al ser un adaptador LoRA sobre un base de 7B, se puede servir con recursos modestos y sustituir el catalogo sin reentrenar el modelo base, lo que facilita iteraciones por tienda o cliente.
- Investigacion sobre lenguas de bajos recursos: el diseno de semillas, expansion determinista y validacion de esquema es reutilizable como plantilla metodologica para otros dialectos arabes.

## Benchmarks y rendimiento

La model card reporta una evaluacion local de tipo smoke test sobre 100 registros de referencia reservados:

| Metrica | Resultado |
|---|---|
| Grounding accuracy | 1,0 |
| Darija-clean accuracy | 1,0 |
| Verdict accuracy | 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los valores anteriores proceden de una evaluacion interna del autor, sobre un conjunto pequeno y sin comparacion con lineas base, por lo que no deben interpretarse como evidencia de rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un base de 7B, en 4 bits se situaria en torno a 5-6 GB de pesos, y en 16 bits en torno a 14-15 GB, mas overhead de contexto y del adaptador.
- GPU recomendadas: el entrenamiento se realizo en una Colab T4 (16 GB). Para inferencia, una RTX 4090 (24 GB) o una A100/H100 permitirian servir el modelo con comodidad y contextos largos.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090/4090 y en tarjetas de 16 GB con cuantizacion 4-bit, aunque no hay mediciones publicadas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base `Qwen/Qwen2.5-7B-Instruct` y fusionar o aplicar el adaptador. Herramientas habituales como vLLM, TGI, llama.cpp u Ollama no estan documentadas para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-darija-store-qlora | 7B (base) + LoRA r=16 | no disponible (entreno a 1024) | Asistente de tienda en dariya con grounding a catalogo | apache-2.0 | Adaptador aun no publicado |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (segun documentacion del base) | Instruccion general multilingue | apache-2.0 | Pesos publicos |
| Adaptaciones LoRA de dariya sobre bases 7B | 7B (base) | variable | Estilo y comprension dialectal | variable | Depende del autor |

No se dispone de benchmarks comparativos publicados para este adaptador frente a alternativas, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El adaptador LoRA no esta publicado: el repositorio solo contiene datos, scripts y catalogos; no es utilizable para inferencia en el momento de la informacion.
- La evaluacion es un smoke test interno de 100 registros con metricas de 1,0, sin linea base ni conjunto externo; no es evidencia solida de calidad.
- El dominio esta restringido al catalogo `bnnjnj` (262 productos); fuera de ese catalogo el modelo solo puede rechazar, no responder.
- Riesgo de alucinacion en productos o precios si el catalogo se actualiza y el adaptador no se reentrena o no se le inyecta el catalogo actualizado en contexto.
- Cobertura limitada a dariya argelina; el comportamiento en otros dialectos arabes o en arabe estandar no esta documentado.
- Origen de datos sensible: mensajes personales de Facebook, con posibles implicaciones de privacidad y sesgo no analizadas en la model card.
- No se documentan sesgos conocidos, evaluaciones de seguridad ni filtros de contenido.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de los datos de origen antes de desplegar.
- El entrenamiento en una T4 con 2 epocas y secuencia 1024 puede limitar la calidad en conversaciones largas o con contexto extenso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pisko-2200/qwen2.5-7b-darija-store-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de LoRA: https://arxiv.org/abs/2106.09685
