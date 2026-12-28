# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen

MedGemma 2 26B-A4B-it es la variante de mezcla de expertos (MoE) de la segunda generación de la colección MedGemma de Google, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales de base. Es un modelo multimodal de instrucción (texto e imagen) entrenado específicamente para comprensión de texto médico e interpretación de imágenes clínicas, con aproximadamente 4B de parámetros activos por token sobre un total de 26B y una ventana de contexto de hasta 256K tokens. Su objetivo es pasar de la respuesta pasiva a preguntas a razonamiento clínico multi-paso en flujos de trabajo reales, incluidos despliegues en servidores hospitalarios y nube privada.

Esta ficha corresponde a la cuantización de 6 bits en formato MLX publicada por Xylolabs (21,651 GB), pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en Apple Silicon. El encoder de visión (SigLIP) se mantiene en BF16 sin cuantizar y la cuantización se realizó con un esquema OBS de dos pasadas con reajuste de escala y sesgo.

La relevancia actual radica en que es una de las pocas opciones abiertas de nivel clínico con ventana de 256K tokens y arquitectura MoE eficiente en cómputo (4B activos), lo que permite inferencia local en hardware de gama alta de consumo y despliegue on-premise en entornos sanitarios con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (Gemma 4 26B A4B) |
| Parametros totales | 26B (aproximado, segun model card) |
| Parametros activos | ~4B por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 6 bits (esta build); tambien 3, 4 y 8 bits en el mismo repo |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (vision SigLIP en BF16) |

## Arquitectura y entrenamiento

El modelo sigue el diseño Gemma 4 26B Mixture-of-Experts (A4B) con arquitectura transformer decoder-only, sin modificaciones respecto a la base Gemma 4. Incorpora un encoder visual SigLIP que permanece en BF16 en esta cuantización. El componente LLM se post-entrenó partiendo de Gemma 4 usando datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta médicos y datos FHIR, entre otros. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO.

La cuantización de Xylolabs emplea dos técnicas: preservación del encoder de visión en BF16 sin cuantizar y un proceso OBS (Optimal Brain Surgeon) de dos pasadas con reajuste de escala y sesgo. Esto reduce el peso del modelo a 21,651 GB en 6 bit, frente a los 27,957 GB de la variante de 8 bit.

## Capacidades

- Generación de texto médico y razonamiento clínico multi-paso.
- Comprensión de imágenes médicas (image-text-to-text): el pipeline declarado es multimodal.
- Respuesta a preguntas médicas y análisis de hallazgos de imagen (por ejemplo, hallazgos de neumonía).
- Modo conversacional de múltiples turnos con contexto de hasta 256K tokens.
- Capacidad de razonamiento (la model card describe el paso de "question answering pasivo" a "reasoning-capable models").
- Integración con el procesado de datos FHIR mencionado en el entrenamiento.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Resumen de informes radiológicos: el modelo puede recibir una imagen y generar un resumen estructurado de hallazgos (la propia model card propone el prompt "Summarize key imaging findings for pneumonia"). El contexto de 256K permite incluir historial clínico extenso en la misma consulta.
- Asistente de documentación clínica en hospital: con despliegue on-premise y 4B parámetros activos, puede integrarse en servidores del hospital para transcribir y estructurar notas clínicas sin salida de datos a la nube.
- Triaje y apoyo a la decisión desde imagen médica: combinando encoder SigLIP y razonamiento multi-paso para priorizar casos según hallazgos visibles.
- Formación médica y simulación de casos: generación de preguntas y explicaciones razonadas sobre patologías a partir de texto e imágenes de referencia.
- Búsqueda y consulta sobre registros FHIR: el entrenamiento con datos FHIR facilita la formulación de consultas y la extracción de información estructurada de historiales.
- Despliegue en portátiles Apple Silicon: la build MLX 6-bit permite ejecutar inferencia local en Mac con memoria unificada (21,651 GB de pesos) para desarrolladores e investigadores que trabajan sobre datos sensibles sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones KL fueron retiradas el 2026-12-28 al haberse medido sobre textos de prueba incorrectos.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos de esta build ocupan 21,651 GB, por lo que se necesita al menos ~24 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto.
- GPU Apple Silicon recomendadas: chips con 32 GB o más (M2/M3/M4 Max o Ultra); con 24 GB puede entrar justo pero el contexto largo requiere más memoria.
- No cabe en GPU consumer de 16 GB en esta cuantización de 6 bit; la variante de 4 bit (15,346 GB) o la de 3 bit (12,953 GB) del mismo repo son alternativas para 16 GB.
- Opciones de despliegue: formato MLX, únicamente con `mlx-lm` y `mlx-vlm`; no es compatible con vLLM, llama.cpp, Ollama ni TGI (esas herramientas usan GGUF u otros formatos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B A4B (esta build MLX 6-bit) | 26B totales, ~4B activos | 256K | HAI-DEF Terms of Use | MLX (Apple Silicon) |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | HAI-DEF Terms of Use | Google (multiplataforma) |
| MedGemma 1.5 | no disponible | no disponible | HAI-DEF Terms of Use | Google |
| Xylolabs MLX 4-bit del mismo modelo | 26B totales, ~4B activos | 256K | HAI-DEF Terms of Use | 15,346 GB |

La principal ventaja de esta build frente a las alternativas de menor precisión es la calidad de cuantización a 6 bit (21,651 GB frente a 15,346 GB en 4 bit y 12,953 GB en 3 bit), a costa de mayor consumo de memoria.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico o tratamiento autónomo sin validación y supervisión clínica.
- Sesgos: no disponible en la información proporcionada.
- Riesgo de alucinación en contextos clínicos: inherente a los modelos de lenguaje, con impacto potencial en salud.
- Idiomas soportados no especificados; no se garantiza calidad en castellano.
- Licencia restrictiva: HAI-DEF Terms of Use, con prohibiciones de uso en la sección 3.2 y la Prohibited Use Policy, aplicables a cualquier uso o redistribución.
- Solo compatible con el ecosistema MLX (Apple Silicon); no se puede ejecutar en CUDA ni con herramientas estándar de servidor.
- La versión cuantizada introduce pérdidas respecto al modelo base en BF16; no se han publicado métricas de degradación tras retirar las puntuaciones KL el 2026-12-28.
- El modelo está modificado por Jiyong Youn (hletrd), Xylolabs Inc.; consultar NOTICE.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de presentación: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Repo de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
