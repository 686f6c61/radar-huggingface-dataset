# xv0y5ncu/Arete-27B-GLQ-trellis-3inst-5bpw

## Resumen

Arete-27B-GLQ-trellis-3inst-5bpw es una cuantizacion de 5,0 bits por peso del modelo NousResearch/Arete-27B, publicada por el usuario xv0y5ncu. Arete-27B es, segun la model card, el modelo Qwen3.8-27B tras un ajuste fino supervisado (SFT) orientado a alineacion de valores, con la arquitectura sin cambios. Esta variante aplica GLQ (trellis-coded quantization QTIP TCQ en variante `3inst`, mas transformada de Hadamard aleatorizada y LDLQ) sobre el decodificador de texto, manteniendo los torres de vision y audio en su formato nativo.

El interes de esta ficha es doble: por un lado, ofrece una version comprimida de un modelo multimodal de ~27B que, a 5,0 bpw, reduce el peso en memoria sin alejarse demasiado de bf16; por otro, documenta un ecosistema de inferencia especifico (kernels CUDA de GLQ, integracion con vLLM y con Transformers) que condiciona su despliegue. El contexto declarado es de 262.144 tokens, aunque el KV cache necesario para esa longitud (unos 16,3 GiB) obliga a recortar `max_model_len` en tarjetas de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto Qwen3.8-27B con torres de vision y audio); cuantizacion GLQ con trellis-coded codebook (QTIP TCQ, variante `3inst`), RHT y LDLQ, VQ residual apilada (etapa primaria K=4 mas residual K=1) |
| Parametros totales | 27B nominales (modelo base); 10.638.740.720 parametros de pesos completos reportados por los metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (coste de KV cache: ~16,3 GiB para una secuencia completa) |
| Tipos de cuantizacion | GLQ a 5,0 bpw uniforme (trellis-3inst + RHT + LDLQ); el decodificador de texto se cuantiza, las torres de vision/audio se mantienen en formato nativo |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; requiere `glq >= 0.8.0` para decodificar la etapa residual) |

## Arquitectura y entrenamiento

