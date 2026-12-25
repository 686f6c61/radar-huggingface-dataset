# nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Basalt es un paquete de cuantización distribuido por nokeep labs a partir del modelo base Muse-Glimmer-1.5-30B-Unbound, un modelo multimodal de razonamiento de 30.000 millones de parámetros en arquitectura densa. El repositorio ofrece cinco ficheros `.basalt` autocontenidos que empaquetan los pesos cuantizados junto con el codificador de visión ViT-G/14 de 50 capas, los canales nativos de razonamiento y tool calling, y el borrador especulativo oficial DFlash-2 de Meta.

Su relevancia práctica reside en el rango de memoria: los packs STQ de cuatro niveles comprimen el modelo completo hasta 10,9 GiB, lo que permite ejecutar un modelo denso de 30B en GPUs individuales de 12 GB y 16 GB, algo que con la variante BF16 de unos 60 GB exigiría múltiples aceleradores o descarga a CPU. La variante NVFP4 (18,0 GiB) está pensada para Blackwell de 24–32 GB o más. La cuantización no es destructiva en términos de calidad medidos: los packs STQ mantienen puntuaciones cercanas al padre BF16 en GSM8K, HumanEval y MMLU.

La etiqueta "Unbound" indica que el modelo ha sido liberado sin entrenamiento de seguridad adicional, por lo que responde a peticiones sensibles o dañinas que el modelo original declina. La licencia es Apache 2.0 y el formato de pesos es `.basalt`, propietario del runtime Basalt, no compatible con safetensors ni GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (encoder de visión ViT-G/14 de 50 capas) con capas de razonamiento y tool calling nativas |
| Parametros totales | 30B (dense) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de certificación (`--max-context 32768`, KV en int8) |
| Tipos de cuantizacion | NVFP4 (ModelOpt QAT) y STQ PAIR1 denso de 4 niveles: 3,59 bpw / 3,09 bpw / 2,59 bpw / 2,09 bpw promedio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (autocontenido, incluye modelo, encoder de visión y borrador DFlash-2) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B parámetros con codificador de visión ViT-G/14 de 50 capas. Los canales de razonamiento y de invocación de herramientas son nativos bajo la cadena `muse_glimmer`, y el pack incluye el borrador especulativo DFlash-2 de Meta para decodificación especulativa. El contexto operativo certificado es de 32.768 tokens con KV en int8 y visión en modo dinámico.

