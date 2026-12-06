# Synapsr/troer-max-v3

## Resumen

Troer Max v3 es un adaptador LoRA de traducción automática para el par bretón-francés y gallo-francés, desarrollado por Synapsr dentro de su familia de modelos de traducción Troer. Se construye sobre el checkpoint base `google/translategemma-12b-it`, un modelo de 12 000 millones de parámetros, y se distribuye como adaptador PEFT de 587,9 MB con rango 32 sobre las 48 capas del transformer base. El modelo aborda un problema clásico de las lenguas minorizadas: la escasez de sistemas de traducción de calidad para el bretón (con sus variantes peurunvan, KLT oral y vannetais/gwenedeg) y para el gallo, idiomas con escasa representación en los traductores comerciales.

La relevancia actual del modelo radica en que declara superar a herramientas ampliamente usadas en Bretaña, como el Portail Numérique OPAB y Google Translate, en la suite auditada BrezhBench v1, manteniendo una ejecución completamente local y sin dependencia de servicios en la nube. El adaptador se presenta como compatible con `transformers`, `peft` y `vLLM`, lo que permite desplegarlo en infraestructura propia.

La ficha se basa exclusivamente en la información publicada en Hugging Face por el autor; los resultados de benchmarks proceden de la model card y no han sido verificados de forma independiente (el propio model-index los marca como `verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only TranslateGemma-12B-IT |
| Parametros totales | 12 000 millones (modelo base); 136,9 millones entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Transformers/vLLM, no detalladas) |
| Idiomas soportados | Bretón (peurunvan, KLT oral, gwenedeg/vannetais) y gallo, con francés como par |
| Licencia | Gemma (licencia de Google asociada al modelo base) |
| Formato de pesos | PEFT LoRA en safetensors (paquete de 587,9 MB) |
| Rango LoRA | 32 (alpha 64), aplicado a las 48 capas |
| Modelo base | `google/translategemma-12b-it` |
| Libreria | `peft` |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino un adaptador de bajo rango (LoRA) inyectado en las 48 capas del checkpoint `google/translategemma-12b-it`. El autor indica un rango de 32 con alpha 64 y 136,9 millones de parámetros entrenables, lo que supone una fracción muy pequena del total de 12 000 millones del base. La técnica declarada es QLoRA, es decir, el ajuste se realiza sobre una versión cuantizada del modelo base para reducir requisitos de memoria durante el entrenamiento.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del corpus, ni si se aplicaron fases de RLHF o DPO. La model card menciona el uso de una "base de conocimiento" (KB) opcional en algunos modos de evaluación, y reporta una mejora "zero-KB" respecto a Troer Max v2 de 32,14 a 48,36 chrF++, lo que sugiere que parte del rendimiento previo dependía de recursos externos y que la v3 mejora la traducción standalone. Tampoco se especifican innovaciones de decodificación (especulativa, atención lineal, etc.).

## Capacidades

- Traducción automática bidireccional bretón-francés y gallo-francés.
- Cobertura de variantes del bretón: peurunvan (estándar), KLT oral (radio) y gwenedeg/vannetais.
- Manejo de mutaciones consonánticas y sintaxis bretona, con una puntuación declarada de fidelidad gramatical simbólica del 99,16.
- Traducción de terminología y topónimos (track específico con chrF++ 73,57).
- Ejecución local y offline, sin dependencia de API en la nube.
- Compatibilidad con `transformers`, `peft` y `vLLM` para servir el modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito; el modelo se presenta como especializado en traducción.

## Casos de uso

- Traducción de documentación administrativa y pública: el adaptador puede integrarse en flujos de publicación bilingüe bretón-francés para ayuntamientos y organismos, aprovechando su cobertura de terminología y topónimos (track con 73,57 chrF++).
- Localización de sitios web y aplicaciones: al ejecutarse localmente con `vLLM`, permite traducir contenido dinámico sin enviar datos a servicios externos, relevante para administraciones con requisitos de soberanía del dato.
- Subtitulado y transcripción de medios audiovisuales en bretón oral: el track "Oral Radio / KLT" (62,86 chrF++) sugiere utilidad para normalizar y traducir contenido radiofónico.
- Preservación y edición de textos en vannetais: aunque el rendimiento es más bajo en gwenedeg (42,54 chrF++), sigue siendo una de las pocas opciones abiertas para esta variante, útil en proyectos de documentación dialectal.
- Traducción de contenido en gallo: al no estar soportado por OPAB, Google Translate ni DeepL, el modelo cubre un hueco para medios locales y asociaciones de Haute-Bretagne (41,38 chrF++ en gallo).
- Investigación lingüística y evaluación de MT para lenguas celtas: el adaptador y la suite BrezhBench permiten reproducir experimentos y comparar variantes dialectales en entornos controlados.
- Herramientas de escritorio o móvil con asistencia a la traducción: el paquete de 587,9 MB sobre un base de 12B puede desplegarse en estaciones de trabajo con GPU, no en móvil (para ese caso el autor remite a Troer Mini v2 de 484M).

## Benchmarks y rendimiento

Resultados declarados por el autor en BrezhBench v1 (48 ítems, 6 tracks, sin fuga de datos); marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---|
| chrF++ global (6 tracks, 48 items) | 61,91 |
| BLEU global | 40,95 |
| Fidelidad gramatical simbolica | 99,16 |
| chrF++ solo breton (40 items) | 65,68 |
| chrF++ peurunvan (estandar) | 71,66 |
| chrF++ mutaciones y sintaxis | 81,52 |
| chrF++ radio oral / KLT | 62,86 |
| chrF++ vannetais (gwenedeg) | 42,54 |
| chrF++ terminologia y toponimos | 73,57 |
| chrF++ gallo | 41,38 |

Comparativa declarada por el autor frente a otras soluciones (misma suite de 48 ítems):

| Solucion | Global 48 (chrF++) | Breton 40 | BR→FR | FR→BR | Gallo |
|---|---:|---:|---:|---:|---:|
| Troer Max v3 (Peak) | 61,91 | 65,68 | 71,4 | 63,2 | 41,4 |
| Troer Max v3 (Fast) | 60,09 | 63,91 | 71,4 | 60,7 | 39,2 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | 54,8 | 65,4 | N/A |
| Google Translate | 50,09 | 57,30 | 45,7 | 62,4 | N/A |
| Troer Mini v2 (484M) | 48,44 | 52,46 | 67,4 | 45,7 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | 69,6 | — | N/A |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 32,6 | 29,3 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | 29,7 | 25,2 | N/A |
| Apertium | 12,63 | 14,71 | 39,6 | — | N/A |

## Requisitos de hardware

- El adaptador ocupa 587,9 MB, pero requiere cargar el modelo base `google/translategemma-12b-it` (12B parámetros) para inferencia.
- En precisión de 16 bits, el base necesita aproximadamente 24 GB de VRAM, además del adaptador; en cuantización de 8 bits, en torno a 13-14 GB; en 4 bits, alrededor de 7-8 GB (estimaciones estándar para un modelo de 12B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia con `vLLM`; RTX 4090 (24 GB) para 16 bits en una sola GPU; GPU consumer de 8-12 GB solo con cuantización de 4 u 8 bits.
- Cabe en GPU consumer (RTX 4090, 3090, 4080) si se cuantiza; no cabe en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` + `peft`, `vLLM` (soportado según el autor), y previsiblemente `llama.cpp`/Ollama mediante conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ global 48) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Synapsr Troer Max v3 | 12B (LoRA 136,9M) | No disponible | 61,91 | Gemma | Hugging Face, adaptador PEFT |
| Google Translate | Propietario | No disponible | 50,09 | Propietaria | API en la nube |
| Portail OPAB (ed. 2026) | No disponible | No disponible | 54,29 | No disponible | Servicio web |
| Troer Mini v2 | 484M | No disponible | 48,44 | MIT | Hugging Face |
| lgrobol M2M-100 418M | 418M | No disponible | 30,08 (solo BR→FR) | No disponible | Hugging Face |
| Google MADLAD-400 3B | 3B | No disponible | 26,73 | No disponible | Hugging Face |

