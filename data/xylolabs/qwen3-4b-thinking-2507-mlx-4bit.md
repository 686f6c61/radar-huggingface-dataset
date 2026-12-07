# Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base pertenece a la familia Qwen3 de Alibaba, en su variante "Thinking" con fecha 2507, disenada para razonamiento explicito mediante etiquetas think antes de emitir la respuesta final. La cuantizacion reduce el peso de los 4.022 millones de parametros del modelo original a un repositorio de 2,3 GB, lo que permite ejecutarlo en equipos con memoria unificada desde 16 GB.

El interes de esta ficha reside en que combina un modelo de razonamiento compacto con una tecnica de cuantizacion relativamente cuidadosa: calibracion Hessiana OBS con precision mixta (4/6/8 bits en capas segun sensibilidad), normas y escalas en BF16 y grupo de cuantizacion de 64. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa en lugar de asumirla.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El principal caveat es que el formato MLX solo es utilizable en hardware Apple; para GPUs NVIDIA o AMD habria que recurrir a otras cuantizaciones del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, variante Thinking); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor; contexto nativo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (affine, grupo de 64), normas/escalas/sesgos en BF16; existe version 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); no se ofrece GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer decoder-only de 4,02 mil millones de parametros pertenecientes a la familia Qwen3. La variante "Thinking" incorpora un modo de razonamiento que genera una cadena de pensamiento delimitada por etiquetas think antes de la respuesta final. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original.

La aportacion de Xylolabs es la cuantizacion: emplea calibracion Hessiana OBS (Optimal Brain Surgeon) con asignacion de precision mixta, de modo que las capas mas sensibles conservan 6 u 8 bits mientras el grueso del modelo va a 4 bits. Las normas, escalas y sesgos se mantienen en BF16. Segun el autor, esta estrategia logra una divergencia KL media de 0,0545 frente a la referencia BF16 en WikiText-2 (88,30% de acuerdo top-1) y 0,0577 en prosa reservada (89,01% top-1). La version 8 bits del mismo autor alcanza 0,0012 de KL y 98,0% top-1, lo que sirve de referencia del coste real de bajar a 4 bits.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento explicito en modo thinking con etiquetas think, orientado a problemas de varios pasos.
- Razonamiento matematico y resolucion de problemas tipo GSM8K por la naturaleza del modelo base.
- Generacion de codigo, herencia de las capacidades del Qwen3 base; no verificado en esta cuantizacion.
- Soporte multilingue: no confirmado en la informacion disponible para esta variante.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: plausibles por el modo thinking, pero no documentadas para esta cuantizacion.
- Sin vision ni audio.

## Casos de uso

- Asistente local en Mac con 16 GB de memoria unificada: el modelo ocupa 2,32 GB y deja margen para contexto de hasta 32K, por lo que sirve para un chatbot de escritorio con historial largo sin depender de la nube.
- Razonamiento offline en entornos sin conectividad: al ejecutarse integramente en el equipo, es adecuado para analisis de documentos sensibles donde no se permite enviar datos a APIs externas.
- Prototipado rapido de pipelines de razonamiento: permite validar prompts con etiquetas think y cadenas de pensamiento en un portatil antes de migrar a un modelo mayor en servidor.
- Generacion y revision de codigo en local: para tareas de autocompletado o explicacion de fragmentos en un IDE, siempre que se acepte la perdida de calidad de la cuantizacion 4 bits (88% de acuerdo top-1 frente a BF16).
- Educacion y demostraciones: el bajo coste de despliegue (mlx_lm.generate en una linea) lo hace util para talleres y clases sobre razonamiento en modelos pequenos.
- Evaluacion comparativa de cuantizaciones: al publicar el autor metricas KL frente a BF16 y una version 8 bits, sirve como caso de estudio para medir el impacto de la cuantizacion mixta en tareas de razonamiento.
- Filtrado y clasificacion de texto con razonamiento: tareas de moderacion o extraccion donde se quiere justificacion del modelo antes de la etiqueta final.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion. Si publica metricas de fidelidad frente a la referencia BF16:

| Metrica | MLX 4-bit (este modelo) | MLX 8-bit (referencia del autor) |
|---|---|---|
| Tamano | 2,32 GB | 4,27 GB |
| KL WikiText-2 | 0,054477 | 0,001233 |
| Top-1 WikiText-2 | 88,30% | 98,00% |
| KL held-out | 0,057687 | 0,001450 |
| Top-1 held-out | 89,01% | 98,21% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,32 GB de pesos mas overhead de contexto y KV cache; con 16 GB de memoria unificada el autor indica contexto de 32K.
- Hardware soportado segun el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con memoria unificada de 16, 24, 36, 48, 64, 128 y 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el formato MLX; requeriria otra cuantizacion del modelo base.
- Cabe en cualquier Mac con Apple Silicon y 16 GB o mas.
- Despliegue: libreria mlx y mlx_lm (comando mlx_lm.generate); no hay version GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4,02 B | 32K (segun autor) | MLX safetensors 4-bit | Apache 2.0 | Este modelo; 2,32 GB |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4,02 B | 32K (segun autor) | MLX safetensors 8-bit | Apache 2.0 | Misma familia; 4,27 GB; 98% top-1 |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF del mismo base (p. ej. Q4_K_M) | 4,02 B | no disponible | GGUF | Apache 2.0 | Compatibles con llama.cpp/Ollama, no con MLX |

## Limitaciones y advertencias

- Perdida de calidad medible: 88,30% de acuerdo top-1 frente a BF16 implica que aproximadamente una de cada nueve predicciones de token difiere del modelo original; en tareas de razonamiento largo el error puede acumularse.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA, AMD ni en CPU x86 de forma practica.
- Sesgos: no documentados para esta cuantizacion; hereda los del modelo base Qwen3, no evaluados aqui.
- Riesgo de alucinacion: presente como en cualquier LLM de 4B; el modo thinking no lo elimina y puede dar falsa sensacion de rigor.
- Idiomas: la model card no declara idiomas soportados; no se debe asumir cobertura multilingue sin verificacion.
- Tool calling y agentes: no confirmados; si se necesita en produccion, conviene validar con el modelo base antes de desplegar esta cuantizacion.
- Contexto: los 32K indicados son el limite practico de memoria en el hardware listado, no necesariamente el contexto nativo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3 por si hubiera condiciones adicionales no reflejadas aqui.
- Repositorio con pocas descargas (69) y sin likes: menor validacion comunitaria que las cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Version 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit/blob/main/BENCHMARKS.md
