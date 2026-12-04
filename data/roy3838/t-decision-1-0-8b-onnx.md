# Roy3838/T-Decision-1-0.8B-ONNX

## Resumen

T-Decision-1-0.8B-ONNX es la exportacion no oficial a formato ONNX del modelo t-tech/T-Decision-1-0.8B, un modelo de decision de 0,8 mil millones de parametros construido sobre la arquitectura Qwen3.5-0.8B. El modelo original lo desarrolla t-tech y esta disenado para tareas de clasificacion, decision binaria, reranking y evaluacion con rubricas, leyendo la salida principalmente a partir de los logits del siguiente token en lugar de generar texto libre. Esta exportacion la mantiene el usuario Roy3838 bajo licencia Apache-2.0.

La relevancia de esta version concreta reside en que empaqueta el modelo en cinco variantes de precision (FP32, FP16, int8, q4 y q4f16) listas para ONNX Runtime, transformers.js y WebGPU, lo que permite ejecutar inferencia tanto en servidor como en navegador. Ademas, la exportacion preserva un detalle poco habitual: la atencion bidireccional en las capas de atencion completa, ya que el modelo original define `is_causal: false`. Esto obliga a sustituir los operadores causales por atencion no causal y exige ONNX Runtime 1.22 o superior.

El modelo combina un codificador de vision ViT con un decoder hibrido de 18 capas Gated DeltaNet (atencion lineal) y 6 capas de atencion completa con GQA, lo que le permite procesar entradas de texto e imagen. Su tamano compacto y su naturaleza de modelo de decision lo orientan a tareas de verificacion, scoring y seleccion de opciones mas que a generacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida tipo Qwen3.5-0.8B: 18 capas Gated DeltaNet (atencion lineal) + 6 capas de atencion completa con GQA + codificador de vision ViT |
| Parametros totales | 0,8B (aproximado, segun denominacion del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, int8 (weight-only, block 32, simetrico), q4 (weight-only 4-bit, block 32, con zero points), q4f16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`embed_tokens`, `vision_encoder`, `decoder_model_merged`) |

## Arquitectura y entrenamiento

La arquitectura es identica a la de Qwen3.5-0.8B: 18 capas Gated DeltaNet (atencion lineal, causal por construccion) y 6 capas de atencion completa con Grouped Query Attention, mas un codificador de vision ViT que produce caracteristicas de imagen de dimension 1024. Los pesos originales del modelo base se convirtieron de bf16 a fp32 de forma exacta y se colocaron en los grafos ONNX de onnx-community/Qwen3.5-0.8B-ONNX. Se usa el `lm_head` no atado (untied) propio de T-Decision.

La innovacion tecnica mas destacable de esta exportacion es el tratamiento de la atencion bidireccional: la configuracion del modelo original fija `is_causal: false`, y tanto transformers como vLLM 0.34 lo respetan en las capas de atencion completa. Por ello, los 6 operadores causales `GroupQueryAttention` se sustituyeron por el operador ONNX `Attention` (opset 23, `is_causal=0`), conservando la mascara de padding de claves. Las capas de atencion lineal permanecen causales por construccion. La exportacion tambien incluye un `preprocessor_config.json` con los parametros de normalizacion y reescalado explicitos para evitar que transformers.js alimente al codificador de vision con pixeles en rango [0,1] en lugar de [-1,1].

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Clasificacion y decision binaria: el modelo se lee a partir de los logits del siguiente token para producir probabilidades sobre opciones (por ejemplo, true/false o A/B/C).
- Reranking de candidatos.
- Evaluacion con rubricas (rubric scoring).
- Produccion de salidas de decision como probabilidades de opcion, `noul` y `score` de rubrica, mediante la logica de adaptador del modelo original.
- Procesamiento de vision: acepta imagenes (por ejemplo, 448x448, 640x320, 300x500) junto con texto.
- Capacidades multilingues limitadas a ruso e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta pensado para lectura de logits del primer token, no para generacion libre.
- Generacion de texto libre: tecnicamente posible (configuracion de decodificacion greedy con parada en `<|im_end|>` / `<|endoftext|>`), pero la model card advierte que al generar mas alla del primer token el modelo se repite.

## Casos de uso

