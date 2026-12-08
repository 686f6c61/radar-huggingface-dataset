# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw es un checkpoint cuantizado del modelo SmolLM2-360M-Instruct de Hugging Face, publicado por el usuario xv0y5ncu mediante la herramienta GLQ. La cuantización emplea un codebook trellis de estilo QTIP (TCQ, trellis-coded quantization) con la variante 3INST sin tablas de búsqueda, a una tasa uniforme de 3 bits por peso en todas las capas. El resultado es un artefacto de 0,2 GB que reduce el peso del modelo base a unos 0,20 GiB cargados en memoria.

El modelo subyacente, SmolLM2-360M-Instruct, es un transformer decoder-only de 360 millones de parámetros entrenado sobre 4 billones de tokens (FineWeb-Edu, DCLM, The Stack y datasets filtrados propios), con SFT y DPO posteriores. La relevancia de esta ficha no está en el modelo base, ampliamente conocido, sino en el ejercicio de compresión extrema: cuantizar a 3 bpw un modelo ya minúsculo y medir el coste real en perplejidad y la ganancia en velocidad de decodificación.

El checkpoint está pensado para inferencia con vLLM y el plugin glq (>= 0.8.8); la ruta de transformers no ha sido validada por el autor. El interés práctico es acotado: sirve para estudiar el compromiso entre huella de memoria, throughput y calidad en el régimen de muy baja precisión, no como sustituto general del modelo en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-like), cuantizado con codebook trellis TCQ (GLQ, variante 3INST) |
| Parametros totales | 106.773.440 (según safetensors del checkpoint cuantizado); modelo base: 360M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base SmolLM2 soporta contexto largo, pero la cifra no se detalla aquí) |
| Tipos de cuantizacion | 3 bits por peso, tasa uniforme en todas las capas, codebook trellis (TCQ), variante 3INST lookup-free |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería trellis; requiere glq en vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia SmolLM2, con 360M de parámetros, preentrenado sobre 4 billones de tokens procedentes de FineWeb-Edu, DCLM, The Stack y datasets filtrados adicionales. El ajuste instruccional se realizó con SFT sobre smol-smoltalk y datasets de Argilla (Synth-APIGen-v0.1), seguido de DPO con UltraFeedback binarizado.

La innovación de este checkpoint es exclusivamente de compresión: GLQ sustituye la cuantización escalar por un codebook trellis de estilo QTIP (trellis-coded quantization), con la variante 3INST que evita tablas de búsqueda en tiempo de inferencia. La cuantización se generó con `GLQ_TRELLIS_VARIANT=3inst glq-quantize --codebook trellis --bpw 3 --nsamples 128 --seqlen 2048`, calibrando con 128 muestras de 2048 tokens. El autor reporta que las cuatro variantes (3, 4, 5 y 6 bpw) se cuantizaron, probaron y midieron en una sola sesión sobre una RTX PRO 6000 Blackwell con vLLM 0.27.1 y glq 0.8.8, con CUDA graphs completos y decodificación de 256 tokens.

## Capacidades

- Generación de texto conversacional con plantilla de chat: el autor confirma salida coherente en la prueba de humo con chat template en las cuatro variantes de bpw.
- Razonamiento básico, conocimiento general y seguimiento de instrucciones heredados del SFT/DPO del modelo base, con el deterioro propio de 3 bpw.
- Reescritura de texto y resumen, tareas para las que el modelo base fue ajustado explícitamente.
- Function calling: la model card original lo atribuye específicamente a la variante de 1.7B; para 360M no se garantiza.
- Capacidades multilingües: no documentadas en la información disponible.
- No soporta visión, audio ni modo de razonamiento extendido (etiquetas think): no se mencionan en la información.

## Casos de uso

- Estudio de compresión extrema: comparar la curva perplejidad/bpw de este checkpoint con las variantes de 4, 5 y 6 bpw del mismo autor para decidir el punto de operación en un despliegue real.
- Inferencia de altísimo throughput en lote: con 6.650 tok/s agregados a B=32 en una RTX PRO 6000 Blackwell, es adecuado para generar grandes volúmenes de texto sintético de baja exigencia (etiquetado aproximado, aumentación de datos).
- Prototipado rápido de pipelines conversacionales: 0,20 GiB de pesos y 16 ms de TTFT permiten iterar sobre plantillas de chat y lógica de aplicación sin coste de infraestructura apreciable.
- Clasificación y extracción de entidades simple: tareas de formato restringido donde el modelo base ya es suficiente y el 11% de degradación en perplejidad no afecta materialmente al resultado.
- Pruebas de integración de vLLM con cuantización GLQ: sirve como caso mínimo para validar el plugin glq, CUDA graphs y el flujo de servicio antes de pasar a modelos mayores.
- Evaluación de robustez de decodificación: útil para medir cómo se degrada la coherencia multi-turno a 3 bpw frente a bf16 en el mismo hardware y sesión.
- Despliegue en entornos con memoria muy restringida: el peso reducido encaja en dispositivos donde el checkpoint bf16 no cabría junto al resto del stack.

