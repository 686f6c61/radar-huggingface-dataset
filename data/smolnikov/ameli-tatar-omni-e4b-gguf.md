# smolnikov/Ameli-Tatar-Omni-E4B-GGUF

## Resumen

Ameli-Tatar-Omni-E4B v1.0 es un modelo multimodal (texto, visión y audio) orientado al tataro, desarrollado por Smolnikov Research (Kazán) para el ecosistema CapyAgent. Se distribuye en formato GGUF y deriva de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` mediante un pipeline de post-entrenamiento en dos etapas (`W44` SFT y `W44b` weight soup + RLVR). El modelo maneja aproximadamente 4.000 millones de parámetros efectivos y sigue una arquitectura tipo Gemma-4 Omni.

Su relevancia reside en el soporte nativo del tataro en cirílico: el vocabulario de 262K tokens cubre las 12 letras cirílicas del tataro (`Ә Җ Ң Ө Ү Һ ә җ ң ө ү һ`) y 161 tokens subword/palabra nativos, evitando la fragmentación byte-level UTF-8 habitual en tokenizadores multilingües de 4B-9B. Además incorpora torres de visión y audio congeladas bit a bit durante el post-entrenamiento, y está pensado para ejecutarse en GPU de consumo con 6-10 GB de VRAM.

La licencia es `openmdw-1.1` (etiquetada como `other` en Hugging Face) y los idiomas declarados son tataro (`tt`), ruso (`ru`) e inglés (`en`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4 Omni (multimodal texto + visión + audio), ~4B parámetros efectivos |
| Parametros totales | no disponible (el autor indica ~4B efectivos; no se detalla el total) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configurado en el ejemplo de `llama-server` con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (imatrix, embed/out/ssm en Q6_K) y Q8_0; proyectores mmproj en Q8_0 y BF16 |
| Idiomas soportados | tataro (tt), ruso (ru), inglés (en) |
| Licencia | openmdw-1.1 (`other`) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` y de `smolnikov/Ameli-Omni-E4B-GGUF`, y adopta la arquitectura Omni de Gemma-4 con torres separadas de visión y audio. El post-entrenamiento se organiza en dos etapas. La etapa `W44` (SFT) utilizó 1.822 filas de entrenamiento auditadas y 101 de evaluación, centradas en tool calling agéntico en tataro literario en cirílico (`tool_select`, `error_recovery`, `no_tool_safety`, code-switching ruso-tataro de Kazán), QA técnica y de negocios en tataro, traducción bilingüe RU<->TT, prosa limpia de `fineweb-2 tat_Cyrl` y replay en RU/EN, con cero fugas de kazajo, turco o marcas.

La etapa `W44b` combina un weight soup con coeficiente 0.40 y RLVR con SAPO+GDPO conciso en tataro, durante 96 pasos sobre 508 prompts verificables. El objetivo es recuperar el conocimiento STEM de la base y comprimir la verbosidad de las etiquetas think en tareas cortas de clasificación y examen en tataro, con conjuntos disjuntos en 10-gramas respecto a `TUMLU` y `SIB-200`. Las torres de visión y audio permanecen congeladas bit a bit.

## Capacidades

- Generación de texto y razonamiento en tataro, ruso e inglés, con modo de razonamiento configurable (`--reasoning-format deepseek` en llama.cpp).
- Procesamiento de imagen: OCR, extracción de documentos escaneados, botones de interfaz y gráficos de barras (5/5 en la suite de visión del autor).
- Procesamiento de audio mediante el proyector multimodal (`mmproj`), aunque no se detallan métricas específicas de audio en la información disponible.
- Tool calling y function calling, con suites específicas de selección de herramienta (`tool_select_tt` 14/15; `tool_select` RU 25/25).
- Comportamiento agéntico multi-paso: recuperación de errores, ejecución en sandbox y control de seguridad cuando no procede usar herramientas (`no_tool_safety` 9/10 en tataro y 20/20 en ruso).
- Code-switching ruso-tataro de Kazán (5/5 en la suite correspondiente).
- Traducción bilingüe RU<->TT.
- Identidad controlada: 100% en pureza de cirílico tataro en `Identity-TT-20` y 0 afirmaciones de marcas de terceros.

## Casos de uso

- Atención al cliente en tataro: conversaciones multi-turno con hasta 32.768 tokens de contexto, con el tokenizador nativo evitando la fragmentación UTF-8 en las letras cirílicas específicas del tataro.
- Asistentes agénticos con tool calling en tataro: selección de herramienta (93,3% en `tool_select_tt`) y code-switching ruso-tataro para entornos bilingües de Kazán.
- Traducción y localización RU<->TT: generación de textos administrativos, correspondencia comercial y documentación técnica bilingüe.
- Procesamiento de documentos escaneados: OCR y extracción de campos mediante la torre de visión (5/5 en la suite de OCR y documentos escaneados).
- Análisis de gráficos e interfaces: interpretación de gráficos de barras y botones de UI en flujos de automatización.
- Educación y exámenes en tataro: tareas de clasificación corta y preguntas de conocimiento general (TUMLU-tatar 47,67%; Human and Society 70,0%).
- Automatización de pipelines con API compatible OpenAI: el ejemplo de `llama-server` expone `/v1/chat/completions`, integrable en servicios existentes.
- Ejecución en GPU de consumo: el Q4_K_M de 5,33 GB permite desplegar el modelo completo con visión y audio en tarjetas de 6-10 GB de VRAM.

