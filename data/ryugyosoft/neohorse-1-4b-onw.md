# ryugyosoft/NeoHorse-1-4B-onw

## Resumen

NeoHorse-1-4B-onw es una conversión del modelo TokenRhythm/NeoHorse-1-4B para el motor onw ("俺のNPUがこんなに動くわけない"), un runtime que ejecuta modelos de lenguaje íntegramente sobre la NPU de procesadores Intel Core Ultra. El modelo está empaquetado en formato propietario de onw (OpenVINO + NPU, cuantización INT4/INT8) y solo contiene pesos y metadatos; el motor se descarga por separado desde el repositorio de ryugyosoft.

Se trata de un transformer hybrid de 4B parámetros de tipo Gated DeltaNet más atención con puertas, derivado de Qwen/Qwen3.5-4B y afinado por TokenRhythm para uso como agente: llamada a herramientas en paralelo, generación de código y seguimiento de instrucciones. Según la model card, el fine-tuning del modelo base mejora entre 6 y 10 puntos las evaluaciones de agentes de Qwen3.5-4B y lleva su media de 10 evaluaciones de 58.9 a 64.9.

Su relevancia actual reside en que permite inferencia local en NPU Intel (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake) sin GPU dedicada, con un perfil de memoria de unos 6 GB operativos, descarga de 2.4 GB y velocidad de 6.3–6.5 tokens/s en NPU 3720, aproximadamente 1.6 veces la del Qwen3.5-9B en la misma NPU. La versión actualizada (2026-12-26) regenera los pesos INT4 con GPTQ.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet (24 capas) + atención con puertas (8 capas), 32 capas totales, 4 segmentos de 8 capas |
| Parámetros totales | 4B (heredados de NeoHorse-1-4B / Qwen3.5-4B) |
| Parámetros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 group 128 (capas internas, pesos GPTQ desde 2026-12-26), INT8 (capa de salida), INT4 (embeddings) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario de onw: `seg*_S1.xml`, `seg*_S16.xml`, `seg*_S64.xml`, `seg*.bin`, `seg*x.bin`, `shared.bin`, `engine.json` |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de Qwen3.5: 32 capas compuestas por 24 bloques de Gated DeltaNet (atención lineal recurrente) y 8 bloques de atención con puertas. Es un modelo de texto puro, sin vision ni audio. En la conversión se reordenan las capas en 4 segmentos de 8 bloques cuantizados en INT4 con grupos de 128; la capa de salida comparte pesos con los embeddings y se emplea en INT8. La DeltaNet utiliza formato matricial por token en decodificación y un formato de procesamiento en chunks con inversa exacta (bloques S16 y S64) durante el prefill. Algunas salidas FP16 se escalan por 1024 y se preprocesa el RMSNorm con puerta posterior para evitar desbordamiento.

El fine-tuning posterior fue realizado por TokenRhythm sobre NeoHorse-1-4B para orientar a herramientas, agentes, código y seguimiento de instrucciones; la propia onw no añade aprendizaje, solo re-cuantiza y reorganiza. La actualización de diciembre de 2026 regenera los pesos INT4 con GPTQ usando textos de calibración, lo que sobre 10 textos (8 conversacionales y 2 documentales, 400 posiciones) eleva la coincidencia del token más probable frente al modelo bf16 del 82.5% al 88.5% y reduce el KL medio de 0.183 a 0.111 (mediana de 0.0479 a 0.0199). Con los pesos anteriores se verificó coincidencia exacta en 24/24 tokens en modo con razonamiento y correspondencia completa hasta el token de fin de respuesta en modo sin razonamiento; en 20 preguntas en japonés coincidió el primer token en 18/20, y las salidas de NPU y CPU FP32 resultaron idénticas.

## Capacidades

- Generación de texto en japonés e inglés en modo conversacional.
- Razonamiento en modo "think" separado, con el campo `reasoning_content` en la API.
- Llamada a herramientas (tool calling) compatible con la API OpenAI, incluida la llamada en paralelo múltiple.
- Uso con dos herramientas en paralelo y consumo de sus resultados en la respuesta.
- Seguimiento de instrucciones y generación de código orientados por el fine-tuning del modelo base.
- Inferencia en NPU Intel mediante el runtime onw, con exportación de API OpenAI en `http://localhost:8000/v1`.
- Procesamiento de prompts largos con prefill en chunks de 64 tokens (onw 2.0+), con 132 tok/s para 1024 tokens frente a 67 tok/s anteriores.

## Casos de uso

- Automatización en PC local sin GPU: ejecutar el asistente en equipos con Intel Core Ultra y NPU (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake) a 6.3–6.5 tokens/s con solo 2.4 GB de descarga y unos 6 GB de memoria, suficiente para un portátil de 16 GB.
- Agente de escritorio con herramientas locales: explotar tool calling y llamadas en paralelo para consultar archivos, ejecutar búsquedas o invocar APIs desde un cliente OpenAI-compatible apuntando a `http://localhost:8000/v1`.
- Asistentes conversacionales en japonés: el modelo está afinado sobre NeoHorse-1-4B con soporte nativo de ja/en y razonamiento separado, útil para agentes y chat en portales internos con usuarios japoneses.
- Generación de código asistida en IDE local: el fine-tuning añade rendimiento de codificación y seguimiento de instrucciones, y la API OpenAI permite conectarlo a plugins de editores sin salir del equipo.
- Razonamiento multi-paso con "thinking": activar el modo de razonamiento y leer `reasoning_content` para tareas de planificación donde interese inspeccionar la cadena de razonamiento antes de la respuesta.
- Procesamiento de prompts largos en local: con el prefill en chunks S64 de onw 2.0 (hasta 132 tok/s por chunk de 1024 tokens), se pueden enviar documentos o logs extensos para resumen o preguntas, sujeto a los límites de contexto del modelo original no publicados.
- Evaluación comparativa de backends NPU: usar el modelo como referencia ya probada (coincidencia 24/24 tokens con bf16) para validar calidad de carga y cuantización en nuevas plataformas Intel.

