# sidhrth/BI-1

## Resumen

BI One es una familia de modelos multimodales desarrollada por "Have an Idea" bajo el paraguas de su plataforma Better Intelligence, orientada a inferencia completamente offline en dispositivos. El repositorio `sidhrth/BI-1` aloja dos versiones: BI One 1.1 E2B, construida sobre `google/gemma-4-E2B-it` y con capacidades de texto, visión y audio (EN/ML/TA/HI), y BI One 1.0, un ajuste fino de `Qwen/Qwen3.5-4B` con perfil de razonamiento configurable y soporte de function calling.

Ambas versiones priorizan el despliegue en hardware modesto: BI One 1.1 E2B se distribuye como `.litertlm` cuantizado en INT4 con un pico de memoria verificado de 3020,30 MiB, mientras que BI One 1.0 ofrece un GGUF `Q4_K_S` de 2,97 GiB estimados en RAM y un paquete LiteRT-LM INT4 de 2,22 GiB. El modelo reporta 4.205.751.296 parámetros totales en safetensors y un tamaño de repositorio de 11,9 GB.

La relevancia actual reside en su propuesta "any-to-any" sobre runtimes móviles (LiteRT-LM y llama.cpp), con contexto de 4096 tokens en la variante E2B y 2048 en la variante Qwen, y licencia Apache-2.0 que facilita su integración comercial en aplicaciones de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio) sobre Gemma 4 E2B (1.1) y Qwen3.5-4B (1.0); no se detalla la arquitectura interna |
| Parametros totales | 4.205.751.296 (safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (BI One 1.1 E2B); 2048 tokens dinámicos (BI One 1.0 LiteRT-LM) |
| Tipos de cuantizacion | INT4 blockwise `dynamic_wi4b32_afp32` (capas 30-31 en `dynamic_wi8_afp32`), visión y audio en `dynamic_wi8_afp32`; GGUF `Q4_K_S`; NF4 QLoRA en entrenamiento |
| Idiomas soportados | Inglés (en), malabar (ml), tamil (ta), hindi (hi); multilingüe heredado de Qwen3.5 en la versión 1.0 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (`Q4_K_S`), LiteRT-LM (`.litertlm` INT4), adaptador LoRA BF16 |

## Arquitectura y entrenamiento

BI One 1.1 E2B parte de `google/gemma-4-E2B-it` y se entrena en cuatro etapas: SFT de texto curado con remapeo a los canales nativos de pensamiento (`<|channel>thought`) y llamadas canónicas de herramientas (`<|tool_call>call:...`); SFT de visión y texto con el `vision_tower` congelado, imágenes redimensionadas a un máximo de 1024 px y datos sintéticos de OCR, recibos, gráficos y escritura índica; SFT de audio con `google/fleurs` (CC-BY-4.0) en inglés, hindi, malabar y tamil a 16 kHz mono con el `audio_tower` congelado; y una etapa final de DPO más pulido de identidad y anclas para rechazos fundamentados y JSON/tools estrictos.

BI One 1.0 se ajustó con QLoRA de 4 bits NF4 sobre el BI Intelligence Dataset (BID v1.0), con 25.000 ejemplos de entrenamiento, 1.575 de validación y 1.575 de test repartidos en 9 categorías de capacidad y 15.487.080 tokens de entrenamiento según el tokenizador de Qwen3.5-4B. Cubre razonamiento avanzado, matemáticas y ciencia, código, function calling, tareas multilingües EN/ML/TA/HI, síntesis fundamentada en evidencias y fiabilidad/abstención. No se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional con identidad propia ("BI One 1.1") y respuestas ancladas.
- Razonamiento multi-paso con modo de pensamiento nativo en 1.1 (`<|channel>thought`) y perfiles FAST/BALANCED/DEEP en 1.0 (``).
- Visión: OCR, lectura de gráficos, documentos, recibos y layouts geométricos (1.1).
- Audio: reconocimiento y comprensión de habla en inglés, hindi, malabar y tamil (1.1).
- Function calling / tool calling canónico con salida JSON estricta.
- Matemáticas, ciencia y generación de código.
- Multilingüe en EN/ML/TA/HI, con herencia multilingüe de Qwen3.5 en la versión 1.0.
- Síntesis fundamentada en evidencias y abstención ante información insuficiente.
- Ejecución offline en dispositivo mediante LiteRT-LM y llama.cpp.

## Casos de uso

- Asistente móvil offline: BI One 1.1 E2B cabe en un pico de 3020,30 MiB de RSS y permite conversaciones multi-turno de hasta 4096 tokens sin conexión, adecuado para apps de productividad en dispositivos de gama media.
- Digitalización de recibos y documentos: el modelo lee texto, tablas y footers en imágenes de hasta 1024 px, lo que permite extraer campos estructurados en aplicaciones de contabilidad o gastos.
- Transcripción y comprensión de audio multilingüe: con soporte de inglés, hindi, malabar y tamil sobre FLEURS, sirve para notas de voz o atención al cliente en esos idiomas sin enviar audio a la nube.
- Automatización con herramientas: el tool calling canónico y el JSON estricto permiten encadenar llamadas a APIs locales (calendario, ficheros, bases de datos) en agentes de escritorio.
- Tutor de matemáticas y ciencia: el perfil DEEP de BI One 1.0 activa razonamiento explícito para problemas de varios pasos y constraints, útil en apps educativas.
- Generación de código en entornos aislados: BI One 1.0 con GGUF `Q4_K_S` (2,97 GiB) puede ejecutarse en portátiles para autocompletado y explicación de código sin conexión.
- Filtrado y abstención en producción: la etapa de DPO y las tareas de fiabilidad permiten construir respuestas con rechazo fundamentado cuando falta evidencia, reduciendo alucinaciones en dominios regulados.
- Asistencia multilingüe en India: cobertura EN/ML/TA/HI para atención al cliente y traducción en despliegues de borde.

## Benchmarks y rendimiento

| Checkpoint | Identidad | Suite BI no-identidad (Texto / Pensamiento / Tools / Visión / Audio) | Global | Memoria pico |
|---|---:|---:|---:|---:|
| `google/gemma-4-E2B-it` stock (BF16) | 0/2 | 19/22 | 19/24 | 9,587 GB VRAM |
| BI One 1.1 E2B (BF16 fusionado) | 2/2 | 20/22 | 22/24 | 9,587 GB VRAM |
| BI One 1.1 E2B (LiteRT-LM CPU, `--cache disk`) | 2/2 | 100% (21/21) | 21/21 | 3020,30 MiB RSS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,587 GB en BF16 para BI One 1.1 E2B; el paquete INT4 `.litertlm` de 3021,0 MiB requiere 3020,30 MiB de RSS en CPU con `--cache disk`.
- BI One 1.0: GGUF `Q4_K_S` de 2.708.804.416 bytes con 2.969 MiB estimados en RAM a 2048 de contexto; LiteRT-LM INT4 de 2,22 GiB.
- GPU recomendadas: no disponible de forma explícita; los runtimes objetivo son CPU/GPU en LiteRT-LM y llama.cpp.
- Cabe en GPU de consumo: sí, por los tamaños indicados (por debajo de 4 GB en cuantización INT4/Q4), aunque no se especifican modelos concretos.
- Opciones de despliegue: `litert-lm >= 0.20.0`, `llama.cpp v0.8.0`, GGUF y `.litertlm`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BI One 1.1 E2B | 4.205.751.296 (repo) | 4096 | Texto, visión, audio | Apache-2.0 | Hugging Face, LiteRT-LM |
| BI One 1.0 (Qwen3.5-4B) | ~4B (base) | 2048 (LiteRT-LM) | Texto | Apache-2.0 | Hugging Face, GGUF y LiteRT-LM |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Texto, visión, audio | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` | ~4B | no disponible | Texto | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo adicionales fuera de la suite interna del autor.

## Limitaciones y advertencias

- Los benchmarks publicados son una suite interna del autor (24 comprobaciones), no estándares de la industria; no deben extrapolarse a MMLU o HumanEval.
- Contexto limitado: 4096 tokens en 1.1 E2B y 2048 en 1.0 LiteRT-LM, insuficiente para documentos largos.
- Cobertura lingüística reducida a EN/ML/TA/HI; el rendimiento fuera de esos idiomas no está verificado.
- Riesgo de alucinación inherente a modelos de 4B, mitigado parcialmente por DPO y tareas de abstención, pero no eliminado.
- No se documentan sesgos específicos ni evaluaciones de seguridad independientes.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones de los modelos base (`gemma-4-E2B-it` y `Qwen3.5-4B`), que deben revisarse por separado.
- El adaptador LoRA BF16 y los informes de entrenamiento se distribuyen en el repo, pero no hay garantías de reproducibilidad de las etapas de datos sintéticos.
- Uso previsto en dispositivo; el rendimiento en servidor con vLLM o TGI no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sidhrth/BI-1
- Modelo base BI One 1.1: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base BI One 1.0: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de audio FLEURS: https://huggingface.co/datasets/google/fleurs
- Runtime LiteRT-LM: no disponible enlace directo en la información proporcionada
- llama.cpp: no disponible enlace directo en la información proporcionada
