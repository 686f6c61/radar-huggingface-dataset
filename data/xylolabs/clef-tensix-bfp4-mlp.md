# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

Clef-Tensix-BFP4-MLP es una versión cuantizada del modelo Cloudflare/clef, adaptada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo al uso, sino de un modelo de decisión entrenado para responder preguntas estructuradas sobre un estado JSON dado, devolviendo distribuciones de probabilidad sobre opciones predefinidas (preguntas de tipo elección, sí/no/no sé, etc.). El pipeline declarado es text-classification y el modelo base es Cloudflare/clef.

La contribución principal de esta ficha es la cuantización en formato block-floating-point: las proyecciones MLP se almacenan en bfloat4_b (BFP4), mientras que la atención y las capas DeltaNet se mantienen en bfloat8_b (BFP8) y el resto de pesos en bf16. El resultado es un checkpoint de 23,59 GB empaquetado (frente a los 55 GB del repo completo) con una divergencia media de KL de 0,0094 respecto al modelo BF16 original, medida sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas con longitudes de 152 a 16.384 tokens.

El modelo tiene 27.356.728.560 parámetros totales según los safetensors, soporta inglés y coreano, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que demuestra un flujo completo de cuantización BFP4/BFP8 para hardware Tenstorrent, con scripts de empaquetado y verificación incluidos, lo que permite desplegar el modelo en NPUs Tensix además de en GPU CUDA mediante Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y proyecciones MLP cuantizadas en BFP4; atención y DeltaNet en BFP8; resto en bf16 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los registros de evaluación cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención y DeltaNet), bf16 (resto) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e índice de shards); empaquetado Tensix mediante pack_tensix.py |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decisión que recibe un registro compuesto por un estado (state) en formato JSON y un conjunto de preguntas con opciones y criterios, y devuelve logits por pregunta sobre las opciones permitidas. La arquitectura combina capas de atención con capas DeltaNet, lo que sugiere un diseño híbrido orientado a eficiencia en secuencias largas. La versión de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento de tipo block-floating-point (BFP) sobre las proyecciones MLP (bfloat4_b) y sobre atención y DeltaNet (bfloat8_b), manteniendo el resto en bf16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el pipeline de cuantización BFP4/BFP8 para Tensix, con verificación de round-trip contra el tensor original (assert torch.equal en el ejemplo de la model card) y scripts de empaquetado (pack_tensix.py, verify_grid.py) que permiten generar los formatos bfp4 y bfp8 en el layout [in, out] de TT-NN. La métrica de calidad reportada es la divergencia KL media frente a BF16 sobre el mismo conjunto de registros y preguntas.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo elección múltiple, sí/no y no-sé sobre un estado JSON proporcionado.
- Manejo de estados anidados: el ejemplo de la model card incluye un estado con un objeto invoice (vendor, total, currency, status) y preguntas asociadas.
- Preguntas múltiples por registro: el modelo devuelve logits por cada pregunta del registro, no una única salida global.
- Soporte de criterios por opción: cada opción puede llevar una descripción textual que guía la decisión.
- Procesamiento de contextos variables: los registros evaluados van de 152 a 16.384 tokens.
- Multilingüe limitado: inglés y coreano.
- Ejecución en hardware Tensix: pesos empaquetables y verificables en NPUs Wormhole y Blackhole mediante TT-NN.
- Ejecución en GPU CUDA: la model card proporciona un ejemplo con Transformers 5.23.0 y PyTorch.
- No se documentan capacidades de generación libre de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Validación de facturas y documentos financieros: dado un estado con campos como vendor, total, currency y status, el modelo responde preguntas de tipo "¿está pagada?", "¿supera los 1000 USD?" o "¿es un borrador?", adecuado para pipelines de contabilidad automatizada.
- Triaje de tickets de soporte: con un estado que describa el ticket (categoría, prioridad, cliente, antigüedad), el modelo clasifica preguntas de elección sobre la acción recomendada, aprovechando su formato de opciones con criterios.
- Enrutamiento de decisiones en backoffice: para registros con múltiples preguntas sí/no sobre un mismo estado (por ejemplo, elegibilidad de un reembolso), el modelo devuelve probabilidades por pregunta en una sola pasada.
- Extracción de decisiones sobre JSON arbitrario: cualquier sistema que mantenga un estado estructurado y necesite respuestas categóricas auditables puede usar el modelo como clasificador de decisión, en lugar de un LLM generativo.
- Despliegue en edge con NPUs Tenstorrent: al estar cuantizado en BFP4/BFP8 y empaquetable con TT-NN, es adecuado para servidores con Wormhole o Blackhole donde se busque eficiencia energética y no se disponga de GPU NVIDIA.
- Evaluación de conformidad y políticas: las preguntas de tipo elección con criterios permiten codificar reglas de negocio (por ejemplo, "¿cumple la política de gasto?") y obtener distribuciones de probabilidad para umbrales de confianza.
- Procesamiento de registros largos: con registros de hasta 16.384 tokens en la evaluación, puede aplicarse a estados extensos con muchas preguntas agregadas en una sola inferencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (BFP4 MLP + BFP8 atención/DeltaNet) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registro | 152 a 16.384 tokens |
| Tamano empaquetado (bfp4/) | 23,59 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a BENCHMARKS.md para la comparación completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: el checkpoint empaquetado ocupa 23,59 GB, por lo que se necesita al menos una GPU con 24 GB (RTX 3090/4090) para cargar los pesos en bf16/BFP sin offload; con cuantización adicional no documentada podría reducirse, pero no se especifica.
- GPU recomendadas: A100 40/80 GB, H100, o RTX 4090 para el ejemplo CUDA de la model card (Transformers 5.23.0 + PyTorch con CUDA).
- Consumer GPU: cabe en RTX 4090 (24 GB) de forma ajustada; en GPUs de 16 GB requeriría cuantización adicional no descrita.
- Despliegue en Tensix: soportado en Wormhole y Blackhole mediante TT-NN, con empaquetado vía pack_tensix.py y verificación con verify_grid.py; el layout de las proyecciones cuantizadas es [in, out].
- Opciones de despliegue: Transformers (con código custom joint_schema_model), TT-NN para Tensix. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Clef-Tensix-BFP4-MLP (este) | 27,36 B | no disponible (evaluado hasta 16.384 tokens) | BFP4 MLP + BFP8 atención/DeltaNet | Apache 2.0 | Tensix (Wormhole, Blackhole) y CUDA |
| Cloudflare/clef (base) | no disponible en la informacion | no disponible | bf16 | Apache 2.0 | GPU |
| Clef-Tenstorrent-Tensix (versión previa) | 27,36 B (presumiblemente) | no disponible | BFP4 (versión anterior del mismo autor) | Apache 2.0 | Tensix |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada. La comparación con el modelo base se limita a la divergencia KL reportada (0,0094) y al tamaño empaquetado (23,59 GB frente a 55 GB del repo completo).

