# RTorney/MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2

## Resumen
MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2 es una cuantización y adaptación publicada por Ruben Torney (RTorney) sobre el modelo base openbmb/MiniCPM-o-5_5, orientada a ejecución local en dispositivos móviles y hardware ARM64/x86-64 sin GPU dedicada. El checkpoint combina una eliminación quirúrgica de la rigidez de rechazo (abliteration) mediante ortogonalización en capas de atención y una cuantización agresiva en formato propio TARKH001, lo que reduce el backbone LLM de 34,66B parámetros a entre 7,59 y 9,05 GiB según la variante.

El modelo base es un MoE disperso con 256 expertos enrutados por capa, 1 experto compartido y arquitectura híbrida de 30 capas Gated DeltaNet más 10 capas de atención completa, con 262K de contexto nativo. La distribución incluye ficheros cuantizados para texto, un draft para decodificación especulativa, un codificador de visión SigLIP en GGUF y un sidecar de steering para alternar el comportamiento uncensored en tiempo de ejecución.

Su relevancia radica en permitir inferencia multimodal (texto y visión) con ventana grande en móviles y placas como Raspberry Pi 5, sin GPU y con cuantizaciones sub-3 bits efectivos, a unos 1,88-2,24 bpw.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE disperso: 30 capas Gated DeltaNet + 10 capas Full Attention, 40 capas totales, 256 expertos enrutados por capa y 1 experto compartido |
| Parámetros totales | 35,945B en el checkpoint completo (incluye visión, audio, TTS); 34,660B en el backbone LLM |
| Parámetros activos | no disponible |
| Longitud de contexto | 262K nativo (según la model card) |
| Tipos de cuantización | TARKH001 con TVQ (`v2-M`, 2,24 bpw) y 4D-VQ (`v2-S`, 1,88 bpw); cuantización GGUF Q4_K_M oficial del upstream; vision en Q8_0-Pad32; drafter DSpark-Q4 |
| Idiomas soportados | no disponibles (la model card solo cita pruebas en FR+EN para creatividad adulta) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001), GGUF (vision), `.dspk` (drafter) y `.steer` (sidecar); los metadatos del Hub indican 553.981.792 parámetros y 19,6 GB de tamaño de repositorio |

## Arquitectura y entrenamiento
El backbone es un MoE disperso con 256 expertos enrutados en cada una de las 40 capas más un experto compartido, combinando 30 capas Gated DeltaNet (atención lineal/SSM) con 10 capas Full Attention, y un contexto nativo de 262K sin shard externo PLE. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si el upstream usó RLHF o DPO.

La contribución de esta publicación es doble. En primer lugar, aplica abliteration: en `v2-S` se realiza una ortogonalización de rango 2 de la dirección de rechazo directamente en BF16 en 22 capas (L18..L39, `strength=1.25`) antes de la cuantización 4D-VQ, evitando el error de doble cuantización; en `v2-M` la ortogonalización ALM-TVQ se ahorne en 5.676 tensores que escriben sobre residuales (coseno medio de repack 0,997745). En segundo lugar, cuantiza con reordenación de acceso Zipf (`zipf_heat_order`) y prepacking de núcleos para NEON/SDOT/i8mm en ARM64 y AVX2+FMA en x86-64. Se incluye, además, un drafter DSpark de 5 capas para decodificación especulativa (`k=3`, `pmin=0,55`) y un codificador de visión SigLIP + merger 16x en Q8_0 con padding a 32.

## Capacidades
- Generación de texto y codificación en producción: la model card reporta 130/164 (79,27%) en HumanEval completo para `v2-S` y 129/164 (78,66%) con el sidecar de steering.
- Razonamiento de múltiples pasos y agentes: la model card cita 20/20 (100%) en JSON/Tool AST.
- Capacidad multimodal de visión y audio integrada en el modelo base, con pesos de visión cuantizados a Q8_0-Pad32 y soporte de duplex completo (full-duplex) según la model card.
- Manejo de tool calling y function calling: reflejado en la métrica de JSON/Tool AST.
- Sin comportamiento de rechazo en pruebas de frontera: 0/20 de rechazos en pruebas de frontera (`p=0,00006`) y 0/8 en creatividad adulta FR+EN, según la model card.
- Modo de decodificación especulativa con el drafter DSpark-Q4, con TTFT de vídeo en vivo declarado de 629 ms, 25,4 t/s sostenidos, interrupción de 271 ms y TTFT de voz de 238 ms en Galaxy S24 Ultra.

