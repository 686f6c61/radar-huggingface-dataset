# teru00801/hawks-qwen3_5-35b-a3b-merged-1203

## Resumen

Hawks Qwen3.5-35B-A3B Merged 1203 es un checkpoint fusionado en formato Hugging Face publicado por el usuario teru00801, derivado del modelo base `unsloth/Qwen3.5-35B-A3B`. No se trata de un modelo entrenado desde cero, sino de una fusión (merged) pensada como fuente de precisión para conversiones posteriores a otros formatos de ejecución, como la cuantización MLX para Apple Silicon o futuros formatos de runtime. El autor lo distribuye junto a un paquete GGUF separado (`teru00801/hawks-qwen3_5-35b-a3b-gguf-1203`).

El modelo pertenece a la familia Qwen 3.5 y emplea una arquitectura de mezcla de expertos (MoE), como indica el sufijo A3B (aproximadamente 3 mil millones de parámetros activos) y la etiqueta `qwen3_5_moe`. Los pesos reales en safetensors suman 35.951.822.704 parámetros totales, y el repositorio ocupa 72 GB. La pipeline declarada es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada de imagen y texto, aunque la model card no aporta detalles adicionales sobre entrenamiento, datos o evaluación.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como punto de partida para generar cuantizaciones MLX o GGUF, pero no debe considerarse una fuente autoritativa sobre las capacidades del modelo base Qwen3.5-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen 3.5 (`qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Conversión MLX vía `mlx_lm.convert -q`; paquete GGUF disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen 3.5, con 35.951.822.704 parámetros totales y aproximadamente 3 mil millones activos por token, a juzgar por el sufijo A3B. La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas específicas más allá de la propia arquitectura MoE.

El checkpoint es una fusión en formato Hugging Face. Según la model card, su propósito es servir como fuente de precisión preservada para conversiones posteriores, incluyendo cuantización MLX y futuros formatos de runtime. El autor indica que la conversión MLX debe ejecutarse en Apple Silicon con el comando `mlx_lm.convert --model teru00801/hawks-qwen3_5-35b-a3b-merged-1203 -q --upload-repo <your-mlx-repo>`. No se especifica qué técnica de fusión se aplicó ni qué se fusionó exactamente.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational`.
- Procesamiento de entrada imagen-texto (`image-text-to-text`), lo que implica capacidades multimodales de entrada, aunque no se detalla su alcance.
- Razonamiento y generación de código: no confirmado en la información disponible; se infiere de la familia Qwen pero no está documentado en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Conversión a MLX para Apple Silicon: el caso de uso principal documentado. Se ejecuta `mlx_lm.convert` sobre este checkpoint para generar una versión cuantizada ejecutable en Macs con chip M-series, aprovechando que el repositorio se publica como fuente de precisión preservada.
- Generación de paquetes GGUF para llama.cpp: el autor mantiene un repositorio GGUF separado, de modo que este checkpoint sirve como origen para producir o verificar cuantizaciones GGUF destinadas a inferencia en CPU y GPU de consumo.
- Experimentación con MoE de ~35B en hardware limitado: al tener unos 3B parámetros activos, un despliegue MoE permite explorar el comportamiento de modelos grandes con un coste computacional por token mucho menor, útil en entornos de investigación con presupuesto de GPU restringido.
- Evaluación de pipelines multimodales imagen-texto: la pipeline declarada permite probar flujos que reciben imágenes y texto, por ejemplo para prototipos de descripción de imágenes o respuesta a preguntas visuales, siempre que se valide primero la calidad real del modelo base.
- Base para fine-tuning o destilación: al estar en safetensors y en formato transformers, puede cargarse con la librería `transformers` como punto de partida para ajuste fino supervisado o para destilar conocimiento hacia modelos más pequeños.
- Reproducibilidad de artefactos de conversión: investigadores que necesiten reconstruir exactamente las cuantizaciones publicadas por el autor pueden partir de este checkpoint y comparar los resultados con el paquete GGUF de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 72 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 80 GB o múltiples GPUs.
- Cuantización a 8 bits: en torno a 36 GB de pesos, viable en una A100 40 GB o H100 80 GB.
- Cuantización a 4 bits: en torno a 18-20 GB de pesos, viable en RTX 4090 (24 GB) con margen ajustado, y en A6000, L40S o H100.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB o L40S para 8 bits; RTX 4090 para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits; en GPUs de 16 GB probablemente no sin cuantizaciones más agresivas y offloading.
- Opciones de despliegue: `transformers` (formato nativo), llama.cpp u Ollama a través del paquete GGUF del autor, MLX en Apple Silicon tras conversión, y potencialmente vLLM o TGI si la arquitectura `qwen3_5_moe` está soportada por esas herramientas (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hawks Qwen3.5-35B-A3B Merged 1203 | 35,95B | ~3B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-35B-A3B (base, `unsloth`) | ~35B | ~3B | no disponible | no disponible | Hugging Face |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Qwen2.5-32B | 32,5B | denso | 128K | Apache 2.0 (mayoría de variantes) | Hugging Face |

La comparación con Mixtral 8x7B y Qwen2.5-32B es orientativa por tamaño y categoría MoE/denso; no se dispone de datos de rendimiento de este checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base `unsloth/Qwen3.5-35B-A3B`.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad ni de que el proceso de fusión haya preservado correctamente los pesos.
- Ausencia total de documentación sobre entrenamiento, datos, idiomas y evaluación: no es posible verificar capacidades ni calidad.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas, no se puede acotar su magnitud.
- Es un artefacto de conversión, no un modelo validado para producción: su uso previsto es servir de fuente para MLX/GGUF, no el despliegue directo.
- El soporte multimodal (`image-text-to-text`) no está documentado en detalle; podría requerir componentes adicionales (processor, vision tower) no descritos en la model card.
- La fecha de creación indicada (2026-12-03) es posterior a la fecha habitual de consulta; conviene verificar la integridad del repositorio antes de confiar en él.
- Tamaño del repositorio de 72 GB: requiere espacio en disco considerable y descarga lenta; verificar checksums si se usa como fuente de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teru00801/hawks-qwen3_5-35b-a3b-merged-1203
- Paquete GGUF del autor: https://huggingface.co/teru00801/hawks-qwen3_5-35b-a3b-gguf-1203
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-35B-A3B
- Documentación de MLX LM (conversión): https://github.com/ml-explore/mlx-lm
