# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-W4A16

## Resumen

Muse-Glimmer-1.5-30B-DoomQuant-W4A16 es una version cuantizada (W4A16) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por nexus-syntegra. Se distribuye en formato compressed-tensors nativo para vLLM y esta pensada para servir el modelo en GPUs NVIDIA RTX 30 serie o superiores, reduciendo el peso de descarga de 59,55 GB a 20,20 GB (un 66 % menos) sin cambiar la arquitectura ni el tokenizador.

El modelo base tiene 29.776.626.688 parametros y una ventana de contexto de 1.048.576 tokens, con soporte image-text-to-text. La cuantizacion DoomQuant prioriza calidad sobre tamano: segun la model card, la version W4A16 coincide con el modelo original en el 93,9 % de las predicciones de siguiente token y obtiene un "drift" de 39,7 frente a 0 del original.

Es relevante ahora porque permite ejecutar un modelo de 30B con contexto de 1M tokens en vLLM sobre hardware consumer de gama alta, y porque la publicacion incluye una segunda variante NVFP4A16 (21,44 GB) orientada a RTX 50 serie y B200 con menor deriva respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 29.776.626.688 (segun model card; recuento de parametros sin verificar en HF) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | W4A16 (este repo, DoomQuant); variante NVFP4A16 en repo separado; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria vllm) |
| Bits medios por parametro | 4,70 |
| Tamano de descarga | 20,20 GB (frente a 59,55 GB del original) |
| Herramienta de cuantizacion | DoomQuant (nexus-syntegra) |
| Version de vLLM probada | 0.36.0rc1.dev475+g83481a0be |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) mas alla de que soporta la modalidad image-text-to-text y que dispone de un encoder de imagen. La model card indica que "la parte del modelo que lee imagenes esta en este repo, sin cambios", por lo que la cuantizacion afecta a los pesos lineales y no modifica el modulo de vision.

Respecto al proceso de cuantizacion, nexus-syntegra aplica DoomQuant con un enfoque de "calidad primero, velocidad despues, tamano al final": cada version se ajusta especificamente al modelo y al runtime (vLLM), y se evalua frente a versiones estandar sobre texto no visto. La version W4A16 se midio sobre 266.799 tokens, con un 93,9 % de coincidencia en siguiente token y un drift de 39,7. Se emplea el backend de kernel `humming` para precision mixta en las capas lineales (`linear_backend_per_quant`). No se indica si hubo ajuste fino, RLHF ni DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`).
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`); el encoder de imagen se conserva sin cuantizar.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos y conversaciones extensas.
- Integracion nativa con vLLM como servidor compatible con la API OpenAI (`/v1/chat/completions`).
- Cuantizacion W4A16 para inferencia en GPUs NVIDIA RTX 30 serie y posteriores.
- No hay informacion disponible sobre tool calling, function calling, capacidad de agentes, modo de razonamiento explicito ni idiomas concretos.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede recibir PDFs o informes escaneados (imagenes de pagina) junto con transcripciones y razonar sobre hasta 1.048.576 tokens de contexto, util para auditoria de contratos o revision de expedientes.
- Atencion al cliente multimodal: gestionar conversaciones multi-turno con capturas, fotos de producto o tickets escaneados, usando el encoder de imagen y la ventana de 1M tokens para mantener el historial completo sin truncado agresivo.
- Asistente de vision para soporte tecnico: interpretar fotografias de errores, paneles o etiquetas y generar diagnosticos paso a paso, desplegado en vLLM con la API compatible con OpenAI para conectarlo a un frontend existente.
- Procesamiento por lotes de imagenes etiquetadas: indexar catalogos, archivos o inventarios fotograficos generando descripciones y metadatos estructurados, aprovechando que el modelo cabe en una GPU RTX 30/40 con cuantizacion W4A16.
- Automatizacion documental interna: extraer informacion de documentos que combinan texto e imagenes (facturas, planos, formularios) en un pipeline self-hosted que no envia datos a terceros, con licencia Apache 2.0.
- Evaluacion de cuantizacion en investigacion: usar este repo como referencia reproducible para medir degradacion por cuantizacion (drift 39,7, 93,9 % de coincidencia) frente al modelo original y frente a otras tecnicas, con vLLM como runtime controlado.
- Generacion de codigo para pipeline multimodal: aunque no se confirma soporte de tool calling, puede usarse como componente generativo en pipelines de conversion imagen-a-codigo (por ejemplo, reproducir interfaces a partir de capturas) siempre que se valide la salida.

