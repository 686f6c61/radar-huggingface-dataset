# nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo Qwen4-35B-A3B-Unbound v1.4, una variante "abliterated" (sin censura) del Qwen4-35B-A3B de Alibaba. Lo publica nokeep labs bajo licencia Apache 2.0 y esta empaquetado en formato MLX con safetensors, pensado para ejecutarse con la libreria mlx-vlm en equipos con chip de Apple. El modelo base es un Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B.

La relevancia de esta ficha esta en que ofrece un punto intermedio entre las versiones de 4 y 8 bits: el conjunto completo de pesos ocupa 46,72 GB, lo que permite ejecutarlo en Macs con memoria unificada alta sin renunciar a demasiada calidad de cuantizacion. El autor documenta verificaciones de integridad (similitud coseno minima de 0,99921 en el modulo MTP dequantizado frente al BF16 de origen) y mejoras de la version 1.4 sobre la 1.3 en Tool-Eval-Bench (de 87,0 % a 91,7 %) y en MMLU (de 233 a 244 aciertos sobre 300) medidas sobre el checkpoint BF16 de referencia.

El modelo conserva las capacidades multimodales del original (image-text-to-text), soporte de tool calling, generacion de codigo y escritura creativa, e incorpora un head MTP separado para decodificacion especulativa. Al estar "abliterated", elimina los rechazos del modelo original, lo que lo hace util para roleplay y escritura sin restricciones, pero exige moderacion externa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4, con head MTP para decodificacion especulativa |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (esta build); tambien disponibles 4 bits, 8 bits, BF16, FP8, NVFP4, GGUF, Basalt, Strata y LoRA en el ecosistema Unbound |
| Idiomas soportados | no disponibles (la model card menciona pruebas en aleman y ruso, y tags de multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards numerados + `model-mtp.safetensors` separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura comercial. Incluye un head MTP (multi-token prediction) empaquetado como archivo independiente (`model-mtp.safetensors`) que habilita decodificacion especulativa; el autor verifico las 76 claves de ese head en la revision 1207 y reporto una similitud coseno minima de 0,99921 frente al BF16 de origen tras dequantizar. La cuantizacion a 6 bits usa group size 64 y mantiene el index base y la configuracion por modulo de la version 1.3.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La variante Unbound v1.4 es un ajuste "abliterated" que, segun el autor, corrige aristas del modelo stock: menos respuestas en idioma incorrecto, tool calls mas estables y margen para responder despues del razonamiento. La model card no detalla la metodologia de abliteration ni el volumen de datos de ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (etiquetas think) y presupuesto de tokens configurable.
- Razonamiento aritmetico y resolucion de problemas; el autor reporta respuestas correctas en pruebas de aritmetica con generacion greedy.
- Generacion de codigo y soporte de tool calling / function calling, con mejora medida en Tool-Eval-Bench (91,7 % en v1.4 sobre BF16 de referencia).
- Capacidades multimodales image-text-to-text (pipeline declarado), aunque el autor no midio calidad de imagen en esta build.
- Soporte multilingue (tags multilingual; pruebas documentadas en aleman y ruso).
- Escritura creativa y roleplay sin restricciones de contenido (variante uncensored/abliterated).
- Decodificacion especulativa mediante head MTP (aceleracion no medida en esta build).
- Compatible con mlx-vlm sin codigo remoto personalizado; carga con `Qwen4Processor`.

## Casos de uso

- Roleplay y narrativa interactiva en local: la variante abliterated evita rechazos en escenarios de ficcion adulta o violenta, y el contexto conversacional permite mantener personajes coherentes en sesiones largas en un Mac con memoria unificada suficiente.
- Asistente de escritura creativa: generacion de escenas, dialogos y borradores con temperatura 0,7 y top-p 0,95, aprovechando el modo de razonamiento para estructurar tramas antes de redactar.
- Automatizacion de tool calling en flujos de agente: el modelo emite llamadas a funciones de forma estable (91,7 % en Tool-Eval-Bench), lo que permite integrarlo en pipelines que consulten APIs, bases de datos o sistemas de ficheros con aprobacion humana de efectos secundarios.
- Generacion de codigo en estacion de trabajo Apple Silicon: autocompletado, refactorizacion y explicacion de fragmentos en un entorno MLX local, sin enviar codigo a servicios externos.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas, aunque la calidad visual no esta medida en esta build.
- Prototipado de chatbots multilingues: util para validar conversaciones en aleman, ruso y otros idiomas antes de desplegar en produccion, con la advertencia de que las tasas de cambio de idioma del modelo stock se han reducido pero no eliminado.
- Investigacion sobre alineacion y seguridad: al ser un modelo sin censura, sirve como caso de estudio para evaluar comportamientos dañinos y diseñar capas de moderacion externas.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint BF16 de referencia de Unbound v1.4, no a esta cuantizacion MLX de 6 bits. El autor indica explicitamente que no midio velocidad en Metal, LM Studio ni oMLX, y que las pruebas se hicieron con el backend CPU de MLX en Linux.

| Benchmark | v1.3 (BF16) | v1.4 (BF16) | Notas |
|---|---|---|---|
| Tool-Eval-Bench | 87,0 % | 91,7 % | Media de tres ejecuciones emparejadas |
| MMLU (300 preguntas) | 233 aciertos | 244 aciertos | Sobre 300 preguntas |

No se han publicado resultados de benchmarks especificos para la build MLX-6bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el conjunto de pesos ocupa 46,72 GB; el sistema necesita ademas memoria para el SO, contexto y buffers de trabajo. En la practica, se recomienda un Mac con 64 GB de memoria unificada o mas.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Ultra, M3 Max/Ultra, M4 Max/Ultra) por su memoria unificada y ancho de banda. No aplica a GPU NVIDIA/AMD en esta build concreta.
- Cabe en consumer GPU: no en el sentido tradicional; esta pensado para Apple Silicon con memoria unificada amplia. En GPUs de consumo con 24 GB no cabe sin cuantizaciones menores (4 bits: 32,65 GB, tampoco suficiente en 24 GB).
- Despliegue: mlx-vlm (probado con version 0.8.4) sobre MLX 0.32.5 y Transformers 5.27.0. Para otras plataformas existen builds GGUF, FP8, NVFP4 y BF16 del mismo modelo base.
- Latencia y throughput: no disponibles. El autor no aporto mediciones en Metal ni en otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-6bit | 35B totales / 3B activos | no disponible | 6 bits MLX | Apache 2.0 | Hugging Face (esta ficha) |
| Qwen4-35B-A3B-Unbound-MLX-4bit | 35B totales / 3B activos | no disponible | 4 bits MLX (32,65 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-MLX-8bit | 35B totales / 3B activos | no disponible | 8 bits MLX (60,80 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparacion con modelos de otros fabricantes (por ejemplo, otros MoE de ~30-40B con ~3B activos) no esta disponible en la informacion proporcionada. Las tres cuantizaciones MLX comparten arquitectura y difieren en tamaño y fidelidad; la de 6 bits es el punto medio.

## Limitaciones y advertencias

- Modelo "abliterated"/uncensored: puede responder a solicitudes dañinas. El propio autor recomienda moderacion independiente y aprobacion humana para efectos secundarios fuera del modelo.
- Riesgo de alucinacion inherente a los LLM; no se han publicado tasas de factualidad especificas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los idiomas soportados no estan listados formalmente; aunque hay tags multilingues y pruebas en aleman y ruso, no se garantiza cobertura amplia.
- Las mediciones de rendimiento corresponden al checkpoint BF16, no a esta build de 6 bits; no hay datos de velocidad ni de calidad de imagen para esta cuantizacion.
- La licencia Apache 2.0 cubre el modelo, pero la model card menciona un termino de atribucion para uso alojado ("hosted-use attribution term") en el archivo NOTICE; conviene revisarlo antes de desplegar como servicio.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de el; el dato fiable es el tamaño del conjunto de pesos (46,72 GB).
- Si un shard falla al cargar, el autor advierte de errores de "invalid data offsets" y ofrece un procedimiento de verificacion SHA256; es necesario mantener juntos los 9 shards, el head MTP, el tokenizer y la configuracion de la misma revision (v1.4).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Modelo base (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Version 4 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Version 8 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Version GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Version FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Version NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Version Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Version Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Version LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Guia de actualizacion: docs/UPGRADE.md (dentro del repo)
- Lista SHA-256: SHA256SUMS.txt (dentro del repo)
- Ajustes de chat para SillyTavern: sillytavern_qwen4_unbound_v1_4.json (dentro del repo)
- Pagina del proyecto: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
