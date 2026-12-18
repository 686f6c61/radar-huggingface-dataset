# nokeepai/Qwen4-35B-A3B-Unbound-LoRA

## Resumen

Qwen4-35B-A3B-Unbound-LoRA es un adaptador LoRA publicado por nokeep labs (usuario `nokeepai` en Hugging Face) que permite reconstruir la version 1.4 del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" y sin censura del modelo base Qwen4-35B-A3B. El adaptador no es un modelo autonomo: es un delta de pesos que se aplica sobre los pesos BF16 de la version 1.3 de Unbound para obtener la 1.4, que segun la model card corrige problemas del modelo original como respuestas en idioma incorrecto, llamadas a herramientas inestables y falta de espacio para responder tras el modo de razonamiento.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. La actualizacion 1.4 se centra en mejorar el tool calling (Tool-Eval-Bench pasa del 87,0 % al 91,7 %) y el conocimiento general (MMLU sube de 233 a 244 aciertos sobre 300). Es relevante porque demuestra un flujo de actualizacion reproducible mediante deltas de pesos verificables por hash, con solo 110,17 MB de descarga para quien ya dispone de la version 1.3.

La licencia declarada es Apache 2.0, aunque la model card remite a un archivo NOTICE con un termino de atribucion para uso alojado. El adaptador se publica en formato safetensors con el formato propietario `q4lora` y requiere un script de reconstruccion especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun los tags `qwen4_moe` |
| Parametros totales | 35B (aproximadamente 35.000 millones, segun el identificador) |
| Parametros activos | 3B (aproximadamente 3.000 millones, segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (modelo reconstruido); FP8, NVFP4, GGUF, MLX 4/6/8-bit y formatos Basalt y Strata disponibles en repositorios derivados |
| Idiomas soportados | no disponible (el tag `multilingual` sugiere soporte multilingue, sin lista concreta) |
| Licencia | Apache 2.0, con termino de atribucion para uso alojado en NOTICE |
| Formato de pesos | safetensors; adaptador en formato `q4lora` (110,17 MB) |

## Arquitectura y entrenamiento

El adaptador pertenece a la familia Qwen4-35B-A3B, un modelo MoE con 35B de parametros totales y 3B activos por token. La model card no detalla la arquitectura interna (numero de capas, dimension del modelo, numero de expertos, atencion) ni la composicion del dataset de preentrenamiento. El adaptador 14 (`14_v1_4_dpo.safetensors`) sugiere un ajuste mediante DPO (Direct Preference Optimization) sobre la version 1.3, aunque la model card no explicita el metodo ni los datos usados.

La innovacion tecnica destacable es el mecanismo de actualizacion reproducible: el script `reconstruct_v1_4.py` suma el delta en FP32 y redondea una sola vez a BF16, verificando el hash SHA-256 del adaptador, del indice de entrada y de los 33 shards. Se modifican 250 tensores repartidos en 7 shards nuevos (22,73 GB) y los 26 restantes se enlazan simbolicamente a la base. La reconstruccion se valido con PyTorch `2.14.0+cu132` y safetensors `0.8.0`.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento con espacio para responder tras el bloque de razonamiento.
- Generacion de codigo (tag `coding`).
- Tool calling y function calling, con mejoras especificas en la version 1.4 (Tool-Eval-Bench del 87,0 % al 91,7 %).
- Escritura creativa (tag `creative-writing`).
- Capacidades multilingues (tag `multilingual`), con correccion de respuestas en idioma incorrecto respecto a versiones anteriores.
- Comportamiento "uncensored" / "abliterated": el modelo puede responder a solicitudes que otros modelos rechazan.
- No se menciona soporte de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre desalineacion y seguridad: el modelo permite estudiar como se comporta un modelo abliterated frente a solicitudes sensibles, util para construir conjuntos de evaluacion de robustez y para comparar con el modelo stock.
- Pipelines de agentes con tool calling: la mejora en Tool-Eval-Bench (91,7 %) lo hace adecuado para orquestacion de herramientas en entornos controlados donde el rechazo excesivo del modelo stock es un problema.
- Generacion de codigo asistida: el tag `coding` y el soporte de function calling permiten integrarlo en asistentes de IDE o revision de codigo, siempre con moderacion externa.
- Escritura creativa sin filtros editoriales: util para ficcion, guiones o contenido donde los modelos alineados aplican rechazos no deseados, con revision humana obligatoria.
- Reproducibilidad de artefactos: el flujo de reconstruccion verificable por hash sirve como caso de estudio para publicar actualizaciones de modelos de forma auditable en entornos de investigacion.
- Evaluacion comparativa de versiones: al ser un delta sobre 1.3, permite medir el efecto aislado del ajuste DPO en benchmarks como MMLU y Tool-Eval-Bench sin cambiar el resto del stack.
- Despliegue en hardware limitado: las variantes GGUF, FP8, NVFP4 y MLX del modelo reconstruido permiten ejecutar el MoE en GPU de consumo o Apple Silicon, aunque el adaptador en si requiere el modelo base completo.

## Benchmarks y rendimiento

Datos publicados en la model card para la version 1.4 sobre el checkpoint BF16 de referencia:

| Benchmark | Version 1.3 | Version 1.4 | Notas |
|---|---|---|---|
| Tool-Eval-Bench | 87,0 % | 91,7 % | Media de tres ejecuciones emparejadas |
| MMLU | 233/300 | 244/300 | Aciertos sobre 300 preguntas |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB para los 35B de parametros, mas overhead de contexto y KV cache; no disponible el dato exacto.
- VRAM para cuantizaciones: las variantes GGUF, FP8, NVFP4 y MLX 4/6/8-bit reducen el requisito, pero no se publican cifras concretas en la informacion disponible.
- GPU recomendadas: no disponible; por tamano, el BF16 requiere GPU de clase A100 80 GB o H100, y las cuantizaciones podrian caber en GPU de consumo de 24 GB o en Apple Silicon con memoria unificada, sin confirmacion del autor.
- Reconstruccion del adaptador: requiere Python 3.11 o superior, PyTorch con CUDA y safetensors; el directorio de salida con `--copy` ocupa unos 114 GB y el modelo base 1.3 debe permanecer disponible si se usan enlaces simbolicos.
- Opciones de despliegue: no se especifican en la model card; existen repositorios GGUF (compatible con llama.cpp y Ollama), FP8, NVFP4 y MLX, lo que sugiere soporte en esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound 1.4 (este, via LoRA) | 35B totales / 3B activos | no disponible | Apache 2.0 con NOTICE | Hugging Face, BF16/GGUF/FP8/NVFP4/MLX |
| Qwen4-35B-A3B stock | 35B totales / 3B activos | no disponible | no disponible en la informacion | Modelo base del que deriva Unbound |
| Qwen4-35B-A3B-Unbound 1.3 | 35B totales / 3B activos | no disponible | Apache 2.0 | Revision `488cdfe` en Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: aplicar el delta directamente sobre Qwen4 stock produce un modelo distinto, y es obligatorio partir de la revision 1.3 BF16 exacta.
- El modelo es "uncensored" y "abliterated": puede responder a solicitudes daninas. La model card recomienda moderacion independiente y aprobacion para efectos secundarios fuera del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; los benchmarks disponibles (MMLU, Tool-Eval-Bench) no miden alucinacion.
- La licencia Apache 2.0 va acompanada de un termino de atribucion para uso alojado en NOTICE; es necesario revisarlo antes de un despliegue comercial como servicio.
- El proceso de reconstruccion depende de versiones concretas de PyTorch y safetensors para reproducir los hashes; diferencias de version pueden invalidar la verificacion.
- No se especifican idiomas soportados ni longitud de contexto; la correccion de "respuestas en idioma incorrecto" sugiere que el multilingue es un punto debil conocido en versiones previas.
- El repositorio tiene 0 descargas y 16 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Adaptador LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Modelo completo Unbound 1.4 (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revision 1.3 (base para la reconstruccion): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/488cdfe13bc814abd8f1594ec67c59c814f237d3
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variantes MLX: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variantes Basalt y Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Pagina del proyecto: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