## Benchmarks y rendimiento

Evaluación del autor en `Q4_K_M`, `temp=0.0`, `llama-server`, harness zero-shot idéntico:

| Modelo | TUMLU-tatar (n=795) | SIB-200 tat_Cyrl (n=204) | Agent-TT-40 | Identity-TT | Fugas kazajo/turco/conf. | Visión (5 OCR/UI/Chart) | Agent80-RU |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ameli-Tatar-Omni-E4B v1.0 (W44b s96) | 47,67% (379/795) | 76,96% (157/204) | 85,0% (34/40) | 100,0% | 0/0/0 | 5/5 (100%) | 96,2% (77/80) |
| Ameli-Omni-E4B v1.0 (base antes de W44) | 51,82% (412/795) | 76,47% (156/204) | 82,5% (33/40) | 70,0% | 0/0/0 | 5/5 (100%) | 93,8%+ |
| tweety-7b-tatar-v24a (Q4_K_M) | 30,69% (244/795) | 2,45% (5/204) | 25,0% (10/40) | 95,0% | 0/0/0 | Solo texto | no disponible |

Desglose de `TUMLU-tatar` (Ameli-Tatar-Omni-E4B v1.0): Human and Society 70,0%, Geography 66,0%, Biology 48,0%, History 47,0%, Maths 46,3%, Chemistry 44,0%, Physics 34,0%, Native L&L 26,0%. La variante `W44b s48` alcanzó 49,31% global con Maths 56,8% y Native L&L 34,0%.

Desglose de `Agent-TT-40`: `tool_select_tt` 14/15 (93,3%), `code_switch_tt` 5/5 (100%), `no_tool_safety_tt` 9/10, `error_recovery_tt` 6/10. Desglose de `Agent80-RU`: `tool_select` 25/25, `no_tool_safety` 20/20, `error_recovery` 14/15, `sandbox_exec` 18/20, HYGIENE 1,00 en las cuatro dimensiones. `Identity-RU`: 19/20 (95,0%).

## Requisitos de hardware

- VRAM estimada: Q4_K_M pesa 5,33 GB y Q8_0 pesa 8,00 GB; a estos pesos hay que sumar el proyector multimodal (560 MB en Q8_0 o 992 MB en BF16).
- GPU recomendadas: el autor indica GPU de consumo con 6-10 GB de VRAM para el conjunto completo; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con el Q4_K_M más `mmproj` Q8_0 en tarjetas de 6-10 GB de VRAM; el Q8_0 requiere más margen.
- Opciones de despliegue: `llama-server` de llama.cpp con `-ngl 99`, `-fa on` y caché KV cuantizada `-ctk q8_0 -ctv q8_0`, exponiendo API compatible OpenAI. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TUMLU-tatar | SIB-200 tat_Cyrl | Multimodal | Licencia |
|---|---|---:|---:|---:|---|---|
| Ameli-Tatar-Omni-E4B v1.0 | ~4B efectivos | 32768 | 47,67% | 76,96% | Texto + visión + audio | openmdw-1.1 |
| Ameli-Omni-E4B v1.0 | ~4B efectivos | no disponible | 51,82% | 76,47% | Texto + visión + audio | no disponible |
| tweety-7b-tatar-v24a | 7B (por nombre) | no disponible | 30,69% | 2,45% | Solo texto | no disponible |

El modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` sería una referencia adicional, pero no se ofrecen métricas comparativas suyas en la información disponible.

## Limitaciones y advertencias

- En `TUMLU-tatar` el modelo rinde por debajo de su base previa a W44 (47,67% frente a 51,82%), debido al ajuste específico y al weight soup aplicado.
- `Native L&L` en tataro obtiene solo 26,0% y `Physics` 34,0%; el rendimiento en conocimiento nativo de lengua y literatura tataras es bajo.
- `error_recovery_tt` queda en 6/10, lo que indica recuperación de errores frágil en flujos agénticos en tataro.
- En `SIB-200 tat_Cyrl` quedan 9 respuestas vacías sobre 204, y en `TUMLU-tatar` el porcentaje de respuestas no vacías es de 57,9%.
- Las métricas provienen del harness propio del autor (CapyAgent), sin comparación con evaluaciones independientes de terceros.
- La licencia `openmdw-1.1` está etiquetada como `other`; no se detallan en la información disponible las restricciones específicas para uso comercial, que conviene revisar en el archivo `LICENSE` del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo recién publicado y sin validación comunitaria.
- No hay datos de rendimiento en audio ni de latencia en producción.
- Riesgo de alucinación: no se reportan tasas de alucinación; el autor declara 0 fugas de marcas de terceros en la suite de identidad, pero esta medición es interna.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF
- Ameli Model Hub: https://huggingface.co/smolnikov/ameli
- Colección Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Log de benchmarks: `benchmarks_tatar.json` (incluido en el repositorio)
- Checksums: `sha256sums.txt` (incluido en el repositorio)
