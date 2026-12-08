# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-3bpw

## Resumen

`gemma-4-26B-A4B-it-GLQ-3bpw` es una cuantización de 3,0 bits por peso del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario xv0y5ncu. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de imagen-texto-a-texto, y esta versión aplica el método GLQ (codebook sobre retícula E8, transformada de Hadamard aleatorizada y LDLQ) para reducir el peso de los pesos del decodificador de texto manteniendo los torres de visión y audio en su formato nativo.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (retícula E8 en lugar de escalas lineales por grupo), y por otro, el propio autor marca esta build como superada por una variante posterior (`GLQ-trellis-3inst-3bpw`), lo que la convierte en referencia histórica más que en opción recomendada para producción. El repositorio ocupa 15,0 GB y declara 7.485.075.406 parámetros en safetensors, un dato que no cuadra con el nombre "26B-A4B" del modelo base y que conviene tratar con cautela.

La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que introduce ambigüedad sobre las restricciones reales de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos en el modelo base |
| Parametros totales | 7.485.075.406 (según safetensors del repo); el modelo base se denomina 26B-A4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=4096`) |
| Tipos de cuantizacion | GLQ a 3,0 bits/peso uniforme; codebook E8 de 65.536 puntos; segunda codebook residual a 3-4 bpw; KV cache E8 opcional (`e8_relaxed:1/2/3` ≈ 2/4/6 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `license_link` a los términos de Gemma 4 de Google) |
| Formato de pesos | safetensors (repo de 15,0 GB); requiere `glq` y `transformers>=5.13.1,<5.15` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer multimodal de la familia Gemma 4, con pipeline `image-text-to-text` y, según la nomenclatura "26B-A4B", un diseño de mezcla de expertos con aproximadamente 4 mil millones de parámetros activos sobre un total nominal de 26 mil millones. Esta build cuantizada conserva las torres de visión y audio en formato nativo y solo comprime el decodificador de texto mediante GLQ.

El método GLQ agrupa los pesos de ocho en ocho, aplica una transformada de Hadamard aleatorizada (sign-flip fijo más rotación de Hadamard) para hacer incoherentes pesos y Hessiano de calibración, y luego redondea cada grupo al punto más cercano de un codebook de 65.536 entradas de la retícula E8. El error de redondeo se propaga hacia delante mediante la factorización LDL del Hessiano (LDLQ). La calibración usó 128 muestras de 2.048 tokens de WikiText-2, y el SQNR medio de pesos reportado es de 14,16 dB sobre 7.885 capas cuantizadas. A 3-4 bpw se añade un segundo codebook residual. La decuantización se realiza en el vuelo con kernels CUDA fusionados.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base ajustado (`-it`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque el ejemplo de servicio de vLLM desactiva las entradas multimodales (`limit_mm_per_prompt` a cero) para servir solo texto.
- Soporte de tool calling y function calling a través de un endpoint compatible con OpenAI (`vllm serve ... --port 8000`).
- Integración con agentes de código: la model card documenta configuración para pi-code y opencode apuntando a la API local de vLLM.
- Capacidades multilingües: no disponible (los idiomas no se declaran en el repo).
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- KV cache comprimido en E8 para contexto largo en la misma VRAM.
- Audio: la model card menciona torres de audio nativas, pero no detalla su uso.

## Casos de uso

- Servicio local de chat de texto: desplegar con `vllm serve` y consumir la API compatible con OpenAI para un asistente conversacional con contexto de 4.096 tokens, aprovechando que los pesos comprimidos caben en menos VRAM que el modelo en bf16.
- Agente de codificación en el puesto de trabajo: configurar pi-code u opencode contra el endpoint local para autocompletado y edición de código sin enviar datos a la nube, gracias al soporte de tool calling y a la API compatible.
- Prototipado de aplicaciones multimodales: usar la integración con Transformers (`AutoModelForImageTextToText`) para experimentar con entrada de imagen y texto, teniendo en cuenta que las torres de visión no están cuantizadas y consumen VRAM adicional.
- Evaluación de técnicas de cuantización: servir como caso de estudio reproducible de GLQ frente a GPTQ/AWQ, con métricas declaradas de SQNR y comparación directa con la build trellis del mismo autor.
- Contexto largo con VRAM limitada: activar el KV cache E8 (`GLQ_KV_QUANT=e8_relaxed:2`) para reducir aproximadamente 4 veces el espacio del caché y sostener conversaciones o documentos más largos en la misma GPU.
- Investigación sobre retículas E8: reutilizar el codebook y los kernels fusionados como base para experimentos de cuantización sub-4 bits en otros modelos.
- Despliegue en entornos con restricciones de memoria: al ocupar 15,0 GB el repo, encaja en GPUs de 24 GB con margen para el KV cache, algo inviable con el modelo base en bf16.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks para esta build concreta. Sí menciona, a modo de comparación, que la build posterior `GLQ-trellis-3inst-3bpw` obtuvo un 82,1 % de media@8 en AIME-2026 (86,25 % a 4 bpw, dentro de la banda de ruido con n=30). No se dispone de cifras de MMLU, HumanEval, GSM8K ni de la propia build de 3 bpw.

| Benchmark | Esta build (3 bpw E8) | Trellis 3 bpw | Trellis 4 bpw |
|---|---|---|---|
| AIME-2026 avg@8 | no disponible | 82,1 % | 86,25 % |
| MMLU | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible |
| GSM8K | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo pesa 15,0 GB, por lo que la inferencia requiere al menos 16 GB de VRAM para los pesos, más el KV cache y las torres multimodales si se activan.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para servicio de texto; en GPUs de 16 GB el margen es muy ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) solo para texto y con contexto reducido.
- Despliegue: vLLM 0.27.1 con `quantization="glq"` (recomendado) o Transformers con `glq.hf_integration`; requiere `transformers>=5.13.1,<5.15` porque la 5.15.0 rompe `config.head_dim` y vLLM falla al cargar.
- Advertencia de ejecución: al lanzar vLLM como script es obligatorio el guard `if __name__ == "__main__"`, ya que el método de arranque `spawn` reimporta el fichero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (GLQ 3bpw E8) | 7,49 B en safetensors (base 26B-A4B) | no disponible | GLQ 3,0 bpw | apache-2.0 | Hugging Face, 48 descargas |
| `xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw` | mismo base | no disponible | GLQ trellis 3 bpw (11,9 GB) | apache-2.0 | Hugging Face, recomendada por el autor |
| `google/gemma-4-26B-A4B-it` (bf16) | 26B nominales, ~4B activos | no disponible | bf16 | términos Gemma 4 | Hugging Face, oficial |

La build trellis domina a esta en tamaño (11,9 GB frente a 15,0 GB) y calidad declarada, por lo que la comparativa interna del propio autor desaconseja la E8 para nuevos despliegues. Frente al modelo base en bf16, esta build reduce el peso a menos de la mitad a costa de una pérdida de precisión no cuantificada en benchmarks públicos.

## Limitaciones y advertencias

- Build superada: el autor indica explícitamente que la variante trellis la domina en tamaño y calidad; los índices de etapa 2 de la E8 caen en int16, lo que explica los 15,0 GB.
- Discrepancia de parámetros: safetensors declara 7,49 B frente al nombre "26B-A4B" del modelo base; conviene verificar la configuración antes de dimensionar el hardware.
- Licencia ambigua: se declara apache-2.0 pero se enlazan los términos de Gemma 4 de Google, que pueden imponer restricciones adicionales al uso comercial.
- Dependencia de versión frágil: `transformers` 5.15.0 rompe la carga tanto en esta build como en el modelo base en bf16.
- Idiomas no declarados: no hay información sobre cobertura multilingüe ni sobre calidad fuera del inglés.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de fidelidad para esta cuantización.
- Multimodalidad parcial: visión y audio no están cuantizados, por lo que el ahorro de VRAM se limita al decodificador de texto.
- Sin benchmarks propios: no hay datos de MMLU, HumanEval o GSM8K para esta build, lo que dificulta evaluar la degradación real frente a bf16.
- Adopción muy baja (48 descargas, 0 likes): sin validación comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-3bpw
- Build recomendada por el autor: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
