# SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st

## Resumen

Illapa Mini-4B-Instruct-st es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base `nvidia/Nemotron-Mini-4B-Instruct`, un transformer de aproximadamente 4.000 millones de parametros de NVIDIA orientado a generacion de texto con instrucciones. El adaptador se distribuye en formato safetensors y se carga mediante la libreria `peft`, por lo que no constituye un modelo independiente: requiere el modelo base para funcionar.

El entrenamiento documentado en el recibo del repositorio registra 200 pasos, una perdida inicial de 11,56 que desciende a 0,0816 en el ultimo paso, y un tiempo total de ejecucion de 212,5 segundos sobre una unica GPU (`gpu=0`). El autor declara explicitamente que la model card no incluye afirmaciones de calidad y que los datos de entrenamiento provienen de un volumen local del estate ("estate training volume harvest, w33 wave, r16 resume"), no de una fuente publica identificada.

La relevancia de esta ficha es limitada pero concreta: sirve para inventariar un adaptador de bajo rango publicado con trazabilidad (recibo de entrenamiento y auditoria con fecha 2026-12-21), con 58 descargas y 0 likes en el momento de la consulta, y con un nombre de visualizacion en quechua ("Illapa") propuesto en el registro de nombres de Chakana, sin cambio en el identificador del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base; adaptador LoRA (PEFT) de rango r16 |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina "Mini-4B" (el recuento de parametros del repositorio no esta verificado y no debe inferirse del nombre) |
| Parametros activos | No aplica (no es MoE; no disponible el desglose de parametros entrenables del adaptador) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License Agreement (junio de 2024) |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

Otros metadatos del repositorio: pipeline `text-generation`, libreria `peft`, tamano de repo 0,0 GB, creado el 2026-11-26 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (r16, segun la model card) que se aplica sobre `nvidia/Nemotron-Mini-4B-Instruct`. No se documentan en la informacion proporcionada los detalles arquitectonicos del modelo base (numero de capas, dimensiones de atencion, atencion lineal o decodificacion especulativa, por ejemplo), ni la composicion del dataset de instrucciones del modelo base, ni si este paso por RLHF o DPO.

El unico registro de entrenamiento disponible es `model_receipt.json`: estado `ok`, 200 pasos, `loss_first` = 11,560990333557129, `loss_min` = 0,017616774141788482, `loss_last` = 0,08161876797676086, `runtime_s` = 212,5 con `gpu=0`. La model card indica que corresponde a una cosecha de datos de entrenamiento del "estate volume" (ola w33, reanudacion r16), que la fuente del modelo base fue una ruta local del volumen de entrenamiento y no un identificador de Hugging Face, y que no se emiten afirmaciones de calidad sobre el resultado.

## Capacidades

- El pipeline declarado es generacion de texto conversacional (`text-generation`); la capacidad efectiva hereda del modelo base, que no se describe en la informacion disponible.
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues; los idiomas figuran como no disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Se documenta la trazabilidad del entrenamiento: recibo con perdida por paso, duracion y auditoria de recibos con fecha 2026-11-26 y etiqueta de auditoria 2026-12-21.
- Nomenclatura: el nombre de visualizacion "Illapa" es una propuesta del registro de nombres de Chakana (2026-11-26), solo de visualizacion; el identificador del repositorio no cambia.

## Casos de uso

