# sidhrth/BI-One-1.2-E2B

## Resumen

BI One 1.2 E2B es un modelo multimodal any-to-any desarrollado por Have an Idea (Better Intelligence), un ajuste fino (LoRA) del modelo base `google/gemma-4-E2B-it` de Google. Está orientado a inferencia en dispositivo (on-device), concretamente en Android mediante LiteRT-LM, y combina texto, visión y audio con un modo de razonamiento nativo (etiquetas think). Su pipeline declarado es `any-to-any` y su artefacto principal es un paquete `int4` de LiteRT-LM de 2.967.568.384 bytes (aproximadamente 2,83 GiB) con una ventana de contexto de 2048 tokens.

La relevancia del modelo radica en su entrenamiento específico para contratos de aplicación reales: paquetes JSON de evidencia, citación estricta de pasajes (`Passage [1]`, selector y verificador `0..N`), calibración de respuestas parciales y multi-parte, defensa frente a inyección de prompt en páginas web no confiables, planificación de consultas de búsqueda y bloques de actualización/olvido de memoria local. Según la model card, el ajuste se realizó con una LoRA nueva (`r=32`, `alpha=64`, `dropout=0.05`, `lr=5e-5`, 1 epoch, batch efectivo 32) sobre el modelo base, con enmascarado de pérdida estricto solo en turnos del asistente (`18,01%` de tokens supervisados).

