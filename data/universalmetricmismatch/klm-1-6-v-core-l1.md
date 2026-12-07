# UniversalMetricMismatch/KLM-1.6-V-CORE-L1

## Resumen

KLM-1.6-V-CORE-L1 es una versión cuantizada del modelo base MinimaLabs/KLM-1.6, un modelo de lenguaje de aproximadamente 99 millones de parámetros con arquitectura híbrida que combina Gated DeltaNet-2, mecanismos de atención y memoria basada en n-gramas. La versión publicada por el autor UniversalMetricMismatch (Efim Sergeevich Markov) aplica el motor de cuantización post-entrenamiento V-CORE (ℓ₁)-Certified v6.0, que según la model card está formalmente verificado en Lean 4 y reduce el checkpoint FP32 de 377,71 MB a un bundle binario `.vcore` de 62,97 MB, con una ratio de compresión de 6,05×.

El interés de esta ficha es doble. Por un lado, documenta un ejercicio de cuantización con garantías formales de error (drift máximo de bloque certificado de 0,0705 y error relativo ℓ₁ de pesos de 0,1023). Por otro, conviene señalar que el repositorio declara 53.883.398 parámetros reales en los safetensors, muy por debajo de los 99M que menciona la model card, y que la librería requerida (`vcore-l1-certified`) es de código propio y no estándar, lo que condiciona su uso en producción.

La relevancia actual del modelo es limitada: se trata de un modelo pequeño, con 59 descargas, sin pipeline declarado, sin licencia especificada y sin idiomas documentados. Su valor principal es como demostración técnica del pipeline de cuantización V-CORE sobre una arquitectura híbrida poco habitual, no como modelo listo para despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet-2 + atención + memoria n-gram (según model card); transformer híbrido con estado recurrente |
| Parametros totales | 53.883.398 (dato real de safetensors); la model card declara 99M en el modelo base |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 por bloques (288 tensores) + FP16 (194 tensores); el tag indica 8-bit; la model card menciona 1.58-bit y E8 pero con 0 capas asignadas a esos formatos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors + bundle binario propietario `.vcore`; también ejecutable nativo C++17/AVX2 con modo integer-only Q14 |
| Modelo base | MinimaLabs/KLM-1.6 |
| Tamano del repo | 0,1 GB |
| Motor de cuantizacion | V-CORE (ℓ₁)-Certified v6.0 (Lean 4, 27 módulos, 0 sorry) |
| Ratio de compresion | 6,05× (377,71 MB FP32 → 62,97 MB) |
| Drift maximo de bloque certificado | ≤ 0,0705 |
| Error relativo ℓ₁ de pesos | 0,1023 |

## Arquitectura y entrenamiento

La información disponible sobre el entrenamiento es escasa. La model card describe el modelo base como una arquitectura híbrida de 99M parámetros que combina Gated DeltaNet-2 (un mecanismo de atención lineal con estado recurrente del linaje DeltaNet), capas de atención convencional y tablas de memoria n-gram. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la configuración de capas, dimensión oculta o número de cabezas.

La innovación técnica documentada se centra en el proceso de cuantización, no en el entrenamiento. El motor V-CORE aplica una asignación híbrida de precisión por capas mediante "EM-Tomography": de 484 tensores, 288 se cuantizan a INT4 por bloques y 194 tensores críticos (embeddings, tablas n-gram y puertas de estado) se mantienen en FP16 para preservar la fidelidad. La model card afirma fidelidad lossless (1,0000) en embeddings atados y tablas n-gram, y una verificación Freivalds de las matrices con hash SHA-256 registrado. Las garantías formales se apoyan en cotas certificadas en Lean 4 (`MarkovL1FullTransformerCert.transformer_block_e2e_certified_bound`).

## Capacidades

