# ThakiCloud/Qwen3-8B-NVFP4A16-INT8Head-B200

## Resumen

Qwen3-8B-NVFP4A16-INT8Head-B200 es una cuantización experimental del modelo Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`) publicada por ThakiCloud, identificada internamente como A82 (experimento D82, candidato H0). Aplica NVFP4A16 (pesos FP4 E2M1, grupo de 16, activaciones de 16 bits) a las 252 capas lineales del decodificador (servidas como 144 capas fusionadas) y INT8 weight-only simétrico con grupo de 128 únicamente a `lm_head`, dejando los embeddings en BF16. El resultado ocupa 5.438 GiB de memoria de pesos en una NVIDIA B200, con un tamaño efectivo de 5,65 bits por peso y un checkpoint de 5.784.430.720 bytes.

La relevancia de esta ficha no es el rendimiento absoluto del modelo, sino la metodología: el autor documenta un test de no inferioridad pre-registrado frente a un checkpoint anterior (A81) sobre un conjunto final de 10.210 ítems, junto con una corrección posterior del scorer numérico que rebajó las cifras publicadas inicialmente. El modelo se declara como liberación experimental de investigación, validada solo en un entorno muy estrecho (una B200, vLLM 0.29.0, modo thinking desactivado) y sin evaluación de seguridad ni de dominio.

La licencia heredada es Apache 2.0, y el repositorio ocupa 5,8 GB. No hay entrenamiento: solo calibración con el mismo fichero de calibración que A81.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B), capas lineales cuantizadas con compressed-tensors (252 módulos, 144 capas fusionadas) |
| Parametros totales | Base Qwen3-8B; recuento exacto del checkpoint no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 verificado (`--max-model-len 8192`); límite nativo de Qwen3-8B no verificado en esta ficha |
| Tipos de cuantizacion | NVFP4A16 (FP4 E2M1, grupo 16, activaciones 16 bits, GPTQ) en cuerpo; INT8 weight-only (simétrico, grupo 128) en `lm_head`; embeddings BF16; 5,65 bits/peso efectivos |
| Idiomas soportados | ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con formato `compressed-tensors` (checkpoint 5.784.430.720 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parámetros. ThakiCloud aplica GPTQ sobre todas las capas lineales del decodificador en formato NVFP4A16, un esquema de FP4 E2M1 con grupo de cuantización de tamaño 16 y activaciones de 16 bits, y reserva una cuantización INT8 weight-only simétrica por grupos de 128 exclusivamente para la cabeza de salida (`lm_head`). Los embeddings permanecen en BF16. No se preserva ningún módulo del cuerpo en INT8: los 46 módulos fusionados que A81 mantenía en INT8 (41 de atención y 5 de MLP) vuelven a NVFP4A16 en A82.

No hay entrenamiento ni ajuste fino posterior: el proceso es exclusivamente de calibración, con el mismo fichero de calibración que el checkpoint A81 y en un entorno fijado por versiones (81 paquetes fijados, coincidentes con los de A81; llm-compressor 0.15.0, compressed-tensors 0.20.1, vLLM 0.29.0, torch 2.13.0+cu130).

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat de Qwen3; todas las mediciones se hicieron con `enable_thinking=False`.
- Modo thinking de Qwen3: la plantilla admite el parámetro `enable_thinking`, pero el autor indica explícitamente que el modo thinking no está verificado en este checkpoint.
- Capacidades heredadas de Qwen3-8B: razonamiento, matemáticas y código, aunque no se han publicado verificaciones específicas en esta ficha.
- Soporte multilingüe declarado únicamente para coreano e inglés.
- Servido mediante la API OpenAI-compatible de vLLM (`vllm serve`, cliente `openai`, endpoint `/v1/chat/completions`).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Investigación sobre cuantización en FP4: el checkpoint sirve como referencia reproducible de un esquema NVFP4A16 con cabeza INT8, útil para comparar técnicas de cuantización sobre pesos FP4 en Blackwell. El autor publica el número de bits por peso y el tamaño exacto del checkpoint, lo que facilita la reproducibilidad.
- Evaluación de precisión numérica bajo cuantización: el autor mide diferencias en precisión sobre ítems numéricos (FINAL-82, 10.210 ítems) con un scorer que penaliza respuestas de un modelo cuantizado frente a BF16; este caso es directamente reproducible con el entorno documentado.
- Benchmark de motores de inferencia: permite medir el rendimiento de vLLM 0.29.0 con concurrency de 1, 8 y 32 peticiones y comparar throughput agregado entre A81, A82 y BF16.
- Exploración de despliegue de Qwen3-8B en B200: el ajuste de 5.438 GiB de pesos deja margen en una GPU de 192 GB para contextos de hasta 8192 tokens con `--gpu-memory-utilization 0.90`.
- Prototipado de asistentes en coreano e inglés sobre infraestructura owned: el modelo se carga con la API OpenAI y un `chat_template_kwargs` de `enable_thinking` a `False`, suficiente para prototipos conversacionales de una sola GPU.
- Estudio de no inferioridad de checkpoints cuantizados: el diseño de test pre-registrado con margen de −1,5 puntos sirve de plantilla metodológica para validar cuantizaciones alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de un conjunto propio, FINAL-82 (10.210 ítems), comparando A82 con A81 y BF16. Los valores son diferencias en puntos de precisión con intervalos de confianza del 95%, y se muestran tanto los publicados inicialmente como los recalculados tras corregir el scorer.

| Medida | Publicado inicialmente | Recalculado |
|---|---|---|
| SEL-82 A82 − A81, global | +1,49 (+0,88 a +2,10) | +0,81 (+0,23 a +1,40) |
| SEL-82 A82 − A81, numérico | +5,50 (+4,26 a +6,74) | +3,43 (+2,28 a +4,57) |
| SEL-82 A82 − BF16, global | +0,98 (+0,35 a +1,61) | +0,55 (−0,07 a +1,16) |
| SEL-82 A82 − BF16, numérico | +2,79 (+1,64 a +3,95) | +1,47 (+0,38 a +2,57) |
| FINAL-82 A82 − A81, global | +0,71 (+0,10 a +1,31) | +0,22 (−0,37 a +0,80) |
| FINAL-82 A82 − A81, numérico | +3,40 (+2,19 a +4,62) | +1,90 (+0,76 a +3,03) |
| FINAL-82 A82 − BF16, global | +0,76 (+0,15 a +1,38) | +0,23 (−0,38 a +0,83) |
| FINAL-82 A82 − BF16, numérico | +2,26 (+1,09 a +3,43) | +0,60 (−0,49 a +1,70) |
| FINAL-82 precisión numérica BF16 → A82 | 88,8% → 91,1% | 90,6% → 91,2% |
| FINAL-82 A82 acierta y A81 falla / al revés | 529 / 457 | 477 / 455 |

El test pre-registrado de no inferioridad de A82 frente a A81 sobre FINAL-82 da +0,71 puntos (IC 95% +0,10 a +1,31) frente a un margen de −1,5 puntos; tras el recálculo es +0,22 (−0,37 a +0,80), con el límite inferior por encima del margen. El veredicto `FINAL82_H0_PASS` no cambia. Solo se pre-registró no inferioridad unilateral: la ficha no permite afirmar superioridad de A82 sobre A81.

Otros datos de rendimiento: en el conjunto de selección, A82 queda significativamente por detrás de A81 en el eje de razonamiento (−3,47 puntos). Además, con 32 peticiones concurrentes, BF16 fue el de mayor throughput agregado de los tres checkpoints, por lo que A82 no es más rápido en todos los escenarios.

## Requisitos de hardware

- VRAM para pesos: 5,438 GiB en B200 según el autor (checkpoint de 5.784.430.720 bytes, 5,65 bits por peso). El tamaño del repo en Hugging Face es de 5,8 GB.
- GPU verificada: una única NVIDIA B200. El autor indica explícitamente que no está verificado en ninguna otra GPU, incluidas otras variantes Blackwell, Hopper o anteriores.
- GPU de consumo (RTX 4090, etc.): no verificado; el formato NVFP4A16 requiere soporte de hardware FP4, por lo que no hay evidencia de que funcione en GPUs consumer no Blackwell.
- Motor de servicio: vLLM 0.29.0 (`vllm/vllm-openai:v0.29.0`, torch 2.13.0+cu130); no verificado en otras versiones de vLLM, Transformers, TGI, SGLang ni llama.cpp.
- Latencia del servidor HTTP y otras cargas: no verificadas. Las mediciones usan el motor offline `vllm.LLM` con 1, 8 y 32 peticiones concurrentes (`max_num_seqs` 8, batch 8).
- Configuración de referencia: `vllm serve ThakiCloud/Qwen3-8B-NVFP4A16-INT8Head-B200 --max-model-len 8192 --gpu-memory-utilization 0.90 --generation-config vllm`.
- Decodificación medida: greedy (temperatura 0), semilla 0, `enable_thinking=False`. El `generation_config.json` incluido conserva los valores de muestreo de Qwen3 (temperatura 0,6, top-p 0,95, top-k 20), que las mediciones ignoraron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3-8B-NVFP4A16-INT8Head-B200 (A82) | Base 8B, 5,65 bits/peso, 5.438 GiB | 8192 verificado | NVFP4A16 + INT8 en `lm_head`, compressed-tensors | Apache 2.0 | Experimental, validado solo en B200 |
| ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200 (A81) | Base 8B; 46 unidades fusionadas en INT8 | No disponible | NVFP4A16 + INT8 en cuerpo y cabeza | Apache 2.0 | Experimental |
| Qwen/Qwen3-8B (BF16) | 8B | No disponible en esta ficha | BF16 safetensors | Apache 2.0 | Modelo base oficial |

A82 ocupa 0,479 GiB menos de memoria de pesos que A81. Tras el recálculo del scorer, la diferencia de precisión global de A82 frente a A81 en FINAL-82 es de +0,22 puntos con intervalo que incluye el cero, y frente a BF16 de +0,23 puntos con intervalo que también incluye el cero. En throughput con 32 peticiones concurrentes, BF16 supera a A82.

## Limitaciones y advertencias

- Liberación experimental de investigación: el autor indica que el checkpoint no está validado ni aprobado para producción ni para servicio comercial, y que no se ha realizado ninguna evaluación de seguridad ni de dominio.
- Alcance de validación muy estrecho: una B200, vLLM 0.29.0, modo thinking desactivado y decodificación greedy. Cualquier otro uso está sin verificar.
- El modo thinking no está verificado; todas las mediciones se hicieron con `enable_thinking=False`.
- Error de scoring corregido a posteriori: las cifras iniciales estaban sobrestimadas (por ejemplo, FINAL-82 A82 − A81 pasa de +0,71 a +0,22 puntos). El recálculo no sustituye a los tests pre-registrados.
- Ejes de razonamiento y numérico declarados insuficientes en potencia antes de ver los resultados; en el conjunto de selección, A82 queda −3,47 puntos por detrás de A81 en razonamiento.
- No se pre-registró ningún test de superioridad: no debe afirmarse que A82 sea más preciso que A81.
- Rendimiento: BF16 tiene mayor throughput agregado a 32 peticiones concurrentes, así que la ventaja de A82 no es universal.
- Idiomas declarados solo coreano e inglés; otras lenguas no verificadas.
- Riesgo de alucinación: no hay evaluación de seguridad ni de dominio que lo acote.
- Licencia Apache 2.0, pero la advertencia de no aprobación para uso comercial procede del propio autor.
- Cuantización NVFP4 dependiente de hardware Blackwell; no hay resultado alguno en GPUs anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4A16-INT8Head-B200
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4A16-INT8Head-B200/blob/main/MODEL_CARD.ko.md
- Checkpoint A81: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (revisión b968826d9c46dd6066d109eabc6255188de91218)
- Otros enlaces (paper, blog, repos, demos): no disponibles en la información proporcionada.