El modelo se publica bajo licencia Apache-2.0 y declara soporte para 16 idiomas, incluyendo español, además de varias lenguas de la India (hindi, malabar, tamil, telugu, kannada, bengala, maratí, guyaratí, panyabí y urdu), árabe, francés, alemán y portugués. El repositorio tiene 3,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base `google/gemma-4-E2B-it`; no se detalla en la model card) |
| Parametros totales | No disponible (la nomenclatura E2B del modelo base sugiere el orden de 2.000 millones, pero no se confirma en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens (segun el artefacto LiteRT-LM) |
| Tipos de cuantizacion | INT4 (`dynamic_wi4b32_afp32` para decodificador de texto y token embedder; `dynamic_wi4c_afp32` para embedder por capa con mmap) |
| Idiomas soportados | en, hi, ml, ta, te, kn, bn, mr, gu, pa, ur, es, fr, de, ar, pt (16 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors (adaptador LoRA); el artefacto principal es `BI-One-1.2-E2B-int4.litertlm` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it` más allá de identificarlo como modelo multimodal con soporte de texto, visión y audio. El ajuste publicado es un adaptador LoRA nuevo entrenado desde el modelo base, no una continuación del ajuste anterior BI One 1.1 E2B. La configuración declarada es `r=32`, `alpha=64`, `dropout=0.05`, tasa de aprendizaje `5e-5`, 1 epoch y batch efectivo de 32, con enmascarado de pérdida estricto en turnos del asistente (18,01% de tokens supervisados) para evitar la dilución de prompt que, según el autor, causaba olvido severo en negativos difíciles y en tool calling en la versión 1.1.

Los datos de entrenamiento provienen de conjuntos con licencias verificadas: `hotpotqa/hotpot_qa`, `rajpurkar/squad_v2` y `ucinlp/drop` (cc-by-sa-4.0), `openai/gsm8k` (mit), `allenai/tulu-3-sft-personas-instruction-following` (odc-by), `HuggingFaceH4/ultrachat_200k` (mit) y `glaiveai/glaive-function-calling-v2` (apache-2.0), todos ellos solo con split de entrenamiento, más datos propietarios `bi11_ecosystem` y `bi12_synthetic` (sintéticos con entidades ficticias). El autor declara una auditoría de contaminación con 0 elementos filtrados frente a `eval_1000_frozen.jsonl` y los ficheros de benchmark de aplicación aislados (`questions.json`, `diagnostic.json`, `scorecard.json`, `blind.json`). También se menciona una fase de DPO (BI 1.2 Pre-DPO y Post-DPO aparecen en la tabla de resultados), aunque no se detallan los hiperparámetros ni el dataset de preferencias.

Entre las innovaciones técnicas destacables están el modo de razonamiento nativo (etiquetas think), la representación de visión con 280 tokens suaves, la entrada de audio en WAV mono a 16 kHz, y un conjunto de contratos de aplicación para RAG con evidencia (paquetes JSON de evidencia, citación verificable, abstención calibrada) y defensa frente a inyección de prompt en contenido web no confiable.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 2048 tokens.
- Razonamiento nativo mediante etiquetas think (modo thinking).
- Visión: procesamiento de imágenes con 280 tokens suaves por entrada.
- Audio: entrada de audio en WAV mono a 16 kHz.
- RAG con evidencia: selección y verificación de pasajes (`0..N`), citación con `Passage [1]`, relevancia de evidencia y abstención cuando la evidencia no es suficiente.
- Tool calling y function calling, con entrenamiento específico en el formato de `glaive-function-calling-v2` y en códigos de rol de `ChatPlanner.kt`.
- Razonamiento numérico y de unidades programático, con extracción numérica y calibración de respuestas multi-parte (2, 3 y 4 partes) y parciales.
- Planificación de consultas de búsqueda.
- Memoria local: bloques de actualización y olvido (`LocalMemory.kt`).
- Defensa frente a inyección de prompt en páginas web no confiables.
- Capacidades multilingües en 16 idiomas, con especial cobertura de lenguas de la India.
- Salida estructurada en JSON.

## Casos de uso

- Asistente de atención al cliente en dispositivo: el modelo gestiona conversaciones multi-turno con 2048 tokens de contexto y puede abstenerse cuando no hay evidencia suficiente (100% de abstención apropiada en el conjunto de evaluación del autor), lo que reduce respuestas inventadas en consultas fuera de dominio.
- RAG con citación verificable en aplicaciones móviles: el modelo consume paquetes JSON de evidencia y devuelve citas `Passage [n]` con un 100% de citas válidas y un 100% de relevancia de evidencia según los resultados publicados, lo que permite auditar cada afirmación contra la fuente.
- Búsqueda y respuesta sobre documentos locales: con selector y verificador de pasajes `0..N` y planificación de consultas, encaja en asistentes que buscan en notas, correos o ficheros del dispositivo sin salir de él.
- Automatización de acciones mediante tool calling: el modelo puede invocar funciones del sistema Android (calendario, recordatorios, aplicaciones) gracias a su entrenamiento en códigos de rol y en el formato de function calling; el autor recomienda derivar la resta de días de calendario a una herramienta determinista `date_difference`.
- Extracción estructurada de datos: con un 100% de JSON estructurado y un 96,2% de extracción numérica en el artefacto INT4, es adecuado para convertir texto libre o formularios en registros JSON para pipelines internos.
- Asistencia multimodal en el dispositivo: descripción de imágenes (visión con 280 tokens suaves) y transcripción o comprensión de audio (WAV mono 16 kHz) en aplicaciones de accesibilidad o toma de notas por voz, con un pico de RSS de 2.707,88 MiB en visión y 2.297,15 MiB en audio.
- Defensa frente a inyección de prompt: al estar entrenado con páginas web no confiables, puede integrarse en navegadores o lectores de contenido que resumen páginas de terceros y necesitan ignorar instrucciones maliciosas incrustadas.
- Memoria persistente de usuario: los bloques de actualización y olvido de `LocalMemory.kt` permiten mantener preferencias del usuario entre sesiones en aplicaciones Android.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluación propia del autor publicada en la model card. No son benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) sino conjuntos internos de evaluación de aplicación.

| Metrica | Base `gemma-4-E2B-it` | BI 1.1 BF16 | BI 1.2 Pilot A BF16 | BI 1.2 Pre-DPO | BI 1.2 Post-DPO | BI 1.2 INT4 LiteRT-LM | Objetivo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frozen Eval | 83,3% (833/1000) | 61,7% (617/1000) | 94,3% (943/1000) | 91,2% | 89,8% | 93,3% (84/90) | — |
| Diagnostico aislado 50 preguntas | 78% (39/50) | 56% (28/50) | 90% (45/50) | 78% (39/50) | 80% (40/50) | 78% (39/50) | — |
| Precision con evidencia aportada | 73,4% | 44,8% | 91,8% | 86,8% | 84,6% | 90,0% | ≥90% |
| Relevancia de evidencia | 80,4% | 76,9% | 100,0% | 100,0% | 94,1% | 100,0% | ≥90% |
| Precision multi-parte | 43,3% | 65,0% | 78,3% | 76,7% | 70,8% | 100,0% (90q) | ≥85% |
| Citas validas | 83,5% | 86,9% | 100,0% | 100,0% | 93,9% | 100,0% | ≥95% |
| JSON estructurado | 98,6% | 60,0% | 100,0% | 98,6% | 100,0% | 100,0% | ≥98% |
| Extraccion numerica | 87,2% | 83,8% | 89,1% | 88,6% | 88,8% | 96,2% | ≥95% |
| Abstencion apropiada | 81,0% | 36,2% | 100,0% | 100,0% | 91,4% | 100,0% | ≥95% |
| Tasa de afirmaciones no respaldadas | 4,3% | 21,8% | 1,2% | 3,6% | 2,6% | 2,2% | ≤5% |
| Conversacion general | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | ≤2 pp de perdida |

Resultados de la suite CLI de `litert-lm` sobre `BI-One-1.2-E2B-int4.litertlm`: 25/26 pruebas no relacionadas con identidad superadas (texto 5/5, multilingüe 3/3, thinking 1/1, TypeRight 4/4, Neuron 1/1, tools 1/1, visión 5/5, audio 4/4, HealthyApp 1/2, identidad 0/2).

## Requisitos de hardware

- Memoria pico del motor (RSS, caché en disco, contexto 2048): 1.958,0 MiB en texto, 2.297,15 MiB en audio y 2.707,88 MiB en visión. El autor declara que se cumple el presupuesto de RAM objetivo de ≤ 2.880 MiB (`within_ram_budget: true`).
- El artefacto INT4 LiteRT-LM ocupa 2.967.568.384 bytes (2.830,1 MiB) en disco.
- El objetivo declarado es ejecución en dispositivo Android mediante LiteRT-LM, no en GPU de servidor. No se proporcionan requisitos de VRAM para GPU dedicadas.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la información disponible.
- Opciones de despliegue: LiteRT-LM (formato nativo del artefacto). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta consumo de memoria, no tiempos de inferencia.
- El adaptador LoRA en BF16 (`adapter-1.2-E2B/`, `r=32`, `alpha=64`) se distribuye junto con el tokenizador y la plantilla de chat, lo que permite reexportar o reajustar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion interna (Frozen Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BI One 1.2 E2B (INT4 LiteRT-LM) | No disponible (base E2B) | 2048 | 93,3% (84/90) | Apache-2.0 | Hugging Face, LiteRT-LM |
| BI One 1.1 E2B (BF16) | No disponible (base E2B) | No disponible | 61,7% (617/1000) | Apache-2.0 (heredada) | Version anterior del mismo autor |
| `google/gemma-4-E2B-it` (base) | No disponible (base E2B) | No disponible | 83,3% (833/1000) | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada. Las cifras de la tabla corresponden a evaluaciones internas del autor y no son directamente comparables con benchmarks públicos.

## Limitaciones y advertencias

- Resta mental de días de calendario en rangos de varios meses: el autor recomienda derivar el cálculo a una herramienta determinista `date_difference`.
- Frases de identidad: 0/2 en la prueba de identidad de BI 1.1; el modelo no responde de forma fiable a preguntas sobre su propia identidad.
- Validación física pendiente en dispositivo HONOR VKP-NX9, según la model card; las pruebas de runtime son en CLI de `litert-lm`, no en hardware final.
- Contexto limitado a 2048 tokens, lo que restringe conversaciones largas y documentos extensos; el RAG debe trocear la evidencia en paquetes compactos.
- La evaluación es interna del autor, con conjuntos propios (`eval_1000_frozen.jsonl`, `diagnostic.json`, `scorecard.json`, `blind.json`) y tamaños reducidos en algunas métricas (84/90 y 90 preguntas en multi-parte); no hay resultados en benchmarks estándar de la comunidad.
- Riesgo de alucinación: la tasa de afirmaciones no respaldadas es del 2,2% en INT4 según la evaluación propia, pero el modelo puede generar contenido incorrecto fuera de los dominios entrenados.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los datasets de entrenamiento se declaran filtrados a licencias compatibles con uso comercial, sin datos NC, GPL, con acceso restringido ni datos privados de usuarios.
- El modelo está optimizado para el ecosistema Android de Better Intelligence (contratos de `ChatPlanner.kt`, `LocalMemory.kt`, TypeRight, HealthyApp, Neuron); fuera de ese ecosistema el rendimiento puede diferir del reportado.
- No se documentan recetas de cuantización alternativas ni soporte para motores de inferencia distintos de LiteRT-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sidhrth/BI-One-1.2-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio del modelo base (referencia de commit citada en la model card): `4adf15748de9e1a0097b6274cee9c15836c41c37`
- Informe de limitaciones y recomendaciones (ruta relativa en el repositorio): `reports/LIMITATIONS_AND_RECOMMENDATIONS.md`
- Auditoría de licencias de datasets (ruta relativa en el repositorio): `reports/dataset_licenses.json`
- Manifiesto de exportación (ruta relativa en el repositorio): `export_manifest.json`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
