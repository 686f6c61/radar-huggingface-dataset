# seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit

## Resumen

Este repositorio contiene un modelo borrador (draft model) para decodificación especulativa DFlash-2 en formato MLX, derivado del asistente Muse-Glimmer-1.5-30B-INT4 de Meta. No es un modelo autónomo: debe emparejarse con un modelo objetivo (Muse-Glimmer-1.5-30B en 4 o 6 bits) para acelerar la generación en Apple Silicon mediante verificación paralela de tokens candidatos.

Lo publica el usuario seudonym (no Meta) como reempaquetado bit-exacto del checkpoint QAT `uint4` de Meta, conservando los códigos de cuantización y convirtiendo las escalas a BF16 para aprovechar los ALUs nativos de BF16 en chips M3-M5. Ocupa 1,9 GB en el repositorio y declara 36 proyecciones cuantizadas en 4 bits (`group_size=64`) más 45 tensores en BF16 sin cuantizar.

Su relevancia práctica es el aumento de throughput en Macs: según la model card, eleva la decodificación sostenida hasta 2,51× en el objetivo QAD-INT4 y 1,55× en el objetivo oQ6e, con tasas de aceptación del 91-98 % en los workloads medidos en un M5 Max. La licencia es Apache-2.0, sujeta a la política de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con módulo borrador DFlash-2 (decodificación especulativa); config con `block_size=16`, `mask_token_id=201818`, `target_layer_ids=[1, 13, 25, 37, 49]`, `sliding_window=2048` |
| Parametros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el borrador; ventana deslizante de 2048 tokens en config DFlash-2. El contexto final depende del modelo objetivo |
| Tipos de cuantizacion | 4-bit `uint4` QAT, `group_size=64`, escalas y sesgos en BF16; 45 tensores retenidos en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeta a la `USAGE_POLICY.md` de Meta |
| Formato de pesos | MLX (`safetensors`), 1,87 GB (1,74 GiB), 153 tensores; repo de 1,9 GB |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: reempaqueta el checkpoint QAT `Muse-Glimmer-1.5-30B-INT4-assistant` de Meta como borrador DFlash-2 para servicios omlx y mlx-vlm en Apple Silicon. Preserva bit-exactamente los códigos `uint4` de los 36 tensores proyectados (capa `fc` y 5 capas × 7 proyecciones `q/k/v/o` y `gate/up/down`, con `weight`, `scales` y `biases`), derivados del formato `fractional_q4 (gs=256)` original; las escalas se convierten a `bfloat16` con ~0,5 % de redondeo relativo medio.

Mantiene 45 tensores sin cuantizar en BF16: el selector de candidatos (`hidden_projection`, `predecessor_codebook`, `successor_codebook`), 20 convoluciones causales dinámicas (`attention_conv`, `mlp_conv`) y 22 normalizaciones de capa/QK. Esta mezcla justifica la instrucción explícita de configurar `dflash_draft_quant_enabled: false` en el objetivo, ya que el borrador ya está cuantizado por QAT. No se documenta el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto acelerada como borrador especulativo: produce bloques de tokens candidatos que el modelo objetivo verifica en paralelo.
- Aceleración cuantificada por workload: la model card reporta aumentos de 5,51× en codificación Python, 5,03× en extracción JSON estructurada y 3,83× en razonamiento matemático multietapa (QAD-INT4, M5 Max).
- Compatibilidad con decodificación greedy y muestreo con temperatura (la configuración recomendada usa `temperature=1.0`, `top_p=0.95`, `top_k=64`, `dflash_block_size=8`).
- Módulo de verificación adaptativa (`dflash_verify_mode: adaptive`) integrable en omlx 0.8.7+.
- Capacidades multimodales heredadas del stack mlx-vlm del que forma parte el modelo base, aunque no se documentan tareas de visión en la model card.
- Funcionalidad limitada: no genera respuestas finales por sí solo; requiere emparejamiento con un objetivo Muse-Glimmer-1.5-30B.

## Casos de uso

- Codificación asistida en local en Mac: emparejado con Muse-Glimmer-1.5-30B-QAD-INT4 en un Mac de 32-36 GB, acelera edición de código hasta unos 74-97 tok/s sostenidos, útil para autocompletado y refactorización interactiva.
- Extracción estructurada de JSON: con una tasa de aceptación del 97,6 % en la prueba de referencia, permite pipelines de extracción de datos en local reduciendo latencia frente a la decodificación simple.
- Razonamiento matemático multietapa: el borrador mantiene 91,2 % de aceptación, acelerando 3,83× respuestas con paso a paso en cuadernos o agentes locales.
- Asistentes de agentes en portátil: al integrarse con la verificación adaptativa de omlx, genera ciclos de herramienta y respuesta con menos latencia en equipos Apple de gama alta.
- Desarrollo sin conexión en Macs M3-M5: el repo BF16 aprovecha los ALUs nativos de BF16 y aporta la mayor velocidad medida frente al build FP16 experimental.
- Evaluación y despliegue de decodificación especulativa: el repositorio sirve como caso reproducible para medir aceptación de borradores DFlash-2 y comparar cuantizaciones QAT frente a QAD en Apple Silicon.