Los datos de rendimiento de las alternativas son los declarados por el autor de Troer Max v3 y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como `verified: false` en el model-index; proceden del propio autor y no de una evaluación independiente.
- El rendimiento en gallo (41,38 chrF++) y en vannetais (42,54 chrF++) es notablemente inferior al del bretón estándar (71,66), por lo que su uso en producción para esas variantes debe validarse con revisión humana.
- No se documentan sesgos específicos, pero al derivar de un modelo base de propósito general puede heredar sesgos del corpus de TranslateGemma.
- Riesgo de alucinación en terminología especializada o nombres propios no cubiertos por el entrenamiento; el track de topónimos obtiene 73,57 chrF++, lo que indica margen de error.
- La licencia es la de Gemma, con las restricciones de uso comercial que impone Google al modelo base; conviene revisar los términos antes de un despliegue comercial.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de documentos largos.
- El modelo está especializado en traducción bretón/gallo-francés; no debe esperarse un comportamiento generalista ni capacidades de agente o tool calling.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v3
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluación citado en la model card: `eval/benchmark_competitors_48.json` (dentro del repositorio del modelo)
- Portail Numérique OPAB: https://niverel.brezhoneg.bzh
- No se han encontrado en la información proporcionada enlaces a papers, blogs o demos adicionales.
