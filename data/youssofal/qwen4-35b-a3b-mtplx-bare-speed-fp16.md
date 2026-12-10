# Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 es un empaquetado optimizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario Youssofal bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión (BF16 a FP16) del checkpoint cuantizado del modelo base, orientada específicamente a su ejecución local en Macs con Apple Silicon de primera y segunda generación (M1 y M2), que carecen de unidades de cómputo BF16 en hardware.

El modelo base es un Mixture-of-Experts (MoE) híbrido de 35B parámetros totales con 3B activos por token, 256 expertos enrutados (8 enrutados más 1 compartido activos), una tabla de embeddings n-gram de 20B, una cabeza nativa de predicción multi-token (MTP) de 2B para decodificación especulativa, una ventana de contexto de 1.048.576 tokens y un codificador de visión completo de 333 tensores. El pack de Youssofal preserva esa arquitectura y añade rutas rápidas FP16 nativas para Metal en M1/M2.

La relevancia de este pack es práctica: reduce el peso descargable a 35,72 GB (frente a los 113,65 GB del BF16 upstream) manteniendo, según el autor, una divergencia KL estadísticamente indistinguible del modelo original, y hace viable ejecutar un modelo de 35B con visión y contexto de 1M en equipos de consumo con 36 GB de memoria unificada. Está empaquetado para el motor de inferencia MTPLX 3.0, no para librerías estándar como transformers o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) híbrido multimodal con cabeza MTP de decodificación especulativa |
| Parámetros totales | 35B (modelo base); 6.536.929.683 parámetros en el checkpoint safetensors de este pack |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | Expertos enrutados en 4 bits con rotación Hadamard y protección de valores atípicos en 8 bits; tensores flotantes, escalas, normas y torre de visión en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para la librería `mtplx`; no GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados de los que se activan 8 más un experto compartido por token, lo que da 3B parámetros activos sobre 35B totales. Incorpora una tabla de embeddings n-gram de 20B parámetros y una cabeza nativa de Multi-Token Prediction (MTP) de 2B que actúa como borrador especulativo para acelerar la decodificación. Dispone además de un codificador de visión de 333 tensores para entrada image-text-to-text. El contexto nativo alcanza 1.048.576 tokens.

Este pack concreto no entrena el modelo: aplica una superposición BF16→FP16 sobre el checkpoint cuantizado del hermano BF16 (Bare Speed), manteniendo los pesos enteros cuantizados bit a bit idénticos y convirtiendo a FP16 todos los tensores flotantes, escalas de cuantización, normas y los 333 tensores de visión. Según el autor, la conversión no introduce pérdida de calidad medible: en la prueba de 12K tokens, el pack FP16 obtiene KLD de 0,0391 frente a 0,0389 del BF16 (empate estadístico, p=0,80). Los expertos enrutados usan cuantización de 4 bits con rotación Hadamard y protección de valores atípicos en 8 bits. No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento y resolución de problemas, incluyendo matemáticas.
- Generación y edición de código, con etiquetas de orientación a workflows de agentes de programación (Claude Code, Codex, opencode).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 333 tensores preservada en FP16.
- Decodificación especulativa nativa mediante cabeza MTP, que acelera la generación token a token.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible el listado de idiomas.
- Ejecución local en Apple Silicon (M1 a M5) a través del motor MTPLX 3.0 con rutas Metal nativas.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede integrarse en flujos tipo Claude Code u opencode sobre un MacBook Pro o Mac Studio con M1/M2, generando y revisando código sin enviar datos a la nube, gracias a sus 3B parámetros activos y a la decodificación especulativa MTP que reduce la latencia por token.
- Análisis de capturas de pantalla y documentos escaneados: la torre de visión de 333 tensores en FP16 permite procesar imágenes junto con texto en el mismo prompt, útil para extraer información de interfaces o diagramas.
- Procesamiento de repositorios y documentación extensa: con 1M tokens de contexto, el modelo puede ingerir bases de código completas o manuales técnicos y responder preguntas sobre ellos en una sola pasada.
- Atención al cliente automatizada en local: conversaciones multi-turno con historial largo aprovechando la ventana de contexto, desplegado en hardware de escritorio sin dependencia de API externa.
- Investigación y prototipado con privacidad estricta: al ejecutarse íntegramente en el Mac del usuario, es adecuado para entornos donde los datos no pueden salir del equipo (sanidad, legal, defensa).
- Agentes de múltiples pasos: la cabeza MTP y el soporte de contexto largo permiten cadenas de razonamiento y llamadas a herramientas en tareas de automatización, aunque el soporte de tool calling debe verificarse en la práctica.
- Generación de documentación técnica y resúmenes: el modelo puede condensar trazas largas de conversación o logs de hasta decenas de miles de tokens manteniendo coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad respecto al modelo BF16 upstream, medidas como divergencia KL (menor es mejor) y acuerdo Top-1 (mayor es mejor) bajo el contrato de muestreo oficial de Qwen (temperature=1.0, top_p=0.95, top_k=20):