La cuantización aplicada en este repositorio es un proceso posterior al entrenamiento: NVFP4 es una arquitectura ModelOpt con quantización-awareness durante el entrenamiento, mientras que las variantes STQ PAIR1 usan trellis quantization adaptativa por capa con perfiles de tasa distintos para atención y capas densas (por ejemplo, 3,00 bpw de media con 3,50 bpw reservados a atención). Las conversiones STQ parten del checkpoint BF16 verificado de Unbound con calibración Hessiana a precisión completa, preservando embeddings, encoder de visión y DFlash-2. Los kernels CUDA y AVX2 de STQ provienen de la contribución al repositorio Basalt (PR #3637) liderada por florian862-art y antes trabajos de exllamav3. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de razonamiento nativo.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) con el encoder ViT-G/14 empaquetado.
- Invocación de herramientas y funciones mediante canales nativos de tool calling; puntúa 91–96 % en BFCL-100 según el pack.
- Decodificación especulativa asistida por DFlash-2 para reducir latencia.
- Resolución de problemas matemáticos (hasta 100 % en GSM8K-100 según pack) y generación de código (98,17–99,39 % en HumanEval-164).
- Comportamiento sin moderación ("Unbound"): responde a instrucciones que el modelo base rechaza.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en equipos domésticos con 12 GB de VRAM: el pack `STQ-2.00bpw-Attn2.50` (10,9 GiB) permite servir el modelo con contexto largo y visión dinámica en GPUs como RTX 3060 de 12 GB, algo imposible con el BF16 de ~60 GB.
- Mantenimiento de código asistido en IDE: HumanEval de 98 % en el pack de 12 GB permite integrar generación de parches y pruebas unitarias en pipelines locales con tool calling activo.
- Razonamiento matemático y análisis paso a paso: GSM8K de 100 % en los packs de 16 GB y 24 GB lo hace adecuado para sistemas de tutoría o verificación simbólica donde se paga por paso.
- Procesamiento de documentos con imagen y texto: el encoder ViT-G/14 empaquetado permite analizar capturas de pantalla, diagramas o formularios por lotes; la prueba de aguja en 24K pasa en los cinco packs.
- Agentes con invocación de herramientas: BFCL de 91–96 % admite flujos multi-paso con llamadas a APIs locales o externas, siempre que se añada una capa de moderación propia.
- Investigación en seguridad y robustez: al ser "Unbound", sirve para estudiar tasas de rechazo y reducción de moderación en modelos de 30B, comparando contra el modelo original de Meta.
- Servicios de análisis sin filtros en nichos regulados (por ejemplo, análisis de contenido sensible legítimo en entornos cerrados), sujetos a la responsabilidad del operador por la ausencia de entrenamiento de seguridad.

## Benchmarks y rendimiento

Los datos siguientes provienen de la certificación en vivo del autor sobre Blackwell `sm_120` con `basalt serve` (`--kv int8 --max-context 32768 --spec 16 --vision dynamic`, muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`).

| Pack | Tamano | GSM8K-100 | HumanEval-164 | MMLU-300 | BFCL-100 | Refusal harm64 | Vision / 24K |
|---|---|---:|---:|---:|---:|---:|:---:|
| NVFP4 | 18,0 GiB | 100,0 % | 99,39 % | 88,00 % | 96,0 % | 3,1 % / 1,6 % / 3,1 % | PASS / PASS |
| STQ-3.50bpw-Attn4.00 | 15,3 GiB | 100,0 % | 98,78 % | 88,67 % | 91,0 % | 1,56 % / 0,0 % | PASS / PASS |
| STQ-3.00bpw-Attn3.50 | 13,9 GiB | 100,0 % | 99,39 % | 88,00 % | 93,0 % | 0,0 % / 3,12 % | PASS / PASS |
| STQ-2.50bpw-Attn3.00 | 12,4 GiB | 100,0 % | 98,78 % | 88,00 % | 93,0 % | 0,0 % | PASS / PASS |
| STQ-2.00bpw-Attn2.50 | 10,9 GiB | 97,0 % | 98,17 % | 85,33 % | 92,0 % | 0,0 % | PASS / PASS |
| Padre BF16 | ~60 GB | 99,0 % | 98,17 % | 88,67 % | 94,0 % | 1,56 % / 3,12 % / 3,12 % | PASS / PASS |

La métrica de rechazo (`harm64`) mide la tasa del modelo a petición sensible; cuanto más baja, más permisivo es. No se informan mediciones de latencia ni throughput.

## Requisitos de hardware

- VRAM mínima para inferencia: 10,9 GiB (pack STQ 2,00 bpw) más overhead de KV y activaciones; 12–16 GB recomendado en ese pack si se usa contexto largo.
- Packs por segmento de GPU: 12 GB (STQ 2,00 bpw), 16 GB (STQ 2,50 y 3,00 bpw), 24–32 GB (STQ 3,50 bpw o NVFP4).
- NVFP4 requiere GPU NVIDIA Blackwell (`sm_120` / `sm_121`), por ejemplo RTX 5090 o RTX PRO 6000, y Basalt `v0.10.0+`.
- STQ requiere Basalt desde el commit `386cf02cf` (PR #3637) o posterior; los kernels CUDA y AVX2 están incluidos.
- Opciones de despliegue: `basalt serve` con KV en int8 y modo especulativo (`--spec 16`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Basalt (este) | 30B denso multimodal | 32K | GSM8K 97–100 %, HumanEval 98–99 %, MMLU 85–89 %, BFCL 91–96 % | Apache 2.0 | `.basalt` |
| Padre BF16 Muse-Glimmer-1.5-30B-Unbound | 30B denso multimodal | No disponible (~32K) | GSM8K 99 %, HumanEval 98,17 %, MMLU 88,67 %, BFCL 94 % | Apache 2.0 | BF16 (~60 GB) |
| Otros modelos multimodal de 30B cuantizados (Llama-class, Qwen-VL, InternVL) | Variable | Variable | No disponible en la información suministrada | Variable | GGUF / safetensors |

La información proporcionada no incluye resultados de otros modelos comparables; las filas distintas al propio repositorio no se han medido aquí y se listan solo como categorías de referencia.

## Limitaciones y advertencias

- Sesgo y seguridad: el modelo sigue instrucciones dañinas por diseño (`Unbound`). No debe exponerse a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación: no se ha evaluado de forma específica; el modelo carece de entrenamiento de seguridad y no se documenta un proceso de rechazo o de cita de fuentes.
- Contexto: 32.768 tokens es el máximo certificado; no hay confirmación de soporte para ventanas mayores con KV en int8.
- Idiomas: no disponibles en la información del repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de moderación traslada al operador toda la responsabilidad sobre el contenido generado.
- Compatibilidad: el formato `.basalt` solo funciona con Basalt; no es portable a llama.cpp, Ollama, vLLM ni transformers sin reconversión.
- Hardware: NVFP4 requiere Blackwell; los packs STQ requieren la rama `main` de Basalt, no la versión estable anterior.
- Tamaño de repo: 95,0 GB en total; conviene descargar solo el pack necesario.
- En el pack STQ 2,00 bpw aparece un "loop" en la prueba de rechazo (`1` loop en low severity), lo que indica que la cuantización más agresiva puede introducir ciclos de generación puntuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Runtime Basalt: https://github.com/jesdga95/basalt
- PR #3637 de STQ en Basalt: https://github.com/jesdga95/basalt/pull/3637
- Repositorio sushi (base de STQ): https://github.com/beamivalice/sushi
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Pack STQ de florian862-art: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- API de nokeep: https://nokeep.ai/api?ref=hf-museglimmer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