## Benchmarks y rendimiento

Resultados publicados en la model card (todos medidos en NPU 3720, Core Ultra 9 285HX, salvo la comparación con CPU):

| Métrica | Valor |
|---|---|
| Generación (NPU 3720) | 6.3–6.5 tok/s (≈1.6× Qwen3.5-9B en la misma NPU) |
| Prefill 23 tokens | ≈0.8 s |
| Prefill 1024 tokens (onw 2.0, chunks de 64) | ≈132 tok/s (antes ≈67 tok/s con chunks de 16) |
| Descarga | 2.4 GB (repo 4.3 GB) |
| Memoria operativa tras carga | ≈6 GB |
| Primer arranque | ≈6 minutos (compilación para NPU) / ≈20 s posteriores |
| Coincidencia token top-1 vs bf16 (GPTQ) | 88.5% (82.5% antes) |
| KL medio vs bf16 (GPTQ) | 0.111 (0.183 antes) |
| KL mediano | 0.0199 (0.0479 antes) |
| Coincidencia con modelo original (modo think) | 24/24 tokens |
| Coincidencia primer token en japonés (20 preguntas) | 18/20 |
| Media en 10 evaluaciones (NeoHorse-1-4B según su card) | 64.9 frente a 58.9 de Qwen3.5-4B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son de fidelidad de cuantización y rendimiento en NPU.

## Requisitos de hardware

- Hardware objetivo: NPU de Intel Core Ultra (series 1/2 Meteor Lake, Arrow Lake, Lunar Lake; serie 3 Panther Lake), en Windows 11 o Ubuntu 22.04+.
- Memoria: ≈6 GB de memoria operativa tras la carga; encaja en equipos de 16 GB o más, según la card.
- Almacenamiento: descarga de 2.4 GB (repositorio de 4.3 GB).
- Primer arranque con compilación NPU: ≈6 minutos; arranques posteriores ≈20 segundos.
- Despliegue: runtime onw (instalación con PowerShell `install.ps1` en Windows o script `curl | bash` en Ubuntu), más API OpenAI en `http://localhost:8000/v1`; también `onw serve <carpeta>` tras descargar con `hf download`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es específico de onw.
- Latencia/throughput directos: 6.3–6.5 tok/s de generación y ≈132 tok/s de prefill en 1024 tokens en NPU 3720.
- No cabe en GPU convencional ni en inferencia CUDA; el formato XML/bin de onw no es compatible con checkpoints safetensors o GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-onw | 4B (INT4/INT8, formato onw) | No disponible | 6.3–6.5 tok/s en NPU 3720; coincidencia 88.5% top-1 vs bf16 | Apache 2.0 | HF (ryugyosoft), solo NPU con onw |
| TokenRhythm/NeoHorse-1-4B | 4B (bf16) | No disponible | Card reporta media 64.9 en 10 evaluaciones | Apache 2.0 | HF, pesos bf16, requiere GPU/CPU |
| Qwen/Qwen3.5-4B | 4B | No disponible | Media 58.9 en las 10 evaluaciones de la card | Apache 2.0 | HF, base sin fine-tuning de agente |
| Qwen3.5-9B (en la misma NPU) | 9B | No disponible | ≈4 tok/s (1/1.6 del 4B-onw) | No disponible | No disponible en esta info |

## Limitaciones y advertencias

- Solo texto; no soporta visión, audio ni multimodalidad.
- Idiomas limitados a japonés e inglés.
- La longitud de contexto no está publicada en la información; conviene validar el uso con prompts largos antes de producción.
- El formato de pesos es propietario de onw: sin soporte de vLLM, llama.cpp, Ollama, TGI, GGUF ni safetensors. Los pesos requieren descarga con `hf download` o Git LFS; un `git clone` sin LFS no funciona.
- Primer arranque muy lento (≈6 min) por compilación para NPU; la actualización de pesos GPTQ obliga a repetir ese proceso.
- Dependencia de hardware Intel con NPU y de Windows 11 / Ubuntu 22.04+; no ejecuta en GPU CUDA.
- Riesgo de alucinación en conversaciones agénticas; la card solo reporta métricas de fidelidad de cuantización (88.5% top-1, KL 0.111) frente a bf16, no evaluaciones de calidad de respuesta en tareas reales.
- El fine-tuning de agentes y código proviene del modelo base NeoHorse-1-4B; no se documentan datos de entrenamiento ni composición del dataset.
- Licencia Apache 2.0: hereda la licencia de Qwen y NeoHorse-1-4B, sin restricciones adicionales por parte de ryugyosoft; el autor indica que no hay entrenamiento en esta conversión.
- Modelo con 0 likes y 111 descargas en la información, señales de baja validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/NeoHorse-1-4B-onw
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- README en inglés: README_en.md del mismo repositorio
