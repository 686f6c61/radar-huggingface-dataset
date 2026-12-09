# RedHatAI/DeepSeek-V3.2-NVFP4-FP8-BLOCK

## Resumen

DeepSeek-V3.2-NVFP4-FP8-BLOCK es una version cuantizada del modelo DeepSeek-V3.2 original de DeepSeek, publicada por Red Hat AI (RedHatAI) dentro de su linea de checkpoints comprimidos para despliegue en produccion. La compresion combina dos esquemas: las capas MLP y de expertos se han convertido a NVFP4 (formato de 4 bits de NVIDIA con escalas por bloque) y los modulos de atencion se mantienen en FP8_BLOCK (8 bits con escalado por bloques). El resultado es un checkpoint de aproximadamente 356.500 millones de parametros totales y un repositorio de 401,6 GB, pensado para servir el modelo con vLLM sobre hardware Blackwell.

El modelo hereda la arquitectura Mixture-of-Experts (MoE) de DeepSeek-V3.2, con atencion dispersa y modo de razonamiento explicito. La cuantizacion busca reducir el coste de memoria y el ancho de banda necesario para inferencia manteniendo una recuperacion de calidad muy alta: segun la model card, se conserva mas del 99 % de la puntuacion original en GSM8K (0,953 frente a 0,9553) y en torno al 86 % en AIME 2025 (0,80 frente a 0,933 en la configuracion de referencia).

La relevancia de este checkpoint es practica: permite desplegar un modelo de clase frontier en 4 GPU B200 con paralelismo tensorial y de datos, algo inviable con los pesos en BF16. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial, y el formato compressed-tensors lo hace directamente compatible con vLLM y DeepGemm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v32) con atencion dispersa y modo de razonamiento |
| Parametros totales | 356.529.236.224 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en capas MLP y de expertos; FP8_BLOCK en modulos de atencion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint es una compresion del modelo base deepseek-ai/DeepSeek-V3.2, que emplea una arquitectura transformer con capas de mezcla de expertos (MoE) y un modo de razonamiento explicito activable mediante la plantilla de chat. La cuantizacion se ha realizado con la herramienta llm-compressor de vLLM, usando un script especifico de offloading a disco para modelos de este tamano. Las capas MLP y de expertos se comprimen a NVFP4, un formato de 4 bits con escalas de bloque disenado para las unidades tensor de las GPU Blackwell, mientras que la atencion se deja en FP8_BLOCK para preservar la precision en las proyecciones QKV y de salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada. La model card solo documenta el proceso de cuantizacion, no el entrenamiento del modelo base. La innovacion tecnica destacable es la mezcla de precisiones (4 bits para el computo dominante de los expertos, 8 bits para atencion) que permite reducir el peso del checkpoint a unos 400 GB manteniendo una recuperacion de calidad superior al 99 % en tareas de matematicas de nivel escolar.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito (etiquetas think), activable mediante chat_template_kwargs con thinking=true.
- Razonamiento matematico de nivel competitivo: recupera 0,953 en GSM8K y 0,80 en AIME 2025 respecto a los valores del modelo original.
- Generacion de codigo y soporte de tool calling / function calling, heredado del modelo base DeepSeek-V3.2.
- Capacidades de agente y razonamiento multi-paso, con parser de razonamiento deepseek_v3 en vLLM.
- Soporte multilingue heredado del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Compatibilidad con decodificacion especulativa y paralelismo de expertos en vLLM.

## Casos de uso

- Razonamiento matematico en produccion: el modelo puede resolver problemas de competicion y calculo simbolico con cadenas de pensamiento largas, gracias a la recuperacion del 95 % en GSM8K y del 80 % en AIME 2025, adecuado para asistentes de analisis cuantitativo.
- Generacion de codigo asistida: con soporte de tool calling y contexto largo, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores de compilacion.
- Agentes multi-paso: el modo de razonamiento y el parser deepseek_v3 permiten construir agentes que planifican, llaman herramientas y verifican resultados en tareas de automatizacion de oficina o investigacion.
- Atencion al cliente avanzada: el modelo puede gestionar conversaciones multi-turno con contexto extenso y derivar a herramientas externas cuando sea necesario, aprovechando la ventana de contexto del modelo base.
- Analisis de documentos tecnicos: con capacidad de razonamiento y contexto largo, es util para resumir especificaciones, extraer requisitos y contrastar informacion en corpus extensos.
- Despliegue en infraestructura Blackwell: al caber en 4 GPU B200 con tensor-parallel 2 y data-parallel 2, permite servir un modelo de clase frontier en entornos con hardware de ultima generacion sin recurrir a BF16.
- Investigacion en cuantizacion: sirve como referencia para estudiar la degradacion de calidad de NVFP4 frente a FP8 y BF16 en modelos MoE de gran escala.

