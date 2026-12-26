# sidhrth/BI-1

## Resumen

BI One (`sidhrth/BI-1`) es una familia de modelos multimodales «any-to-any» orientada a ejecución local en dispositivos (`on-device`), publicada por el desarrollador independiente **Have an Idea** (cuenta de Hugging Face `sidhrth`). El repositorio agrupa dos releases diferenciados: **BI One 1.1 E2B**, ajustado sobre `google/gemma-4-E2B-it` y distribuido en formato LiteRT-LM (`BI-One-1.1-E2B-int4.litertlm`, 3.023,4 MiB) con soporte de texto, visión y audio; y **BI One 1.0**, derivado de `Qwen/Qwen3.5-4B` y disponible tanto en LiteRT-LM como en GGUF (`BI-One-1.0-Q4_K_S.gguf`).

El modelo está diseñado para su integración en la aplicación Android **Better Intelligence**, que funciona sin conexión una vez descargado el archivo del modelo. Además del chat conversacional, el ajuste cubre tareas verticales concretas: pulido multilingüe (TypeRight, 10 modos de escritura en 24 idiomas), coaching de salud con datos estructurados (HealthyApp) y síntesis de investigación con citas (Neuron), junto con razonamiento nativo (etiquetas think) y llamadas a herramientas canónicas.

Su relevancia radica en la combinación de multimodalidad completa (texto, imagen y audio) en un artefacto de unos 3 GB pensado para memoria de móvil, con cifras de consumo verificadas por el autor (RSS pico de 1.967,29 MiB en texto y hasta 2.702,87 MiB en visión) y licencia Apache-2.0. La ventana de contexto es reducida (2.048 tokens), lo que acota sus usos a interacciones cortas y tareas de una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de `google/gemma-4-E2B-it` (v1.1) y `Qwen/Qwen3.5-4B` (v1.0); multimodal con torres de visión y audio; ajuste mediante LoRA BF16 (r=32) y DPO |
| Parametros totales | No disponible (el recuento del hub no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens (verificado en LiteRT-LM CPU/GPU para la variante 1.1 E2B) |
| Tipos de cuantizacion | `dynamic_wi4b32_afp32` (decodificador de texto y embedder), `dynamic_wi4c_afp32` (embedder por capas, mmap), `dynamic_wi8_afp32` (visión y audio), `Q4_K_S` (GGUF en la variante 1.0), int4 |
| Idiomas soportados | 24 idiomas: inglés, 10 lenguas de la India (hindi, malayalam, tamil, telugu, kannada, bengala, maratí, guyaratí, panyabí, urdu) y sus variantes romanizadas, más español, francés, alemán, árabe y portugués |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), GGUF, safetensors (adapter BF16 en el repositorio) |

## Arquitectura y entrenamiento

