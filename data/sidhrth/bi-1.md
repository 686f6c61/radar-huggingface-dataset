# sidhrth/BI-1

## Resumen

BI One (repositorio `sidhrth/BI-1`) es un proyecto de modelos multimodales orientados a dispositivos ("on-device") desarrollado por Have an Idea, que empaqueta dos versiones distintas bajo un mismo repositorio: BI One 1.1 E2B, ajustado sobre `google/gemma-4-E2B-it`, y BI One 1.0, derivado de `Qwen/Qwen3.5-4B`. El objetivo es ofrecer un asistente local para Android con capacidades de texto, visión y audio, con soporte para múltiples idiomas de la India y cinco idiomas globales, además de funciones específicas de la aplicación Better Intelligence (TypeRight, HealthyApp y Neuron).

La versión 1.1 E2B se distribuye en formato LiteRT-LM con cuantización int4 (aproximadamente 3,2 GB) y una ventana de contexto de 2048 tokens, optimizada para reducir el consumo de memoria en dispositivos móviles. El proyecto es relevante porque combina ajuste fino multietapa (SFT de texto, visión y audio, más DPO) con despliegue en el móvil mediante LiteRT-LM, un formato poco habitual frente a GGUF o safetensors en el ecosistema de modelos abiertos.

La licencia declarada es Apache-2.0 y el pipeline es `any-to-any`. El repositorio ocupa 15,3 GB e incluye adaptadores LoRA en BF16, informes de evaluación y artefactos GGUF y LiteRT-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio) derivado de Gemma 4 E2B y Qwen3.5-4B; no se detalla la arquitectura interna exacta |
| Parametros totales | No disponible (el recuento del Hub está sin verificar; no se infiere tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens (BI One 1.1 E2B, LiteRT-LM) |
| Tipos de cuantizacion | int4 (LiteRT-LM `dynamic_wi4b32_afp32` / `dynamic_wi4c_afp32`), int8 para visión y audio (`dynamic_wi8_afp32`), Q4_K_S (GGUF en la versión 1.0), BF16 para el adaptador LoRA |
| Idiomas soportados | Inglés, 10 idiomas de la India (hindi, malayalam, tamil, telugu, kannada, bengalí, maratí, guyaratí, panyabí, urdu) y sus variantes romanizadas, más español, francés, alemán, árabe y portugués |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), GGUF, safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