| Conjunto de evaluación | KLD vs BF16 upstream | Acuerdo Top-1 |
|---|---|---|
| 12K benchmark estándar (Lossless) | 0,0379 | 93,4 % |
| 12K benchmark estándar (S-Mode) | 0,0388 | 93,1 % |
| 40 sesiones reales de agente de código 0-32K (Lossless) | 0,0182 | 96,6 % |
| 40 sesiones reales de agente de código 0-32K (S-Mode) | 0,0189 | 96,6 % |
| 12,8K trazas públicas de contexto largo 0-64K (Lossless) | 0,0378 | 94,0 % |
| 12,8K trazas públicas de contexto largo 0-64K (S-Mode) | 0,0387 | 94,2 % |

El autor también declara reproducibilidad determinista de 384/384 ejecuciones (max |dKL| = 0,000000) y paridad en las 333/333 comprobaciones de tensores de visión. Estas cifras provienen de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- Memoria mínima: 36 GB de RAM unificada para el pack completo; el autor indica un suelo de 24 GiB de memoria residente, con la tabla n-gram de 12,80 GB transmitiéndose desde SSD en equipos de 36 a 128 GB y fijándose en memoria GPU en equipos de 192 GB.
- Peso de los pesos sin tabla n-gram: 22,92 GB; descarga total: 35,72 GB.
- GPU compatibles: Apple Silicon M1 y M2 exclusivamente (incluye M1 Max, M1 Ultra, M2 Max, M2 Ultra). Para M3, M4 y M5 el autor recomienda el build BF16 hermano.
- No está pensado para GPU NVIDIA (A100, H100, RTX 4090) ni para hardware x86: el motor MTPLX es específico de Metal en macOS.
- Despliegue: motor MTPLX 3.0, mediante la app de Mac o el comando `mtplx start`. No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles cifras concretas en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 (este pack) | 35B totales / 3B activos | 1M | 4 bits + FP16, safetensors (mtplx) | Apache 2.0 | Apple Silicon M1/M2 |
| Qwen4-35B-A3B-MTPLX-Bare-Speed (BF16) | 35B totales / 3B activos | 1M | 4 bits + BF16, safetensors (mtplx) | Apache 2.0 | Apple Silicon M3/M4/M5 |
| Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 | 35B totales / 3B activos | 1M | 4 bits + FP16, safetensors (mtplx) | Apache 2.0 | Apple Silicon M1/M2, 64 GB+ |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | 1M | BF16 sin cuantizar | Apache 2.0 | 192 GB+ |

Las alternativas comparables son los propios packs del ecosistema MTPLX, que difieren en precisión y requisitos de memoria. El pack Optimized-Speed FP16 reporta mejor fidelidad (KLD 0,0339 en 12K frente a 0,0379 de este pack) a cambio de mayor tamaño (25,49 GB de pesos). No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de calidad y las afirmaciones de "cero pérdida" provienen únicamente de la model card del autor; no hay evaluación independiente disponible.
- El pack está atado al motor propietario MTPLX 3.0 y a macOS con Apple Silicon; no es portable a otros runtimes ni a GPU NVIDIA.
- Restringido a M1 y M2: en M3, M4 y M5 el autor recomienda el build BF16 por diferencias de soporte hardware.
- Requiere al menos 36 GB de memoria unificada; por debajo, el rendimiento depende del streaming de la tabla n-gram desde SSD y puede degradarse.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en este pack.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- El soporte de tool calling y de agentes multi-paso no está confirmado explícitamente en la documentación, aunque el modelo se promociona para flujos de agentes de código.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del motor MTPLX, que es software separado del modelo.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack BF16 hermano (M3/M4/M5): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Pack Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Pack Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Sitio del motor MTPLX: https://mtplx.com