BI One 1.1 E2B parte de `google/gemma-4-E2B-it` (revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`) y añade adaptadores LoRA nativos en BF16 con rango 32, manteniendo congeladas las torres de visión y audio durante el ajuste. El pipeline de entrenamiento declarado tiene cuatro etapas:

1. **Etapa 1 (SFT de texto del ecosistema y BID):** 23.356 filas de entrenamiento y 922 de validación, procedentes de splits redistribuibles de BID v1.0, pulido multilingüe TypeRight, coaching saludable anclado en JSON de evidencia, síntesis con citas de Neuron, razonamiento nativo con etiquetas think y llamadas a herramientas canónicas, más identidad BI en 24 idiomas.
2. **Etapa 2 (SFT visión+texto):** 2.032 filas de entrenamiento y 100 de validación, con razonamiento visual, capturas sintéticas de salud, nutrición y wearables, más OCR, gráficas y preguntas visuales en lenguas índicas.
3. **Etapa 3 (SFT de audio):** 1.600 filas de entrenamiento y 100 de validación a partir de `google/fleurs` bajo CC-BY-4.0, en inglés, hindi, malayalam y tamil, con WAV mono de 16 kHz.
4. **Etapa 4 (DPO y pulido de identidad):** 1.200 pares DPO y 760 filas de pulido, orientadas a rechazos anclados en evidencia, corrección de texto sin traducción implícita, guías de seguridad con banderas rojas y salida JSON estricta.

BI One 1.0 se conserva sin cambios como release previo derivado de `Qwen/Qwen3.5-4B`, con variantes LiteRT-LM y GGUF. El despliegue en dispositivo se realiza con `litert_lm.Engine` y memoria mapeada (`mmap`) sobre el embedder por capas; el autor documenta un pico de RSS de 1.967,29 MiB en modo texto, 2.341,15 MiB con audio y 2.702,87 MiB con visión, y 2.829,11 MiB con caché de disco desde la CLI.

## Capacidades

- Generación de texto conversacional y razonamiento nativo, con etiquetas think para modo de pensamiento.
- Comprensión de imagen: OCR, lectura de gráficas, pantallas de nutrición y wearables, recibos y documentos.
- Comprensión de audio y reconocimiento de voz en inglés, hindi, malayalam y tamil (16 kHz mono).
- Capacidades «any-to-any»: combinaciones de entrada y salida exponentes de texto, imagen y audio según la pipeline declarada.
- Llamada a herramientas y funciones mediante formato canónico `call:...`, con soporte de agentes y razonamiento de varios pasos.
- Pulido de escritura TypeRight en 10 modos (`PROOFREAD`, `REWRITE`, `SHORTEN`, `EXPAND`, `TONE_PROFESSIONAL`, `TONE_CASUAL`, `TRANSLATE_FIX`, `FIX_GRAMMAR`, `FIX_SPELLING`, `CLARIFY`).
- Síntesis de investigación con citas numéricas (`[1]`, `[2]`) y resumen de documentos.
- Salida JSON estricta para coaching de salud con 13 intenciones de bienestar, nutrición, recuperación y seguridad, con reglas de bandera roja y datos ausentes.
- Multilingüismo en 24 idiomas, incluidas transliteraciones romanizadas tipo Hinglish, Manglish o Tanglish.

## Casos de uso

- **Chat offline en Android:** la aplicación Better Intelligence carga `BI-One-1.1-E2B-int4.litertlm` (3,0 GiB) y permite conversación local con modo avión activado, sin depender de la nube; es adecuado por su tamaño reducido y su RSS pico verificado por debajo de 2,9 GiB.
- **Asistente de escritura multilingüe:** los 10 modos TypeRight permiten corregir gramática, ortografía, tono o traducir y corregir textos en inglés, 10 lenguas de la India y variantes romanizadas, en una sola pasada y sin salida de red.
- **Digitalización de documentos con OCR:** el modelo procesa recibos, documentos y gráficas directamente en el dispositivo usando la torre de visión cuantizada en `dynamic_wi8_afp32`, útil en entornos sin conexión o con requisitos de privacidad.
- **Accesibilidad por voz:** la entrada de audio en inglés, hindi, malayalam y tamil permite transcribir y comprender dictado de voz en móvil para usuarios que prefieren hablar antes que escribir.
- **Coaching de salud estructurado:** la integración HealthyApp exige salida JSON estricta sobre 13 intenciones de bienestar y nutrición, con reglas de seguridad para banderas rojas, lo que permite mostrar tarjetas y resúmenes deterministas en la interfaz.
- **Resumen de literatura con trazabilidad:** la funcionalidad Neuron genera síntesis con citas numeradas y extracción multimodal de gráficas, adecuada para revisar documentos largos troceados en fragmentos de hasta 2.048 tokens.
- **Agente local con llamadas a herramientas:** el formato `call:...` permite encadenar consultas a calendario, notas o APIs locales en varios pasos, útil en asistentes personales sin backend.
- **Atención al cliente de bajo coste en lenguas regionales:** con cobertura de hindi, malayalam, tamil, telugu, kannada, bengala, maratí, guyaratí, panyabí y urdu, resulta apto para desplegar asistencia de primer nivel en mercados de la India.

## Benchmarks y rendimiento

El repositorio declara `reports/1.1-E2B/` con informes de evaluación (comparativa BF16 de línea base frente a BI 1.1, entrenamiento y verificación en LiteRT-LM), pero no se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| Evaluación BF16 base frente a BI 1.1 | Informe disponible en `reports/1.1-E2B/`, sin cifras en la información proporcionada |
| MMLU / HumanEval / GSM8K | No disponible |

## Requisitos de hardware

- **VRAM/RAM estimada:** el artefacto 1.1 E2B ocupa 3.023,4 MiB (3,17 GB); el pico de RSS medido con `litert_lm.Engine` es de 1.967,29 MiB en texto, 2.341,15 MiB con audio y 2.702,87 MiB con visión; con caché de disco desde la CLI alcanza 2.829,11 MiB (2.463,96 MiB en texto).
- **GPU recomendadas:** no se especifican modelos concretos en la información proporcionada; el runtime LiteRT-LM admite CPU y GPU en el dispositivo.
- **Cabe en GPU de consumo:** el tamaño de artefacto de 3,0 GiB permite, en principio, ejecución en GPU de consumo con 6-8 GB de memoria, si bien el diseño y las mediciones publicadas corresponden a móviles, no a tarjetas de escritorio.
- **Opciones de despliegue:** `litert_lm.Engine` (CPU/GPU), CLI de LiteRT-LM con `--cache disk`, importación mediante la aplicación Android Better Intelligence y, para la variante 1.0, GGUF (compatible con runtimes que carguen cuantización `Q4_K_S`).
- **Latencia y throughput:** no disponible; el autor solo publica consumos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BI One 1.1 E2B | No disponible (base Gemma 4 E2B) | 2.048 | Texto, visión, audio | Apache-2.0 | LiteRT-LM, adapter BF16 |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| BI One 1.0 | No disponible (base Qwen3.5-4B) | No disponible | No disponible | Apache-2.0 | LiteRT-LM, GGUF `Q4_K_S` |

La comparación con alternativas de terceros (por ejemplo, otros modelos multimodales pequeños para móvil) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Ventana de contexto corta:** 2.048 tokens limitan la conversación multi-turno prolongada y el procesamiento de documentos largos, que deben trocearse.
- **Cuantización agresiva:** los artefactos distribuidos usan pesos de 4 y 8 bits (`dynamic_wi4b32_afp32`, `dynamic_wi8_afp32`), lo que introduce pérdida de precisión frente a los adaptadores BF16 originales.
- **Conjuntos de ajuste pequeños:** las etapas de visión (2.032 filas) y audio (1.600 filas) son reducidas, por lo que el rendimiento fuera de los dominios entrenados (salud, nutrición, wearables, OCR general) puede degradarse.
- **Audio restringido:** el reconocimiento de voz cubre solo inglés, hindi, malayalam y tamil, aunque el texto admita 24 idiomas.
- **Riesgo de alucinación:** los informes DPO apuntan a rechazos anclados en evidencia, pero no se publican tasas de alucinación ni evaluaciones de fiabilidad factual.
- **Uso comercial:** la licencia Apache-2.0 permite uso comercial, pero debe contrastarse con los términos de los modelos base (`google/gemma-4-E2B-it` y `Qwen/Qwen3.5-4B`), que el autor identifica como Apache-2.0.
- **Metadatos inconsistentes:** la etiqueta `language` del hub lista solo inglés, malayalam, tamil y hindi, mientras que la model card declara 24 idiomas; conviene verificar el soporte real por idioma antes de producción.
- **Recuento de parámetros no verificado:** el hub advierte explícitamente de que el número de parámetros no está verificado, por lo que no deben inferirse tamaños de pesos ni VRAM a partir de él.
- **Madurez del proyecto:** 0 «likes», autor individual y fechas de creación en noviembre de 2026; el soporte y la continuidad del mantenimiento no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sidhrth/BI-1
- Aplicación Better Intelligence para Android: https://play.google.com/store/apps/details?id=com.aistudio.betterintelligence.mobile
- Sitio web de Have an Idea: https://haveanidea.co/
- Modelo base BI One 1.1: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base BI One 1.0: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de audio FLEURS: `google/fleurs` (CC-BY-4.0)
