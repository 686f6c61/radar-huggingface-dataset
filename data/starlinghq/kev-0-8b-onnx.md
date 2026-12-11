# Starlinghq/kev-0.8b-onnx

## Resumen

Kev-0.8b-onnx es la distribucion en formato ONNX del modelo Kev-0.8B, un modelo de decision de 0,8 mil millones de parametros construido por StarlingHQ para su ecosistema .NET (paquete `Starlings.Models.Kev` del repositorio `starlinghq/starling`). El modelo original, alojado en `jaredpalmer/kev-0.8b`, consiste en un adaptador LoRA fusionado en fp32 sobre el backbone Qwen3.5-0.8B-Base, junto con una cabeza de puntero (pointer head) y una temperatura calibrada para tareas de decision.

Este repositorio no contiene pesos en safetensors ni GGUF, sino grafos ONNX exportados con onnxruntime-genai model builder 0.17.1 en precision fp32 para CPU y para el proveedor de ejecucion CUDA. Incluye el backbone sin la cabeza del modelo de lenguaje (`exclude_lm_head=true`) ni la cabeza de prediccion multi-token (`exclude_mtp=true`), de modo que la salida son los estados ocultos finales, y la clasificacion se realiza mediante `head.safetensors`.

Su relevancia es acotada y muy especifica: sirve como artefacto de inferencia reproducible y verificado por hash para aplicaciones .NET que necesitan ejecutar el modelo de decision Kev sin depender de PyTorch. El paquete fija cada archivo por tamano y SHA-256, lo que garantiza integridad binaria en despliegues. No es un modelo de proposito general ni esta pensado para generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (atencion y Gated DeltaNet) con cabeza de puntero |
| Parametros totales | 0,8 mil millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.onnx.data`), safetensors para la cabeza (`head.safetensors`) |

## Arquitectura y entrenamiento

El backbone procede de Qwen/Qwen3.5-0.8B-Base (revision `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`), una arquitectura hibrida que combina atencion clasica con capas Gated DeltaNet, segun se deduce de la presencia de una cache de estado de atencion y de estado Gated DeltaNet en el grafo ONNX. Sobre ese backbone se fusiono en fp32 el adaptador LoRA del modelo Kev (revision `9a45d25eb2ab761841196625383fa1dff0e56c1e`), usando el cargador propio de Kev (fuente `6b719c3c3f367295f6ef336f4f751cf5ff970abc`, tag `kev-1.0`).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el proceso de exportacion y reparacion: el grafo CUDA (`model-cuda-fp32-repaired.onnx`) incorpora tres parches de `model-pipeline/reference/kev/repair_cuda_graph.py` (issue #140 del repositorio starlinghq/starling) para que sea cargable y continuable en cache sobre el proveedor CUDA con `use_tf32=0`. La fusion LoRA en fp32 no es bit-reproducible entre builds (desviacion maxima de 1,9e-9 en algunas proyecciones fusionadas), por lo que el repositorio conserva el build cualificado.

## Capacidades

- Clasificacion y decision: el modelo emite estados ocultos que alimentan una cabeza de puntero con temperatura calibrada, orientada a tareas de seleccion o decision.
- Inferencia con cache persistente: el grafo expone como entradas y salidas las caches de atencion y de estado Gated DeltaNet, lo que permite continuar conversaciones o secuencias entre llamadas.
- Ejecucion en CPU y CUDA: dos grafos separados, uno para CPU y otro reparado para el proveedor CUDA.
- Verificacion de integridad: todos los archivos se fijan por tamano y SHA-256 (`SHA256SUMS`), con rechazo de ficheros alterados.
- Generacion de texto libre: no disponible en este artefacto, ya que la cabeza del modelo de lenguaje se excluye de la exportacion.
- Tool calling, function calling, agentes multi-paso, vision, audio y modo thinking: no disponible.

## Casos de uso

- Integracion en aplicaciones .NET: el paquete `Starlings.Models.Kev` consume estos archivos directamente, de modo que un servicio .NET puede cargar el modelo ONNX y ejecutar inferencia sin dependencias de Python o PyTorch.
- Tareas de decision y enrutamiento: la cabeza de puntero con temperatura calibrada permite usar el modelo como clasificador o selector dentro de un pipeline, por ejemplo para elegir entre acciones o rutas de procesamiento.
- Despliegue en servidores sin GPU: el grafo fp32 para CPU (`-e cpu`) permite ejecutar el modelo en maquinas sin acelerador, adecuado para entornos de CI o servicios de baja carga.
- Inferencia acelerada en CUDA: el grafo reparado con `use_tf32=0` se puede cargar en el proveedor CUDA de onnxruntime para reducir latencia cuando hay GPU disponible.
- Verificacion de cadena de suministro: al fijar cada archivo por SHA-256, el repositorio sirve como artefacto auditable en pipelines que exigen reproducibilidad binaria.
- Evaluacion y experimentacion controlada: investigadores pueden comparar el comportamiento del build cualificado frente a reconstrucciones propias, dado que la fusion LoRA no es bit-reproducible y la desviacion documentada es de hasta 1,9e-9.
- Conversacion multi-turno con cache: las caches de atencion y Gated DeltaNet como entradas y salidas permiten reutilizar estado entre llamadas en lugar de reprocesar la secuencia completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,1 GB en total; el grafo fp32 y sus datos externos dominan ese tamano, por lo que se necesita del orden de 3 GB de memoria (VRAM en CUDA o RAM en CPU) solo para los pesos, mas el espacio de activaciones y caches.
- GPU recomendadas: no disponible; el autor solo documenta compatibilidad con el proveedor CUDA de onnxruntime con `use_tf32=0`, sin especificar modelos concretos.
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: onnxruntime-genai (builder 0.17.1) y el paquete .NET `Starlings.Models.Kev`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kev-0.8b-onnx (este) | 0,8B | no disponible | ONNX fp32 | Apache-2.0 | Cabeza de decision, sin LM head |
| jaredpalmer/kev-0.8b | 0,8B | no disponible | no disponible | Apache-2.0 | Modelo original con adaptador LoRA y cabeza |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | no disponible | Apache-2.0 | Backbone base sin adaptador |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El artefacto excluye la cabeza del modelo de lenguaje (`exclude_lm_head=true`) y la cabeza MTP (`exclude_mtp=true`): no sirve para generacion de texto, solo para producir estados ocultos y aplicar la cabeza de decision.
- La fusion LoRA en fp32 no es bit-reproducible entre builds, con desviaciones de hasta 1,9e-9 en algunas proyecciones; comparaciones estrictas entre reconstrucciones pueden diferir.
- El grafo CUDA requiere las tres reparaciones documentadas para ser cargable; sin ellas no funciona en el proveedor CUDA. Ademas, no hay ningun perfil de Starling que lo fije todavia, por lo que su estado es menos validado que el grafo CPU.
- Solo se publican pesos fp32: no hay versiones cuantizadas (int8, fp16, GGUF), lo que limita el despliegue en hardware con poca memoria.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinacion ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` por las obligaciones de atribucion heredadas de Qwen3.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Starlinghq/kev-0.8b-onnx
- Modelo base Kev: https://huggingface.co/jaredpalmer/kev-0.8b
- Backbone Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio Starling (.NET): https://github.com/starlinghq/starling
- Issue de reparacion del grafo CUDA: https://github.com/starlinghq/starling/issues/140
