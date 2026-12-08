# OpenFormosa/barbet-1b-structured-sft

## Resumen

Barbet 1B Structured SFT es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Barbet 1B, desarrollado por OpenFormosa. El modelo está diseñado como columna vertebral de texto ("text backbone") para sistemas de ASR, TTS, OCR y traducción automática, donde procesa candidatos y produce respuestas estructuradas en formato JSON con campos como decisión, evidencia y confianza. No es un modelo de chat general: su propósito es servir de base textual para pipelines multimodales posteriores.

La arquitectura es un transformer híbrido de atención y Mamba con 29 capas, 1.118.799.096 parámetros y una ventana de contexto configurada de hasta 1.048.576 tokens. El entrenamiento se realizó sobre 1.490.165.039 tokens de entrada (de los cuales 225.601.357 tokens de respuesta del asistente participaron en la pérdida), cubriendo 51 familias de tareas y cuatro formatos de salida estructurada. La licencia es Apache-2.0.

Su relevancia actual radica en que demuestra una mejora drástica en tareas estructuradas sintéticas (NLL de 1.6-1.7 a 0.0024-0.0029), pero también un deterioro medible en capacidades generales de código (-27,4 %) y matemáticas (-16,2 %). Es, por tanto, un modelo especializado cuyo valor depende de integrarse en un pipeline concreto y continuar el entrenamiento con datos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido atención/Mamba, 29 capas |
| Parámetros totales | 1.118.799.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (límite de configuración); muestra de entrenamiento más larga: 168.442 tokens |
| Tipos de cuantización | BF16 para la mayoría de pesos; 336 parámetros Mamba en FP32 (cargador de precisión conservada incluido) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (pesos SFT, código y documentación); componentes de terceros y dataset completo con sus propias condiciones |
| Formato de pesos | safetensors (repo de 2,2 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Barbet 1B: un transformer híbrido que combina capas de atención con capas Mamba, con 29 capas en total. Esta combinación busca eficiencia en secuencias largas, aunque la model card no detalla la proporción exacta entre atención y Mamba ni la dimensión oculta o número de cabezas. El cargador incluido mantiene 336 parámetros Mamba en FP32 y el resto en BF16; se advierte explícitamente de no aplicar `.half()` ni `.bfloat16()` al modelo completo.

El SFT se ejecutó durante una época sobre las 980.000 muestras de entrenamiento del dataset `voidful/barbet-sft`, con 8 GPUs, pesos maestros FP32, estados AdamW, autocast BF16, learning rate máximo de 1e-5, warmup del 3 % y decaimiento coseno hasta el 10 % del pico, con batch efectivo de 128 muestras. Los datos son exclusivamente textuales, sintéticos y deterministas, con 51 familias de tareas y cuatro formatos estructurados. La partición train/validation/test se hizo por grupo de origen y prompt completo, sin solapamiento entre splits. Se añadió una plantilla de chat usando marcadores de rol ya presentes en el tokenizer (`<|system|>`, `<|user_channel|>`, `<|assistant_channel|>`, cierre `</s>`), sin modificar el vocabulario. No se menciona RLHF ni DPO; es SFT puro.

## Capacidades

- Generación de texto estructurado en JSON para tareas de ASR, TTS, OCR y traducción: decisión, evidencia, confianza y puntuación de calidad.
- Procesamiento de candidatos de transcripción ASR (selección y corrección de hipótesis).
- Lectura y juicio de contenido para TTS (cómo debe pronunciarse un texto y qué contenido transmitir).
- Procesamiento de candidatos de texto OCR.
- Juicio de candidatos de traducción y postedición.
- Extracción de campos y números en contextos controlados (probado hasta 128K tokens con resultados limitados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a chino e inglés; evaluación general incluye japonés, coreano y multilingüe solo como holdout de medición.
- Modo thinking, visión o audio: no disponible (solo texto; audio e imagen requieren codificadores/decodificadores externos).

## Casos de uso

- Backbone de texto para pipelines ASR: el modelo recibe las hipótesis de un reconocedor y produce una decisión estructurada con evidencia y confianza; su NLL de 0,0029 en ASR y 100 % de formato parseable lo hacen adecuado como etapa de selección y corrección de candidatos.
- Postedición de traducción automática: integrado tras un motor MT, selecciona y corrige la mejor candidata; el 40,6 % de exact match canónico en MT y el 100 % de acierto en el campo de decisión lo sitúan como filtro previo a revisión humana.
- Normalización de texto para TTS: determina la lectura correcta de textos antes de la síntesis, con 59,4 % de exact match canónico en el conjunto de prueba sintético.
- Limpieza de salida OCR: evalúa y corrige candidatos de reconocimiento óptico antes de almacenarlos en un sistema documental; 60,0 % de exact match canónico en la prueba.
- Generación de datos estructurados de validación: al producir JSON parseable en el 100 % de los casos probados, sirve para construir conjuntos de evaluación y anotación en pipelines internos.
- Extracción controlada en documentos largos: con prompts de hasta 128K tokens puede localizar números o campos en documentos extensos, aunque los resultados de la prueba propia muestran que solo funciona de forma fiable cerca del final del contexto.
- Base para SFT específico de dominio: al ser un modelo de 1B con licencia Apache-2.0 y cargador propio, es viable continuar su entrenamiento con datos reales de una organización antes de desplegarlo en producción.

## Benchmarks y rendimiento

Resultados de la model card sobre el test fijo del dataset sintético (NLL más bajo es mejor; exact match canónico exige coincidencia de todo el objeto de respuesta):

| Categoría | Base NLL | SFT NLL | Base exact | SFT exact | SFT formato parseable | Generaciones |
|---|---:|---:|---:|---:|---:|---:|
| ASR | 1,6994 | 0,0029 | 0,0 % | 56,2 % | 100,0 % | 48 |
| TTS | 1,6405 | 0,0027 | 0,0 % | 59,4 % | 100,0 % | 32 |
| OCR | 1,6231 | 0,0026 | 0,0 % | 60,0 % | 100,0 % | 40 |
| MT | 1,5686 | 0,0024 | 0,0 % | 40,6 % | 100,0 % | 32 |

Coincidencia por campo (decisión y lista de evidencia):

| Categoría | Base decisión | SFT decisión | Base evidencia | SFT evidencia |
|---|---:|---:|---:|---:|
| ASR | 0/48 (0,0 %) | 48/48 (100,0 %) | 0/48 (0,0 %) | 48/48 (100,0 %) |
| TTS | 0/32 (0,0 %) | 32/32 (100,0 %) | 0/32 (0,0 %) | 32/32 (100,0 %) |
| OCR | 0/40 (0,0 %) | 40/40 (100,0 %) | 0/40 (0,0 %) | 40/40 (100,0 %) |
| MT | 0/32 (0,0 %) | 32/32 (100,0 %) | 0/32 (0,0 %) | 32/32 (100,0 %) |

Capacidad general de texto (BPB, menor es mejor; variación positiva indica retroceso):

| Categoría | Base BPB | SFT BPB | Variación relativa |
|---|---:|---:|---:|
| Chino tradicional y simplificado | 1,1399 | 1,1756 | +3,13 % |
| Matemáticas | 0,6890 | 0,8007 | +16,21 % |
| Japonés y coreano | 0,9680 | 0,9833 | +1,58 % |
| Inglés general | 0,8615 | 0,8727 | +1,30 % |
| Código | 0,7154 | 0,9111 | +27,36 % |
| Multilingüe | 1,1374 | 1,1679 | +2,69 % |

Prueba de instrucciones libres (16 preguntas nuevas, coincidencia literal): 0/16 tanto en base como en SFT. Prueba de extracción en contexto largo: 0/4 exact en 8.192 tokens y 0/4 en 131.072 tokens; NLL de respuesta 0,0046 y 2,1821 respectivamente.

## Requisitos de hardware

- VRAM estimada: con 1.118.799.096 parámetros en BF16, los pesos ocupan aproximadamente 2,24 GB; sumando activaciones y caché KV para contextos largos, se recomienda un mínimo de 8-12 GB de VRAM para inferencia práctica.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) para uso en BF16; A100 o H100 para lotes grandes o prompts de 128K-1M tokens.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más, dado el tamaño reducido del modelo.
- Opciones de despliegue: el modelo requiere el cargador propio `load_barbet` incluido en el repo y `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La instalación exige `torch==2.11.0` y compilación de extensiones nativas con `--no-build-isolation`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| Barbet 1B Structured SFT | 1.118.799.096 | 1.048.576 (config.) | Apache-2.0 | SFT especializado en salidas estructuradas ASR/TTS/OCR/MT |
| Barbet 1B (base) | ~1.118.799.096 | 1.048.576 (config.) | no disponible (acceso controlado) | Modelo base sin SFT; referencia de comparación en la propia model card |
| Alternativas de 1B para texto general | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la única comparación documentada es contra el modelo base Barbet 1B.

## Limitaciones y advertencias

- Las mejoras medidas se limitan al formato de petición estructurado del dataset sintético; no se trasladan a instrucciones libres (0/16 en la prueba propia).
- Retroceso en capacidades generales: código -27,36 % y matemáticas -16,21 % en BPB respecto al base.
- El campo de confianza proviene de un prior sintético y no debe interpretarse como probabilidad calibrada.
- La extracción en contexto largo no es fiable: en 128K tokens solo acertó en posiciones cercanas al final y con continuaciones espurias.
- Los datos de entrenamiento son sintéticos y deterministas; la distribución de errores reales puede diferir sustancialmente y requiere evaluación y adaptación adicionales.
- Solo texto: no procesa audio ni imagen sin codificadores externos, y no genera voz.
- Idiomas limitados a chino e inglés; el rendimiento en otros idiomas no está validado.
- La arquitectura híbrida atención/Mamba y el cargador personalizado implican que las herramientas estándar (vLLM, llama.cpp) pueden no funcionar sin adaptación.
- El modelo base original está en un repositorio de acceso controlado; solo se publica esta versión SFT.
- Licencia Apache-2.0 para pesos y código, pero el dataset completo y componentes de terceros conservan sus propias condiciones; revisar LICENSE y NOTICE.md antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenFormosa/barbet-1b-structured-sft
- Repositorio GitHub: https://github.com/voidful/barbet-structured-sft
- Sitio de documentación (chino): https://voidful.github.io/barbet-structured-sft/zh.html
- Model card en inglés: https://huggingface.co/OpenFormosa/barbet-1b-structured-sft/blob/main/README.en.md
- Dataset de entrenamiento: https://huggingface.co/datasets/voidful/barbet-sft
- Modelo base (revisión fijada): https://huggingface.co/OpenFormosa/barbet-1b-base/tree/pre-sft-20260916
- Documentación de inferencia: https://github.com/voidful/barbet-structured-sft/blob/main/docs/usage.md
- Configuración de entrenamiento: https://github.com/voidful/barbet-structured-sft/tree/main/training
