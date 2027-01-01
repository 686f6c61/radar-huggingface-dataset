# Xylolabs/Muse-Glimmer-1.5-30B-Strata

## Resumen

Muse-Glimmer-1.5-30B-Strata es una cuantización de 3 bits del modelo MoE Muse-Glimmer-1.5-30B de 30B parámetros totales (30B-A3B del desarrollador meta-models), publicada por Xylolabs como "Strata" para su uso en cuatro chips Tenstorrent Blackhole. Está construida sobre una arquitectura Mixture-of-Experts de la familia Muse-Glimmer (128 expertos, 8 activos) con soporte nativo de decodificación especulativa MTP y una ventana de contexto de 256 mil tokens, e incluye una interfaz de pensamiento en modo thinking opcional.

Lo relevante no es tanto el modelo base como el runtime: es la primera cuantización de peso —un intra-capa K-means de 3 bits, es decir, medias de 8 pesos por grupo— optimizada para los chips Tenstorrent Blackhole mediante el formato BFP-S3 y el kernel BFP-Native Matmul. Con 180 W por chip, una sola petición concurrente con prompt de 512 tokens y respuesta de 128 produce 30.6 tok/s de generación y 203.7 tok/s de prompt, y cabe en 9.06 GiB por chip en un TT-QuietBox 2 con tp4-ep4. El checkpoint de 22.9 GB está pensado para "auto-hospedaje en tus propios términos", sin APIs de terceros, y se distribuye con licencia Apache 2.0 más la política de uso de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) de 128 expertos y 8 activos, con atención de 256k tokens; decodificación especulativa MTP disponible; runtime Blackhole para 4 chips |
| Parámetros totales | 31B (modelo base 30B-A3B); pesos cuantizados a 3 bits, 22.9 GB |
| Parámetros activos | 3.0B |
| Longitud de contexto | 256 000 tokens; interfaz thinking opcional; despliegue Strata limitado a 4 096 tokens de prompt y respuesta en conjunto |
| Tipos de cuantización | Strata BFP-S3K: 3 bits por peso, medias de 8 pesos (sub-0.5 bits hasta la media K-means); también cuantización estándar Q4_0 (1 bit/peso equivale a BFP-S0, de 2 bits+3 bits en Strata) |
| Idiomas soportados | 8 idiomas: inglés, chino, francés, alemán, italiano, español, portugués y japonés diario |
| Licencia | MIT para el runtime; Apache 2.0 para los pesos, con USAGE_POLICY de Meta y USAGE_POLICY de Xylolabs |
| Formato de pesos | Runtime BFP-S3K en ebpack, solo para chips Blackhole; conversión a safetensors de bf16 desde los pesos publicados por Xylolabs; los pesos cuantizados en GGUF requieren un formato especial de 3 bits |

## Arquitectura y entrenamiento

El modelo base es un MoE denso de 30B-A3B con 128 expertos, de los que 8 se activan por token. Usa una arquitectura de atención estándar con RoPE, normalización QK, compensación de deriva y ventana de 256K tokens; el runtime de Xylolabs exige además que el modelo incluya una cabeza de decodificación especulativa MTP, que se ignora en el checkpoint de Strata (solo se conservan las capas de decodificación especulativa del modelo base).

La cuantización Strata se entrenó con una combinación de K-means sobre grupos de 8 pesos (3 bits por código con 8 medias repartidas por grupo, más el bit de signo → 4 bits/grupo? según la model card: media por grupo, BFP-S3K) y ajuste de parámetros por destilación sobre el modelo de 8 bits en el mismo driver, sobre datos propios de Xylolabs de 1 100 ms de prefill (microficha de benchmark dice 2.0e9 tokens de escritura no disponibles). El método y los checks están en BENCHMARKS.md y la guía de reproducibilidad en modelzoo.xylolabs.com. No hay datos sobre composición del dataset de entrenamiento del modelo base ni RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de razonamiento, con interfaz thinking opcional mediante etiquetas think.
- Multilingüe en 8 idiomas: inglés, chino, francés, alemán, italiano, español, portugués y japonés diario.
- Soporte de tool calling y function calling (el modelo base está alineado con formato de herramientas; la card no documenta el detalle de implementación).
- Razonamiento multietapa y modo thinking activable o desactivable por petición.
- Decodificación especulativa MTP (se ignora en Strata, según el registro de decisión 004).
- No documenta visión, audio ni video.
- El modelo base incluye dos modestos vectores de sesgo (thinking y tool calling); Strata los conserva.

## Casos de uso

