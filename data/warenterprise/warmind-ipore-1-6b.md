# warenterprise/WARMIND-IPORE-1.6B

## Resumen

WARMIND IPORÉ 1.6B es un modelo de lenguaje autorregresivo de tipo decoder-only Transformer, orientado al portugués y desarrollado por WAR Enterprise (Brasil) bajo el paraguas de la familia WARMIND. Se trata de un modelo de 1.577 millones de parámetros únicos entrenado desde cero (sin inicialización de checkpoints de terceros) con un tokenizador SentencePiece propio de 65.536 entradas, y publicado como research preview en diciembre de 2026 con licencia Apache-2.0.

El modelo incorpora arquitectura Transformer estándar con 32 capas, ancho oculto de 2.048, 16 cabezas de atención agrupada con 4 KV, FFN SwiGLU de 5.632, RMSNorm, QK-normalization y RoPE con theta 500.000. El preentrenamiento procesó 29.710.264.064 tokens (no únicos) en 113.308 pasos sobre 4 × NVIDIA L4 (24 GB cada una) con BF16 y FSDP.

Su relevancia radica en ser un ejemplo reciente de entrenamiento completo desde cero en portugués con recursos modestos, documentado con métricas de validación internas (pérdida y perplejidad por dominio) y experimentos posteriores de SFT y destilación de secuencia. No está certificado para producción y su ventana operativa publicada es de solo 1.024 tokens, pese a que la longitud arquitectónica del modelo es de 4.096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal Transformer (atención GQA, RMSNorm, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 1.577 millones únicos (metadatos Hub: 1.711.417.344 incluyendo duplicados de embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens arquitectónicos; 1.024 tokens operativos en release actual |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugués (pt; variante de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso con 32 capas, ancho oculto 2.048 y ancho FFN de 5.632 con activación SwiGLU. La atención emplea 16 cabezas Q y 4 KV (GQA), con normalización QK, RMSNorm y RoPE con theta 500.000. El vocabulario es de 65.536 tokens SentencePiece. El tokenizador se construyó sobre 968.918 registros seleccionados: 500.000 de portugués general, 200.000 de administración pública y legislación, 200.000 de ciencia y medicina, 41.631 de matemáticas y 27.287 libros de dominio público (esta distribución corresponde al corpus del tokenizador, no a la mezcla completa de preentrenamiento).

El preentrenamiento partió de inicialización aleatoria, sin checkpoint base de terceros, procesando 29.710.264.064 tokens en 113.308 pasos con longitud de secuencia 4.096, microbatch 1 por GPU, acumulación de gradiente 16 y gradient checkpointing sobre 4 × NVIDIA L4 (24 GB), en BF16 y FSDP. Existe un checkpoint CPT posterior en el paso 120.294 cuya contabilidad acumulada no está reconciliada en la documentación. En post-entrenamiento se documentan dos pasos de SFT (pérdidas 2,6681 y 2,5457), con SFT V1 reteniendo el paso 600, y un experimento separado R4.1 con pérdida inicial en torno a 1,88 y checkpoints hasta el paso 6.250. También se mencionan experimentos de destilación de secuencia, sin datos comparativos publicados.

## Capacidades

- Generación de texto autorregresiva en portugués de Brasil.
- Modelado de lenguaje y continuación de texto en dominios cubiertos: general, legislación, ciencia, matemáticas, medicina y código.
- Razonamiento básico y resolución de problemas textuales limitada por la ventana operativa de 1.024 tokens.
- Tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: restringidas al portugués (único idioma declarado).
- Capacidades especiales (visión, audio, modo thinking): no disponible.
- Generación condicionada tras SFT y destilación de secuencia (resultados experimentales, sin evaluación estándar publicada).

## Casos de uso

- Fine-tuning específico en portugués de Brasil: la licencia Apache-2.0 y el tamaño de 1.6B permiten acometer ajustes sobre conjuntos propios en una sola GPU L4/A6000, partiendo de un modelo entrenado nativamente en portugués en lugar de adaptar uno inglés.
- Investigación académica sobre entrenamiento desde cero: reproduce íntegramente la pipeline (tokenizador SentencePiece, Transformer estándar, FSDP en 4 × L4), sirviendo como caso de estudio de dinámicas de pérdida y perplejidad por dominio durante el preentrenamiento.
- Experimental de modelos compactos para portugués jurídico o administrativo: el modelo muestra pérdidas bajas en el dominio de derecho en las métricas internas y puede servir como base para clasificación o resumen de documentos legales tras SFT.
- Exploración de destilación de secuencia: la model card documenta un experimento de destilación, por lo que resulta útil como base o alumno en experimentos de compresión en portugués.
- Prototipado de asistentes especializados de corto alcance: con una ventana operativa de 1.024 tokens encaja en tareas de respuesta a consultas cortas o genera-a-completa (por ejemplo, resumen de campos estructurados) más que en conversaciones largas.
- Benchmarking comparativo de modelos en portugués: sirve como referencia base de 1.6B específica de portugués frente a modelos generalistas del mismo tamaño, siempre que se evalúe con benchmarks externos ya que no hay cifras publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de validación interna del preentrenamiento (protocolo RPD2, contexto 512, dos registros por dominio):

| Dominio | Pérdida paso 5.000 | Pérdida paso 81.600 |
|---|---:|---:|
| Validación ponderada | 3,9219 | 2,1275 |
| Perplejidad (global) | 50,4963 | 8,3941 |
| Portugués general | 3,7419 | 2,1558 |
| Ciencia | 3,4453 | 2,1406 |
| Matemáticas | 4,7500 | 2,0781 |
| Código | 4,7031 | 2,8281 |
| Derecho | 6,0469 | 1,4023 |
| Medicina (muestra pequeña provisional) | 4,1563 | 1,3086 |

El diagnóstico separado RPD8 (ocho registros por dominio) obtuvo pérdida global 2,3536 en el paso 60.000 y 2,3356 en el 81.600. Los protocolos no son comparables entre sí y la pérdida no equivalen a precisión en tareas ni a competencia clínica o legal.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,2 GB solo de pesos para 1.577 millones de parámetros (2 bytes por parámetro), más caché KV y activaciones; con contexto operativo de 1.024 tokens las activaciones son muy reducidas y el modelo cabe holgadamente en GPU de 8-12 GB.
- VRAM en cuantización de 8 bits: ~1,6-2 GB de pesos; en 4 bits: ~0,8-1,2 GB. No se han publicado ficheros cuantizados específicos.
- GPU recomendadas: NVIDIA L4 (la propia configuración de entrenamiento), A10G, A100 o H100 para entrenamiento continuado. Para inferencia basta una GPU de gama media.
- Cabe en GPU de consumo: sí; tarjetas como RTX 3060 (12 GB), RTX 4070 y RTX 4090 pueden alojarlo sin problemas en BF16.
- Opciones de despliegue: la model card solo declara `pytorch` como librería; no se publican conversiones a GGUF, Ollama, vLLM ni TGI. Sería necesario convertir los safetensors a formatos estándar para usos en esos entornos.
- Latencia y throughput estimados: no disponible (no hay datos de medición publicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| WARMIND IPORÉ 1.6B | 1.577 M | 4.096 arq. / 1.024 op. | Portugués (BR) | Apache-2.0 | Hugging Face (research preview) |
| WARMIND-200M V2 | 203,3 M | no disponible | Portugués (BR) | Apache-2.0 (misma familia) | Hugging Face |
| Modelos equivalentes de 1B-2B en portugués | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras comparativas de rendimiento frente a alternativas de la misma categoría en la información proporcionada. El modelo de referencia de la propia familia (WARMIND-200M V2) es 7,76 veces menor y la model card aclara que el aumento de tamaño no implica mejora proporcional de calidad.

## Limitaciones y advertencias

- Es un research preview, explícitamente no certificado para producción ni como asistente general.
- Ventana operativa de solo 1.024 tokens pese a los 4.096 tokens arquitectónicos, lo que limita tareas de contexto largo.
- Entrenamiento íntegramente en portugués de Brasil; no hay capacidades multilingües demostradas y el rendimiento en otros idiomas será pobre.
- Riesgo elevado de alucinación y de errores factuales, típico de un modelo de 1.6B entrenado con una pipeline experimental y sin benchmarks estándar.
- Las métricas publicadas son pérdida/perplejidad internas sobre muestras pequeñas (2 u 8 registros por dominio) y no son comparables ni equivalen a precisión en tareas.
- No se han publicado resultados de seguridad, filtrado de contenido ni de sesgos; el comportamiento en contexto sensible (médico, legal) no debe extrapolarse de las métricas de pérdida.
- La contabilidad de parámetros no está totalmente reconciliada entre los metadatos Hub (1.711.417.344) y los 1.577.199.616 declarados en la model card; tampoco la línea de checkpoints CPT/SFT está reconstruida en su totalidad.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un research preview esto no garantiza idoneidad técnica ni presencia de salvaguardas.
- No hay ficheros cuantizados, servidores de inferencia alternativos ni documentación de despliegue (GGUF, vLLM, Ollama) publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/warenterprise/WARMIND-IPORE-1.6B
- Familia WARMIND en Hugging Face: https://huggingface.co/warenterprise
- Modelo predecesor: https://huggingface.co/warenterprise/WARMIND-200M-V2
- Nota de lanzamiento oficial (PT-BR): https://warenterprise.com/noticias/warmind-ipore-1-6b
- Sitio de WAR Enterprise: https://warenterprise.com/
- Informe técnico (PT-BR): ipore-research/TECHNICAL-REPORT-PT-BR.md (inside the repository)
- Informe técnico (EN): ipore-research/TECHNICAL-REPORT-EN.md (inside the repository)
