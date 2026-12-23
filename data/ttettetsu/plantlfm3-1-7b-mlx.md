# ttettetsu/PlantLFM3-1.7B-MLX

## Resumen

PlantLFM3-1.7B-MLX es la conversion a formato MLX de PlantLFM3-1.7B, un ajuste fino especializado en cultivo de plantas, horticultura, botanica y agricultura desarrollado por el usuario ttettetsu a partir del modelo base LiquidAI/LFM3-1.7B. El proyecto es experimental e independiente: no cuenta con afiliacion ni respaldo de Liquid AI ni del Ministerio de Agricultura, Silvicultura y Pesca de Japon (MAFF).

El modelo conserva la arquitectura LFM3 de 1.700 millones de parametros y una ventana de contexto nominal de 256.000 tokens, pero el ajuste se ha orientado a respuestas tecnicas sobre fitotecnia y jardineria en ingles y japones. La relevancia practica de esta publicacion radica en que ofrece tres variantes cuantizadas (BF16, 8 bits y 4 bits) listas para ejecutarse en Apple Silicon mediante MLX, con mediciones publicadas de rendimiento en un chip Apple M6.

Es importante senalar que el autor advierte explicitamente de que la validacion a longitud completa de 256.000 tokens no se ha realizado, y que el corpus de entrenamiento era casi exclusivamente en ingles (99,94 % EN frente a 0,04 % JA), lo que limita el alcance real del soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (modelo base LiquidAI/LFM3-1.7B; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256.000 tokens (especificacion del modelo base; validacion completa no realizada) |
| Tipos de cuantizacion | BF16 (16,00 BPW), 8 bits (8,502 BPW, group_size=64), 4 bits (4,503 BPW, group_size=64) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | LFM Open License v1.0 (lfm1.0), licencia de obra derivada de LiquidAI/LFM3-1.7B |
| Formato de pesos | safetensors (variantes MLX); tambien existen repositorios GGUF y BF16 Safetensors del mismo autor |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, revision `1da06bec6a819da10b54c67e5c90972b46d81871`, y se ha adaptado mediante un ajuste fino en dos etapas con LoRA. La etapa 1 (entrenamiento continuado, CPT) consto de 160 pasos y duro 1 hora, 39 minutos y 12 segundos; la etapa 2 (SFT) consto de 180 pasos y duro 8 minutos y 27 segundos. Los adaptadores resultantes se fusionaron en pesos BF16 sobre un Apple M6. Los adaptadores y los datos de entrenamiento en bruto no se han publicado; solo se ofrece un archivo `DATA_ATTRIBUTIONS.md` con metadatos de las fuentes.

La conversion a MLX se realizo con `mlx 0.33.0` y `mlx-vlm 0.8.6` usando `group_size=64`. Un detalle tecnico relevante es que `mlx-lm` hasta la version 0.32.2 no soporta el formato `lfm3`, por lo que es obligatorio emplear `mlx-vlm >= 0.7.11` para la inferencia. No se documenta en la informacion disponible si el modelo base emplea atencion lineal, mezcla de expertos u otra innovacion concreta de la familia LFM3.

## Capacidades

- Generacion de texto en ingles y japones, con especializacion en horticultura, botanica, agricultura y cultivo de plantas.
- Respuestas tecnicas sobre riego, sustratos, plagas, taxonomia vegetal y practicas de jardineria.
- Modo de razonamiento desactivable mediante el flag `--no-enable-thinking` en `mlx_vlm.generate` (etiquetas think del modelo base).
- Inferencia local en Apple Silicon mediante MLX, con tres niveles de cuantizacion para ajustar memoria y velocidad.
- No es multimodal: el modelo es exclusivamente de texto (text-only), pese a que la libreria de ejecucion sea `mlx-vlm`.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Asistente de jardineria domestica: un chatbot local que responde en japones o ingles sobre riego, luz, abonos y trasplantes de plantas de interior, ejecutandose en un Mac con 4 bits (945 MiB de pesos) sin conexion a internet.
- Soporte tecnico en viveros y centros de jardineria: consultas de clientes sobre especies, epocas de siembra y cuidados, con respuestas concisas gracias al ajuste SFT.
- Herramienta de consulta agronomica en campo: tecnicos agricolas que necesitan recordatorios rapidos sobre tecnicas de cultivo en un portatil Apple, aprovechando la cuantizacion 8 bits (1,70 GiB) para liberar memoria.
- Generacion de fichas de plantas: produccion automatizada de descripciones breves de especies a partir de datos estructurados, integrable en pipelines de contenido editorial.
- Base para sistemas RAG horticulas: el propio autor recomienda emparejar el modelo con recuperacion aumentada, dado que la precision en taxonomia no vista (`wikidata_*`) fue solo del 1,8 %.
- Prototipado de asistentes bilingues EN/JA en entornos de investigacion: util para evaluar el comportamiento de LFM3 cuantizado en MLX antes de escalar a modelos mayores.
- Educacion y divulgacion botanica: generacion de explicaciones introductorias sobre cultivo para materiales didacticos, con la cautela de revisar las salidas por riesgo de alucinacion taxonomica.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M6 (PP512 / TG128, 1 warmup + 3 ejecuciones cronometradas, `mx.get_peak_memory()`):

| Modelo / Variante | Tamano | PP512 (tok/s) | TG128 (tok/s) | PPL EN | PPL JA | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Base LFM3-1.7B (bf16) | 3,30 GiB | 4786,02 ± 7,24 | 42,99 ± 0,03 | 16,8321 | 63,3842 | 3,62 GiB |
| PlantLFM3 bf16 | 3,30 GiB | 4779,65 ± 12,15 | 42,95 ± 0,04 | 13,0142 (-22,7 %) | 27,5575 (-56,5 %) | 3,62 GiB |
| PlantLFM3 8bit (g=64) | 1,70 GiB | 4884,66 ± 13,45 | 76,01 ± 0,00 | 13,0263 (+0,09 %) | 27,5753 (+0,06 %) | 2,17 GiB |
| PlantLFM3 4bit (g=64) | 945 MiB | 4994,50 ± 1,03 | 131,12 ± 0,01 | 13,9903 (+7,50 %) | 30,9131 (+12,18 %) | 1,39 GiB |

Comparacion con GGUF en el mismo Apple M6: MLX 4bit lidera el prefill (PP512 de 4994,50 frente a 3967,74 tok/s de `IQ4_XS`, un +25,9 %), mientras que en decodificacion GGUF `IQ4_XS` (131,62 ± 0,12 tok/s) y MLX 4bit (131,12 ± 0,01 tok/s) practicamente empatan. GGUF `IQ4_XS` muestra menor degradacion de perplejidad en 4 bits en japones (+4,34 % frente a +12,18 % en MLX 4bit).

Nota de reproducibilidad: los textos de evaluacion held-out son privados y no se redistribuyen; la PPL de MLX usa un evaluador separado de 512 tokens no solapado, por lo que solo debe compararse dentro del mismo motor.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 3,62 GiB en BF16, 2,17 GiB en 8 bits y 1,39 GiB en 4 bits (memoria pico medida en Apple M6).
- GPU recomendadas: Apple Silicon (M-series) con MLX; el autor publica datos especificos para Apple M6. No se aportan mediciones para NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada usando la variante 4 bits (945 MiB de pesos). No hay datos para GPUs de consumo NVIDIA con este formato MLX.
- Opciones de despliegue: `mlx-vlm >= 0.7.11` (obligatorio; `mlx-lm` hasta 0.32.2 no soporta `lfm3`). Para llama.cpp existe el repositorio hermano `ttettetsu/PlantLFM3-1.7B-GGUF`; para safetensors BF16, `ttettetsu/PlantLFM3-1.7B`.
- Latencia y throughput: en Apple M6, 4994,50 tok/s de prefill (PP512) y 131,12 tok/s de decodificacion (TG128) con la variante 4 bits; 4884,66 y 76,01 tok/s con 8 bits; 4779,65 y 42,95 tok/s con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantLFM3-1.7B-MLX | 1,7B | 256K (nominal, no validado) | PPL EN 13,01 / JA 27,56 (bf16) | lfm1.0 (uso comercial < 10 M USD de ingresos anuales) | Hugging Face, MLX |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 256K | PPL EN 16,83 / JA 63,38 (bf16) | lfm1.0 | Hugging Face |
| PlantLFM3-1.7B-GGUF | 1,7B | 256K | IQ4_XS: 3967,74 tok/s PP512, 131,62 tok/s TG128; PPL JA +4,34 % | lfm1.0 | Hugging Face, llama.cpp |
| PlantLFM3-1.7B (BF16 safetensors) | 1,7B | 256K | no disponible | lfm1.0 | Hugging Face |

La comparativa directa es con las otras distribuciones del mismo ajuste (GGUF y BF16 safetensors), ya que no se han publicado comparaciones con modelos de dominio horticula de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- El corpus de entrenamiento era 99,94 % ingles y solo 0,04 % japones, por lo que la calidad real en japones es inferior a lo que sugiere la etiqueta de idioma.
- Las plantillas SFT concisas comprimen el estilo libre del japones, lo que puede producir respuestas mas rigidas o truncadas en ese idioma.
- Precision del 1,8 % en el conjunto de prueba de taxonomia `wikidata_*` no vista: el modelo no es fiable para identificacion taxonomica sin apoyo de RAG.
- Riesgo de alucinacion en nombres cientificos, dosis de fertilizante y tratamientos fitosanitarios; requiere revision humana antes de uso en produccion.
- La ventana de 256.000 tokens es una especificacion del modelo base; no se ha validado a longitud completa en este ajuste.
- Modelo solo de texto: no procesa imagenes de plantas ni otros datos multimodales.
- Licencia LFM Open License v1.0: el uso comercial esta permitido solo por debajo de 10 millones de USD de ingresos anuales; por encima es necesario negociar con Liquid AI.
- Proyecto experimental e independiente, sin respaldo de Liquid AI ni del MAFF de Japon; los adaptadores y datos de entrenamiento no son publicos, lo que dificulta la auditoria del ajuste.
- El repositorio no registra descargas ni likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en comunidad.
- Es necesario usar `mlx-vlm >= 0.7.11`; versiones de `mlx-lm` hasta 0.32.2 fallan al cargar el modelo.

## Enlaces

- Repositorio MLX: https://huggingface.co/ttettetsu/PlantLFM3-1.7B-MLX
- Repositorio BF16 Safetensors: https://huggingface.co/ttettetsu/PlantLFM3-1.7B
- Repositorio GGUF (llama.cpp): https://huggingface.co/ttettetsu/PlantLFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/ttettetsu/PlantLFM3-1.7B-MLX/blob/main/LICENSE
