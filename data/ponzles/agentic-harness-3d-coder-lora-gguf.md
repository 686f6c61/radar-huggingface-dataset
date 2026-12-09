# ponzles/Agentic-Harness-3D-Coder-LoRA-GGUF

## Resumen

Agentic-Harness-3D-Coder-LoRA-GGUF es un modelo derivado publicado por el usuario ponzles en Hugging Face, distribuido en formato GGUF y orientado a generacion de codigo con enfasis en contenido 3D (Blender, Three.js, GLSL) y flujos de trabajo agenticos. No se trata de un modelo entrenado desde cero, sino de un merge de LoRAs y adaptadores superpuestos sobre la familia Qwen3.8-27B, segun declara la propia model card en sus metadatos de `base_model`.

El modelo se presenta como un "harness adapter": una combinacion de adaptadores procedentes de ocho repositorios distintos (DaisyRose-27B, super-adapter, ThinkingCap, Swift-1.5, Terse-Coder, 3D-Coder y 3dcodeverse-lora) fusionados sobre una base Qwen3.8-27B. El objetivo declarado es cubrir codigo agentico de larga duracion con soporte especifico para generacion de escenas y shaders 3D.

La relevancia del modelo es limitada y debe contextualizarse: el repositorio acumula 817 descargas y 2 likes desde su creacion el 25 de noviembre de 2026, y la model card contiene principalmente CSS de presentacion en lugar de documentacion tecnica sustantiva. Los datos de arquitectura, contexto y entrenamiento no estan documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, segun metadatos de modelo base); no documentada en detalle por el autor |
| Parametros totales | 933.822.464 (dato real de safetensors); discrepancia con la denominacion "27B" del nombre y modelos base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados); repo de 7,7 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors de referencia con 933.822.464 parametros) |

## Arquitectura y entrenamiento

El autor declara una relacion de tipo `merge` sobre ocho modelos base: Qwen/Qwen3.8-27B, RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. No se especifica la metodologia de fusion (task arithmetic, TIES, DARE, SLERP u otra), ni los pesos relativos de cada adaptador.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. La etiqueta `harness-adapter` sugiere un adaptador orientado a interaccion con arneses de agentes, pero el autor no describe que implica. Existe una inconsistencia notable: el nombre y los modelos base apuntan a un modelo de 27B parametros, mientras que el recuento real de safetensors es de 933.822.464 parametros, lo que sugiere que el repositorio aloja un subconjunto (posiblemente un adaptador o un modelo parcial) y no los pesos completos.

## Capacidades

- Generacion de codigo en el dominio 3D: Blender (scripts Python), Three.js y shaders GLSL, segun las etiquetas del repositorio.
- Codificacion agentica: etiquetas `agentic` y `agentic-coding` indican orientacion a tareas multi-paso con herramientas.
- Ingenieria de software general: etiqueta `software-engineering`.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal entrada imagen+texto, aunque no se detalla la arquitectura de vision.
- Contexto largo: etiqueta `long-context` sin cifra concreta.
- Compatibilidad con llama.cpp y LM Studio para inferencia local en GGUF.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado; uno de los modelos base (ThinkingCap) sugiere herencia, pero el autor no lo verifica.

## Casos de uso

- Generacion de scripts de Blender: el modelo puede producir codigo Python para automatizar modelado, materiales y renderizado, aprovechando la especializacion declarada en Blender.
- Prototipado de escenas Three.js: generacion de codigo JavaScript para escenas web 3D interactivas, util en equipos de visualizacion y demos.
- Escritura de shaders GLSL: produccion de fragment y vertex shaders para efectos visuales, adecuado por la etiqueta explicita `glsl`.
- Asistencia en pipelines de codigo agentico: integrable como generador de pasos en agentes que orquestan edicion de codigo, dado el enfasis en `agentic-coding` y `harness-adapter`.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp o LM Studio en equipos sin GPU de datacenter, aunque el tamano real de pesos (7,7 GB) limita el contexto practico.
- Experimentacion con merges de LoRA: util como referencia para investigadores que estudian fusion de adaptadores sobre la familia Qwen3.8.
- Tareas image-text-to-text basicas: el pipeline declarado permite experimentar con entradas multimodales, aunque sin documentacion sobre calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye MMLU, HumanEval, GSM8K ni metricas de generacion 3D, y no hay evaluaciones de terceros en el repositorio.

## Requisitos de hardware

- VRAM estimada: con 933.822.464 parametros y repo de 7,7 GB, la inferencia en Q8 requeriria aproximadamente 1-2 GB de VRAM; en Q4, por debajo de 1 GB. Si el modelo completo fuera realmente de 27B, las necesidades serian de 14-18 GB en Q4 y 27-30 GB en FP16.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4090) seria suficiente para el tamano declarado en safetensors; para un 27B real harian falta RTX 4090 (24 GB) en Q4 o A100/H100 para FP16.
- Cabe en GPU consumer: si, segun el recuento de parametros del repo.
- Despliegue: llama.cpp y LM Studio (etiquetas explicitas); vLLM y TGI no estan confirmados para este GGUF concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-3D-Coder-LoRA-GGUF | 933.822.464 (declarado 27B) | no disponible | Apache 2.0 | GGUF en HF | Merge de LoRAs, poca documentacion |
| Qwen3.8-27B (base) | 27B | no disponible | segun Qwen | HF | Modelo base de referencia |
| syaikhipin/Qwen3.8-27B-3D-Coder | 27B (presunto) | no disponible | no disponible | HF | Especializado en 3D, uno de los insumos del merge |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27B (presunto) | no disponible | no disponible | HF | Orientado a razonamiento, insumo del merge |

La comparativa es limitada porque los modelos alternativos son, en varios casos, componentes del propio merge y no disponen de fichas tecnicas publicas verificables.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre "27B" y el recuento real de 933.822.464 parametros; el repositorio podria contener solo un adaptador o un subconjunto, no el modelo completo.
- Model card sin documentacion tecnica: predomina el CSS de presentacion sobre especificaciones, entrenamiento o evaluacion.
- Sin benchmarks: imposible validar calidad en codigo, 3D o tareas agenticas frente a alternativas.
- Riesgo de alucinacion no evaluado; los merges de multiples LoRAs pueden degradar coherencia si la fusion no esta bien calibrada.
- Idiomas y contexto no documentados; no apto para produccion sin evaluacion previa.
- Licencia Apache 2.0 declarada, pero la procedencia de los ocho modelos base y adaptadores deberia verificarse para uso comercial, ya que las licencias de los insumos pueden imponer restricciones adicionales.
- Repositorio de autor individual con muy baja traccion (2 likes, 817 descargas) y sin mantenimiento documentado.
- La fecha de creacion (noviembre de 2026) y actualizacion (diciembre de 2026) deben contrastarse con la disponibilidad real de la familia Qwen3.8.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-LoRA-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- harness-hub/Qwen3.8-27B-super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- bottlecapai/ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- ukisai/Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Shockem/Qwen3.8-27b-Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- syaikhipin/Qwen3.8-27B-3D-Coder: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- 3dcodeverse/3dcodeverse-qwen3.8-27b-lora: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