BI One 1.1 E2B parte de `google/gemma-4-E2B-it` (revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`) y se ajusta mediante un pipeline de cuatro etapas. La primera etapa realiza SFT de texto sobre 23 356 filas de entrenamiento y 922 de validación, cubriendo pulido multilingüe TypeRight, coaching de salud HealthyApp, síntesis citada Neuron, etiquetas think nativas y llamadas a herramientas canónicas con etiquetas `tool_call`. La segunda etapa añade SFT de visión y texto (2 032 filas de entrenamiento, 100 de validación) con el `vision_tower` congelado. La tercera etapa incorpora SFT de audio y habla (1 600 filas de entrenamiento, 100 de validación) usando `google/fleurs` en inglés, hindi, malayalam y tamil, con el `audio_tower` congelado. La cuarta etapa aplica DPO con 1 200 pares de preferencia y 760 filas de pulido de identidad y ecosistema.

La cuantización de la versión LiteRT-LM emplea decodificador de texto `dynamic_wi4b32_afp32`, embedder `dynamic_wi4b32_afp32`, embedder por capa mapeado en memoria `dynamic_wi4c_afp32`, y cuantización int8 para visión y audio. El autor reporta un pico de RSS de 1967,29 MiB en inferencia de texto, 2341,15 MiB con audio y 2702,87 MiB con visión, y un máximo de 2829,11 MiB con caché en disco. La versión 1.0 se mantiene sobre `Qwen/Qwen3.5-4B` en GGUF Q4_K_S y LiteRT-LM int4, sin cambios respecto a su publicación anterior.

## Capacidades

- Generación de texto conversacional con modo de razonamiento nativo mediante etiquetas think.
- Comprensión de imágenes: OCR, gráficos, capturas de pantallas de nutrición y wearables, recibos y documentos.
- Comprensión de audio y reconocimiento de habla en inglés, hindi, malayalam y tamil.
- Llamada a herramientas y funciones con formato canónico `tool_call`.
- Funciones específicas de la aplicación Better Intelligence: TypeRight (diez modos de escritura y pulido), HealthyApp (coaching de salud con JSON de evidencia y avisos de seguridad) y Neuron (síntesis de investigación con citas `[1]`, `[2]`).
- Capacidades multilingües en 16 idiomas, incluidas variantes romanizadas de idiomas de la India.
- Despliegue local en Android con funcionamiento sin conexión tras la descarga del modelo.

## Casos de uso

- Asistente de escritura multilingüe en el móvil: los modos TypeRight (corrección, reescritura, resumen, expansión, cambio de tono, traducción) permiten pulir texto en inglés, diez idiomas de la India y cinco idiomas globales directamente en el dispositivo, sin enviar datos a la nube.
- Coaching de salud con base documental: HealthyApp genera respuestas en JSON de evidencia sobre nutrición, recuperación y seguridad, con avisos de bandera roja y gestión de datos ausentes, adecuado para aplicaciones de bienestar que requieren trazabilidad.
- Síntesis de investigación con citas: Neuron produce resúmenes con referencias numeradas y extracción multimodal de documentos y gráficos, útil para revisión rápida de literatura o informes.
- Accesibilidad para usuarios con discapacidad visual o auditiva: la combinación de OCR, comprensión de gráficos y reconocimiento de voz en cuatro idiomas permite leer documentos e interpretar audio en local.
- Atención al cliente offline en dispositivos sin conectividad: con 2048 tokens de contexto y soporte de llamadas a herramientas, el modelo puede gestionar conversaciones multi-turno breves y consultar funciones locales de la aplicación.
- Procesamiento de recibos y documentos en campo: el OCR y la extracción de datos estructurados permiten digitalizar tickets o formularios en dispositivos Android sin depender de servicios externos.
- Prototipado de agentes locales: el soporte de `tool_call` y razonamiento en varios pasos facilita construir agentes sencillos que invocan funciones del dispositivo (calendario, contactos, archivos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una verificación comparativa frente a `google/gemma-4-E2B-it` ("Head-to-Head Verification"), pero la tabla aparece truncada en la model card y no se ofrecen cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto LiteRT-LM int4 ocupa 3 170 274 944 bytes (aproximadamente 3,02 GiB); el pico de RSS reportado es de 1967,29 MiB en texto, 2341,15 MiB con audio y 2702,87 MiB con visión, y hasta 2829,11 MiB con caché en disco.
- GPU recomendadas: no se especifican modelos de GPU; el despliegue está orientado a SoC móviles Android con aceleración LiteRT-LM (CPU/GPU).
- Cabe en GPU de consumo: no hay datos para GPU de escritorio; el objetivo declarado es ejecución en teléfonos con memoria y almacenamiento suficientes.
- Opciones de despliegue: LiteRT-LM (formato `.litertlm`), GGUF (versión 1.0, Q4_K_S) y la aplicación Better Intelligence para Android.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BI One 1.1 E2B | No disponible | 2048 | Apache-2.0 | LiteRT-LM, GGUF, LoRA BF16 | Ajuste multimodal sobre Gemma 4 E2B, orientado a móvil |
| `google/gemma-4-E2B-it` | No disponible | No disponible | Apache-2.0 | Hugging Face | Modelo base de la versión 1.1 |
| `Qwen/Qwen3.5-4B` | No disponible | No disponible | No disponible | Hugging Face | Modelo base de la versión 1.0 |
| Qwen3.5-4B GGUF Q4_K_S (BI One 1.0) | No disponible | No disponible | Apache-2.0 | GGUF, LiteRT-LM | Versión anterior del proyecto |

Los datos de parámetros y contexto de los modelos base no están disponibles en la información proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Ventana de contexto reducida (2048 tokens), insuficiente para documentos largos o conversaciones extensas.
- El recuento de parámetros del Hub está sin verificar; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- La model card está parcialmente truncada y no incluye resultados completos de benchmarks ni detalles de sesgos.
- El ajuste de visión y audio congela los torres correspondientes, lo que puede limitar la adaptación a dominios visuales o acústicos muy específicos.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene verificar las licencias de los modelos base y de los conjuntos de datos empleados (por ejemplo, `google/fleurs` con CC-BY-4.0).
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en tareas de síntesis citada y coaching de salud; el autor declara mecanismos de seguridad, pero no se aportan métricas de fiabilidad.
- El despliegue está pensado para Android mediante LiteRT-LM; el soporte en otros entornos (servidores, GPU de escritorio) no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sidhrth/BI-1
- Modelo base 1.1: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base 1.0: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicación Better Intelligence en Google Play: https://play.google.com/store/apps/details?id=com.aistudio.betterintelligence.mobile
- Sitio web de Have an Idea: https://haveanidea.co/
- Conjunto de datos de habla: https://huggingface.co/datasets/google/fleurs