- Verificacion visual binaria: dada una imagen y una pregunta del tipo "¿hay un circulo rojo?", el modelo devuelve la probabilidad de true/false leyendo los logits del primer token; util para filtros automaticos de contenido visual.
- Reranking de resultados de busqueda o recuperacion: se puntuan pares consulta-documento y se ordenan candidatos segun la probabilidad asignada a cada opcion.
- Clasificacion de texto en ruso e ingles: asignacion de etiquetas discretas mediante la comparacion de logits de opciones, adecuado para moderacion o triaje.
- Evaluacion automatica con rubricas: puntuacion de respuestas generadas por otros modelos usando la logica de `score` de rubrica del adaptador original.
- Despliegue en navegador: gracias a las variantes q4f16 e int8 y a la compatibilidad con transformers.js y WebGPU, se puede ejecutar clasificacion texto-imagen en el cliente sin backend.
- Servicios de inferencia ligeros en servidor: con ONNX Runtime 1.22 o superior y las variantes int8 o FP16 se puede servir el modelo en CPU o GPU con baja huella de memoria para tareas de decision de alto volumen.
- Seleccion de opciones en pipelines de agentes: uso del modelo como componente de decision (elegir entre A/B/C) dentro de un sistema mayor, alimentando los logits al adaptador correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una validacion de equivalencia numerica frente a PyTorch (transformers 5.25, fp32, atencion bidireccional) sobre 5 prompts (2 de texto y 3 de imagen):

| Variante | Diferencia maxima absoluta de logits | Top-1 token identico | Misma opcion elegida | Delta maximo de probabilidad |
|---|---|---|---|---|
| fp32 | 1,1e-5 | 5/5 | 5/5 | 1e-6 |
| fp16 | 5,9e-3 | 5/5 | 5/5 | 3,3e-4 |
| int8 | 7,9e-2 | 5/5 | 5/5 | 2,3e-3 |
| q4 | 1,18 | 4/5 | 5/5 | 3,6e-2 |
| q4f16 | 1,09 | 4/5 | 5/5 | 4,1e-2 |

En la validacion en navegador (transformers.js 4.3.0, onnxruntime-web 1.31-dev, Chromium, WebGPU): fp32 queda a menos de 3e-5 de PyTorch en logits; int8 y q4 a menos de 2e-5 de Python ORT; fp16 y q4f16 a menos de 0,03 en probabilidad de opcion. La opcion elegida coincide en todos los casos.

## Requisitos de hardware

- VRAM estimada para inferencia segun tamano de ficheros: FP32 4,4 GB, FP16 2,2 GB, int8 1,2 GB, q4 0,7 GB, q4f16 0,65 GB.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM puede alojar las variantes int8 o q4.
- Cabe en GPU consumer: si, en las variantes int8, q4 y q4f16; la variante FP32 requiere aproximadamente 4,4 GB.
- Opciones de despliegue: ONNX Runtime (version 1.22 o superior obligatoria), transformers.js con onnxruntime-web y WebGPU en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportacion.
- Latencia y throughput: no disponibles.
- No probado: batch mayor que 1 con padding y backend WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| T-Decision-1-0.8B-ONNX | 0,8B | no disponible | Si (ViT) | Apache-2.0 | ONNX (fp32/fp16/int8/q4/q4f16) | Modelo de decision, lectura de logits |
| t-tech/T-Decision-1-0.8B | 0,8B | no disponible | Si | Apache-2.0 | safetensors (bf16) | Modelo original, requiere transformers o vLLM 0.34 |
| onnx-community/Qwen3.5-0.8B-ONNX | 0,8B | no disponible | Si | no disponible | ONNX | Grafos base reutilizados; atencion causal |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado para leerse desde los logits del primer token; la generacion libre mas alla del primer token produce repeticiones.
- En 4 bits (q4 y q4f16) se observo una discrepancia de top-1 en 1 de 5 prompts (`' true'` frente a `'T'`), aunque la opcion elegida coincide; para puntuaciones calibradas se recomienda int8 o fp16.
- La cuantizacion dinamica de activaciones rompe el modelo por valores atipicos en las activaciones, por lo que solo se emplea cuantizacion weight-only.
- Requiere ONNX Runtime 1.22 o superior por el uso del operador `Attention` no causal (opset 23).
- Idiomas limitados a ruso e ingles; no se declara soporte de castellano.
- No se han probado batch mayor que 1 con padding ni el backend WASM.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al ser un modelo de decision, el riesgo principal es una calibracion incorrecta de probabilidades.
- Licencia Apache-2.0: permite uso comercial, pero al ser una conversion no oficial, la responsabilidad de validacion recae en el usuario.
- El repositorio no incluye pipeline declarado ni resultados de benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Roy3838/T-Decision-1-0.8B-ONNX
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Grafos ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX
