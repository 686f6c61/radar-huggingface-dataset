# stevyhacker/Gemma-4-E2B-LokalBot-GGUF

## Resumen

Gemma-4-E2B-LokalBot-GGUF es una colección de cuantizaciones GGUF de ajustes finos (fine-tunes) del modelo base `google/gemma-4-E2B`, desarrollados por Stevan Bogosavljević para el proyecto LokalBot, un sistema de autocompletado inline en dispositivo (Cotyping). El modelo está especializado en autocompletado de texto bilingüe inglés-serbio (alfabeto latino y cirílico), con gestión de contexto anclado mediante etiquetas de contexto visible y memoria recuperada.

La relevancia de esta ficha radica en que no se trata de un modelo de propósito general, sino de un fine-tune altamente especializado para una tarea concreta: sugerencias de autocompletado en tiempo real con baja latencia. Incluye cuantizaciones optimizadas con imatrix bilingüe (Q5_K_M con embeddings por capa en Q4_K, y Q6_K) que reducen el tamaño del archivo hasta un 21,4% manteniendo o mejorando métricas de precisión.

Los pesos completos en el Hub suman 4.647.450.147 parámetros, y el repositorio ocupa 14,6 GB. La licencia es Apache 2.0 y el modelo está etiquetado para generación de texto en inglés, serbio, alemán, francés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E2B; detalles de arquitectura interna no disponibles) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q5_K_M + PLE Q4_K, Q6_K |
| Idiomas soportados | en, sr (latino y cirílico), de, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B` como modelo base preentrenado y ha sido ajustado finamente para la tarea de autocompletado inline en LokalBot. La model card menciona el uso de un imatrix bilingüe inglés-serbio para la cuantización, lo que indica que el proceso de calibración de la cuantización se realizó con datos representativos de ambos idiomas. También se menciona el uso de "Per-Layer Embeddings" (PLE) en la variante Q5_K_M, donde los embeddings por capa se cuantizan a Q4_K para reducir el uso de memoria.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se emplearon técnicas como RLHF o DPO. La model card describe tres versiones principales (v4, v3 y v2) con diferentes puntos de operación: v4 con escala s=1.0 como predeterminada, v3 con s=1.15 orientada a mayor cobertura y recall en serbio, y v2 como legado con imatrix estándar. Las innovaciones destacables incluyen el uso de imatrix bilingüe y la optimización de embeddings por capa para reducir el consumo de RAM y VRAM.

## Capacidades

- Autocompletado inline de texto (Cotyping) en inglés y serbio, con soporte para alfabeto latino y cirílico.
- Gestión de contexto anclado mediante etiquetas de contexto visible ("Visible in this window:") y memoria recuperada ("Relevant saved facts:").
- Generación de texto en inglés, serbio, alemán, francés y español (según los idiomas declarados en los metadatos).
- Capacidad de abstención conservadora en la recuperación de memoria (evita recuperaciones falsas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a los idiomas declarados, con especial énfasis en inglés y serbio.
- Capacidades especiales: autocompletado con puertas de producción (gates) nativas de LokalBot, veredictos de ortografía nativos de macOS.

## Casos de uso

- Autocompletado inline en editores de texto: el modelo está diseñado específicamente para sugerir completaciones de palabras y frases mientras el usuario escribe, con baja latencia (20,2 ms de mediana en límites de palabra y 80,0 ms p95 en tecleo en Apple M4 Max), lo que lo hace adecuado para integración en editores de código o procesadores de texto.
- Asistencia bilingüe inglés-serbio en entornos de escritura: el ajuste fino con imatrix bilingüe y el soporte de alfabeto latino y cirílico permiten sugerencias precisas en ambos idiomas, útil para usuarios que alternan entre inglés y serbio.
- Autocompletado con contexto de ventana visible: el modelo maneja etiquetas de contexto "Visible in this window:" para anclar las sugerencias al contenido actual de la pantalla, lo que permite sugerencias coherentes con el documento abierto.
- Autocompletado con memoria recuperada: mediante "Relevant saved facts:", el modelo puede incorporar hechos guardados previamente, útil en asistentes personales que mantienen un historial de información del usuario.
- Integración en pipelines de autocompletado con puertas de producción: las métricas de precisión y cobertura (por ejemplo, 60,76% de precisión en midword q6pub_prod con la variante Q5_K_M) permiten configurar umbrales de aceptación para filtrar sugerencias de baja confianza.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones GGUF (3,02 GB para Q5_K_M y 3,85 GB para Q6_K) permiten ejecutar el modelo en GPUs de consumo como RX 6600 XT o Apple M4 Max, con reducción de RAM y VRAM respecto a la versión stock.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card comparan las variantes del modelo con la versión stock `gemma-4-E2B.i1-Q6_K.gguf` en Apple M4 Max con el binario de producción de LokalBot.

| Benchmark / Pilar | Stock i1-Q6_K | v3 i1-Q6_K (s=1.15) | v4 i1-Q6_K (s=1.0) | v4 i1-Q5_K_M + pleQ4K (s=1.0) |
|---|---:|---:|---:|---:|
| Tamano de archivo | 3.85 GB | 3.85 GB | 3.85 GB | 3.02 GB (-21.4%) |
| Engine Overall (788) acc / cov / prec | 23.10% / 46.1% / 50.1% | 30.71% / 58.6% / 52.4% | 25.25% / 48.4% / 52.2% | 25.51% / 49.4% / 51.7% |
| Engine Correct / Wrong shown | 182 / 181 | 242 / 220 | 199 / 182 | 201 / 188 |
| English (624) acc / prec | 25.32% / 49.5% | 31.41% / 52.0% | 26.60% / 51.9% | 26.92% / 52.0% |
| Email (52) acc / prec | 50.00% / 74.3% | 55.77% / 70.7% | 53.85% / 80.0% | 53.85% / 77.8% |
| Formatting (39) acc / prec | 41.03% / 61.5% | 41.03% / 53.3% | 41.03% / 57.1% | 41.03% / 57.1% |
| Science (85) acc / prec | 21.18% / 39.1% | 18.82% / 42.1% | 22.35% / 47.5% | 22.35% / 48.7% |
| Other Languages (164) acc / prec | 14.63% / 54.6% | 28.05% / 54.1% | 20.12% / 54.1% | 20.12% / 50.0% |
| Serbian Latin (66) acc / prec | 7.58% / 55.6% | 22.73% / 46.9% | 12.12% / 42.1% | 13.64% / 45.0% |
| Serbian Cyrillic (58) acc / prec | 8.62% / 38.5% | 18.97% / 40.7% | 13.79% / 40.0% | 12.07% / 30.4% |
| Midword q6pub_prod (288) acc / prec | 56.94% / 74.2% | 60.42% / 71.3% | 59.03% / 73.6% | 60.76% / 75.8% |
| Midword prefixconf_prod heldout (288) acc / prec / acc2 | 52.78% / 67.3% / 18.8% | 54.86% / 67.5% / 18.4% | 53.82% / 68.9% / 19.1% | 52.78% / 65.5% / 19.1% |
| Visible Context dev / heldout / link (30 total) | 6/8 / 14/18 / 3/4 | 8/8 / 18/18 / 4/4 | 8/8 / 18/18 / 4/4 | 8/8 / 17/18 / 4/4 |
| Memory dev (6) / heldout (12+10) / rel heldout (5+7) | 6/6 / 12+10 / 5+7 | 5/6 / 12+10 / 4+7 | 6/6 / 12+10 / 5+7 | 6/6 / 12+10 / 5+7 |
| Blind fresh_holdout_v2 (82) acc / prec / forb | 43.90% / 87.8% / 1 | 68.29% / 91.8% / no disponible | no disponible | 57.32% / 94.0% / no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante Q5_K_M + PLE Q4_K ocupa 3,02 GB en disco y reduce el uso combinado de RAM y VRAM en 785 MiB respecto a Q6_K (3,85 GB). El uso de VRAM en GPU se reduce en 208 MiB con Q5_K_M y el uso de RAM en host en 578 MiB por los embeddings por capa.
- GPU recomendadas: Apple M4 Max (donde se midieron los benchmarks), AMD RX 6600 XT con Vulkan (donde se midió una mejora de velocidad del 6,9% en caliente y 9,5% en frío con Q5_K_M frente a Q6_K). No se especifican otras GPU.
- Cabe en GPU de consumo: sí, en GPUs con al menos 4 GB de VRAM (Q5_K_M) o 5 GB (Q6_K), como RX 6600 XT o Apple M4 Max.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama (compatible con GGUF), y el binario de producción de LokalBot. vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput estimados: en Apple M4 Max, 20,2 ms de mediana en límites de palabra y 80,0 ms p95 en tecleo para v4 Q6_K. En RX 6600 XT Vulkan, la variante Q5_K_M es un 6,9% más rápida en caliente y un 9,5% más rápida en frío que Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Engine Overall) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Gemma-4-E2B-LokalBot v4 Q5_K_M | 4.647.450.147 | no disponible | 25.51% acc / 49.4% cov / 51.7% prec | apache-2.0 | Hugging Face (GGUF) |
| Gemma-4-E2B-LokalBot v4 Q6_K | 4.647.450.147 | no disponible | 25.25% acc / 48.4% cov / 52.2% prec | apache-2.0 | Hugging Face (GGUF) |
| Gemma-4-E2B-LokalBot v3 Q6_K | 4.647.450.147 | no disponible | 30.71% acc / 58.6% cov / 52.4% prec | apache-2.0 | Hugging Face (GGUF) |
| Stock gemma-4-E2B i1-Q6_K | 4.647.450.147 | no disponible | 23.10% acc / 46.1% cov / 50.1% prec | no disponible | Referencia en benchmarks |

No se dispone de información sobre otros modelos comparables de la misma categoría (autocompletado inline bilingüe) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está orientado a autocompletado y puede generar sugerencias incorrectas; las métricas de precisión (por ejemplo, 51,7% en Engine Overall para Q5_K_M) indican que aproximadamente la mitad de las sugerencias mostradas pueden ser incorrectas, por lo que se recomienda usar las puertas de producción de LokalBot para filtrar.
- Limitaciones de contexto o idioma: el modelo está especializado en inglés y serbio; aunque declara soporte para alemán, francés y español, el rendimiento en "Other Languages" es bajo (20,12% de precisión en Q5_K_M). La longitud de contexto no está disponible.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft. No obstante, el modelo base `google/gemma-4-E2B` puede tener sus propias condiciones que deben verificarse.
- Caveats para producción: el modelo está diseñado para el ecosistema LokalBot y su rendimiento óptimo depende de las puertas de producción y del formato de contexto específico ("Visible in this window:", "Relevant saved facts:"). El uso fuera de ese entorno puede degradar la calidad de las sugerencias. La variante v3 tiene mayor cobertura pero también más sugerencias incorrectas mostradas (220 frente a 182 en v4 Q6_K).

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Gemma-4-E2B-LokalBot-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio LokalBot: https://github.com/stevyhacker/LokalBot
- Perfil del autor: https://stevan.bogosavljevic.me/
- X (Twitter): https://x.com/stevyhacker
- LinkedIn: https://www.linkedin.com/in/stevan-bogosavljevic/