## Benchmarks y rendimiento

Datos reportados por el autor en M5 Max con oMLX 0.8.7, objetivo QAD-INT4, prompts cortos y decodificación greedy:

| Workload | DFlash OFF | DFlash ON | Tok/cycle | Aceptación | Aceleración | Parity greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Codificación Python (`is_valid_bst`) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4 % (169/181) | 5,51× | 100 % exacta |
| Extracción JSON estructurada | 28,4 tok/s | 143,0 tok/s | 9,86 | 97,6 % (122/125) | 5,03× | 100 % exacta |
| Razonamiento matemático multietapa | 28,1 tok/s | 107,4 tok/s | 6,68 | 91,2 % (208/228) | 3,83× | 100 % exacta |

En ejecuciones sostenidas de miles de tokens, el autor reporta 73,8-97,2 tok/s con QAD-INT4 y 53,6-72,2 tok/s con oQ6e en M5 Max. Un M1 Max (64 GB, oMLX 0.8.9) independiente habría medido 83,8 % de aceptación y 3,82 tok/ciclo. Comparativas directas BF16 frente a FP16 en M5 Max: 107,2 frente a 93,5 tok/s en edición de código y 96,1 frente a 76,0 tok/s en muestreo sobre QAD-INT4; 67,9 frente a 73,6 y 57,9 frente a 59,1 sobre oQ6e. No se publican benchmarks de calidad MMLU, HumanEval ni GSM8K para este borrador.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M1-M5) con memoria unificada; omlx 0.8.7+ o mlx-vlm ≥ 0.8.1.
- Memoria residente combinada: 18,1 GiB con objetivo QAD-INT4 (Macs de 32-36 GB) y 27,3 GiB con objetivo oQ6e (Macs de 48-128 GB).
- M3/M4/M5: usar este repositorio con escalas BF16; M1/M2 sin ALUs BF16 nativos: build experimental FP16 disponible, sin benchmarks del autor en ese hardware.
- Despliegue: mlx-vlm y omlx; no se mencionan vLLM, llama.cpp, Ollama ni TGI, orientados a otro ecosistema y formatos.
- Latencia: decodificación sostenida de 54-72 tok/s con oQ6e y 74-97 tok/s con QAD-INT4 en M5 Max; picos por workload de 107-146 tok/s.

## Comparativa con modelos similares

| Modelo | Rol | Cuantización | Memoria combinada | Aceleración | Licencia |
|---|---|---:|---:|---:|---|
| QAT-INT4-DFlash2-MLX-4bit (este) | Borrador | 4-bit gs=64 + BF16 | 18,1 / 27,3 GiB (según objetivo) | 2,51× (QAD) / 1,55× (oQ6e) | Apache-2.0 + política de Meta |
| DFlash2-MLX-4bit-FP16 (seudonym) | Borrador alternativo | FP16 experimental | No disponible | No disponible | Apache-2.0 + política de Meta |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | Objetivo | 4-bit QAD | 18,1 GiB con este borrador | 2,51× con borrador | Apache-2.0 + política de Meta |
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | Objetivo | 6-bit | 27,3 GiB con este borrador | 1,55× con borrador | Apache-2.0 + política de Meta |

No se dispone de comparativas con otros borradores de decodificación especulativa (por ejemplo Eagle o Medusa) en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un objetivo Muse-Glimmer-1.5-30B emparejado no produce respuestas, y las mediciones de rendimiento solo aplican a ese emparejamiento.
- Debe configurarse `dflash_draft_quant_enabled: false` en el objetivo; cuantizar de nuevo el borrador degradaría los 45 tensores BF16 y el selector de candidatos.
- La ganancia depende del workload: es mayor en código y JSON (5,0-5,5×) y menor en matemáticas (3,8×); en ejecuciones largas se estabiliza en 73,8-97,2 tok/s con QAD-INT4.
- Solo está probado en Apple Silicon; no hay soporte documentado para CUDA ni para GPUs NVIDIA.
- Los benchmarks provienen del autor (M5 Max) y de registros de la comunidad (M1 Max); no se han reproducido de forma independiente ni hay métricas de calidad del modelo base en esta ficha.
- La licencia Apache-2.0 queda sujeta a la `USAGE_POLICY.md` de Meta, que puede imponer restricciones adicionales al uso comercial del modelo base; conviene revisarla antes de producción.
- Los idiomas soportados no están documentados; las tasas de aceptación pueden variar en lenguas distintas de las evaluadas.
- El build FP16 para M1/M2 está marcado como experimental y sin benchmarks del autor.
- No se ha publicado información sobre sesgos ni sobre el dataset de entrenamiento; no hay datos para evaluar riesgos de alucinación del borrador más allá de la paridad greedy del 100 % reportada en las pruebas cortas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base (6 bits): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo recomendado (oQ6e 6-bit): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Objetivo recomendado (QAD-INT4 4-bit): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Build experimental FP16 para M1/M2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16
- Benchmarks en Apple Silicon: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Política de uso de Meta: no disponible como URL directa en la información proporcionada
