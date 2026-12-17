# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-Base-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original lo desarrolla el equipo Qwen (Alibaba) y pertenece a la generacion Qwen3.5, presentada en febrero de 2026 como una familia de modelos fundacionales multimodales con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion completa y capas FFN.

El paquete resulta relevante porque permite ejecutar un modelo de 4B parametros con contexto nativo de 262.144 tokens (extensible hasta 1.010.000) en hardware de consumo, con un peso de solo 2,644 GB en Q4_K_M. Ademas, el autor incluye un proyector multimodal (mmproj) en BF16 y Q8_0, de modo que el modelo conserva capacidad de vision pese a que el encoder visual no va embebido en el GGUF principal.

Es un modelo base (pre-entrenado, no instruct), pensado para fine-tuning, experimentos de in-context learning e investigacion, no para interaccion directa en produccion sin ajuste previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrido: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, con encoder de vision |
| Parametros totales | 4.205.751.296 (~4B) |
| Parametros activos | No disponible (no se indica que sea MoE en los metadatos; la model card upstream menciona MoE disperso como rasgo de la familia, sin detalle para esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | Q4_K_M (principal); proyector mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles y coreano (segun metadatos del repo); la familia declara soporte para 201 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

Detalles adicionales de arquitectura del modelo base: dimension oculta 2560, 32 capas, layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), embedding de 248.320 tokens (padded), dimension intermedia FFN de 9216, 32 cabezas de atencion lineal (16 para QK) con dimension 128, 16 cabezas Q y 4 KV en atencion completa con dimension 256, RoPE de 64 dimensiones, LM head atada al embedding y MTP (multi-token prediction) entrenado con multiples pasos.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet (una forma de atencion lineal con compuertas) con bloques de atencion completa estandar. En concreto, cada 8 bloques se combinan 3 bloques de Gated DeltaNet + FFN con 1 bloque de Gated Attention + FFN. Esta mezcla busca reducir el coste de atencion en contextos muy largos manteniendo la calidad de la atencion completa, lo que explica que el modelo pueda sostener 262.144 tokens nativos y extenderse hasta 1.010.000.

Segun la model card upstream, Qwen3.5 se entreno con fusion temprana multimodal (early fusion) sobre tokens de texto e imagen, con paridad entre generaciones frente a Qwen3 y mejoras sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Tambien se menciona escalado de RL en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto a texto solo. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo DPO o RLHF especifico para esta variante base.

La cuantizacion de Xylolabs se genero con imatrix (el tag lo indica) y se evaluo frente a los pesos GGUF BF16 del modelo: en WikiText-2, el Q4_K_M obtiene KL de 0,013224 y top-1 del 94,353% en el conjunto principal, y KL de 0,014679 con top-1 del 93,912% en held-out.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (completion), no chat directo al ser modelo base.
- Razonamiento, codigo y matematicas heredados de la familia Qwen3.5 (la model card upstream cita mejoras en reasoning, coding y agents).
- Capacidad multimodal de vision si se carga el proyector `mmproj-Qwen3.5-4B-Base-BF16.gguf` o `Q8_0` con `llama-mtmd-cli`; el GGUF principal omite el encoder visual.
- Contexto muy largo: 262.144 tokens nativos, extensible a 1.010.000, adecuado para documentos extensos y tareas de recuperacion en contexto.
- Multi-token prediction (MTP) entrenado, que puede aprovecharse para decodificacion especulativa en implementaciones compatibles.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA/PEFT eficiente con la plantilla de chat oficial sin reentrenar embeddings.
- Soporte multilingue amplio en la familia (201 idiomas); en este repo los metadatos declaran ingles y coreano.
- No se documenta soporte explicito de tool calling ni de modo thinking en esta variante base; al ser pre-entrenado, esas capacidades dependen del post-entrenamiento que se aplique.

## Casos de uso