- Evaluacion de adaptadores de bajo rango: cargar el adaptador con PEFT sobre `nvidia/Nemotron-Mini-4B-Instruct` para estudiar el efecto de 200 pasos de ajuste con una perdida inicial y final registradas, y comprobar si el ajuste saturo o sobreajusto el conjunto de entrenamiento.
- Reproduccion de la cadena de custodia de un experimento: el repositorio incluye recibo con `sha256` y campos medidos, lo que permite verificar la procedencia del adaptador en un proceso de auditoria interna antes de reutilizarlo.
- Base para ajuste incremental: al ser un adaptador de rango 16, se puede mezclar, reanudar o apilar sobre el modelo base en experimentos de fine-tuning continuado sin redistribuir los pesos completos del base.
- Servicio de generacion de texto de baja huella: el adaptador puede la maleta al tap de despliegue existente del modelo base, de modo que un servidor que ya aloja Nemotron-Mini-4B-Instruct puede atender una variante adicional cambiando solo los pesos del adaptador.
- Estudio academico sobre ecosistemas de artefactos con trazabilidad: el repositorio incluye campos como `szl-kind:adapter`, `szl-audit:2026-12-21` y un documento de estado con valores marcados como UNKNOWN, util como caso de estudio de gobernanza de modelos en el Hub.
- Inventario y catalogacion de patrimonio interno: en un "estate" con varios adaptadores de distintas olas, la ficha del recibo facilita indexar que version resume que ola (w33, r16) y que condiciones de ejecucion se usaron.
- Prueba de tuberias PEFT: sirve como fixture ligero (el repositorio ocupa 0,0 GB) para validar rutas de carga de adaptadores en un pipeline de despliegue antes de usar adaptadores de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador declara explicitamente que no emite afirmaciones de calidad; los unicos valores medidos son las perdidas de entrenamiento: `loss_first` = 11,560990333557129, `loss_min` = 0,017616774141788482 y `loss_last` = 0,08161876797676086 en 200 pasos, con una relacion `loss_last`/`loss_first` = 0,01.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio del adaptador ocupa 0,0 GB; el consumo real lo determina el modelo base y su cuantizacion, que no se especifican. No se debe inferir el tamano de los pesos del modelo base a partir del nombre "4B" ni del recuento de parametros no verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Despliegue: la ruta documentada es PEFT (cargar adaptador sobre el modelo base). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador; su compatibilidad depende del modelo base y del formato de exportacion.
- Latencia y throughput: no medidos. El unico dato temporal es de entrenamiento: 212,5 segundos para 200 pasos sobre `gpu=0`, lo que no permite extrapolar rendimiento de inferencia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables a un adaptador LoRA sobre `nvidia/Nemotron-Mini-4B-Instruct`. La comparativa con el modelo base no es directa, dado que el adaptador no es autonomo.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st` | Adaptador LoRA (PEFT) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 58 descargas, 0 likes |
| `nvidia/Nemotron-Mini-4B-Instruct` | Modelo base | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciado) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no contiene los pesos completos: sin el modelo base no es utilizable, y su comportamiento final depende de esa carga.
- No hay evaluacion de calidad publicada; las perdidas de entrenamiento (0,0816 al final frente a 11,56 al principio) indican ajuste sobre el conjunto de datos, no capacidad general.
- Los datos de entrenamiento provienen de un volumen local del autor y no se documenta su composicion, por lo que no se pueden evaluar sesgos ni contaminacion.
- Riesgo de alucinacion: no caracterizado; no hay pruebas documentadas.
- No se documentan idiomas soportados; no se debe asumir cobertura multilingue.
- Licencia: NVIDIA Open Model License Agreement (junio de 2024). Contiene condiciones adicionales propias de las licencias de modelos de NVIDIA; es necesario revisar el texto completo antes de cualquier uso comercial o redistribucion.
- El recuento de parametros del repositorio no esta verificado y el nombre "4B" corresponde al modelo base; no inferir tamano de pesos ni VRAM a partir de el.
- El proceso de entrenamiento es de 200 pasos y 212,5 segundos en una GPU: el alcance del ajuste es acotado y no se indica el conjunto de datos ni la perdida de validacion.
- El modelo se publica con 58 descargas y 0 likes; el soporte de la comunidad es minimo.
- La auditoria de recibos de la propia model card marca `publication_eligible` como UNKNOWN, y la model card usa valores UNKNOWN en varios campos de su tabla de estado.
- El nombre de visualizacion "Illapa" es una propuesta de registro (con uso secundario atestiguado como arma de fuego en quechua); el identificador de repositorio sigue siendo `SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st`.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st/blob/1381a58588e467905b017159a0f7cad68c6e5c4d/model_receipt.json
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Imagen de auditoria de recibos: https://huggingface.co/SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st/blob/main/assets/receipts-audit/receipts-2026-11-26.png
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st/blob/main/assets/banner.svg
