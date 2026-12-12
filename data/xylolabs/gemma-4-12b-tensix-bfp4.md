# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

Gemma 4 12B Tensix BFP4 es una cuantización del modelo multimodal google/gemma-4-12B realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo conserva la arquitectura original del Gemma 4 12B (transformer denso con torre de visión, pipeline any-to-any) y sustituye los pesos de las capas de atención y MLP por formatos de coma flotante por bloques (bfloat4_b y bfloat8_b), almacenados directamente como tiles Tensix en lugar de safetensors convencionales.

La relevancia de esta ficha es doble: por un lado demuestra el estado del ecosistema de cuantización para hardware no-GPU (NPU de Tenstorrent), y por otro ofrece métricas de degradación medibles (KL divergence frente a BF16) que permiten evaluar el coste de comprimir a 4 bits por bloque. Con 12.966.363.184 parámetros totales y un repositorio de 21,9 GB, el modelo se distribuye en dos carpetas empaquetadas (BFP4 de 10,297 GB y BFP8 de 15,746 GB).

El modelo está pensado para despliegues en placas TT-QuietBox 2 con chips Blackhole, no para GPU convencional. Requiere el runtime tensix-runner (commit e4361257 o posterior) y TT-NN 0.83.0. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (any-to-any) con torre de visión; pesos cuantizados en formato block floating point (bfloat4_b / bfloat8_b) sobre tiles Tensix |
| Parámetros totales | 12.966.363.184 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (atención y MLP en bfloat4_b, resto bf16) y BFP8 (atención y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estándar; conversión a bf16 vía `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B es un transformer denso multimodal de la familia Gemma 4 (Gemma Team, arXiv:2607.02770), con pipeline any-to-any que incluye torre de visión. Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento de tipo block floating point (BFP) sobre las matrices de atención y proyecciones MLP, manteniendo el resto de pesos en bf16. La técnica BFP agrupa valores en bloques con un exponente compartido, lo que reduce el rango dinámico necesario por elemento y permite 4 bits efectivos por valor con menor error que una cuantización escalar uniforme.

Los pesos resultantes se almacenan como bytes de tiles TT-NN, el formato nativo de los núcleos Tensix, evitando la conversión en tiempo de carga. La evaluación de degradación se mide como divergencia KL media sobre 8.184 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de tolerancia de 1,5 veces la referencia Q4_K_M. No se documentan en la información disponible detalles sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificación (la model card indica decodificación plana sin MTP).

## Capacidades

- Generación de texto y razonamiento en el modelo base Gemma 4 12B (capacidades heredadas, no reentrenadas).
- Procesamiento multimodal any-to-any según el pipeline declarado, aunque la torre de visión no se ejecuta todavía en el dispositivo Blackhole (solo prompts de texto).
- Generación de código y matemáticas: capacidades del modelo base, no verificadas de forma independiente en esta cuantización.
- Soporte multilingüe: la evaluación KL cubre inglés y coreano; el resto de idiomas del modelo base no está documentado en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en NPU Tensix con decodificación trazada (traced decode) y batch 1.

## Casos de uso

- Despliegue en placas TT-QuietBox 2 con chips Blackhole: el modelo está empaquetado específicamente para tensix-runner y TT-NN, por lo que es la opción directa para servir Gemma 4 12B en hardware Tenstorrent sin GPU.
- Inferencia de texto de baja potencia: con 61,3 W en decodificación (BFP4) y 18,5 tok/s, encaja en entornos con restricciones energéticas donde el rendimiento por vatio prima sobre la latencia absoluta.
- Evaluación de cuantización BFP4 vs BFP8: la diferencia de KL (0,07334 vs 0,00201) permite decidir el formato según tolerancia a la degradación en tareas sensibles.
- Prototipado de pipelines any-to-any en texto: al no ejecutarse aún la torre de visión en dispositivo, se usa para validar flujos de texto antes de migrar a multimodal.
- Investigación en hardware alternativo: sirve como referencia reproducible para comparar NPUs Tensix frente a GPU en cargas de 12B parámetros.
- Fine-tuning o destilación posterior: la conversión a bf16 vía `tensix_bfp.packed` permite reutilizar los pesos en Transformers para experimentos fuera de la NPU.
- Serving de contexto largo en batch 1: la decodificación a profundidad 4096 mantiene 17,9 tok/s (BFP4), adecuada para asistentes de documento único.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole de una placa p300c, batch 1, decodificación plana (sin MTP), relojes de fábrica, media de 3 ejecuciones con tensix-runner:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia decode (W) | KL media a BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 | 2.675 | 191,4 | 18,5 | 17,9 | 61,3 | 0,07334 |
| BFP8 | 2.765 | 185,2 | 16,5 | 16,0 | 65,7 | 0,00201 |

La KL se mide sobre 8.184 posiciones de inglés y coreano, con límite de 1,5 veces la referencia Q4_K_M. En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 24 y 47 coinciden con PCC ≥ 0,99997. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, chip Blackhole (placa p300c, TT-QuietBox 2). No está pensado para GPU.
- VRAM: no aplica; el modelo ocupa 10,297 GB (BFP4) o 15,746 GB (BFP8) empaquetado en el repositorio.
- GPU recomendadas: no disponible; el modelo no se ejecuta en CUDA sin conversión previa a bf16.
- Consumer GPU: no soportado de forma nativa; tras descomprimir a bf16 (~26 GB) podría caber en GPU de 32 GB o más, pero no es el caso de uso previsto.
- Despliegue: tensix-runner (commit e4361257 o posterior) sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0); conversión a bf16 con `tensix_bfp.packed` para Transformers.
- Latencia y throughput: primer token en 191,4 ms (BFP4) y 185,2 ms (BFP8) con prompt de 512; decodificación de 18,5 y 16,5 tok/s respectivamente; consumo de 61,3 y 65,7 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Tensix BFP4 (este) | 12,97 B | no disponible | Tiles Tensix, NPU Blackhole | Apache 2.0 | Hugging Face, 144 descargas |
| google/gemma-4-12B | 12 B (aprox.) | no disponible | safetensors / GPU | Apache 2.0 (según card base) | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de Gemma 4 12B | 12 B | no disponible | GGUF / CPU-GPU | Apache 2.0 | Comunidad |

La comparación directa con otras cuantizaciones de 4 bits no está disponible en la información proporcionada; la model card solo cita Q4_K_M como referencia de tolerancia KL, sin publicar sus métricas.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo: solo admite prompts de texto pese al pipeline any-to-any.
- Degradación medible en BFP4: KL media de 0,07334 frente a 0,00201 en BFP8; tareas sensibles a la precisión deberían usar BFP8.
- Dependencia estricta de tensix-runner e4361257 o posterior y TT-NN 0.83.0; versiones anteriores no cargan los tiles empaquetados.
- Los pesos no están en safetensors estándar: requieren descomprimir a bf16 para usarse en Transformers, con el coste de almacenamiento asociado.
- Idiomas evaluados limitados a inglés y coreano; el comportamiento en castellano no está documentado.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 4 12B, no evaluados en esta cuantización.
- Licencia Apache 2.0 heredada; las modificaciones se listan en NOTICE, sin restricciones comerciales adicionales conocidas.
- Sin datos publicados de tool calling, modo thinking ni benchmarks de tareas; no apto para producción en esos escenarios sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4/blob/main/BENCHMARKS.md
