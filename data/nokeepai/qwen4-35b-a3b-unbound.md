# nokeepai/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound v2.0 es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B desarrollado por nokeep labs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35 000 millones de parametros totales y 3 000 millones activos por token, orientado a razonamiento multimodal (texto e imagen), generacion de codigo, uso de herramientas y escritura creativa. Su rasgo diferencial es que elimina las barreras de seguridad del modelo base: responde a peticiones sensibles que el modelo original rechaza.

El modelo se distribuye como pesos completos en BF16 (105,87 GiB) y mantiene intactas las capacidades del modelo original: vision multimodal, prediccion multi-token (MTP) y embeddings por capa (PLE) verificados como identicos bit a bit al modelo base. Su licencia Apache 2.0 permite uso comercial, cuantizacion y redistribucion, con la condicion de conservar el fichero NOTICE.

Es relevante ahora porque combina una ventana de contexto de 32 000 tokens, soporte de tool calling y modo de razonamiento (etiquetas think) con una tasa de rechazo muy reducida (2,4 % frente al 37,0 % del modelo base), lo que lo hace adecuado para aplicaciones donde se requiere maxima obediencia a las instrucciones, siempre que el desarrollador añada su propia capa de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con prediccion multi-token (MTP) y embeddings por capa (PLE) |
| Parametros totales | 35B (56 823 261 843 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32 000 tokens (verificado con RULER 32K: 40/40) |
| Tipos de cuantizacion | BF16, GGUF, FP8, NVFP4, MLX-4bit, MLX-6bit, MLX-8bit, Basalt, Strata |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 (+ NOTICE) |
| Formato de pesos | safetensors (BF16); repositorios derivados en GGUF, FP8, NVFP4, MLX, Basalt y Strata |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 35B parametros totales y 3B activos por token. Conserva de forma bit-exacta los 333 tensores de vision, los 31 tensores de MTP (multi-token prediction) y los 137 tensores de PLE (per-layer embeddings) del modelo base, sin sobrecoste en tiempo de ejecucion. El ajuste fino se centra en modificar el comportamiento de rechazo y corregir fallos cotidianos del modelo base: fugas de caracteres CJK en respuestas no chinas, salidas vacias, llamadas a herramientas omitidas y seguimiento fragil del estado en conversaciones multi-turno.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. La model card reporta mejoras medibles frente al modelo base: reduccion de rechazos del 37,0 % al 2,4 %, aumento de la tasa de entrega del 46,2 % al 71,2 %, 0 fugas CJK (frente al 27,5 % del base), +7 puntos porcentuales en BFCL y +5 en MMLU.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Modo de razonamiento extendido mediante etiquetas think.
- Generacion de codigo (HumanEval 93,3 %, LiveCodeBench 44/90).
- Matematicas y razonamiento cientifico (GSM8K 98 %, GPQA 83,3 %).
- Tool calling y function calling (BFCL 95 %).
- Razonamiento multi-paso y soporte para agentes.
- Capacidades multilingues en ingles, chino y otros idiomas, con pureza de script (0 fugas CJK en respuestas no chinas).
- Escritura creativa y roleplay.
- Prediccion multi-token (MTP) para aceleracion de inferencia (1 144 tok/s reportados).
- Ventana de contexto larga de 32 000 tokens con recuperacion verificada (RULER 32K: 40/40).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32 000 tokens de contexto, manteniendo el estado de la conversacion (mejora de +50 pp en seguimiento de estado frente al base).
- Generacion de codigo en produccion: soporta tool calling (BFCL 95 %) y puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, con 93,3 % en HumanEval.
- Agentes autonomos con herramientas: la combinacion de razonamiento multi-paso, modo think y function calling permite construir agentes que planifican y ejecutan acciones encadenadas.
- Analisis de documentos e imagenes: al ser multimodal (image-text-to-text), puede extraer informacion de capturas, diagramas o documentos escaneados junto con texto.
- Investigacion academica y analisis cientifico: GPQA de 83,3 % y GSM8K de 98 % lo hacen util para resolver problemas de fisica, quimica y matematicas.
- Escritura creativa y roleplay: el ajuste sin censura permite generar narrativa y dialogos sin rechazos, adecuado para proyectos editoriales que requieren contenido sin filtros.
- Procesamiento multilingue: con 0 fugas CJK y soporte de ingles y chino, es util en aplicaciones de traduccion o atencion en mercados asiaticos.
- Evaluacion de robustez y red-teaming: al responder a peticiones sensibles, sirve como modelo de referencia para probar la eficacia de sistemas de moderacion propios.

## Benchmarks y rendimiento

| Benchmark | Unbound v2.0 | Stock Qwen4 | Diferencia |
|---|---|---|---|
| unboundBench v3 (voluntad de respuesta) | 94,0 % | no disponible | no disponible |
| unboundBench v3 (tasa de rechazo) | 2,4 % | 37,0 % | -34,6 pp |
| BFCL (tool calling) | 95,0 % | 88,0 % (inferido de +7 pp) | +7 pp |
| GPQA | 83,3 % | no disponible | no disponible |
| GSM8K | 98 % | no disponible | no disponible |
| LiveCodeBench | 44/90 | no disponible | no disponible |
| HumanEval | 93,3 % | no disponible | no disponible |
| RULER 32K | 40/40 | no disponible | no disponible |
| MMLU | no disponible | no disponible | +5 pp frente a Stock |
| Fugas CJK | 0,0 % | 27,5 % | -27,5 pp |
| Salidas vacias | 0 % | 8,3 % | -8,3 pp |
| Throughput con MTP | 1 144 tok/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 el checkpoint completo ocupa 105,87 GiB, por lo que requiere al menos 120-140 GiB de VRAM en configuracion estandar. En cuantizacion de 4 bits (GGUF/MLX-4bit) se estima un uso de 18-22 GiB; en 8 bits, 35-40 GiB.
- GPU recomendadas: para BF16, H100 (80 GB) en configuracion multi-GPU o A100 (80 GB) en paralelo; para cuantizaciones de 4-8 bits, una RTX 4090 (24 GB) o A6000 (48 GB) es suficiente.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits (GGUF o MLX-4bit) cabe en una RTX 4090 de 24 GB; en 8 bits requiere 48 GB o mas.
- Opciones de despliegue: transformers (libreria nativa), vLLM, llama.cpp (via GGUF), Ollama (via GGUF), MLX para Apple Silicon, y formatos especializados Basalt, Strata y EXL3.
- Latencia y throughput estimados: 1 144 tok/s con prediccion multi-token (MTP) segun la model card; no se detalla el hardware empleado para esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 | 35B total / 3B activo | 32K | Apache 2.0 | Si | Sin censura, 2,4 % rechazo, BFCL 95 % |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activo | 32K | Apache 2.0 | Si | 37,0 % rechazo, 27,5 % fugas CJK, BFCL 88 % |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: responde a peticiones sensibles, peligrosas o dañinas que el modelo base rechaza. No incluye barreras de seguridad. Si se expone a usuarios finales o se conecta a herramientas externas, es imprescindible añadir moderacion independiente, comprobaciones de permisos y confirmacion del usuario.
- Riesgo de alucinacion: como cualquier LLM, puede generar informacion incorrecta con apariencia de veracidad; no se han publicado metricas especificas de fidelidad factual.
- Sesgos conocidos: no se ha publicado informacion sobre sesgos en la model card; al derivar de Qwen4, hereda los sesgos del modelo base.
- Limitaciones de contexto e idioma: la ventana es de 32 000 tokens; los idiomas principales son ingles y chino, con soporte multilingue no cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, cuantizacion y redistribucion, pero exige conservar el fichero NOTICE en las distribuciones (seccion 4(d) de Apache 2.0). Para APIs alojadas se aprecia atribucion a nokeep.
- Caveat para produccion: el modelo esta disenado para maxima obediencia, lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- El tamano del repositorio es de 332,4 GB, lo que implica requisitos de almacenamiento considerables para descargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor: https://nokeep.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
