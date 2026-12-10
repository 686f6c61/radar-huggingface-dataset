# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-5.64bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-5.64bpw es una cuantización de precisión mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario vcruz305. Emplea el método propietario SAGE sobre el formato EXL3 (REXL3) para comprimir los pesos a 5,64 bits por peso, reduciendo el modelo a un footprint residente en GPU de 25,66 GiB (27,55 GB) más una tabla n-gram hasheada sin cuantizar de 38,15 GiB (40,96 GB) que reside en host. El objetivo es hacer viable el despliegue del modelo base en GPUs de 32 GB (RTX 5090) y 48 GB (RTX 6000 Ada / L40S), así como en un único DGX Spark, manteniendo contextos de hasta 262K–1M tokens.

El modelo base es un transformer híbrido MoE de 40 capas que combina Gated DeltaNet (atención lineal) con atención dispersa QSA, 256 expertos enrutados con top-8 más un experto compartido, codificador de visión multimodal y cabeza especulativa MTP integrada. La cuantización conserva una fidelidad elevada respecto al checkpoint BF16 original: 94,95 % de acuerdo top-1 y divergencia KL media de 0,0256.

Es relevante ahora porque permite ejecutar un MoE multimodal de contexto muy largo en hardware de consumo o de gama profesional de una sola GPU, algo que el checkpoint BF16 original no permite. La licencia Apache 2.0 facilita su uso comercial. El método SAGE no está publicado, lo que limita la reproducibilidad de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas híbridas Gated DeltaNet + QSA sparse full-attention, MoE 256 expertos enrutados top-8 + 1 compartido, codificador de visión ViT, cabeza MTP especulativa, tabla n-gram hasheada BF16 |
| Parámetros totales | 13.769.517.552 (según safetensors); el nombre del modelo indica 35B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.048.576 nativos |
| Tipos de cuantización | EXL3 / REXL3 a 5,64 bits por peso (precisión mixta SAGE, distintos valores K por tensor); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que alterna 30 capas de Gated DeltaNet (atención lineal con estado recurrente fijo de ~0,10 GiB por slot que no crece con el contexto) y 10 capas de atención completa dispersa QSA. La componente MoE enruta cada token a 8 de 256 expertos más un experto compartido. Incluye un codificador de visión para entrada image-text-to-text, una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla n-gram hasheada que actúa como embedding de predicción de siguiente token.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La cuantización SAGE es un método de precisión mixta propietario del autor, no publicado, que asigna distintos valores K de trellis EXL3 a cada tensor; los kernels leen K de cada tensor al cargar. La tabla n-gram permanece sin cuantizar en BF16 y se transmite desde NVMe por defecto o se mantiene en RAM del host, sin consumir VRAM de GPU discreta. El pack referencia el commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del modelo base y una actualización MTP `e45bb9529f2e`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y matemáticas (heredado del modelo base, sin benchmarks publicados en esta ficha).
- Generación de código.
- Visión: pipeline image-text-to-text con codificador ViT integrado.
- Decodificación especulativa mediante cabeza MTP integrada.
- Soporte multilingüe (inglés y otros idiomas, según etiqueta del modelo base).
- Capacidad MoE con 256 expertos enrutados top-8 más experto compartido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en RTX 5090 (32 GB): el pack cabe con contexto de hasta ~459K tokens en KV Q4 o ~295K en Q8, lo que permite asistentes conversacionales de contexto largo en una GPU de consumo de gama alta.
- Procesamiento de documentos largos con visión: al ser image-text-to-text, puede ingerir imágenes y texto en una misma ventana de hasta 262K tokens nativos para tareas de extracción y resumen de documentos escaneados.
- Servicio de atención al cliente multi-turno: la ventana de 262K–1M tokens y las 30 capas de atención lineal con estado fijo permiten mantener conversaciones muy largas sin crecimiento desproporcionado del KV cache.
- Despliegue en DGX Spark (96 GB): permite ejecutar el modelo a FP16 con contexto de 1M tokens (50,1 GiB), útil para investigación y prototipado de agentes de contexto masivo.
- Inferencia en RTX 6000 Ada / L40S (48 GB): contexto de 1M+ en Q4/Q8 y ~840K en FP16, adecuado para pipelines de análisis de código o corpus extensos en servidor de gama profesional.
- Generación de código asistida en producción: el modelo base soporta generación de código; la cuantización a 5,64 bpw permite servirlo en una sola GPU con throughput aceptable mediante exllamav3.
- Experimentación con decodificación especulativa: la cabeza MTP integrada permite medir aceleraciones de decodificación sin modelo borrador externo.

## Benchmarks y rendimiento

Calidad de la cuantización frente al checkpoint BF16 de origen (logits en float64, vocabulario completo):

| Métrica | Valor |
|---|---:|
| Acuerdo top-1 | 94,95 % |
| KLD media | 0,0256 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 25,66 GiB (27,55 GB) con visión; 24,82 GiB solo texto.
- Sidecar n-gram BF16: 38,15 GiB (40,96 GB) en host (NVMe o RAM), 0 bytes de VRAM.
- KV cache (Q4): 0,95 / 1,89 / 3,78 / 7,56 GiB para 131K / 262K / 524K / 1M tokens.
- KV cache (Q8): 1,47 / 2,93 / 5,87 / 11,73 GiB para 131K / 262K / 524K / 1M tokens.
- KV cache (FP16): 2,84 / 5,67 / 11,34 / 22,69 GiB para 131K / 262K / 524K / 1M tokens.
- Estado GDN/conv y scratch fijos: ~1,75 GiB (un slot activo).
- RTX 5090 (32 GB, ~30,8 GiB útiles): ~459K contexto en Q4, ~295K en Q8; 524K Q4 solo texto.
- RTX 6000 Ada / L40S (48 GB, ~46,5 GiB útiles): 1M+ en Q4/Q8; ~840K en FP16.
- DGX Spark (96 GB, ~92–121 GiB): 1M+ en FP16/Q8/Q4.
- Despliegue: exllamav3 (librería nativa del pack). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están soportadas por el formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B (según nombre) | 262K–1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-SAGE-REXL3-5.64bpw | 13,77B safetensors (35B-A3B nominal) | 262K–1M | EXL3 5,64 bpw | Apache 2.0 | Hugging Face (54 descargas) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre el pack cuantizado y el modelo base más allá del acuerdo top-1 y la KLD indicados.

## Limitaciones y advertencias

- El método de cuantización SAGE es propietario y no está publicado; no es posible reproducir la cuantización ni auditar el proceso.
- Solo es compatible con exllamav3; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- El sidecar n-gram de 38,15 GiB debe residir en host (NVMe o RAM); en hosts con menos de 64 GB de RAM se transmite desde disco, lo que puede afectar la latencia.
- La tabla n-gram permanece en BF16, por lo que el footprint total en disco es de 68,6 GB.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Idiomas: la etiqueta indica inglés y multilingüe, pero no se detalla la cobertura por idioma; el castellano no está confirmado explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener restricciones adicionales no detalladas.
- El número de parámetros de safetensors (13,77B) no coincide con el nominal 35B-A3B del nombre; conviene verificar el inventario real de tensores antes de planificar el despliegue.
- Sin benchmarks de tareas publicados; la evaluación de calidad se limita a acuerdo top-1 y KLD frente al BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-5.64bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de serving (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