## Benchmarks y rendimiento

Datos medidos por el autor sobre RTX PRO 6000 Blackwell, vLLM 0.27.1, glq 0.8.8, CUDA graphs completos, decodificación de 256 tokens, perplejidad teacher-forced sobre wikitext-2 (seqlen 2048, 128 ventanas no solapadas, medida a través de vLLM):

| Variante | Pesos cargados | PPL wikitext-2 | Delta vs bf16 | SQNR medio | tok/s B=1 | tok/s agregado B=32 |
|---|---|---|---|---|---|---|
| bf16 (referencia) | — | 12,735 | — | — | — | — |
| 6 bpw | 0,31 GiB | 12,755 | +0,16% | 33,20 dB | 264 | 4.466 |
| 5 bpw | 0,27 GiB | 12,834 | +0,78% | 27,67 dB | 264 | 4.383 |
| 4 bpw | 0,24 GiB | 13,085 | +2,7% | 22,04 dB | 303 | 6.478 |
| 3 bpw (este) | 0,20 GiB | 14,173 | +11,3% | 16,19 dB | 294 | 6.650 |

TTFT de 16 ms a B=1 en todas las variantes. Las variantes bajas decodifican más rápido por menor tráfico de memoria; 5 y 6 bpw pagan además una segunda etapa RVQ apilada. El autor advierte que no se ejecutaron evaluaciones de tareas a este tamaño y que estos valores no deben mezclarse con series de PPL medidas con transformers.

## Requisitos de hardware

- VRAM: aproximadamente 0,20 GiB de pesos cargados; el consumo total depende del runtime y de la caché KV, pero el modelo cabe holgadamente en cualquier GPU con más de 1 GB libre.
- GPU validadas: RTX PRO 6000 Blackwell (entorno de medida del autor). No se documentan otras.
- GPU de consumo: por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU, aunque el soporte de glq fuera de vLLM no está validado.
- Despliegue: `vllm serve xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw --quantization glq` con `pip install glq vllm` y glq >= 0.8.8. La ruta de transformers está sin probar para este checkpoint.
- Latencia y throughput: TTFT de 16 ms a B=1; 294 tok/s a B=1 y 6.650 tok/s agregados a B=32 en la RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (3 bpw) | 360M (106,8M en safetensors) | no disponible | 14,173 | apache-2.0 | vLLM + glq |
| SmolLM2-360M-Instruct-GLQ 6 bpw | 360M | no disponible | 12,755 | apache-2.0 | vLLM + glq |
| SmolLM2-360M-Instruct (bf16) | 360M | no disponible | 12,735 | apache-2.0 | transformers, vLLM, TRL, Transformers.js |
| SmolLM2-135M-Instruct | 135M | no disponible | no disponible | apache-2.0 | transformers, Transformers.js |

## Limitaciones y advertencias

- Degradación medible de calidad: +11,3% de perplejidad frente a bf16 en wikitext-2. El autor la califica de coste real, no de ruido de medida.
- Sin evaluaciones de tareas: no hay MMLU, HumanEval, GSM8K ni ninguna métrica downstream para este checkpoint; solo perplejidad y velocidad.
- Soporte de runtime restringido: solo vLLM con glq >= 0.8.8 está validado. La ruta de transformers, llama.cpp, Ollama y TGI no está probada y probablemente no funcione sin soporte del codebook trellis.
- Riesgo de alucinación: inherente a un modelo de 360M, agravado por la cuantización agresiva; no apto para producción con requisitos de fidelidad factual.
- Sesgos: no documentados en la información disponible; hereda los del dataset de preentrenamiento y del DPO con UltraFeedback.
- Idiomas: no especificados; el modelo base está orientado principalmente al inglés.
- Function calling: la model card original lo atribuye a la variante de 1.7B, no a 360M.
- Licencia apache-2.0, sin restricciones conocidas para uso comercial, pero la responsabilidad del comportamiento del checkpoint cuantizado recae en quien lo despliega.
- Trazabilidad: 50 descargas y 0 likes; checkpoint de un solo autor sin revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Variante 6 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Variante 5 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 4 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset de function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de alineamiento: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
