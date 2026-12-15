# Younicorn/pplx-embed-v1-0.6b-ONNX

## Resumen

`Younicorn/pplx-embed-v1-0.6b-ONNX` es una conversion a formato ONNX del modelo de embeddings `perplexity-ai/pplx-embed-v1-0.6b`, publicado por el usuario Younicorn. El modelo original es un encoder bidireccional de la familia Qwen3 desarrollado por Perplexity AI, orientado a generacion de embeddings de texto para tareas de recuperacion (retrieval), busqueda semantica y RAG. Con 0,6 mil millones de parametros, se posiciona como un modelo compacto de recuperacion densa.

La aportacion de este repositorio no es un modelo nuevo, sino un empaquetado multiplataforma: ofrece los grafos ONNX en seis precisiones distintas (fp16, int16, int8, q4f16, q8 y una cuantizacion propietaria yd-q4sf16), permitiendo ejecutar el modelo en GPU, CPU, NPU, WebGPU y WASM mediante ONNX Runtime en Python, C++, C# o transformers.js. Es relevante porque facilita el despliegue en entornos sin PyTorch y en dispositivos de borde, con tamanos que van de 382 MB a 1.201 MB por grafo.

El repositorio ocupa 5,3 GB en total por incluir todas las precisiones y sus pesos externos (`*.onnx_data`). La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bidirectional pplx Qwen3 (encoder bidireccional basado en Qwen3) |
| Parametros totales | 0,6 mil millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8 estatico), q4f16 (4 bits pesos + fp16 compute), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media + fp16 compute) |
| Idiomas soportados | no disponibles (la evaluacion incluye retrieval bitext-fr-en y squad-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional de la familia Qwen3 con 0,6 mil millones de parametros, disenado especificamente para producir embeddings de texto. La arquitectura `bidirectional_pplx_qwen3` indica que se parte de Qwen3 pero se elimina la mascara causal para permitir atencion bidireccional, lo cual es el patron habitual en modelos de embedding derivados de LLMs. El repositorio ONNX conserva esta arquitectura y requiere `custom_code` para cargarse en transformers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta en la informacion proporcionada ninguna innovacion de entrenamiento especifica. La innovacion de este repositorio concreto es de despliegue: la cuantizacion propietaria `yd-q4sf16` ("Youni Dynamic") reduce el modelo a 4,5 bits de media manteniendo calculo en float16, con una fidelidad de coseno del 100 % frente al grafo float32 en los benchmarks de retrieval reportados.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (dense retrieval) y busqueda semantica.
- Evaluado en tareas de retrieval multilingue (bitext-fr-en) y en ingles (squad-en).
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de aceleracion en GPU (CUDA), CPU, NPU, TensorRT, WebGPU, WebNN y WASM segun la precision.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes multi-paso.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponibles (fuera del proposito del modelo).

## Casos de uso

- RAG en produccion: el modelo genera embeddings de fragmentos documentales y de consultas para un indice vectorial; su tamano de 0,6B permite indexar y consultar con latencia baja y sin GPU dedicada en precisiones q8 o yd-q4sf16.
- Busqueda semantica en aplicaciones web: los grafos fp16 y q4f16 corren en WebGPU y WASM via transformers.js, permitiendo busqueda en el navegador sin backend.
- Recuperacion multilingue: los benchmarks bitext-fr-en con ndcg10 superior al 99 % en varias precisiones lo hacen adecuado para busqueda cruzada entre frances e ingles, y potencialmente otros pares.
- Clasificacion y deduplicacion de documentos: los embeddings pueden alimentar clasificadores ligeros o detectar duplicados por similitud coseno.
- Despliegue en dispositivos de borde: las variantes int8, q8 y yd-q4sf16 (382-614 MB) caben en CPU, NPU o WASM, utiles para entornos sin GPU como portatiles o sistemas embebidos.
- Servicio de embeddings a gran escala: con 903-925 queries/s en una RTX 4070 Ti (fp16 y q4f16), puede atender cargas de indexacion masiva o consultas concurrentes en un solo servidor.
- Re-ranking en pipelines de busqueda: combinando el score coseno del embedding con un re-ranker ligero para refinar resultados de un buscador lexical.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente al grafo float32 (similitud coseno) y de calidad de retrieval en dos tareas, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Calidad (ndcg10 bitext-fr-en / squad-en) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 1.201 MB | 99,88 % / 89,40 % | 903,1 queries/s (GPU) | 1.363 MB |
| int16 | 1.082 MB | 100,00 % / 89,26 % | no medida | no medida |
| int8 | 1.082 MB | 99,67 % / 89,06 % | 13,4 queries/s | 505 MB |
| q4f16 | 568 MB | 100,00 % / 89,73 % | 925,2 queries/s (GPU) | 773 MB |
| q8 | 614 MB | 99,83 % / 88,99 % | 15,5 queries/s | 496 MB |
| yd-q4sf16 | 382 MB | 100,00 % / 89,27 % | 908,4 queries/s (GPU) | 611 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos de embedding en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 496 MB (q8 en CPU) y 1.363 MB (fp16 en GPU) segun la precision y el pool de memoria de ONNX Runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, q4f16 y yd-q4sf16; los datos reportados usan una RTX 4070 Ti (12 GB). Para TensorRT, la variante int8.
- Cabe holgadamente en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM para fp16 y menos de 1 GB para q4f16 o yd-q4sf16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backends CUDA, TensorRT, WebGPU, WebNN y WASM. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder de embeddings en ONNX).
- Latencia y throughput: 903-925 queries/s en GPU para fp16, q4f16 y yd-q4sf16; 13,4-15,5 queries/s en CPU para int8 y q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| pplx-embed-v1-0.6b (base) | 0,6B | no disponible | referencia float32 | MIT | safetensors |
| Younicorn/pplx-embed-v1-0.6b-ONNX | 0,6B | no disponible | ndcg10 89-100 % segun tarea y precision | MIT | ONNX (6 precisiones) |
| Alternativas de embedding de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos de embedding comparables (por ejemplo de la familia BGE, E5 o GTE) en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni responde preguntas; usarlo como generador no es valido.
- No se documentan sesgos conocidos del modelo base ni de la conversion.
- Riesgo de alucinacion no aplica en sentido generativo, pero los embeddings pueden producir recuperaciones incorrectas si el dominio de uso difiere del entrenamiento.
- Los idiomas soportados no estan declarados; los unicos datos de evaluacion son en frances-ingles y en ingles, por lo que el rendimiento en castellano no esta verificado.
- La calidad reportada es fidelidad frente al grafo float32, no una evaluacion independiente frente a otros modelos; los ndcg10 son autoinformados por el autor de la conversion.
- La cuantizacion `yd-q4sf16` es propietaria ("Youni Dynamic") y su implementacion no esta documentada en detalle; conviene validarla en el caso de uso concreto.
- La longitud de contexto no esta disponible, lo que limita la planificacion de chunking para documentos largos.
- El repositorio pesa 5,3 GB por incluir todas las precisiones; en produccion conviene descargar solo el grafo necesario.
- Uso comercial permitido por licencia MIT, pero el modelo base pertenece a Perplexity AI y conviene revisar las condiciones del modelo original.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/pplx-embed-v1-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
