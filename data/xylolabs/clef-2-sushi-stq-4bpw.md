# Xylolabs/clef-2-Sushi-STQ-4bpw

## Resumen

clef-2-Sushi-STQ-4bpw es una cuantización de pesos del modelo Cloudflare/clef-2 (revisión `0fe0dd34811c`), publicada por Xylolabs. Se trata de una variante cuantizada a 4 bits por peso (4bpw) mediante la técnica STQ (trellis quantization) de Xylolabs, que reduce el tamaño de las capas de expertos a 16,26 GB frente a los 61,01 GB de pesos totales del modelo original en BF16. El modelo base, Cloudflare/clef-2, es un modelo de decisión multimodal (pipeline `image-text-to-text`) con arquitectura Qwen4 MoE, orientado a tareas de decisión estructurada con un cabezal conjunto (`joint_head`).

La relevancia de esta variante reside en que permite ejecutar un modelo MoE multimodal de gran tamaño con una huella de memoria notablemente menor, manteniendo una fidelidad alta respecto al modelo original: según la model card, el acuerdo de decisión es del 100% (49/49 preguntas) y el KL medio es de 0,068. El repositorio incluye el cabezal conjunto en BF16, la torre de visión, un shard MTP y el tokenizador y procesador originales, aunque requiere descargar por separado los shards n-gram `ngram-00000..00009` del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos), multimodal imagen-texto |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ trellis 4 bits por peso (4bpw); cabezal conjunto, torre de vision y shards PLE n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 22,8 GB; capas de expertos 16,26 GB) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura Qwen4 MoE con capacidad multimodal (imagen-texto) y un componente de decisión denominado `joint_head`, que se mantiene en BF16 en esta cuantización. La variante Sushi-STQ-4bpw aplica cuantización trellis STQ a 4 bits por peso sobre las capas de expertos, mientras que la torre de visión, el cabezal conjunto (`joint_head.safetensors`, 218,4 MB) y los shards PLE n-gram se conservan en BF16 sin modificar. También se incluye un shard `mtp-0.safetensors` y el shard `ngram-00010.safetensors`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card indica que la cuantización se evaluó en una NVIDIA H200 con decodificación trellis STQ exacta en PyTorch, comparando contra el modelo BF16 original en WikiText-2, chat y texto reservado, así como en 20 registros de decisión deterministas de Clef-2 (49 preguntas de tipo `choice`, `noul` y `score`) usando el cabezal `JointSchemaHead` en BF16 sin modificar.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto) según el pipeline declarado `image-text-to-text`.
- Tareas de decisión estructurada: el modelo base incluye un cabezal conjunto (`joint_head`) con esquema de decisión (`joint_schema_model.py`) para preguntas de tipo `choice`, `noul` y `score`.
- Soporte de visión mediante torre de visión conservada en BF16.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Clasificación y decisión estructurada: el modelo puede resolver preguntas de tipo `choice`, `noul` y `score` mediante el cabezal conjunto `JointSchemaHead`, con un acuerdo del 100% frente al modelo BF16 en las 49 preguntas evaluadas, lo que lo hace adecuado para pipelines de decisión deterministas.
- Inferencia multimodal con restricciones de memoria: al reducir las capas de expertos a 16,26 GB en 4bpw, permite desplegar un modelo MoE multimodal en hardware con menos VRAM que el modelo BF16 original (61,01 GB de pesos totales).
- Evaluación de calidad de cuantización: el repositorio incluye métricas KL y de acuerdo de decisión, útil para equipos que necesitan validar fidelidad de cuantizaciones antes de pasar a producción.
- Procesamiento de imagen y texto combinados: el pipeline `image-text-to-text` permite tareas que requieren entrada visual junto con texto, aunque no se detallan capacidades específicas en la model card.
- Integración con el ecosistema de decisión de Clef-2: al conservar el tokenizador, el procesador y el cabezal conjunto originales, puede sustituir al modelo BF16 en flujos existentes que usen el esquema de decisión de Clef-2.
- Experimentación en investigación: útil para investigadores que quieran estudiar el impacto de la cuantización trellis STQ en modelos MoE multimodales con métricas de KL y acuerdo publicadas.

## Benchmarks y rendimiento

| Variante | Capas de expertos | Pesos totales | KL medio | Top-1 medio | Acuerdo de decisión (49 Q) | KL de decisión |
|---|---:|---:|---:|---:|---:|---:|
| Sushi-STQ-4bpw | 16,26 GB | 61,01 GB | 0,068203 | 89,22% | 49/49 (100,00%) | 0,000704 |

Las métricas se midieron en NVIDIA H200 (PyTorch, decodificación trellis STQ exacta) frente al modelo BF16 original en WikiText-2, chat y texto reservado, y en 20 registros de decisión deterministas de Clef-2 (49 preguntas). Las métricas por split están en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 22,8 GB y las capas de expertos cuantizadas suman 16,26 GB, a lo que se añaden el cabezal conjunto, la torre de visión y los shards n-gram en BF16.
- GPU recomendadas: la model card reporta mediciones en NVIDIA H200; no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la model card menciona decodificación trellis STQ exacta en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Sushi-STQ-4bpw | no disponible (capas de expertos 16,26 GB en 4bpw) | no disponible | KL medio 0,068203; Top-1 89,22%; acuerdo de decisión 49/49 | Apache-2.0 | Hugging Face (Xylolabs/clef-2-Sushi-STQ-4bpw) |
| Cloudflare/clef-2 (BF16) | no disponible (61,01 GB de pesos totales) | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face (Cloudflare/clef-2) |
| Otras cuantizaciones de clef-2 | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de fidelidad medible: KL medio de 0,068203 y Top-1 medio del 89,22% frente al BF16, aunque el acuerdo de decisión fue del 100% en la muestra evaluada de 49 preguntas.
- El repositorio no incluye los shards `ngram-00000..00009`; es necesario descargarlos del repositorio upstream Cloudflare/clef-2, renombrarlos y verificar sus hashes SHA-256 antes de usar el modelo.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir de él.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- La licencia Apache-2.0 del modelo base se mantiene, pero el archivo `NOTICE` documenta modificaciones; conviene revisarlo antes de uso comercial.
- No se documentan opciones de despliegue en servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que puede limitar la integración en producción.
- Los benchmarks se midieron en una H200 con decodificación trellis STQ exacta en PyTorch; el rendimiento en otro hardware o con otras implementaciones de decodificación puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw/blob/main/BENCHMARKS.md
