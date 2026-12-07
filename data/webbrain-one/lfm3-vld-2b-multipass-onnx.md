# webbrain-one/lfm3-vld-2b-multipass-onnx

## Resumen

LFM3-VLD-2B Multipass ONNX es un paquete de inferencia en formato ONNX derivado de `webbrain-one/lfm3-vld-2b-multipass`, a su vez basado en `LiquidAI/LFM3-VL-2B-ONNX`. Lo desarrolla webbrain-one, el equipo del agente de navegador open source WebBrain, y su proposito es ejecutar un modelo vision-lenguaje de 2.000 millones de parametros directamente en el navegador mediante WebGPU. El modelo base pertenece a la familia LFM3-VL de Liquid AI, de arquitectura transformer con encoder de vision, orientada a tareas image-text-to-text.

La particularidad de esta variante es la exposicion de la salida de la capa de normalizacion final del decodificador (`layers.24/final_norm_layernorm/output_0`) como tensor `decision_hidden` de forma `[batch, seq, 2048]`. Sobre ese vector se anade una sonda de decision en JavaScript que puntua la diferencia entre los logits de "Yes" y "No", lo que convierte al modelo en un clasificador binario de decision para tareas de agente web, ademas de un generador de texto e imagen. Los 459 pesos del decodificador adaptados con LoRA han sido recuantizados a Q8/Q8G32 y Q4G32.

Es relevante ahora porque demuestra un patron de despliegue de modelos de 2B en el cliente (navegador) sin servidor, con cuantizacion mixta y una cabeza de decision ligera que evita generar texto completo cuando solo se necesita una respuesta si/no. El repositorio ocupa 3,7 GB e incluye decodificador Q8 (1,9 GB), decodificador Q4 (1,3 GB) y encoder de vision en FP16 (362 MB), con validacion reportada de 126/126 aciertos en el conjunto `final_test` y 0/48 completados falsos en la sonda de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (LFM3-VL) con encoder de vision y decodificador de 24 capas; exportado a ONNX |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 / Q8G32 y Q4G32 en decodificador; FP16 en encoder de vision |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | ONNX (archivos `.onnx` + `.onnx_data`), con modulos JS de runtime |
| Dimension oculta del decodificador | 2048 |
| Capas del decodificador | 24 (se expone la salida de `layers.24/final_norm_layernorm`) |
| Pesos LoRA recuantizados | 459 |
| Tamano del repositorio | 3,7 GB |
| Libreria | onnx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es LFM3-VL-2B de Liquid AI, un modelo vision-lenguaje que combina un encoder de vision con un decodificador transformer de 24 capas y dimension oculta 2048. Esta variante ONNX reexporta el modelo original y recuantiza los 459 pesos del decodificador adaptados con LoRA, ofreciendo dos variantes: Q8/Q8G32 (1,9 GB) y Q4G32 (1,3 GB). El encoder de vision se mantiene en FP16 (362 MB). La innovacion principal es la exposicion de la salida de la normalizacion final como tensor `decision_hidden` de forma `[batch, seq, 2048]`, que permite aplicar una sonda de decision ligera sobre el estado oculto sin necesidad de generar tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La model card no detalla el proceso de entrenamiento del modelo base ni de la adaptacion LoRA. La validacion incluida en el repositorio (`validation/probe.json`, `validation/probe-cs.json`, `validation/summary.json`, `validation/ort-parity.json`) reporta 126/126 aciertos en el conjunto `final_test` y 0/48 completados falsos para la sonda de decision, y verifica la paridad entre el runtime ONNX y el modelo de referencia.

## Capacidades

- Generacion de texto e imagen-a-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada y produce texto.
- Decision binaria si/no: la sonda `lfm3-vl-decision-probe.js` puntua `[decision_hidden, logit("Yes") - logit("No")]` sobre el estado oculto, permitiendo clasificaciones rapidas sin generar texto completo.
- Ejecucion en navegador: los modulos JS de runtime estan pensados para WebGPU, lo que permite inferencia local en el cliente.
- Conversacional: etiquetado como `conversational`, admite dialogos multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a decision de agente (etiqueta `decision-model` y `webbrain-vld`), pero sin detalle de planificacion multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de decision por sonda sobre estado oculto; vision integrada; cuantizacion mixta Q8/Q4 seleccionable.

