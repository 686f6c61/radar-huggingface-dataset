# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283

## Resumen

El modelo `scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283` es un ajuste fino (fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a la tarea ScienceWorld (un entorno de razonamiento cientifico y textual), con un esquema de entrenamiento por imitacion (IL, imitation learning) y un tamano de batch de 32, aunque la model card no aporta detalles sobre el dataset ni el procedimiento mas alla de la referencia al nombre.

Se trata de un checkpoint intermedio: los pesos corresponden al paso 1.500 de un schedule total de 2.283 pasos. El autor indica explicitamente que solo se publican los pesos, sin el estado del optimizador. Esto lo convierte en una instantanea de un proceso de entrenamiento en curso, no en un modelo final validado.

Por su tamano (3.606.752.256 parametros, unos 3,6 mil millones) y su base Llama 3.2, es un modelo que cabe en GPUs de consumo y puede desplegarse con herramientas estandar del ecosistema Llama. Su relevancia es limitada fuera del contexto de investigacion para el que fue creado: no hay benchmarks publicados, no tiene descargas ni likes, y la informacion disponible es minima. Debe tratarse como material de experimentacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no documenta cambios) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU. El fine-tune no modifica la arquitectura base; solo ajusta los pesos. El modelo resultante conserva por tanto las caracteristicas estructurales de la familia Llama 3.2, incluida la posibilidad de usar el tokenizer y las plantillas de chat originales.

Sobre el entrenamiento, la model card solo indica que se trata del paso 1.500 de un schedule de 2.283 pasos, que los pesos publicados no incluyen el estado del optimizador y que el nombre del repositorio codifica un batch de 32 y el prefijo `IL` (probablemente imitation learning). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni innovaciones tecnicas adicionales. Tampoco se especifica si se congelaron capas o se entreno el modelo completo. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Llama 3.2 3B Instruct.
- Respuesta a instrucciones y conversacion multi-turno mediante la plantilla de chat de Llama 3.2.
- Generacion de codigo basica, limitada por el tamano del modelo.
- Razonamiento matematico de complejidad baja o media.
- Soporte de tool calling y function calling heredado de la base instruct (no verificado en este checkpoint).
- Capacidades multilingues heredadas de Llama 3.2 (no documentadas para este fine-tune).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en imitation learning sobre ScienceWorld: el checkpoint sirve para evaluar el progreso del entrenamiento en el paso 1.500 y comparar con checkpoints posteriores del mismo schedule.
- Experimentos de razonamiento cientifico y textual: el modelo puede emplearse como baseline en tareas de comprension de textos cientificos y resolucion de problemas guiados, aunque sin garantias de calidad por la falta de evaluacion publicada.
- Generacion de codigo en entornos de prototipado: al derivar de Llama 3.2 Instruct, puede integrarse en asistentes de codigo ligeros que quepan en una GPU de consumo, aceptando la perdida de calidad frente a modelos mayores.
- Chatbot de proposito general en local: desplegable con llama.cpp u Ollama en hardware modesto para pruebas de concepto y demos internas.
- Fine-tuning adicional o destilacion: util como punto de partida para experimentos que requieran un modelo de 3B ya ajustado a instrucciones, con la ventaja de su licencia Llama 3.2.
- Evaluacion de robustez de checkpoints intermedios: permite estudiar como evoluciona el comportamiento de un modelo a lo largo del entrenamiento comparando este paso con otros del mismo schedule.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: unos 4 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: unos 2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4 u 8 bits (RTX 3060 Ti, RTX 4060, RTX 3070 y superiores).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, muy usado |

La comparacion de rendimiento con estas alternativas no es posible porque el modelo no publica benchmarks. Frente a la base Llama 3.2 3B Instruct, este checkpoint incorpora un ajuste adicional cuyo efecto no esta documentado.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 2.283): no representa el modelo final y su calidad puede ser inferior a la de la base.
- No se publican benchmarks ni evaluaciones, por lo que no hay evidencia de mejora sobre el modelo original.
- Riesgo de alucinacion inherente a los modelos de 3B, agravado por la falta de validacion.
- Sesgos desconocidos: no se documenta el dataset de ajuste ni sus posibles sesgos.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del de la base.
- Licencia Llama 3.2: permite uso comercial con las condiciones de la licencia de Meta (incluida la politica de uso aceptable y la obligacion de atribucion), pero conviene revisar los terminos antes de desplegarlo.
- El nombre del repositorio sugiere un uso especifico (ScienceWorld) que no se detalla; usarlo fuera de ese dominio puede dar resultados pobres.
- No hay pipeline declarado ni descargas, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