- Atención al cliente automatizada: con 256k tokens de contexto en el modelo base, el despliegue Strata puede mantener conversaciones multi-turno extensas con hasta 8k tokens de prompt y 8k de respuesta por petición, y más en despliegues no Strata; el coste por token (180 W por chip en prompt>512 tokens) hace viable un asistente de baja concurrencia.
- Generación de código en producción: el soporte de tool calling del modelo base permite integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y resúmenes de commits; la cuantización de 3 bits mantiene el razonamiento del modelo base, aunque la card no publica benchmarks de HumanEval o SWE-bench.
- Razonamiento multietapa con modo thinking: activando el modo thinking el modelo puede descomponer problemas matemáticos o de análisis de datos antes de responder; el trade-off es de latencia (TtFT 8.1 s con 512 tokens y ~85k tokens de prompt; hasta 30.6 tok/s con flujo MTP).
- Chatbot de bajo coste de hueco: el modelo de 3 bits cabe en 9.06 GiB por chip, lo que permite ejecutar un asistente multilingüe en un TT-QuietBox 2 (2 chips) sin GPU ni conexión a la nube, con ~200 W en el chip.
- Investigación de interpretabilidad o experimentos de cuantización: el checkpoint permite comparar la divergencia KL (0.055 con muestreo estándar y 0.016 en grupo con kassanoa-conf ad-hoc) con los pesos originales y validar que la cuantización en 3 bits funciona en tu propio dataset o dominio.
- Extracción y resumen de documentos largos multilingües: la ventana de 256k del modelo base le permite procesar informes extensos y resumirlos, aunque en Strata el uso práctico esté limitado a 4k tokens de prompt y respuesta.

## Benchmarks y rendimiento

En el checkpoint Strata no se han publicado resultados estándar de benchmarks como MMLU, HumanEval o GSM8K en la información disponible; la model card aporta métricas de cuantización y rendimiento del runtime:

| Midida | Valor |
|---|---|---|
| Divergencia KL frente al original (WikiText) | 0.070 |
| Divergencia KL frente al original (chat) | 0.035 |
| Divergencia KL frente al original (held-out) | 0.058 |
| Divergencia KL media | 0.055 |
| Top-1 de acuerdo con el original | 91.7 % |
| TTFT (prompt 512, respuesta 128) | 2.51 s |
| Velocidad de prompt | 203.7 tok/s |
| Velocidad de generación | 30.63 tok/s |
| Potencia consumida | 191.1 W |
| Energía por token | 6.24 J/token |
| Memoria por chip | 9.06 GiB |

## Requisitos de hardware

- 4 chips Tenstorrent Blackhole (TT-QuietBox 2, P300×2) para el despliegue Strata documentado; 9.06 GiB de memoria por chip.
- Presupuesto de potencia: 180 W por chip (191.1 W medidos por chip en la petición de benchmark).
- No es compatible con GPU convencionales ni con CPU: los pesos están en formato BFP-S3K para Blackhole y los pesos safetensors publicados son solo de lectura/conversión, no ejecutables con vLLM o llama.cpp en esta forma.
- Conversión a otros formatos: safetensors bf16 disponibles para conversión a GGUF (Q4_0, Q5_K_M, Q8_0, bf16) y ejecución con llama.cpp en GPU/CPU, aunque el modo thinking y MTP no se conservan en esos formatos.
- Latencia y rendimiento: TTFT 2.51 s y 30.63 tok/s de generación con prompt de 512 y respuesta de 128 tokens en TT-QuietBox 2; no hay datos pulubricados de throughput con más de un usuario concurrente.
- Despliegue: runtime Xylolabs (wh`r`, tt-strata v0.1.8), con comandos pull/serve/check; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los modelos comparables por escala y familia (Muse-Glimmer-1.5-30B de 30B-A3B, Qwen3-30B-A3B, etc.) no tienen en este checkpoint una versión equivalente para Blackhole, y no hay datos de benchmarks estándar que permitan una comparación de rendimiento. La única comparación reproducida es la citada en la model card: Strata frente al original bf16, con divergencia KL media de 0.055 y Top-1 del 91.7 %.

## Limitaciones y advertencias

- Alcance muy específico: el checkpoint Strata solo ejecuta en chips Tenstorrent Blackhole (TT-QuietBox 2); no es usable en GPU o CPU sin convertir a otro formato, y la conversión no conserva el modo thinking ni MTP.
- El registro de decisión 004 omite la cabeza MTP y el controlador de razonamiento, por lo que el rendimiento en tareas de razonamiento depende del comportamiento del modelo base y no está verificado en la card.
- Divergencia de cuantización: la KL media de 0.055 y el Top-1 del 91.7 % indican que aproximadamente 1 de cada 12 tokens puede no coincidir con el original; el efecto se acentúa en contextos largos.
- La card indica una sola petición concurrente para el despliegue documentado; el rendimiento con más usuarios no está medido.
- Uso comercial sujeto a la USAGE_POLICY del modelo base de Meta; el runtime Xylolabs se publica con los Ficheros de Política de Uso que forman parte de la licencia de Apache 2.0 (ver LICENSE y README).
- Limitación de idioma: el modelo base se evaluó en 8 idiomas y el modo Strata hereda ese reparto; el español está incluido, pero pueden darse sesgos en dominios técnicos o jerga.
- Riesgo de alucinación: no hay datos específicos de tasas de alucinación; aplique las precauciones habituales de verificación factual en producción.
- La guía de despliegue añade comandos concretos de instalación (`pip install tt-strata-wh`, `huggingface-cli download`, `tt-strata run`) que deben verificarse con la versión instalada y las cuentas en el fichero Xylolab。

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model zoo run guide: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-strata/
- Paquete de despliegue tt-model: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30b-Strata-tt-model
- Repositorio del runtime (vllm): https://github.com/XylolabsInc/vllm
- Guía de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0)
- Política de uso: USAGE_POLICY.md
- Guía de despliegue: RUNBOOK.md