## Casos de uso

- Agente de navegador local: el modelo puede decidir si ejecutar una accion (clic, navegacion, extraccion) respondiendo si/no mediante la sonda de decision, sin generar texto completo, lo que reduce latencia en bucles de agente dentro del navegador.
- Chat con paginas y PDFs: al ser image-text-to-text, puede procesar capturas o renders de documentos y responder preguntas sobre su contenido, ejecutandose en local con WebGPU y sin enviar datos a un servidor.
- Clasificacion de intencion en cliente: la sonda `decision_hidden` permite construir un clasificador binario ligero (por ejemplo, "¿es esta consulta una peticion de compra?") reutilizando el estado oculto del modelo sin coste de generacion.
- Automatizacion de tareas web repetitivas: integrado en el agente WebBrain, el modelo puede validar condiciones antes de continuar un flujo (por ejemplo, comprobar si un formulario esta completo) usando la salida si/no.
- Prototipado de asistentes multimodales offline: con el bundle ONNX y los modulos JS, un desarrollador puede montar una demo de asistente vision-lenguaje que funcione sin backend, util para entornos con restricciones de privacidad.
- Filtrado y enrutado en pipelines: la variante Q4 (1,3 GB) permite desplegar el modelo en equipos de gama media para tareas de enrutado o verificacion de contenido antes de llamar a un modelo mayor en servidor.
- Educacion e investigacion: sirve como referencia de como exponer estados ocultos intermedios en ONNX y anadir cabezas ligeras de decision sobre un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la validacion de la sonda de decision: 126/126 aciertos en `final_test` y 0/48 completados falsos, ademas de un fichero de paridad `ort-parity.json` que verifica la equivalencia entre el runtime ONNX y el modelo de referencia. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el decodificador Q8 ocupa 1,9 GB y el Q4 1,3 GB; el encoder de vision FP16 ocupa 362 MB. El total en memoria ronda los 2,3 GB en Q8 y 1,7 GB en Q4, mas overhead de runtime.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (Chrome/Edge recientes); en servidor, GPUs con soporte ONNX Runtime como A100, H100 o RTX 4090.
- GPU de consumo: si, el bundle esta disenado para ejecutarse en navegador con WebGPU, por lo que cabe en GPUs de consumo modernas (RTX 3060 en adelante, Apple Silicon, iGPU recientes) segun la memoria disponible.
- Opciones de despliegue: ONNX Runtime (WebGPU en navegador), con los modulos JS incluidos (`runtime/lfm3-vl-decision-probe.js` y `runtime/lfm3-vl-decision-probe-cs.js`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VLD-2B Multipass ONNX (este) | 2B | no disponible | ONNX (Q8/Q4 + FP16 vision) | lfm1.0 | Sonda de decision expuesta, WebGPU |
| LiquidAI/LFM3-VL-2B-ONNX | 2B | no disponible | ONNX | lfm1.0 | Modelo base sin sonda de decision ni LoRA recuantizado |
| webbrain-one/lfm3-vld-2b-multipass | 2B | no disponible | safetensors (presumiblemente) | lfm1.0 | Version no ONNX del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 es una licencia propia de Liquid AI con restricciones; es necesario revisar sus terminos antes de uso comercial, ya que no es una licencia open source permisiva.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este modelo.
- La sonda de decision esta validada solo sobre los conjuntos incluidos en el repositorio (`final_test`, 126 ejemplos); su generalizacion a otros dominios no esta documentada.
- El modelo esta orientado a ejecucion en navegador con WebGPU, lo que limita su despliegue a entornos con esa API disponible; el rendimiento puede variar segun el hardware del cliente.
- La cuantizacion Q4 puede degradar la calidad respecto a Q8; no se aportan metricas de degradacion.
- El repositorio incluye codigo personalizado (`custom_code`) y modulos JS propios, lo que implica dependencia del runtime del autor.
- No se detalla la longitud de contexto, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/webbrain-one/lfm3-vld-2b-multipass-onnx
- Modelo base (no ONNX): https://huggingface.co/webbrain-one/lfm3-vld-2b-multipass
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-ONNX
- WebBrain (proyecto del autor): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