La model card indica que Arete-27B es Qwen3.8-27B tras un ajuste fino supervisado, con la arquitectura sin modificar. El dataset citado en las etiquetas es `NousResearch/arete-data-pairs`, y las etiquetas de la ficha incluyen `supervised-fine-tuning` y `value-alignment`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica de esta variante es la cuantizacion GLQ: un codebook con codificacion trellis (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatorizada (RHT) y LDLQ, con VQ residual apilada (una etapa primaria K=4 mas una etapa residual K=1, decodificadas en dos pasadas). Los pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante un kernel CUDA fusionado. El SQNR medio de pesos reportado es de 27,69 dB sobre 400 capas cuantizadas, con calibracion de 128 muestras x 2048 tokens de WikiText-2. La model card advierte de que la ganancia de GLQ es mayor a 2-4 bpw y que a 5,0 bpw el ahorro de huella es menor, por lo que este nivel busca mantener calidad cercana a bf16 en tarjetas donde el modelo completo no cabria.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.8-27B.
- Razonamiento y modo de pensamiento: la model card menciona el parser de razonamiento `qwen3` (etiquetas think) para vLLM.
- Tool calling / function calling: soportado mediante el parser `qwen3_xml` de Qwen; la model card insiste en que el parser debe coincidir con el markup del modelo o las llamadas fallan en silencio.
- Capacidades multimodales de base: el modelo base es image-text-to-text y conserva torres de vision y audio en formato nativo, aunque la model card muestra ejemplos de servicio solo texto (`limit_mm_per_prompt` a 0).
- Contexto largo de hasta 262.144 tokens (con coste de memoria proporcional).
- Capacidades de agente y razonamiento multi-paso: la model card documenta uso con agentes de codigo (pi-code, opencode) a traves de `glq-code`.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 20 (en `generation_config.json`, aplicado por defecto en vLLM).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de hasta 262.144 tokens, aunque en tarjetas de 32 GB conviene limitar `max_model_len` (la model card sugiere 65.536 tokens) para no agotar el KV cache.
- Generacion de codigo en produccion con agentes: la model card documenta `glq-code --model ...` para lanzar un vLLM correctamente configurado y ejecutar el agente pi; el tool calling con parser `qwen3_xml` permite integrarlo en pipelines de CI/CD y flujos de edicion de codigo.
- Asistentes de razonamiento con modo de pensamiento: el parser `qwen3` permite separar el razonamiento interno de la respuesta final, util en tareas de analisis y resolucion de problemas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, es adecuado para resumen y extraccion sobre contratos, informes o bases de codigo extensas, siempre que la GPU tenga VRAM suficiente para el KV cache.
- Despliegue en tarjetas de 32 GB: la cuantizacion a 5,0 bpw permite servir el modelo en GPUs consumer de gama alta (32 GB) donde el modelo completo en bf16 no cabria, manteniendo calidad cercana a bf16.
- Evaluacion de alineacion de valores: al ser un SFT sobre Qwen3.8-27B con dataset `arete-data-pairs` y etiqueta `value-alignment`, sirve como referencia para estudios comparativos de alineacion frente al modelo base.
- Servicio multimodal de base: aunque los ejemplos de la model card son solo texto, el modelo base es image-text-to-text y conserva las torres de vision y audio, por lo que puede habilitarse entrada de imagen si el runtime lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es el SQNR medio de pesos de 27,69 dB sobre 400 capas cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 21,3 GB en disco (pesos cuantizados a 5,0 bpw). La model card indica que este build no cabe en una tarjeta de 24 GB y que en una de 32 GB `glq-code` planifica una ventana de 65.536 tokens.
- KV cache: una secuencia de 262.144 tokens requiere aproximadamente 16,3 GiB de KV cache adicionales sobre los pesos (medido con la comprobacion de arranque de vLLM); en una tarjeta de 32 GB hay que reducir `max_model_len`.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamaño, encaja en GPUs de 32 GB o superiores (por ejemplo, A100 40/80 GB, H100, o consumer de 32 GB).
- Caben en consumer GPU: si, en tarjetas de 32 GB; no en tarjetas de 24 GB segun la model card.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin automatico de GLQ), Transformers con `glq.hf_integration` y `device_map="auto"`, y los wrappers `glq-chat` y `glq-code`. Requiere `glq >= 0.8.0` para la VQ residual apilada y `glq >= 0.8.36` para `glq-code`/`glq-chat` con este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-GLQ-trellis-3inst-5bpw (esta ficha) | 27B nominales (10,64B en metadatos) | 262.144 | GLQ 5,0 bpw | apache-2.0 | Hugging Face, requiere runtime GLQ |
| NousResearch/Arete-27B (base) | 27B | 262.144 (heredado) | bf16 | apache-2.0 (segun esta ficha) | Hugging Face |
| Qwen3.8-27B (modelo original) | 27B | 262.144 | bf16 y cuantizaciones estandar | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion GLQ a 5,0 bpw introduce perdida de calidad frente a bf16; la model card solo reporta SQNR de pesos (27,69 dB), no evaluaciones de tareas.
- Requiere `glq >= 0.8.0`: versiones anteriores decodifican solo la etapa primaria y dan calidad de 4 bpw de forma silenciosa.
- El tool calling depende de un parser coincidente (`qwen3_xml`); un parser incorrecto o ausente falla en silencio y produce llamadas que nunca se parsean.
- El contexto de 262.144 tokens consume ~16,3 GiB de KV cache; en tarjetas de 32 GB hay que recortar `max_model_len`.
- No cabe en tarjetas de 24 GB segun la model card.
- La lista de idiomas soportados no esta disponible.
- El modelo base es multimodal, pero los ejemplos de la model card sirven solo texto; el comportamiento multimodal no esta documentado en esta variante.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un SFT de alineacion de valores, conviene evaluar sesgos antes de uso en produccion.
- Licencia apache-2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base y del runtime GLQ.
- El modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026; el ecosistema GLQ evoluciona rapido y las versiones de `glq` importan.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Arete-27B-GLQ-trellis-3inst-5bpw
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Repositorio GLQ: https://github.com/cnygaard/glq
- Dataset citado: NousResearch/arete-data-pairs (referenciado en las etiquetas de la ficha)
- Paper citado en las etiquetas: arxiv:2406.11235
