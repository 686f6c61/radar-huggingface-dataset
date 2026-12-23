# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1

## Resumen

SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1 (nombre de visualizacion "Chimpu 1.5B-estate-sft-v1") es un adaptador LoRA de tipo PEFT publicado por SZLHOLDINGS sobre el modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent, segun la metadata del repositorio. El adaptador esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0.

El repositorio contiene unicamente los pesos del adaptador, no un modelo completo: la libreria declarada es `peft` y los tags incluyen `lora` y `adapter`. El identificador sugiere un ajuste supervisado (SFT) orientado a un agente de recibos en un dominio "estate", aunque la model card no describe la tarea ni el dataset de forma explicita.

La relevancia de esta ficha es limitada: la model card no ofrece datos de arquitectura, entrenamiento, benchmarks ni calidad, y el propio recibo de entrenamiento registra una variacion de perdida muy pequena (loss_last/loss_first = 0.96). Cualquier evaluacion seria requiere inspeccionar el adaptador y el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre modelo base no especificado en la card; el YAML indica base UNKNOWN) |
| Parametros totales | No disponible (el nombre del repo sugiere escala 1.5B para el modelo base, no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base: la model card marca el campo `base` como UNKNOWN y el modelo base listado en el repositorio (SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent) no incluye detalles arquitectonicos en la informacion proporcionada. El adaptador es un LoRA de rango 16 (segun la nota "r16 resume") entrenado sobre una "estate training volume harvest (w33 wave)" y publicado el 2026-11-26.

El recibo de entrenamiento (`model_receipt.json`) registra 200 pasos, una perdida inicial de 13.788, una perdida minima de 13.147 y una perdida final de 13.228, con un tiempo de ejecucion de 138,9 segundos en la GPU 0. La relacion loss_last/loss_first es 0,96, lo que indica que la perdida apenas se movio durante el ajuste. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, tecnicas de RLHF/DPO) ni innovaciones tecnicas.

## Capacidades

- Generacion de texto en ingles (pipeline declarado: `text-generation`).
- Ajuste especifico de dominio orientado, segun el nombre del repositorio, a un agente de recibos ("ReceiptAgent") en un contexto "estate".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan capacidades especiales (modo think, vision, audio).

## Casos de uso

- Extraccion de campos de recibos: el adaptador podria aplicarse sobre el modelo base para tareas de extraccion estructurada de datos de recibos, aunque no hay evaluacion publicada que lo respalde.
- Clasificacion de documentos de tipo "estate": el nombre del adaptador sugiere un ajuste para documentos de gestion patrimonial o inmobiliaria; su uso requeriria validacion previa con datos propios.
- Prototipado de agentes de dominio: al ser un adaptador LoRA ligero, permite experimentar con el modelo base sin duplicar pesos completos.
- Investigacion sobre ajuste de bajo rango: el recibo de entrenamiento (200 pasos, rango 16) sirve como referencia para reproducir experimentos de LoRA a pequena escala.
- Evaluacion comparativa de adaptadores: puede usarse como caso de estudio de adaptadores con perdida practicamente estancada para analizar criterios de publicacion.
- Integracion en pipelines de generacion de texto en ingles: al ser compatible con `peft`, puede cargarse sobre el modelo base en entornos de inferencia que soporten adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repositorio no esta verificado y la informacion advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT/LoRA en safetensors, requiere cargarse sobre el modelo base; no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo base ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La model card declara explicitamente que no se hacen afirmaciones de calidad ("no quality claims made on this card").
- El recibo de entrenamiento muestra una perdida practicamente estancada (loss_last/loss_first = 0,96), lo que sugiere un ajuste muy debil o inefectivo.
- El modelo base figura como UNKNOWN en el YAML y su ruta de origen era un volumen local de entrenamiento, no un identificador de Hugging Face; esto dificulta la reproducibilidad.
- El campo `publication_eligible` figura como UNKNOWN.
- Solo se declara soporte de ingles; no hay informacion sobre otros idiomas.
- No hay datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base no especificado, las condiciones del modelo base podrian aplicar y no se documentan.
- El adaptador no es un modelo autonomo: requiere el modelo base para funcionar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1/blob/bfa7a78a878c3f1caa01d8f880eb8bcb2d2a95bc/model_receipt.json
- Modelo base declarado: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
