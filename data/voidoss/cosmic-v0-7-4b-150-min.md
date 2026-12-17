# VoidOSS/Cosmic-v0.7-4B-150-min

## Resumen

Cosmic v0.7 (`4.13B` Sparse MoE, checkpoint de 150 minutos, Stage 6) es un modelo de lenguaje experimental desarrollado por Talmeez Ahmad bajo el sello VoidOSS. Se trata de un modelo entrenado desde cero ("from scratch") en Rust y CUDA, sin PyTorch, sin atención Transformer clásica y sin caché KV, lo que lo convierte en una propuesta de investigación poco convencional dentro del ecosistema open source. El checkpoint se publica como "transparency release" para documentar el historial completo de entrenamiento.

El modelo tiene 4.130 millones de parámetros en una arquitectura MoE dispersa (sparse MoE) con "zero-attention" y fue entrenado durante 150 minutos de reloj en una única GPU de 8 GB (RTX 4060 Ti). El autor advierte explícitamente de que la calidad de las muestras ha regresado respecto al checkpoint anterior de 125 minutos (Stage 5), por lo que se trata de un artefacto de investigación y no de un modelo listo para producción.

Su relevancia radica en la transparencia del proceso (código fuente completo en Rust + CUDA, tokenizador BPE-6144, checkpoints intermedios de 50, 75, 100 y 200 minutos) y en la exploración de arquitecturas alternativas a la atención estándar, más que en su rendimiento competitivo frente a modelos convencionales del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con zero-attention (sin atención Transformer ni KV cache), implementada en Rust + CUDA |
| Parametros totales | 4,13 B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | 4-bit (checkpoint `ccosmic-cb`, 3,85 GB) y checkpoint completo en precisión de entrenamiento (`ccosmic`, 8,82 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic` (checkpoint de entrenamiento reanudable) y `.ccosmic-cb` (checkpoint de despliegue 4-bit); tokenizador `.cbpe` (BPE-6144) |

## Arquitectura y entrenamiento

La arquitectura es un MoE disperso ("sparse MoE") con "zero-attention": el modelo no emplea atención Transformer clásica ni caché KV, sino un mecanismo propio de recuperación de contexto denominado "recall bus" (`knowledge.rs`). El entrenamiento se realizó íntegramente desde cero, sin destilación de modelos externos, con 1.024 tokens de ventana (`--batch 2 --seq 1024`) y un total de 182 pasos en este stage (1.109 acumulados), unos 1.460 ejemplos de entrenamiento vistos. El autor reporta 991 tok/s y un pico de 5,78 GB de VRAM en una RTX 4060 Ti.

En el Stage 6 (125 → 150 minutos) se corrigió un bug del recall bus (que buscaba el estado en la posición equivocada), una condición de carrera en el kernel, el backward pass de WIPE y el redondeo del optimizador. Con el motor real, el "needle recall" pasó del 1,56 % (azar) al 100 %. También se añadió el dataset `cosmic_omni_v5`: 48.000 ejemplos sintéticos de Three.js (forma, material, color, layout, animación, iluminación, interacción), cada uno ejecutado contra three.js real y verificado contra su prompt, mezclados con 29.419 ejemplos de replay (código, matemáticas, lógica, identidad). No hubo RLHF ni DPO documentados.

## Capacidades

- Generación de texto en inglés con ventana de 1.024 tokens.
- Generación de código, con foco declarado en módulos Three.js (geometría, materiales, animación, iluminación, interacción).
- Razonamiento básico y matemáticas (presentes en el dataset de replay, aunque el autor reporta errores aritméticos en las muestras).
- Capacidad de "needle recall" en el motor real: 100 % tras la corrección del recall bus.
- Formato de respuesta con checklist de requisitos previa al código (aprendido en este stage).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüe: no; solo inglés.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como banco de pruebas reproducible (código Rust + CUDA incluido) para estudiar mecanismos de recuperación de contexto alternativos a la atención y la caché KV.
- Generación de escenas Three.js en prototipos: aunque la calidad es irregular, el dataset `cosmic_omni_v5` está verificado contra three.js real, por lo que puede usarse para explorar la generación de módulos de geometría, materiales y animación en un entorno controlado.
- Estudio de la regresión entre checkpoints: la serie de checkpoints (50, 75, 100, 125, 150 y 200 minutos) permite analizar curvas de aprendizaje, pérdida de validación y olvido catastrófico en un entrenamiento desde cero.
- Docencia y divulgación: el código fuente completo y el tokenizador BPE-6144 permiten explicar de forma tangible cómo se construye un MoE disperso sin PyTorch.
- Evaluación de cuantización: el par de checkpoints (completo de 8,82 GB y 4-bit de 3,85 GB con RMSE 0,00127) permite medir el impacto de la cuantización en un modelo pequeño entrenado desde cero.
- Reproducción de experimentos de entrenamiento en hardware de consumo: el autor documenta un entrenamiento completo en una RTX 4060 Ti de 8 GB, lo que sirve como referencia de requisitos mínimos para entrenar modelos de este tamaño.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| val_BPC (precisión completa) | 0,3937 | Evaluado sobre 12 ejemplos fijos de validación con batch 2; el autor indica que es ruidoso y no comparable con checkpoints anteriores |
| val_BPC (4-bit) | 0,3995 | Mismo conjunto y condiciones |
| Needle recall (motor real) | 100 % | Tras corregir el recall bus; antes 1,56 % (azar) |
| Throughput de entrenamiento | 991 tok/s | RTX 4060 Ti, 8 GB |
| VRAM pico de entrenamiento | 5,78 GB | RTX 4060 Ti |
| RMSE de cuantización 4-bit | 0,00127 | Checkpoint `ccosmic-cb` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reconoce que la calidad de las muestras empeoró respecto al checkpoint de 125 minutos: el modelo aprendió el formato de respuesta pero a menudo responde a un prompt distinto del solicitado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con el checkpoint 4-bit (3,85 GB de pesos) y unos 9 GB con el checkpoint completo (8,82 GB), más overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el checkpoint 4-bit; el autor entrenó en una RTX 4060 Ti de 8 GB.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti, RTX 4070, RTX 3080 y superiores para 4-bit; el checkpoint completo requiere 12 GB o más.
- Opciones de despliegue: el modelo usa formatos propios (`.ccosmic` y `.ccosmic-cb`) y un motor propio en Rust + CUDA (`cuda/cosmic_gpu.cu`, `build_cosmic_gpu.bat`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; solo se reporta 991 tok/s durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cosmic v0.7 4B 150-min | 4,13 B (MoE disperso) | 1.024 | Apache-2.0 | Hugging Face + GitHub | Zero-attention, sin KV cache, entrenado desde cero en Rust/CUDA; calidad en regresión |
| Qwen2.5-3B | 3,1 B (denso) | 32.768 | Apache-2.0 | Hugging Face, vLLM, llama.cpp, Ollama | Modelo convencional con benchmarks publicados y amplio soporte de despliegue |
| Phi-3-mini (3,8 B) | 3,8 B (denso) | 4.096 | MIT | Hugging Face, ONNX, llama.cpp | Entrenado con datos curados; orientado a instrucciones y código |
| Llama 3.2 3B | 3,2 B (denso) | 128.000 | Llama 3.2 Community License | Hugging Face, vLLM, llama.cpp, Ollama | Amplio ecosistema; licencia con restricciones comerciales |

La comparación debe interpretarse con cautela: Cosmic es un experimento de investigación con formatos propios y sin benchmarks estándar, mientras que los modelos citados son alternativas de producción con soporte maduro. No se dispone de datos de rendimiento comparables para Cosmic.

## Limitaciones y advertencias

- El propio autor advierte de que la calidad de las muestras ha regresado respecto al checkpoint de 125 minutos (Stage 5): el modelo aprende el formato pero a menudo responde a un prompt distinto del solicitado.
- Riesgo elevado de alucinación y errores aritméticos; no es apto para producción sin validación exhaustiva.
- Contexto muy limitado (1.024 tokens), insuficiente para la mayoría de aplicaciones reales.
- Solo inglés; sin capacidades multilingües documentadas.
- El val_BPC reportado (0,3937) se calcula sobre 12 ejemplos fijos con batch 2 y el autor lo declara ruidoso y no comparable con checkpoints anteriores.
- No hay soporte documentado para tool calling, agentes, visión ni audio.
- Los formatos de pesos son propios (`.ccosmic`, `.ccosmic-cb`) y requieren el motor Rust + CUDA del repositorio; no hay integración con vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0: permisiva para uso comercial, pero la falta de calidad y de soporte de despliegue limita su viabilidad práctica.
- El checkpoint de 200 minutos (VoidOSS/Cosmic-v0.7-4B-200-min) tiene menor pérdida de validación, pero el autor indica que el seguimiento de instrucciones sigue sin estar resuelto en ninguno de los dos.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-150-min
- Repositorio fuente: https://github.com/TerminalDev-1/Cosmic
- Checkpoint 50-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoint 75-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Checkpoint 100-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-100-min
- Checkpoint 200-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-200-min