## Limitaciones y advertencias

- No es un modelo generativo: solo produce distribuciones sobre opciones predefinidas; no puede redactar texto libre ni mantener conversaciones.
- Idiomas limitados a inglés y coreano; no se garantiza comportamiento en castellano ni en otros idiomas.
- La cuantización BFP4 introduce una divergencia medible (KL media 0,0094) que puede afectar a decisiones con umbrales de confianza ajustados; conviene recalibrar umbrales si se migra desde BF16.
- Riesgo de alucinación en el sentido de asignar probabilidad alta a opciones incorrectas cuando el estado JSON es ambiguo, incompleto o contradictorio; no hay mecanismo de abstención documentado más allá de la opción "no sé" si se define.
- Dependencia de código custom (joint_schema_model, pack_tensix.py, verify_grid.py) y de versiones concretas (Transformers 5.23.0); la compatibilidad futura no está garantizada.
- El soporte en Tensix requiere empaquetado previo y verificación; no es un checkpoint listo para usar directamente en TT-NN sin ejecutar los scripts.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el NOTICE con los cambios y citar la release original de Cloudflare/clef.
- No se documentan sesgos específicos del modelo base ni evaluaciones de seguridad en la información disponible.
- El tamaño de 55 GB del repo completo y 23,59 GB empaquetado exige planificación de almacenamiento y transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base Cloudflare/clef: https://huggingface.co/Cloudflare/clef
- Repositorio de código tensix-bfp-gptq (v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (referenciado en la model card, no incluido en los datos): https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