- Generación de texto autoregresiva con decodificación estándar y caché dinámica propia (`VCoreDynamicCache`).
- Razonamiento de propósito general y respuesta a instrucciones, presumiblemente heredado del modelo base (no documentado explícitamente).
- Memoria n-gram integrada en la arquitectura, orientada a la recuperación de patrones locales y repeticiones.
- Ejecución en modo integer-only (Q14) mediante runtime nativo C++17/AVX2, sin dependencias de Python.
- Cuantización dinámica con caché configurable en modo "spherical" y tamaño de grupo ajustable.
- Soporte de `device="cuda"` en la API de Python.
- Tool calling / function calling: no disponible en la documentación.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en cuantización formal: el modelo sirve como banco de pruebas para validar el motor V-CORE y sus cotas Lean 4 sobre una arquitectura híbrida real, comparando el drift certificado con el error empírico medido.
- Despliegue en entornos con restricciones extremas de memoria: con 62,97 MB de bundle y 53,9M de parámetros, puede ejecutarse en dispositivos embebidos o contenedores con límites de RAM muy ajustados, usando el runtime nativo C++17.
- Inferencia integer-only en CPU sin Python: el binario `vcore-run` permite integrar el modelo en sistemas donde no se puede instalar un stack de PyTorch, por ejemplo utilidades de línea de comandos o servicios ligeros.
- Prototipado de asistentes de texto de baja latencia: para tareas de autocompletado, resumen corto o generación de etiquetas donde un modelo de 50-100M es suficiente y el coste por token importa.
- Educación y demostraciones de compresión de modelos: el repositorio incluye gráficas de compresión y métricas formales que lo hacen útil para explicar cuantización post-entrenamiento con garantías.
- Evaluación de la fidelidad de embeddings y tablas n-gram tras cuantización: permite reproducir el análisis de qué tensores toleran INT4 y cuáles deben permanecer en FP16.
- Experimentación con arquitecturas híbridas DeltaNet + atención: útil para investigadores que quieran comparar el comportamiento de este linaje frente a transformers puros del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas del proceso de cuantización (drift de bloque, error ℓ₁, fidelidad de embeddings), no evaluaciones de calidad lingüística como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para los 53,9M de parámetros (~108 MB de pesos) y en torno a 0,5-1 GB con caché KV y overhead del runtime; el bundle `.vcore` ocupa 62,97 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para estas GPU.
- Cabe holgadamente en GPU de consumo e incluso en iGPU y CPU.
- Opciones de despliegue: `vcore-l1-certified` (Python/PyTorch con `VCoreModelForCausalLM`), runtime nativo C++17/AVX2 con `vcore-run` en modo integer-only. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Por el tamaño, se espera latencia de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KLM-1.6-V-CORE-L1 | 53,9M (declara 99M) | no disponible | no disponible | Hugging Face, 59 descargas | Cuantización INT4/FP16 con verificación Lean 4; runtime propio |
| MinimaLabs/KLM-1.6 (base) | ~99M | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar; arquitectura híbrida DeltaNet |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, ampliamente adoptado | Transformer estándar, tool calling, multilingüe |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | Hugging Face | Transformer pequeño con licencia permisiva y ecosistema estándar |

La comparación directa es difícil porque KLM-1.6-V-CORE-L1 no declara licencia ni contexto, y su ecosistema de ejecución es propietario. Frente a alternativas como SmolLM2-135M o Qwen2.5-0.5B, este modelo ofrece un tamaño menor y un formato comprimido con garantías formales, pero carece de la documentación, licencia y compatibilidad de herramientas que hacen desplegables a los modelos de referencia.

## Limitaciones y advertencias

- Discrepancia de parámetros: los safetensors declaran 53.883.398 parámetros, mientras que la model card habla de 99M; conviene verificar el checkpoint antes de asumir capacidades.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido. Contactar con el autor o con MinimaLabs antes de cualquier despliegue productivo.
- Idiomas no documentados: no hay garantía de calidad en castellano ni en ningún otro idioma concreto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Dependencia de una librería no estándar (`vcore-l1-certified`) y de un formato binario propietario (`.vcore`), lo que dificulta la integración con el ecosistema Hugging Face, vLLM o llama.cpp.
- Riesgo de alucinación: inherente a modelos de este tamaño; sin benchmarks publicados no se puede cuantificar.
- Sesgos: no documentados; al desconocerse el dataset de entrenamiento del modelo base, no se pueden evaluar sesgos de género, idioma o dominio.
- El tag `1.58-bit` y la mención a códigos esféricos E8 aparecen en los metadatos, pero la propia model card indica 0 capas asignadas a 1.58-bit y 0 a E8; la cuantización efectiva es INT4 + FP16.
- La verificación formal Lean 4 cubre el proceso de cuantización, no la calidad del modelo resultante; un certificado de drift acotado no implica que las respuestas sean correctas.
- Actividad muy baja (59 descargas, 0 likes) y creado en diciembre de 2026: ecosistema sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalMetricMismatch/KLM-1.6-V-CORE-L1
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Perfil del autor: https://huggingface.co/UniversalMetricMismatch
- Documentación de la librería `vcore-l1-certified`: no disponible
- Paper o blog del motor V-CORE: no disponible en la información proporcionada
- Repositorio del runtime C++17/AVX2: no disponible en la información proporcionada
