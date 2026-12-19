# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context

## Resumen

Selenite-Qwen3.8-27B-Clear (anteriormente Qwen3.8-27B-GeoRefine-Context) es un checkpoint multimodal de 27.781 millones de parámetros derivado de Qwen/Qwen3.8-27B y publicado por Tsotchke-Corporation. Su particularidad no es el modelo en sí, sino el formato de almacenamiento: los pesos se guardan en el códec reversible bitexact-predictive-context-package-v1, que combina tramas BCTX de pesos con tramas predictivas PPCX condicionadas por referencia, logrando una compresión sin pérdida de 1,530696x (de 55,586 GB a 36,314 GB) sin cuantización, poda ni ablación.

Todos los componentes del checkpoint original se conservan literalmente y se restauran bit a bit: los 18 shards de safetensors y 13 assets, incluyendo pesos del modelo de lenguaje, torre de visión, pesos de predicción multi-token (MTP), configuración y tokenizador. El objetivo declarado es demostrar que es viable servir un modelo de 27B en formato comprimido con aceleración real frente a BF16, manteniendo exactitud bit a bit.

La relevancia actual radica en que el modelo base Qwen3.8-27B es un VLM de última generación con capacidades de razonamiento, código y agentes, y este paquete demuestra una vía de despliegue que reduce el almacenamiento y mejora el throughput en un 34% en el runtime medido, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de visión + MTP), base Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (bfloat16); almacenamiento en tramas BCTX/PPCX sin cuantizacion |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | bitexact-predictive-context-package-v1 (BCTX + PPCX); restaurable a safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es una derivación del checkpoint Qwen/Qwen3.8-27B (revisión 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0), un transformer multimodal con torre de visión y cabezas de predicción multi-token. No se realizó entrenamiento adicional: el paquete es una recompresión sin pérdida del checkpoint original mediante el códec GeoRefine Context v2 de Tsotchke Corporation.

El códec combina tramas BCTX (pesos) con tramas PPCX predictivas condicionadas por referencia. La restauración es bit a bit: los 18 shards y 13 assets originales se recuperan de forma idéntica. La decodificación se acelera con kernels CUDA TBE21-v2 en el runtime georefine-context-fast-runtime 0.1.1+cu129, con un punto de entrada medido: glc_serve.context_batch_server.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y conocimiento general (ARC-Challenge, MMLU).
- Razonamiento matemático (GSM8K).
- Generación de código (HumanEval).
- Capacidades multimodales de visión (pipeline image-text-to-text, torre de visión).
- Soporte declarado para agentes y razonamiento multi-paso (etiquetas reasoning, agentic).
- Multilingüe (inglés, chino y otros).
- Compatibilidad de despliegue con vLLM, SGLang, MLX y llama.cpp según etiquetas del autor, aunque solo Linux x86-64/CUDA está cualificado.

## Casos de uso

- Despliegue de un VLM de 27B en infraestructura con almacenamiento limitado: el paquete reduce el checkpoint de 55,6 GB a 36,3 GB sin pérdida, lo que permite almacenar y distribuir el modelo en entornos con cuotas de disco ajustadas.
- Servicio de chat multimodal en producción: el pipeline image-text-to-text permite atender consultas sobre imágenes con contexto conversacional, y el runtime medido ofrece 855 tokens/s agregados a 128 usuarios en RTX PRO 6000 Blackwell 96GB.
- Análisis de documentos con imágenes: combinando la torre de visión con el razonamiento del modelo base se pueden procesar capturas, diagramas o páginas escaneadas.
- Asistente de código con soporte de imágenes: HumanEval pass@1 de 87,5 en el modelo base permite integrarlo en flujos de revisión de código donde además se aporten capturas de errores o diagramas.
- Razonamiento matemático en pipelines de evaluación: GSM8K de 96,88 en modo greedy con 1024 tokens sirve para tareas de cálculo verificable.
- Investigación en compresión sin pérdida de modelos: el paquete es un caso de estudio reproducible para evaluar códecs de checkpoint y su impacto en latencia y throughput.
- Sustitución de BF16 en servidores CUDA: el runtime reporta 1,4197x de velocidad por petición a 128 usuarios frente a BF16, útil para reducir coste de inferencia sin cambiar pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| AI2 ARC-Challenge (test, N=200) | Accuracy | 97,0 | Reasoning & Knowledge |
| MMLU (test, N=200 estratificado) | Accuracy | 82,5 | World Knowledge |
| GSM8K (test, N=64, greedy 1024 tok) | Exact Match | 96,88 | Mathematical Reasoning |
| HumanEval (test, N=40, ejecución real) | pass@1 | 87,5 | Code Generation |

