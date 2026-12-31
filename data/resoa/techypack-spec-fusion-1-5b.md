# resoa/techypack-spec-fusion-1.5b

## Resumen

`resoa/techypack-spec-fusion-1.5b` es un modelo de lenguaje pequeno (SLM) obtenido mediante fine-tuning con LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`. Lo desarrolla el usuario `resoa` dentro del proyecto TechyPack y su funcion es fusionar observaciones ruidosas de deteccion de prendas, landmarks y atributos (`garment-attributes-v3`) en un JSON estricto, validado contra esquema y compatible con `GarmentCode`, denominado `GarmentSpecIR`. Ese JSON alimenta la generacion de fichas tecnicas editables (SVG) y patrones de costura 2D/3D (DXF/OBJ).

El modelo actua como etapa C1 de un pipeline de vision estructurada: no percibe imagenes directamente, sino que consume las salidas de detectores y extractores de atributos previos. Su relevancia practica radica en la conversion de observaciones multimodales ruidosas en especificaciones de confeccion validas y revisables, con una tasa de validez de esquema del 98,8 % frente al 41,2 % del modelo base sin ajuste.

El repositorio ocupa 0,1 GB y esta publicado bajo licencia Apache 2.0, con fecha de creacion y actualizacion del 31 de diciembre de 2026. El autor indica que este modelo debe combinarse con una etapa posterior, `resoa/techypack-spec-vl-3b`, para la percepcion visual directa de pinzas y lineas de costura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros, y aplica un ajuste fino con LoRA registrado como adaptador (`base_model:adapter:Qwen/Qwen2.5-1.5B-Instruct`). El objetivo del entrenamiento es la fusion estructurada de observaciones: entradas de 1 a N fotos de una prenda procesadas por detectores, extractores de landmarks y el esquema `garment-attributes-v3`, convertidas en un objeto `GarmentSpecIR` conforme a esquema estricto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango o alpha de LoRA ni si se emplearon tecnicas de RLHF o DPO. Si se especifica que la evaluacion se realizo sobre 80 prendas estrictamente no vistas de `val2020` de Fashionpedia. La innovacion destacable es la politica de rechazo explicita: el modelo marca las vistas no observadas (por ejemplo, la vista trasera cuando solo hay fotos frontales) con `back_view.inferred_default: true`, de modo que el disenador revise la inferencia antes de cortar tejido.

## Capacidades

- Generacion de JSON estricto validado contra esquema `GarmentSpecIR`.
- Fusion de observaciones ruidosas de 1..N fotos, detectores y atributos en una especificacion de prenda coherente.
- Clasificacion del tipo de prenda a partir de las observaciones de entrada.
- Extraccion de atributos de construccion (listado de materiales y acabados) con F1 de 0,9875.
- Extraccion de la lista de materiales (BOM) de adornos y avios con F1 de 0,9857.
- Marcado explicito de vistas inferidas por defecto (`inferred_default: true`) para revision humana.
- Generacion de estructura compatible con `GarmentCode` para fichas tecnicas (SVG) y patrones 2D/3D (DXF/OBJ).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de fichas tecnicas a partir de fotos de producto: el modelo recibe las salidas del detector y de `garment-attributes-v3` y emite un `GarmentSpecIR` valido que se renderiza como ficha tecnica editable en SVG.
- Generacion automatizada de patrones base: el JSON `GarmentSpecIR` es compatible con `GarmentCode`, lo que permite producir patrones 2D/3D en DXF u OBJ sin intervencion manual de transcripcion.
- Control de calidad en e-commerce: al validar el 98,8 % de los esquemas, el modelo puede procesar lotes de catalogos de prendas y senalar las especificaciones incompletas o inferidas para revision humana.
- Extraccion de listas de materiales (BOM): con un F1 de 0,9857 en avios y adornos, sirve para alimentar sistemas de compras o ERP con los componentes de cada prenda.
- Revision de vistas no observadas: la marca `back_view.inferred_default` permite construir flujos de aprobacion donde el disenador confirma o corrige la vista trasera antes de fabricar.
- Prototipado asistido en estudios de diseno: convierte fotografias de prendas de referencia en especificaciones legibles por CAD, reduciendo el trabajo manual de medicion y anotacion.
- Integracion en pipelines de vision industrial: como etapa C1 de un sistema mayor que combina detectores, clasificadores y un modelo visual posterior (`resoa/techypack-spec-vl-3b`) para la percepcion de pinzas y costuras.

## Benchmarks y rendimiento

Evaluacion sobre 80 prendas estrictamente no vistas de Fashionpedia `val2020`, comparando el modelo base en zero-shot con el adaptador LoRA:

| Metrica | Base Qwen2.5-1.5B (zero-shot) | resoa/techypack-spec-fusion-1.5b (LoRA) |
|---|---:|---:|
| JSON valido (%) | 51,2 % | 98,8 % |
| Esquema estricto `GarmentSpecIR` valido (%) | 41,2 % | 98,8 % |
| Precision del tipo de prenda (%) | 23,8 % | 98,8 % |
| Marcado honesto `back_view.inferred_default` (%) | 0,0 % | 98,8 % |
| F1 de atributos de construccion | 0,0096 | 0,9875 |
| F1 de extraccion de BOM y avios | 0,1625 | 0,9857 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.500 millones de parametros suele requerir entre 3 y 4 GB en FP16, pero el autor no aporta cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el tamano de 1.500 millones de parametros es compatible con GPU de consumo de gama media-alta, aunque el autor no lo confirma.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA sobre un modelo Qwen2.5 es tecnicamente desplegable con frameworks compatibles con LoRA y safetensors, pero no se documenta soporte concreto de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se proporcionan modelos comparables con los mismos fines especificos (fusion de observaciones de vision en `GarmentSpecIR`). Como referencia dentro de la misma familia de tamano:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoa/techypack-spec-fusion-1.5b` | 1.500 M | no disponible | 98,8 % JSON valido; F1 0,9875 en atributos | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1.500 M | no disponible | 51,2 % JSON valido; F1 0,0096 en atributos | Apache 2.0 | Hugging Face |
| `resoa/techypack-spec-vl-3b` | 3.000 M (segun nomenclatura) | no disponible | etapa C2 pendiente | no disponible | anunciado |

## Limitaciones y advertencias

- Alucinacion: el modelo puede generar atributos de construccion o BOM no presentes en las observaciones; la validacion de esquema no garantiza correccion semantica, solo estructural.
- Vistas no observadas: cuando solo hay fotos frontales, el modelo asume una vista trasera por defecto marcada con `inferred_default: true`, que requiriere revision humana antes de fabricar.
- Dependencia del pipeline: no percibe imagenes directamente; la calidad de la salida depende por completo de los detectores, landmarks y atributos suministrados como entrada. La etapa C2 (`resoa/techypack-spec-vl-3b`) no esta disponible todavia.
- Cobertura de dominio: la evaluacion se limita a 80 prendas de Fashionpedia `val2020`; no hay datos de generalizacion a otros dominios de prendas ni a otros esquemas.
- Idiomas: no se documentan los idiomas soportados, por lo que no se puede asumir cobertura multilingue en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Qwen2.5.
- Tasa de descargas y likes nulas en el repositorio en el momento de la consulta, lo que indica ausencia de validacion externa por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoa/techypack-spec-fusion-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Etapa C2 anunciada: `resoa/techypack-spec-vl-3b` (enlace no disponible)
- Dataset de evaluacion: Fashionpedia `val2020` (enlace no disponible)
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