- Fine-tuning con LoRA/PEFT: al ser modelo base con tokens de control entrenados, se puede adaptar a dominios concretos (legal, medico, codigo) sin reentrenar la matriz de embeddings de 248.320 tokens, lo que reduce coste y VRAM.
- Continuacion de texto y experimentos de in-context learning: la model card upstream lo orienta explicitamente a investigacion y desarrollo; se usa con `llama-completion -f prompt.txt -no-cnv` para evaluar capacidades base.
- Procesamiento de documentos largos: con 262.144 tokens nativos se pueden pasar libros completos, expedientes o bases de codigo en una sola ventana sin troceado agresivo.
- Analisis de imagenes en local: cargando el mmproj BF16 o Q8_0 con `llama-mtmd-cli` se puede hacer captioning, OCR o VQA en equipos de consumo, utiles para prototipos de accesibilidad o clasificacion documental.
- Generacion de codigo asistida en IDE: el modelo base puede servir de punto de partida para un modelo de autocompletado ajustado con datos del repositorio propio, ejecutandose en una RTX 4090 o Mac con Apple Silicon.
- Base para destilacion o modelos especializados pequenos: su tamano de 4B y licencia Apache 2.0 facilitan derivar modelos de dominio publicables comercialmente.
- Evaluacion de cuantizaciones: el repo incluye BENCHMARKS.md con KL y top-1 frente a BF16, util para comparar estrategias de cuantizacion en pipelines de despliegue.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de la cuantizacion frente a los pesos GGUF BF16 del modelo base, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2,644 GB | 0,013224 | 94,353% | 0,014679 | 93,912% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a BENCHMARKS.md para comparativas con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6 GB de pesos en Q4_K_M mas KV cache; con contexto de 32K el consumo total ronda los 4-6 GB segun configuracion.
- La model card indica que cabe en GPUs de 24 GB o mas y en Mac con Apple Silicon a contextos de hasta 32K usando el Q4_K_M.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, y en Mac con 16 GB o mas de memoria unificada, siempre que se ajuste el contexto.
- Para contexto completo de 262K o extension a 1M se requiere hardware de mayor capacidad (A100 40/80 GB, H100) o tecnicas de offload.
- Opciones de despliegue: llama.cpp (build concreta enlazada en la model card, commit cd959bae), llama-completion, llama-mtmd-cli para multimodal, y servidores compatibles con GGUF como Ollama o llama-server. El modelo base original soporta Transformers, vLLM y SGLang en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | 4B | 262.144 (ext. 1M) | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de Qwen3.5-4B-Base, incluye mmproj |
| Qwen/Qwen3.5-4B-Base | 4B | 262.144 (ext. 1M) | Apache 2.0 | safetensors | Modelo original, multimodal completo |
| Qwen3-VL-4B (familia anterior) | ~4B | no disponible | Apache 2.0 | safetensors | La model card upstream indica que Qwen3.5 supera a Qwen3-VL en razonamiento, codigo y agentes |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | safetensors/GGUF | Alternativa de tamano similar, contexto menor y licencia mas restrictiva |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada para cuantificar la diferencia frente a estas alternativas.

## Limitaciones y advertencias

- Es un modelo base pre-entrenado: no responde instrucciones de forma fiable sin fine-tuning; la model card upstream desaconseja su uso para interaccion directa.
- El GGUF principal omite el encoder de vision; sin cargar el mmproj no hay capacidades visuales.
- Los metadatos del repo declaran solo ingles y coreano, pese a que la familia anuncia 201 idiomas; el rendimiento en espanol u otros idiomas no esta verificado para esta variante.
- Riesgo de alucinacion propio de un modelo base sin alineamiento RLHF/DPO.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base carece de filtros de seguridad; hay que anadir moderacion en produccion.
- La cuantizacion Q4_K_M introduce una divergencia medible frente a BF16 (KL 0,0132 en WikiText-2); para tareas sensibles conviene validar con Q8 o BF16.
- El contexto de 262K es nativo, pero el rendimiento en contextos superiores a 32K depende del hardware y de la configuracion de RoPE; la extension a 1M requiere ajuste adicional.
- El repo no incluye informacion sobre sesgos especificos del modelo base.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card upstream (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF/blob/main/BENCHMARKS.md