Rendimiento medido en Linux CUDA (RTX PRO 6000 Blackwell 96GB, runtime 0.1.1+cu129):

| Medicion | Resultado | Ambito |
|---|---|---|
| Ratio referencia/paquete | 1.530696x (55.586 GB / 36.314 GB) | Inventarios completos con metadatos |
| Decodificacion batch vs BF16, 64 usuarios | 1.2106x (14,6145 vs 12,0724 tok/s) | Tasa media por peticion |
| Decodificacion batch vs BF16, 128 usuarios | 1.4197x (8,7160 vs 6,1393 tok/s) | Tasa media por peticion |
| Throughput agregado vs BF16, 64 usuarios | 1.2333x (787,17 vs 638,25 tok/s) | Ventana de cliente completa |
| Throughput agregado vs BF16, 128 usuarios | 1.3412x (855,49 vs 637,86 tok/s) | Ventana de cliente completa |
| Exactitud mismo runtime | 768 comparaciones identicas | Token/logit en frame Blackwell |
| TTFT p99 | 2,4738 s (64 usuarios); 5,7606 s (128 usuarios) | Frame Blackwell |
| Pico GPU del proceso | 93.306.486.784 bytes | Incluye el proceso de servicio |
| Pico RSS host | 67.127.918.592 bytes | Frame Blackwell |

## Requisitos de hardware

- VRAM estimada: el pico medido del proceso completo es de 93,3 GB en GPU, por lo que se requiere una GPU con al menos 96 GB para el runtime medido.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96GB (configuración medida); GPUs con memoria equivalente o superior.
- ¿Cabe en consumer GPU? No con el runtime medido; no hay datos publicados de despliegue en GPUs de consumo.
- Plataformas cualificadas: Linux x86-64 con CUDA. Windows y macOS Metal no están cualificados.
- Opciones de despliegue: runtime georefine-context-fast-runtime (glc_serve.context_batch_server) para el paquete comprimido; restauración previa a BF16 para usar transformers, vLLM, SGLang, MLX o llama.cpp.
- Latencia y throughput: TTFT p99 de 2,47 s a 64 usuarios y 5,76 s a 128 usuarios; 787,17 y 855,49 tokens/s agregados respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27,78B | no disponible | BCTX/PPCX (comprimido) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Otros derivados de Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el modelo base: misma arquitectura y pesos, pero el paquete Selenite ocupa 36,3 GB frente a 55,6 GB y ofrece mayor throughput en el runtime medido, a cambio de requerir un runtime específico y no poder cargarse directamente con transformers.from_pretrained.

## Limitaciones y advertencias

- Los pesos están en formato propietario BCTX/PPCX: transformers.from_pretrained no puede cargarlos directamente; es necesario restaurar el checkpoint o usar el runtime específico.
- Solo Linux x86-64/CUDA está cualificado; Windows y macOS Metal no lo están.
- Los benchmarks declarados no están verificados y usan muestras pequeñas (N=200, N=64, N=40), por lo que la incertidumbre estadística es alta.
- Las mediciones de rendimiento corresponden a una configuración concreta (RTX PRO 6000 Blackwell 96GB, 48 vCPU) y no garantizan los mismos resultados en otros entornos.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación multilingüe detallada.
- Licencia Apache-2.0: el uso comercial está permitido siempre que se conserven las licencias y avisos del modelo base.
- El modelo base Qwen3.8-27B puede generar contenido incorrecto; la compresión no altera los pesos, por lo que hereda todas sus limitaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine/tree/main/context-runtime
