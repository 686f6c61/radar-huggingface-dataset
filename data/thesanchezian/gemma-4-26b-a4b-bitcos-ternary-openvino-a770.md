# TheSanchezian/Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770

## Resumen

Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770 es una compilación cuantizada y optimizada del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario TheSanchezian. Se trata de una arquitectura Mixture-of-Experts (MoE) de 25,2 mil millones de parámetros totales con 3,8 mil millones activos por token, distribuidos en 8 de 128 expertos enrutados más un experto compartido, y un contexto de 262.144 tokens. El autor aplica una cuantización mixta ternaria (BITCOS v5) combinada con capas selectivas en INT4 e INT8, empaquetada para OpenVINO 2026.4.1 con kernels OpenCL personalizados.

El objetivo del proyecto es ejecutar el modelo completo en una única GPU de consumo Intel Arc A770 de 16 GB, manteniendo el contexto íntegro de 256k tokens con caché KV en FP16 sin cuantizar. Para ello incorpora decodificación especulativa híbrida (Prompt Lookup Decoding más Multi-Token Prediction con Split-K=128) y un pipeline de visión y vídeo INT8. El autor reporta velocidades de decodificación de 104 tok/s en contextos cortos y 47 tok/s a 252k tokens, con una huella de VRAM estable de aproximadamente 12,9 GB.

La relevancia de esta ficha radica en que demuestra una vía práctica para desplegar un MoE multimodal de gran tamaño en hardware de consumo no NVIDIA, algo poco habitual en el ecosistema. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque las optimizaciones concretas dependen del stack OpenVINO y de GPU Intel Arc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, 8/128 expertos enrutados + 1 compartido |
| Parámetros totales | 25,2 mil millones (26B nominales) |
| Parámetros activos | 3,8 mil millones por token |
| Longitud de contexto | 262.144 tokens (256k), caché KV FP16 sin cuantizar |
| Tipos de cuantización | Ternaria BITCOS v5 (24 capas MoE), INT4 OSV32 (6 capas sensibles), INT8 OSV32 (Q/K/V/O), W4G64 (MLP compartido y lm_head); ViT y proyector en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para OpenVINO (repo de 29,8 GB); no se indica GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Google DeepMind con 25,2B parámetros totales y 3,8B activos por token, distribuido en 8 expertos enrutados de 128 más un experto compartido. La pila de atención alterna 25 capas con ventana deslizante de 1.024 tokens (con anillo de 1.280 para verificación M=4) y 5 capas globales de 262.144 tokens. Sobre esta base, el autor aplica una cuantización mixta por sensibilidad: 24 capas MoE en ternaria BITCOS v5 con LoRA de rango 4 sin fusionar, 6 capas sensibles (L10, L12, L13, L22, L27, L29) en INT4 OSV32, atención Q/K/V/O en INT8, MLP compartido y `lm_head` en W4G64, y flujo residual, routers, RMSNorms y RoPE en FP32.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO). La innovación técnica destacable de esta compilación es la decodificación especulativa híbrida: un escáner Prompt Lookup Decoding de coste O(1) combinado con un asistente Multi-Token Prediction de 302,5 MB implementado con tres kernels OpenCL Split-K=128 sin derrame de registros. El autor reporta paridad exacta en decodificación greedy entre el modo puro M=1, el híbrido PLD+MTP y el servidor de visión v1.1, con una divergencia KL de 0,181–0,183 frente al profesor BF16 de 52 GB.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento multimodal de visión: comparación de imágenes y descripción con ViT y proyector en INT8 (235 ms por imagen de 280 tokens).
- Procesamiento de vídeo: análisis de clips `.mp4` a 1 fps y 70 tokens por fotograma (849 ms para un clip de 5 segundos).
- Decodificación especulativa con MTP y PLD para acelerar la generación manteniendo paridad greedy.
- Recuperación en contexto largo verificada mediante prueba NIAH a 252.067 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto largo y el modo conversacional lo permiten.

## Casos de uso

- Análisis de documentos extensos: el modelo puede ingerir contratos, informes o expedientes de hasta 256k tokens en una sola pasada, manteniendo la caché KV en FP16 sin cuantizar, lo que resulta adecuado para auditoría legal o revisión técnica.
- Asistente conversacional local con privacidad: al ejecutarse íntegramente en una GPU Intel Arc A770 de 16 GB, permite desplegar un chatbot multimodal sin enviar datos a la nube, útil en entornos sanitarios o financieros con requisitos de confidencialidad.
- Descripción y comparación de imágenes en flujos de accesibilidad: con 235 ms por imagen y 318 ms para comparación de dos imágenes, puede generar texto alternativo o descripciones comparativas en pipelines de publicación de contenido.
- Análisis de vídeo de vigilancia o monitorización: el procesamiento de clips `.mp4` a 1 fps y 70 tokens por fotograma permite resumir secuencias cortas en menos de un segundo, adecuado para alertas automatizadas.
- Generación de código asistida en estaciones de trabajo con GPU Intel: el contexto largo facilita la comprensión de repositorios completos, y la decodificación a 80–104 tok/s en contextos cortos mantiene una experiencia interactiva.
- Investigación en cuantización extrema: el modelo sirve como banco de pruebas reproducible para estudiar el impacto de la cuantización ternaria mixta (KL 0,181–0,183) en modelos MoE multimodales, con métricas de VRAM y latencia documentadas.
- Despliegue en clústeres de GPU de consumo para prototipado: la huella estable de 12,9 GB permite ejecutar el modelo en varias máquinas con Arc A770 sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

El autor publica métricas de velocidad y fidelidad, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

| Contexto | Prompt (tokens) | Prefill (tok/s) | Híbrido PLD+MTP (tok/s) | M=1 puro (tok/s) | VRAM (GB) |
|---|---:|---:|---:|---:|---:|
| Corto | 50 | — | 104,43 (pico 182,45) | 80,89 | 12,909 |
| 32k | 32.811 | 358,4 | 83,10 | 69,32 | 12,919 |
| 64k | 65.588 | 312,8 | 76,28 | 64,90 | 12,919 |
| 128k | 131.130 | 248,7 | 62,62 | 57,29 | 12,919 |
| 192k | 196.665 | 206,2 | 54,72 | — | 12,919 |
| 252k | 252.067 | 180,2 | 47,58 | 45,97 | 12,919 |

| Métrica de fidelidad | Valor |
|---|---|
| Divergencia KL vs. profesor BF16 52 GB | 0,181–0,183 |
| Similitud coseno ViT/Proyector (f32 / f16) | 0,9993 / 0,9959 |
| NaNs | 0 |
| Prueba NIAH a 252.067 tokens | PASS |
| Precisión MTP (short / 32k / 64k / 128k / 192k / 252k) | 85,2% / 96,3% / 91,0% / 86,8% / 88,6% / 79,9% |
| Precisión PLD (short / 32k / 64k / 128k / 192k / 252k) | 72,5% / 34,5% / 60,0% / 50,0% / 50,0% / 67,9% |

## Requisitos de hardware

- VRAM estimada: 12,92 GB para texto a contexto completo de 256k; 13,07 GiB en régimen estable y 13,62 GiB en pico con visión y MTP activos.
- GPU recomendada: Intel Arc A770 de 16 GB (única configuración validada por el autor).
- Cabe en GPU de consumo: sí, en Intel Arc A770 16 GB; no se documenta compatibilidad con otras GPU Intel Arc ni con GPU NVIDIA o AMD.
- Opciones de despliegue: OpenVINO 2026.4.1 con kernels OpenCL personalizados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 358,4 tok/s a 32k y 180,2 tok/s a 252k; decodificación de 104,43 tok/s en corto y 47,58 tok/s a 252k con híbrido PLD+MTP.
- Tiempo de arranque: 226,2 s de compilación JIT OpenCL en frío más 56,3 s de warmup M=128; recargas en caliente de 10–15 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Gemma-4-26B-A4B BITCOS (esta ficha) | 25,2B totales / 3,8B activos | 262.144 | Apache 2.0 | Intel Arc A770 16 GB |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales / 3,8B activos | no disponible | Apache 2.0 | GPU de datacenter (BF16 ~52 GB) |
| Alternativas de cuantización ternaria para MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de benchmarks académicos de modelos comparables, por lo que la comparación se limita a parámetros, contexto, licencia y hardware.

## Limitaciones y advertencias

- La compilación está validada únicamente en Intel Arc A770 de 16 GB con OpenVINO 2026.4.1 y kernels OpenCL personalizados; no hay garantía de funcionamiento en otras GPU Intel, NVIDIA o AMD.
- Los pesos empaquetados para OpenVINO no son directamente portables a otros runtimes (llama.cpp, vLLM), lo que limita su reutilización fuera del stack del autor.
- La cuantización ternaria mixta introduce una divergencia medible (KL 0,181–0,183) frente al modelo BF16; aunque el autor la califica de casi sin pérdida, puede afectar a tareas de razonamiento fino no evaluadas.
- No se han publicado resultados en benchmarks académicos estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas específicas es desconocido.
- Los idiomas soportados no están documentados; el comportamiento multilingüe no puede verificarse con la información disponible.
- El arranque en frío requiere compilación JIT de aproximadamente 226 s, lo que penaliza despliegues efímeros o sin caché persistente.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones de las herramientas OpenVINO y los kernels personalizados incluidos.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta compilación.
- No se detallan sesgos conocidos del modelo base en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/TheSanchezian/Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- OpenVINO: no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