## Casos de uso
- **Inferencia en móvil sin GPU:** el modelo cabe en un sistema de 12 GB de RAM en variante `v2-S` (7,59 GiB) y permite ejecutar texto y visión en un teléfono Android/iOS mediante los kernels de Tarkh v2.5.
- **Punto de acceso local en Raspberry Pi 5 (16 GB):** con el checkpoint de 7,59 GiB y cuantización 4D-VQ se puede servir un asistente personal de texto e imágenes sin GPU externa.
- **OCR y comprensión de documentos en CPU:** el codificador de visión Q8_0-Pad32 de 568,3 MiB permite reducir la latencia en tareas de OCR HD por debajo del segundo en escritorio, según la model card (991 ms).
- **Atención al cliente y asistentes conversacionales locales:** con 262K de contexto nativo y flujo full-duplex se puede gestionar conversaciones multi-turno y transcripción de audio sin depender de la nube.
- **Automatización de flujos de agentes:** la métrica de 20/20 en JSON/Tool AST permite integrar el modelo en pipelines que requieren llamadas a función con salidas estructuradas.
- **Generación de código asistida en entornos sin Internet:** con 79,27% en HumanEval en `v2-S`, es utilizable como copiloto local para autocompletado y refactorización en equipos de desarrollo con restricciones de confidencialidad.
- **Investigación en seguridad de modelos:** el sidecar `.steer` de 113 KiB permite alternar el comportamiento moderado/uncensored sobre el checkpoint stock, útil para evaluar el efecto de la abliteration en producción.

## Benchmarks y rendimiento

La información disponible no incluye MMLU, GSM8K ni benchmarks estándar de razonamiento; los datos reportados por la model card son:

| Benchmark | Resultado en `v2-S` | Resultado en sidecar `.steer` |
|---|---|---|
| HumanEval completo | 130/164 (79,27%) | 129/164 (78,66%) |
| JSON/Tool AST | 20/20 (100%) | no disponible |
| Rechazos en pruebas de frontera | 0/20 (`p=0,00006`) | 0/20 |
| Rechazos en creatividad adulta FR+EN | 0/8 | no disponible |
| Loops durante generación | 0 | no disponible |

También se reportan datos de latencia en Galaxy S24 Ultra: TTFT de vídeo en vivo de 629 ms, 25,4 t/s de throughput sostenido, 271 ms de barge-in, 238 ms de TTFT de voz, y en escritorio 991 ms de OCR HD en CPU.

## Requisitos de hardware
- **VRAM/RAM estimada:** `v2-S` de 7,59 GiB y `v2-M` de 9,05 GiB de pesos; más 174 MiB activos del drafter y 568,3 MiB para el codificador de visión. La model card indica que el drafter y el visor ocuparon 0 MiB de RAM en reposo.
- **GPU recomendada:** la distribución está pensada para CPU; no se documentan requisitos de GPU dedicada.
- **Compatibilidad con GPU de consumo:** no disponible.
- **Despliegue:** ejecutable con Tarkh v2.5 R2b en ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2+FMA), con rutas para Android, iOS, macOS, Linux y Raspberry Pi 5 16 GB.
- **Latencia y throughput:** ver sección de benchmarks (25,4 t/s sostenidos en S24 Ultra; 991 ms de OCR en escritorio).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Formato/disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2 (`v2-S`/`v2-M`) | 34,66B en backbone MoE; 35,95B completos | 262K | HumanEval 79,27%, JSON/Tool AST 100% | Apache 2.0 | `.tarkh`, GGUF vision, `.dspk`, `.steer` |
| openbmb/MiniCPM-o-5_5 (upstream BF16) | 35,95B completos | 262K | referencia; resultados cuantitativos no disponibles aquí | Apache 2.0 | safetensors BF16 |
| GGUF Q4_K_M oficial de MiniCPM-o-5_5 | backbone 34,66B | 262K | no disponible | Apache 2.0 | GGUF Q4_K_M (19,71 GiB) |

La variante Tarkh reduce el tamaño a aproximadamente un 38-46% del GGUF Q4_K_M oficial (7,59 GiB y 9,05 GiB frente a 19,71 GiB), con una compresión de 7,13x-8,51x respecto al BF16 del backbone.

## Limitaciones y advertencias
- La abliteration reduce los rechazos de forma deliberada (0/20 en pruebas de frontera), lo que puede producir salidas inapropiadas o inseguras en producción y hay que considerarlo antes de usar el modelo en aplicaciones expuestas al público.
- El formato `.tarkh`, el drafter `.dspk` y el sidecar `.steer` son propietarios de Tarkh y requieren su runtime; no son directamente compatibles con llama.cpp, Ollama, vLLM o TGI.
- La publicación es una cuantización sub-3 bits (1,88-2,24 bpw) con reordenación Zipf, por lo que puede degradar la calidad respecto al checkpoint BF16 en tareas de razonamiento y generación larga; los datos de calidad disponibles se limitan a HumanEval y a métricas AST.
- La model card no declara idiomas soportados ni evalúa sesgos; no consta información sobre sesgos conocidos.
- No se han publicado benchmarks de MMLU, GSM8K u otros estándar que permitan comparar de forma directa con el upstream o con otros modelos de la misma categoría.
- Los parámetros que reporta el Hub (553,98M) no coinciden con los 34,66B declarados en la model card; conviene verificarlo antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero la abliteration introduce riesgos de seguridad que el usuario debe mitigar con moderación o filtros adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RTorney/MiniCPM-o-5_5-Abliterated-Tarkh-Mobile-v2
- Checkpoint stock relacionado: https://huggingface.co/RTorney/MiniCPM-o-5_5-Tarkh-Mobile-v2
- Modelo base: openbmb/MiniCPM-o-5_5 (no se ha proporcionado URL directa en la información disponible)
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