## Benchmarks y rendimiento

| Benchmark | Modelo original (DeepSeek-V3.2) | Este checkpoint | Recuperacion |
|---|---|---|---|
| GSM8K (5-shot, exact match) | 0,9553 | 0,953 | >99 % |
| AIME 2025 (thinking, exact match) | 0,933 | 0,80 (0,7667 con tokenizer-mode y reasoning-parser) | ~86 % |
| GSM8K (W4A16, referencia interna) | no disponible | 0,9469 | no disponible |

Los resultados de AIME 2025 dependen de la configuracion de servicio: 0,80 sin `--tokenizer-mode` ni `--reasoning-parser`, y 0,7667 con la configuracion recomendada de vLLM. La model card indica que la caida en AIME es consistente con otros checkpoints NVFP4 de Red Hat AI, como Mistral-Large-3-675B-Instruct-2512-NVFP4.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 401,6 GB en safetensors; en inferencia se necesita al menos esa cantidad repartida entre GPU, mas overhead de KV cache y activaciones.
- GPU recomendadas: 4 GPU B200 para el comando de servicio documentado (tensor-parallel-size 2, data-parallel-size 2, expert-parallel). No se documenta soporte en A100, H100 ni RTX 4090, ya que NVFP4 requiere hardware Blackwell para aprovechar las unidades tensor de 4 bits.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de datacenter convencional.
- Despliegue: vLLM con DeepGemm, siguiendo las instrucciones de la receta oficial de DeepSeek-V3.2. Requiere `--tokenizer-mode deepseek_v32` y `--reasoning-parser deepseek_v3` para el modo de razonamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo reporta 5,46 iteraciones por segundo en la evaluacion de GSM8K con 32 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/DeepSeek-V3.2-NVFP4-FP8-BLOCK | 356,5 B | no disponible | NVFP4 + FP8_BLOCK | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V3.2 (base) | no disponible | no disponible | BF16 | MIT | Hugging Face |
| RedHatAI/DeepSeek-V3.2-W4A16 | no disponible | no disponible | W4A16 | no disponible | no disponible (referencia interna) |
| RedHatAI/Mistral-Large-3-675B-Instruct-2512-NVFP4 | 675 B (aproximado) | no disponible | NVFP4 | no disponible | Hugging Face |

La comparativa se limita a los checkpoints mencionados en la model card; no se dispone de datos de rendimiento de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la recuperacion en AIME 2025 cae al 86 %, por lo que no es recomendable para tareas de razonamiento matematico de maxima exigencia sin validacion previa.
- El resultado de AIME depende de la configuracion de vLLM; sin `--tokenizer-mode` ni `--reasoning-parser` se obtiene 0,80, y con ellos 0,7667, lo que exige fijar y documentar la configuracion de servicio.
- NVFP4 requiere hardware Blackwell (B200); no hay soporte documentado en A100, H100 ni GPU de consumo, lo que limita el despliegue a infraestructura especifica.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este checkpoint; se heredan los del modelo base DeepSeek-V3.2, no documentados aqui.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones de uso del modelo original y de las herramientas de cuantizacion (llm-compressor, vLLM, DeepGemm) antes de un despliegue comercial.
- El checkpoint tiene solo 191 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- El tamano del repositorio (401,6 GB) implica requisitos de almacenamiento y tiempos de carga considerables en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/DeepSeek-V3.2-NVFP4-FP8-BLOCK
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Script de creacion (llm-compressor): https://github.com/vllm-project/llm-compressor/blob/893081332ab3402017a159bae7efba539d5765f7/examples/disk_offloading/deepseek_v32_example.py
- Receta de vLLM para DeepSeek-V3.2: https://docs.vllm.ai/projects/recipes/en/latest/DeepSeek/DeepSeek-V3_2.html
- Checkpoint de referencia NVFP4 de Mistral-Large-3: https://huggingface.co/RedHatAI/Mistral-Large-3-675B-Instruct-2512-NVFP4
