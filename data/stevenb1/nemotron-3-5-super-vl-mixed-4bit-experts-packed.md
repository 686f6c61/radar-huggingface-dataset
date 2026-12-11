# stevenb1/Nemotron-3.5-Super-VL-mixed-4bit-experts-packed

## Resumen

Nemotron-3.5-Super-VL-mixed-4bit-experts-packed es una conversión a MLX de precisión mixta del checkpoint original en BF16 de NVIDIA Nemotron 3.5 Super VL 120B A12B, publicada por el usuario stevenb1. El modelo es multimodal (texto, imagen y vídeo) y emplea una arquitectura híbrida `nemotron_h_omni` que combina capas de atención con capas Mamba y un mecanismo MoE (Mixture of Experts) de 512 expertos enrutados por proyección, del cual se activan 22 expertos por token. Con 124.453.395.974 parámetros totales según los safetensors, el checkpoint está pensado para ejecutarse en Apple Silicon mediante MLX.

La innovación principal de este build es su política de cuantización mixta: los expertos enrutados (112,74 mil millones de parámetros, la mayor parte del peso) se cuantizan a 4 bits, mientras que las capas compartidas —expertos compartidos, proyecciones latentes MoE, proyecciones de atención Q/K/V/O, proyecciones Mamba, embeddings y cabeza de salida— se mantienen a 8 bits. El router de expertos, las normalizaciones, el encoder de visión, el conector visual y la cabeza MTP (multi-token prediction) conservan la precisión original. El resultado son 79,49 GB repartidos en 45 archivos safetensors.

El modelo es relevante porque demuestra una estrategia de cuantización selectiva que reduce el error en capas críticas con un sobrecoste de solo 3,92 GB frente a una cuantización uniforme a 4 bits (75,57 GB), y porque preserva la cabeza MTP nativa de NVIDIA para decodificación especulativa: en las pruebas del autor en un M5 Max de 128 GiB, MTP aumentó el throughput de decodificación un 30,8 % (de 42,03 a 54,97 tokens/s) con salidas idénticas en las ocho comparaciones realizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `nemotron_h_omni` híbrida: atención + Mamba + MoE con 512 expertos enrutados por proyección (22 activos por token) |
| Parámetros totales | 124.453.395.974 (124,45 mil millones) |
| Parámetros activos | No disponible (el nombre "A12B" sugiere ~12 mil millones activos, no confirmado en la información) |
| Longitud de contexto | 1.048.576 tokens (límite de configuración) |
| Tipos de cuantización | Mixta: 4 bits en expertos enrutados, 8 bits en capas compartidas y proyecciones, BF16 en router y corrección de sesgo, precisión original en visión, conector, normalizaciones y MTP; grupos afines de 64 pesos; fallback de 5 bits en configuración |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (45 archivos, custom_code, etiqueta 5-bit) |
| Tamaño del repo | 79,5 GB |
| Módulos cuantizados | 80 módulos a 4 bits (expertos) y 274 módulos a 8 bits; 354 módulos cuantizados en total |
| Componentes en precisión original | Encoder de visión, conector visual, cabeza MTP (1.040 tensores, ~5,88 GB), normalizaciones, pesos auxiliares Mamba |

## Arquitectura y entrenamiento

La arquitectura es una variante híbrida denominada `nemotron_h_omni` que intercala capas de atención con capas Mamba (modelo de espacio de estados recurrente) y capas MoE. El MoE contiene 512 expertos enrutados por proyección, de los cuales se seleccionan 22 por token, y el converter apila los expertos en 80 módulos de 4 bits que representan 40.960 matrices de experto individuales. El modelo incorpora además un encoder de visión y un conector multimodal para entradas de texto, imagen y vídeo, y una cabeza MTP nativa de NVIDIA que permite generación especulativa usando los mismos pesos.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada; esos detalles corresponden a la model card de NVIDIA, no incluida aquí. La contribución técnica de este checkpoint es la conversión: el autor cuantiza cada experto individualmente antes de apilarlos para limitar la memoria temporal durante la conversión, y posteriormente reempaqueta el resultado en 45 shards indexados sin recuantizar los pesos. La configuración solicita estado Mamba en FP32, aunque la precisión real de la caché depende del runtime.

## Capacidades

- Generación de texto y razonamiento con modo Thinking controlable mediante la plantilla de chat (el perfil de LM Studio expone el toggle y el parser de razonamiento).
- Procesamiento multimodal: entrada de texto, imagen y vídeo gracias al encoder de visión y el conector preservados en precisión original; el export incluye ficheros de procesador, tokenizer y plantilla de chat.
- Decodificación especulativa mediante la cabeza MTP nativa, que en las pruebas del autor mantuvo coincidencia de tokens en 8 de 8 comparaciones con generación estándar.
- Contexto largo de hasta 1.048.576 tokens según configuración (no validado a longitud completa en el hardware de prueba).
- Capacidades de código: las pruebas del autor usan un prompt de Python de 35 tokens y respuestas de código de 160 tokens.
- No se dispone de información sobre tool calling, function calling, soporte de agentes o capacidades multilingües específicas en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está empaquetado para MLX y cabe en un M5 Max de 128 GiB con un pico de asignación MLX de 78,06 GB, lo que permite ejecutar un modelo de 124 mil millones de parámetros en hardware de consumo de gama alta.
- Generación de código asistida con baja latencia: con MTP activo, una respuesta de código de 160 tokens se genera en 3,07 segundos de mediana (frente a 3,98 s sin MTP), adecuado para autocompletado o pair programming interactivo.
- Análisis de documentos con imágenes: el encoder de visión a precisión original permite procesar capturas, diagramas o páginas escaneadas junto con texto en una sola ventana de contexto.
- Procesamiento de vídeo y descripción de contenido: el soporte de entrada de vídeo del conector multimodal habilita tareas de resumen o extracción de información de clips.
- Razonamiento multi-paso con modo Thinking: útil en tareas analíticas donde conviene separar el razonamiento interno de la respuesta final, con el parser de razonamiento integrado en LM Studio.
- Investigación sobre cuantización selectiva: el checkpoint y sus informes (plan de tensores, política de precisión) sirven como referencia reproducible para estudiar el impacto de mantener capas compartidas a 8 bits frente a una cuantización uniforme a 4 bits.
- Evaluación de decodificación especulativa: la cabeza MTP nativa y los informes de ejecución permiten medir aceleraciones de decodificación en distintos runtimes MLX.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en Apple M5 Max de 128 GiB con MLX 0.32.5 y MLX-VLM 0.8.2, Thinking desactivado y temperatura cero, sobre un prompt de Python de 35 tokens y tres repeticiones:

| Modo | Decodificación (tokens/s) | Extremo a extremo (tokens/s) | Pico MLX (GB) | Respuestas cortas correctas | Coincidencia de tokens vs single-pass |
|---|---:|---:|---:|---:|---:|
| Estándar, prefill single-pass | 42,03 | 40,19 | 78,06 | 5/5 | Referencia |
| MTP nativo, prefill single-pass | 54,97 | 52,13 | 78,20 | 5/5 | 8/8 |
| Estándar, prefill por defecto | 44,26 | 42,15 | 78,29 | 5/5 | 5/8 |

MTP nativo aumentó la mediana de throughput de decodificación un 30,8 % y el extremo a extremo un 29,7 %, con salidas idénticas en las ocho comparaciones. El tiempo mediano para una respuesta de código de 160 tokens bajó de 3,98 a 3,07 segundos. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 79,49 GB en disco; el pico de asignación MLX medido durante inferencia fue de 78,06–78,29 GB, más cachés, activaciones y buffers temporales.
- Hardware validado: Apple M5 Max con 128 GiB de memoria unificada. El autor indica que la inferencia a longitud completa de 1.048.576 tokens no se ha validado en ese equipo.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) ni de 48 GB; requiere al menos ~80 GB de memoria, por lo que en el ecosistema NVIDIA haría falta una A100 80 GB o H100 80 GB, y aun así el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: MLX y MLX-VLM (versiones probadas 0.32.5 y 0.8.2); perfil de LM Studio incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con `custom_code` limita su uso fuera de MLX.
- Latencia y throughput: 54,97 tokens/s de decodificación con MTP en M5 Max de 128 GiB; 3,07 s de mediana para 160 tokens de código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-mixed-4bit-experts-packed (este) | 124,45 mil M | 1.048.576 | Mixta 4/8 bits MLX | No disponible | Hugging Face (0 descargas) |
| Nemotron 3.5 Super VL 120B A12B BF16 (original NVIDIA) | ~120 mil M (según nombre) | No disponible en esta información | BF16 | No disponible | Checkpoint de NVIDIA referenciado |
| Uniform 4-bit MLX del mismo modelo | 124,45 mil M | 1.048.576 | 4 bits uniforme | No disponible | Configuración de referencia (75,57 GB, estimado) |
| Mixed precision 5/8 bits (export anterior) | 124,45 mil M | 1.048.576 | 5 bits expertos / 8 bits resto | No disponible | Export anterior (93,58 GB) |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada para una comparación de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del checkpoint original de NVIDIA antes de cualquier despliegue en producción.
- Modelo derivado y no oficial: es una conversión de un usuario particular (stevenb1), no una publicación de NVIDIA; no hay garantías de soporte ni de paridad exacta con el modelo original.
- Cuantización con pérdida: aunque se preservan capas críticas a 8 bits, los expertos enrutados a 4 bits introducen error de cuantización; el autor no ha publicado evaluaciones de calidad frente al BF16 original más allá de comprobaciones de respuestas cortas.
- Contexto largo no validado: el límite de 1.048.576 tokens está en configuración, pero la inferencia a longitud completa no se ha probado en el hardware de referencia.
- Compatibilidad limitada: el formato MLX y el `custom_code` restringen su uso a Apple Silicon; no hay soporte documentado para vLLM, llama.cpp u otros runtimes.
- Etiqueta "5-bit" confusa: algunas herramientas muestran 5 bits por el fallback de la configuración, aunque las anchuras reales las determinan las entradas por módulo del `config.json`.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de fiabilidad factual para este checkpoint; aplican los riesgos habituales de los modelos generativos.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validación independiente.
- El rendimiento medido corresponde a un único hardware (M5 Max 128 GiB) y a un prompt concreto; no es extrapolable a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/stevenb1/Nemotron-3.5-Super-VL-mixed-4bit-experts-packed
- Política de precisión: `nemotron/policy.py` (referenciado en la model card)
- Código de conversión: `nemotron/build.py` (referenciado en la model card)
- Plan de tensores: `reports/tensor-plan.json` (referenciado en la model card)
- Perfil LM Studio: `nemotron/integrations/lmstudio/model.yaml` (referenciado en la model card)
- Informe de ejecución MTP: `reports/mtp-20261210-022629.json` (referenciado en la model card)
- Informe de divergencia: `reports/mtp-20261210-022320.json` (referenciado en la model card)
