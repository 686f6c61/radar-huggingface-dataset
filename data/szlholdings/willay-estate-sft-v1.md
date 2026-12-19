# SZLHOLDINGS/WILLAY-estate-sft-v1

## Resumen

WILLAY-estate-sft-v1 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre un modelo base denominado WILLAY, cuyo identificador exacto no se declara en la model card (aparece como "UNKNOWN" en el YAML y como "SZLHOLDINGS/WILLAY" en los metadatos del Hub). El adaptador está orientado a generación de texto y se presenta como resultado de una fase de fine-tuning supervisado (SFT) sobre un volumen de entrenamiento interno denominado "estate training volume harvest" (ola w33, reanudación r16).

La relevancia de esta ficha es limitada desde el punto de vista técnico: la propia model card no realiza ninguna afirmación de calidad, la arquitectura y el tamaño del modelo base no se especifican, y la auditoría de recibos incluida en el repositorio muestra que la pérdida de entrenamiento apenas varió durante el run (loss_first 13,69 frente a loss_last 13,03, ratio 0,95 en 200 pasos). Esto sugiere un ajuste muy débil o un problema de configuración del entrenamiento, por lo que el adaptador debe considerarse un artefacto experimental de procedencia interna más que un modelo listo para producción.

El repositorio tiene un tamaño declarado de 0,0 GB, 46 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y etiqueta de idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre modelo base WILLAY; arquitectura del base no declarada) |
| Parametros totales | no disponible (el recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del base) |
| Idiomas soportados | inglés (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA gestionado con la librería PEFT, pensado para aplicarse sobre el modelo base WILLAY. No se documenta la arquitectura del base (transformer, MoE, híbrido u otra), ni su número de parámetros, ni la longitud de contexto. La model card indica que el modelo base procede de una ruta local del volumen de entrenamiento ("local estate copy, not an HF id"), lo que impide verificar su identidad exacta a partir del repositorio.

El entrenamiento registrado en `model_receipt.json` consta de 200 pasos, con una duración de 113,9 segundos en una sola GPU. La pérdida pasa de 13,6896 en el primer paso a 12,9502 en el mínimo y termina en 13,0339, lo que arroja un ratio loss_last/loss_first de 0,95. La propia auditoría del repositorio señala que "the recorded loss barely moved over the run". No se documenta el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés, según el pipeline declarado (`text-generation`).
- Aplicación como adaptador LoRA sobre el modelo base WILLAY mediante PEFT.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio ni modo de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el único idioma declarado es inglés.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Evaluación experimental de adaptadores LoRA: el artefacto puede cargarse con PEFT sobre el base WILLAY para reproducir el run de SFT registrado en `model_receipt.json` y estudiar por qué la pérdida apenas descendió en 200 pasos.
- Investigación de procedencia y trazabilidad de artefactos: el repositorio incluye recibos con hashes sha256 y una auditoría de valores, útil como ejemplo de gobernanza de modelos en entornos internos.
- Pruebas de infraestructura de fine-tuning: el run de 113,9 segundos en una GPU sirve como caso de referencia para validar pipelines de entrenamiento PEFT de bajo coste.
- Benchmarking de adaptadores de bajo rango: puede compararse frente a otros adaptadores LoRA del mismo base para medir el efecto del rango (r16) y de la reanudación del entrenamiento.
- Docencia y formación en PEFT: el repositorio ilustra el formato de un adaptador LoRA con safetensors, YAML de metadatos y recibos de entrenamiento.
- No se recomienda su uso en producción, atención al cliente, generación de código ni tareas que requieran calidad verificada, dado que la model card no realiza afirmaciones de calidad y la evidencia de entrenamiento es débil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base WILLAY, cuyo tamaño no se declara.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no puede determinarse sin conocer el tamaño del base.
- Opciones de despliegue: carga del adaptador mediante PEFT sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de cómputo es el del entrenamiento (113,9 segundos para 200 pasos en una GPU), que no es extrapolable a inferencia.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma familia, tamaño o tarea, y el modelo base no está identificado de forma verificable.

## Limitaciones y advertencias

- La model card declara explícitamente que no se realizan afirmaciones de calidad sobre el adaptador.
- La pérdida de entrenamiento apenas varió (ratio 0,95 en 200 pasos), lo que sugiere un ajuste débil o un posible problema de configuración; el adaptador podría no aportar mejora apreciable sobre el base.
- El modelo base no está identificado de forma verificable (aparece como "UNKNOWN" en el YAML y como ruta local en la procedencia), lo que impide reproducir el entrenamiento y auditar el artefacto.
- Arquitectura, tamaño, contexto e idiomas del base no están documentados; el único idioma declarado para el adaptador es inglés.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluación cualitativa publicada.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base no se declara, por lo que el uso comercial del adaptador queda condicionado a los términos del base.
- El tamaño del repositorio se declara como 0,0 GB y el recuento de parámetros del Hub no está verificado; no deben inferirse de ellos ni el tamaño real de los pesos ni los requisitos de VRAM.
- El artefacto tiene 46 descargas y 0 likes, sin evidencia de adopción ni validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/WILLAY-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/WILLAY-estate-sft-v1/blob/1ea23512669e77e40008c7d2f7e6bb421055d193/model_receipt.json
- Modelo base declarado en metadatos: https://huggingface.co/SZLHOLDINGS/WILLAY
