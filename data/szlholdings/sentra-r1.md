# SZLHOLDINGS/sentra-r1

## Resumen

Sentra-r1 es un adaptador LoRA de tipo PEFT publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen3.5-0.8B`, un transformer denso de aproximadamente 0,8 mil millones de parametros. El adaptador se presenta como la "vertical de gobernanza y politica" del ecosistema interno de SZL Holdings, con una doctrina declarada de "fail-closed": las decisiones automatizadas deben llevar estados de verdad explicitos y los efectos permanecen en espera (HOLD) hasta que se completa una confirmacion humana.

El modelo no es un modelo fundacional nuevo ni un lanzamiento de gran escala. Se trata de un ajuste fino de 120 pasos con rango LoRA r=8 y alpha=16, entrenado sobre un conjunto de datos propio de solo 51 filas (`SZLHOLDINGS/szl-1-doctrine-sft`), con una perdida de entrenamiento final de 1,6853. Su relevancia es, por tanto, acotada: sirve como ejemplo de adaptador vertical de dominio muy especifico, no como alternativa generalista a modelos de su tamano.

La ficha tecnica se ve limitada por la escasez de informacion publica: la model card no documenta idiomas, contexto efectivo, benchmarks ni resultados de evaluacion mas alla de un fichero de humo (`smoke_eval.json`) que declara salidas medidas sin puntuaciones. Todo dato no verificable se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | ~0,8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base se obtiene por separado |
| Tamano del repo | 0,0 GB (adaptador de pesos ligeros) |
| Rango LoRA / alpha | r=8 / alpha=16 |
| Pasos de entrenamiento | 120 |
| Dataset de entrenamiento | `SZLHOLDINGS/szl-1-doctrine-sft` (51 filas) |
| Perdida de entrenamiento | 1,6853 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-0.8B`, un transformer denso decoder-only de la familia Qwen3.5 en su variante de 0,8 mil millones de parametros. El ajuste se realizo con el patron QLoRA de Unsloth, con rango r=8 y alpha=16, durante 120 pasos sobre el dataset `szl-1-doctrine-sft`, compuesto por 51 filas. No se documenta composicion del dataset, numero de tokens, ni si hubo RLHF, DPO o preferencias; la model card solo aporta el recibo de entrenamiento con el modelo base, la revision del dataset (`091bf9a5…`), el recuento de filas y la perdida final.

La innovacion declarada no es arquitectonica sino de gobernanza: la doctrina "fail-closed" establece que la confianza del modelo nunca debe anular el kernel de denegacion y que las decisiones denegadas por defecto permanecen denegadas. La card incluye un sistema de "recibos" con hashes sha256 para verificar que el modelo fue entrenado y medido, pero no aporta metricas de calidad. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Ajuste orientado a respuestas de gobernanza y politica con estados de verdad explicitos.
- Comportamiento fail-closed: las decisiones denegadas por defecto se mantienen denegadas.
- Soporte de estados HOLD hasta la confirmacion humana en flujos de decision.
- Capacidad multilingue: no documentada.
- Tool calling / function calling: no documentado.
- Razonamiento multi-paso y agentes: no documentado.
- Vision, audio o modos de pensamiento: no disponibles.

## Casos de uso

- Clasificacion de solicitudes con denegacion por defecto: el adaptador puede usarse para etiquetar peticiones como permitidas o denegadas dentro de un flujo de gobernanza, manteniendo el estado HOLD hasta la revision humana.
- Asistente interno de politicas: respuesta a consultas sobre reglas de la organizacion con estados de verdad explicitos, util en entornos donde la trazabilidad importa mas que la fluidez.
- Filtro previo en pipelines de aprobacion: el modelo actua como primera capa que nunca concede permisos por si misma, derivando la decision final a un humano.
- Prototipado de agentes con confirmacion humana: integracion en flujos donde cada efecto requiere una confirmacion explicita antes de ejecutarse.
- Evaluacion de adaptadores verticales: sirve como caso de estudio de ajuste LoRA de bajo coste (120 pasos, 51 filas) para equipos que investigan tecnicas de alineacion con doctrina.
- Despliegue en hardware modesto: al ser un base de 0,8B con adaptador ligero, puede ejecutarse en CPU o GPU de consumo para pruebas de concepto internas.
- Generacion de respuestas controladas en dominios regulados: util donde se prefiere una negativa conservadora a una respuesta creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `smoke_eval.json` que declara "salidas medidas, sin puntuaciones reclamadas", por lo que no aporta cifras comparables.

## Requisitos de hardware

- VRAM estimada: un base de 0,8B en fp16 ocupa aproximadamente 1,6 GB de pesos; en cuantizacion de 4 bits, alrededor de 0,5 GB. El adaptador LoRA anade una fraccion minima. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base `unsloth/Qwen3.5-0.8B` y fusionar o aplicar el LoRA. Compatible con transformers + PEFT, vLLM (tras fusion), llama.cpp u Ollama (tras conversion a GGUF del modelo fusionado). No se documenta soporte directo en TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sentra-r1 (este) | ~0,8B (base) + LoRA | No disponible | Apache 2.0 | Adaptador vertical de gobernanza, dataset de 51 filas |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Apache 2.0 | Modelo fundacional generalista sin ajuste de dominio |
| Adaptadores LoRA genericos sobre modelos <1B | ~0,5-1B | Variable | Variable | Ajustes de bajo coste; comparacion cualitativa, sin datos publicados |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El dataset de entrenamiento es de solo 51 filas, lo que limita severamente la generalizacion y aumenta el riesgo de sobreajuste a la doctrina interna.
- No hay benchmarks publicados; no es posible evaluar su calidad frente a alternativas.
- Riesgo de alucinacion inherente a un modelo de 0,8B, agravado por la falta de evaluacion.
- Idiomas soportados no documentados; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- La doctrina fail-closed es una convencion de diseno, no una garantia tecnica: el modelo puede fallar en mantenerla bajo entradas adversarias.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion hace desaconsejable su uso en produccion sin validacion propia.
- La model card contiene elementos de presentacion (banners, recibos, nombres en quechua) que no sustituyen documentacion tecnica; conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/sentra-r1
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/sentra-r1/blob/3e306eeebbc98570fa5fefd56fe1bc57aa251016/training_receipt.json