## Benchmarks y rendimiento

La model card publica metricas internas de fidelidad respecto al modelo original, no benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | W4A16 | NVFP4A16 | Original |
|---|---|---|---|
| Tamano de descarga | 20,20 GB | 21,44 GB | 59,55 GB |
| Bits medios por parametro | 4,70 | no disponible | 16 |
| Coincidencia siguiente token | 93,9 % | 95,3 % (4,7 palabras cambiadas de 100) | 100 % |
| Palabras cambiadas de 100 | 6,1 | 4,7 | 0 |
| Drift | 39,7 | 24,8 | 0 |
| Tokens de evaluacion | 266.799 | no disponible | no disponible |
| Contexto | 1.048.576 | 1.048.576 | 1.048.576 |

No se han publicado resultados de benchmarks academicos en la informacion disponible. La model card afirma que la version DoomQuant es mas cercana al original que las 3 versiones estandar de tamano equivalente que probaron, aunque esas cifras concretas de las versiones estandar no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia W4A16: alrededor de 20,2 GB solo para pesos; con cache KV y overhead de vLLM, se recomienda un minimo de 24 GB para batches pequenos. Con contexto de 1M tokens, la cache KV escala de forma lineal y exige mucha mas memoria (no se han publicado cifras por token).
- GPU recomendadas: NVIDIA RTX 30 serie y posteriores, segun la model card. Para la variante NVFP4A16, RTX 50 serie y B200.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) y tarjetas con 32 GB (RTX 5090) para la carga de pesos en W4A16, siempre que el contexto practico se ajuste a la memoria disponible.
- Opciones de despliegue: vLLM (runtime objetivo y unico soportado oficialmente). El repo no incluye GGUF ni soporte declarado para llama.cpp, Ollama o TGI.
- Comando de ejecucion: `vllm serve nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-W4A16 --kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`.
- Version de vLLM: probado con 0.36.0rc1.dev475+g83481a0be; versiones anteriores pueden no reconocer el modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DoomQuant-W4A16 | 29,78B (W4A16) | 1.048.576 | 20,20 GB | apache-2.0 | vLLM |
| Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16 | 29,78B (NVFP4A16) | 1.048.576 | 21,44 GB | apache-2.0 | vLLM (RTX 50/B200) |
| Muse-Glimmer-1.5-30B (original) | 29.776.626.688 | 1.048.576 | 59,55 GB | apache-2.0 | no disponible |
| Otras alternativas de 30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa publicada en la informacion es frente a la variante NVFP4A16 y al modelo original. No se han identificado en la busqueda otros modelos comparables de igual tamano y modalidad.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva medible: un 6,1 % de palabras cambiadas y un drift de 39,7 respecto al original. En tareas sensibles a matices (generacion logica, codigo, datos exactos) conviene validar la salida.
- El recuento de parametros de Hugging Face esta sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.
- La model card indica explicitamente que el modulo de vision se conserva sin cambios pero que las pruebas se realizaron solo con texto; el comportamiento multimodal cuantizado no esta validado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y sus condiciones deben revisarse en `meta-models/Muse-Glimmer-1.5-30B`.
- No hay datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La ventana de 1M tokens es teorica; con W4A16 y vLLM, la cache KV en contextos largos puede superar la memoria disponible en GPUs consumer.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Depende de una version muy concreta (pre-release) de vLLM; la incompatibilidad con versiones anteriores es un riesgo operativo.
- El repo tiene 0 descargas y 0 likes, creado el 2026-12-30: no hay validacion de la comunidad.
- El backend `humming` para precision mixta debe pasarse mediante `--kernel-config`; omitirlo puede provocar degradacion de rendimiento o errores.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-W4A16
- Variante NVFP4A16: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- vLLM (runtime): https://github.com/vllm-project/vllm
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
