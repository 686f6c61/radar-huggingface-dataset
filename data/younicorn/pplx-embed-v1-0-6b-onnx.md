# Younicorn/pplx-embed-v1-0.6b-ONNX

## Resumen

pplx-embed-v1-0.6b-ONNX es una conversion a formato ONNX del modelo de embeddings perplexity-ai/pplx-embed-v1-0.6b, un modelo bidireccional de la familia Qwen3 (arquitectura `bidirectional_pplx_qwen3`) con aproximadamente 0,6 mil millones de parametros, desarrollado originalmente por Perplexity AI y convertido y cuantizado por Younicorn. Resuelve el problema de generar representaciones vectoriales densas para tareas de recuperacion, similitud semantica y clasificacion (pipeline `feature-extraction`), con soporte multilingue y evaluado en MTEB.

La relevancia de este repositorio concreto es de despliegue: ofrece todos los grafos en un unico lugar (`onnx/{componente}_{precision}.onnx`) con pesos externos, cargables desde ONNX Runtime en Python, C++, C#, transformers.js o navegador (WebGPU y WASM), y con seis precisiones distintas (fp16, int16, int8, q8, yd-q4sf16 y q4f16) que cubren desde servidores GPU hasta NPU y CPU.

El modelo base esta bajo licencia MIT, condicion que hereda esta conversion. El tamaño total del repositorio es de 8,7 GB porque agrupa todas las precisiones, aunque cada variante individual ocupa entre 382 MB y 1.201 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bidirectional Qwen3 (`bidirectional_pplx_qwen3`), transformer bidireccional para embeddings |
| Parametros totales | ~0,6 B (modelo base `pplx-embed-v1-0.6b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, ~4,5 bits medios, computo fp16), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un transformer bidireccional derivado de la arquitectura Qwen3, disenado para producir una representacion vectorial por entrada en lugar de decodificar texto secuencialmente. Al ser un modelo de embeddings no dispone de modo generativo ni de capas de salida tipo LM en la inferencia util. En este repositorio, cada componente del modelo original se ha exportado por separado a ONNX, de modo que el grafo puede ejecutarse en ONNX Runtime con backends CUDA, CPU, WebNN, TensorRT, NPU, WebGPU y WASM.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del corpus ni si el modelo base utilizo RLHF, DPO o entrenamiento contrastivo especifico. La model card documenta unicamente el proceso de conversion y cuantizacion: la referencia es el grafo en float32 (no publicado) y las variantes publicadas se construyen a partir de el, descartando las que perdian calidad o no aportaban ventaja.

## Capacidades

- Generacion de embeddings densos para similitud semantica y recuperacion de informacion (pipeline `feature-extraction`).
- Recuperacion semantica multilingue y bilingual retrieval (la model card reporta evaluacion en `bitext-fr-en` y `squad-en`).
- Clasificacion y agrupacion de texto a partir de representaciones vectoriales.
- Compatible con MTEB y con `text-embeddings-inference`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en frances, ingles y otros idiomas con un unico modelo y recuperar por similitud coseno; la evaluacion en `bitext-fr-en` lo respalda directamente.
- RAG en servidores con limite de VRAM: desplegar la variante `q4f16` (422 MB) o `yd-q4sf16` (382 MB) en ONNX Runtime con CUDA para generar embeddings de fragmentos documentales con un uso de memoria del proceso de 611-633 MB.
- Inferencia en CPU sin GPU: usar `q8` (658 MB, 0,92 runs/s) o `int8` (616 MB, 7,0 runs/s en CPU) en entornos donde no hay acelerador, manteniendo fidelidad de 0,998 y 0,892 respecto a float32 respectivamente.
- Similitud y deduplicacion de contenido en pipelines de datos: calcular embeddings por lote y eliminar duplicados semanticos en corpus de entrenamiento o catalogos de productos.
- Busqueda en navegador: integrar `onnxruntime-web/webgpu` (v1.30+) con la variante `q4f16` o `fp16` para busqueda semantica local en el cliente sin backend.
- Despliegue en NPU o TensorRT: la variante `int8` (W8A8) esta pensada para NPU, TensorRT, CPU, WebNN y WASM, util en dispositivos de borde.
- Clasificacion de tickets o resenas: usar los embeddings como entrada de un clasificador ligero (regresion logistica o kNN) sobre vectores del modelo, evitando un LLM generativo.
- Deteccion de temas y clustering: agrupar noticias o feedback con k-means sobre los vectores producidos por la variante `fp16` (fidelidad 1,000 respecto a float32).

## Benchmarks y rendimiento

Resultados de fidelidad y velocidad reportados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Fidelidad a fp32 | Retrieval bitext-fr-en (ndcg10) | Retrieval squad-en (ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.201 MB | 1,000 | 99,88 % | 89,40 % | 76,1 runs/s (GPU) | 1.363 MB |
| int16 | 616 MB | 0,997 | 100,00 % | 89,26 % | no disponible | no disponible |
| int8 | 616 MB | 0,892 | no disponible | no disponible | 7,0 runs/s (CPU) | 671 MB |
| q8 | 658 MB | 0,998 | 99,83 % | 88,99 % | 0,92 runs/s | 698 MB |
| yd-q4sf16 | 382 MB | 0,901 | 100,00 % | 89,27 % | 69,6 runs/s (GPU) | 611 MB |
| q4f16 | 422 MB | 0,903 | 100,00 % | 89,73 % | 71,4 runs/s (GPU) | 633 MB |

Definiciones de "run" segun la model card: una llamada de todos los componentes sobre entradas registradas. "Fidelidad" es la similitud coseno de las salidas respecto al grafo float32 en entradas reales. No se publican resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni similares, porque se trata de un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: entre 611 MB y 1.363 MB de memoria del proceso segun variante (`yd-q4sf16` 611 MB, `q4f16` 633 MB, `q8` 698 MB, `int8` 671 MB, `fp16` 1.363 MB); lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: caracterizado sobre una NVIDIA RTX 4070 Ti (12 GB). Cualquier GPU con CUDA suficiente para 1,4 GB de proceso puede ejecutar `fp16`; `q4f16` y `yd-q4sf16` reducen el requisito a ~650 MB.
- Cabe en GPU de consumo: si, en cualquier GPU con >= 2 GB de memoria, incluidas RTX 3060, RTX 4070 Ti y equivalentes; tambien en graficos integrados via WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime (CUDA, CPU, TensorRT, WebNN, NPU), `onnxruntime-web` 1.30+ (WebGPU y WASM), transformers.js, text-embeddings-inference, endpoints de Hugging Face.
- Latencia y throughput: 76,1 runs/s en GPU con `fp16`, 71,4 con `q4f16`, 69,6 con `yd-q4sf16`; 7,0 runs/s en CPU con `int8` y 0,92 runs/s con `q8`.
- Nota de compatibilidad: los grafos de 8 bits y algunos `fp16` requieren el proveedor WebGPU nuevo (`onnxruntime-web/webgpu` >= 1.30); el import plano de `onnxruntime-web` solo es fiable para WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/pplx-embed-v1-0.6b-ONNX | ~0,6 B | no disponible | MIT | ONNX (6 precisiones) | Hugging Face |
| perplexity-ai/pplx-embed-v1-0.6b | ~0,6 B | no disponible | MIT | pesos nativos | Hugging Face (modelo base) |

No se dispone de datos sobre modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia clave entre el modelo base y esta conversion es el formato: esta version elimina la dependencia de PyTorch y anade cuantizacion a 4 y 8 bits con medidas propias de fidelidad y velocidad.

## Limitaciones y advertencias

- Modelo de embeddings: no genera texto, por lo que no sirve para tareas generativas ni para razonamiento en varios pasos.
- Longitud de contexto no documentada en la informacion disponible; conviene validar la truncacion en documentos largos antes de produccion.
- Fidelidad reducida en las variantes cuantizadas: `int8`, `q4f16` y `yd-q4sf16` presentan fidelidades de 0,892, 0,903 y 0,901 respecto a float32; para aplicaciones sensibles a la precision conviene usar `fp16` o `int16`.
- `int8` y `q8` no tienen metricas de retrieval publicadas en la model card; la evaluacion solo aparece para `fp16`, `int16`, `q8`, `yd-q4sf16` y `q4f16`.
- Compatibilidad WebGPU delicada: la version plana de `onnxruntime-web` no carga correctamente `yd-q4sf16` y da salidas erroneas en algunos grafos `fp16`; es imprescindible onnxruntime-web 1.30 o superior con el import `webgpu`.
- Los datos de rendimiento se midieron en una unica configuracion (RTX 4070 Ti + i7-8700K) y con ONNX Runtime 1.29; extrapolar a otros hardwares no esta verificado.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo multilingue entrenado con datos web es razonable esperar sesgos culturales y de dominio, a validar en cada caso de uso.
- Riesgo de alucinacion: no aplica de la misma forma que en modelos generativos, pero si aplica el riesgo de recuperaciones semantica falsas positivas o de vecinos irrelevantes en dominios no representados en el entrenamiento.
- Licencia MIT heredada del modelo base: permite uso comercial, pero esta informacion proviene de la model card y conviene reconfirmar en el repositorio original.

## Enlaces

- https://huggingface.co/Younicorn/pplx-embed-v1-0.6b-ONNX
- https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
