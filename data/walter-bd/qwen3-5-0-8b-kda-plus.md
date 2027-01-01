# walter-bd/Qwen3.5-0.8B-KDA-Plus

## Resumen

Qwen3.5-0.8B-KDA-Plus es una release de investigación publicada por el usuario walter-bd que aplica una modificación de memoria denominada KDA+ sobre el modelo causal base Qwen/Qwen3.5-0.8B. El repositorio no contiene un modelo afinado desde cero, sino una conversión de arquitectura más cinco checkpoints de adaptadores (*adapter-only*) para el mismo LM congelado, cada uno en un fichero `*_weights.pt` (FP32) que se carga por encima del modelo base. La propuesta sustituye 18 de los 24 bloques del transformer por bloques KDA+ (16 cabezas de anchura 128), conservando la convolución, la normalización y la *output gate* de Qwen.

Su relevancia es estrictamente de investigación: el conversor sin entrenamiento reproduce la salida original (512/512 tokens greedy coincidentes, KL 1,15e-11) y los adaptadores mejoran métricas sintéticas de memoria asociativa, como el *overwrite* (57,03% en el arm base A0 frente a 96,88–99,22% en los adaptadores) o el *multi-hop recall* (62,50% frente a 46,88–54,69%). No es un modelo listo para producción: no soporta el estándar de llama.cpp, Ollama ni LM Studio, y requiere una build personalizada con el operador `GGML_OP_KDA_PLUS` aún no publicada.

El modelo base tiene 0,8 mil millones de parámetros nominales según su identificador. El alcance del recuento de parámetros no está verificado, y el tamaño del repo (2,6 GB) incluye los pesos base, los adaptadores y los ficheros GGUF parciales, no debe interpretarse como tamaño del checkpoint adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 24 bloques, de los cuales 18 son KDA+ (16 cabezas de anchura 128) y 6 son bloques de atención completa; se conservan convolución, normalización y *output gate* de Qwen |
| Parámetros totales | 0,8B nominales (Qwen/Qwen3.5-0.8B); alcance del recuento no verificado |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenables de los adaptadores | 2.764.800 (C1, B5); 4.921.344 (C1_plus_lora, B5_plus_lora); 1.081.344 nuevos sobre C1+LoRA (C1_plus_lora_plus_kvlora) |
| Longitud de contexto | no disponible (los experimentos usan secuencias de 512 tokens y sondas hasta 4096) |
| Tipos de cuantización | GGUF (versión preliminar con operador KDA+ no estándar); pesos del adaptador en FP32; modelo base en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (se mantienen los términos de acceso del modelo base) |
| Formato de pesos | safetensors (base) + `*_weights.pt` (adaptadores PyTorch FP32, no son checkpoints PEFT) + GGUF (requiere build propia) |

## Arquitectura y entrenamiento

Qwen3.5-0.8B-KDA-Plus sustituye la atención estándar en 18 de los 24 bloques por una regla de actualización de estado recurrente por cabeza (KDA+). Dada una clave $k$ normalizada, una query escalada $q$, unos logits de puerta $(a, b_0, w_0)$ y un estado previo $S$, el modelo calcula $g = -\exp(A_{log})\,\mathrm{softplus}(a)$, $d = \exp(g)$, $b = \sigma(b_0)$, $w = \sigma(w_0)$ y actualiza $S' = DS + u(z^T - u^TDS) + rz^T$ con $D=\mathrm{diag}(d)$, $u=\sqrt b \odot k$, $r=\sqrt{1-d^2}\odot(k-u)$ y $z = w \odot v$; la salida es $y = q^T S'$. El mapa exacto de Gated DeltaNet corresponde a $b=\beta$, $c=\sqrt{\beta}+\sqrt{1-d^2}(1-\sqrt{\beta})$ y $w=\beta/c$. La variante B5 añade residuales de rango 16 a los tres logits mapeados; C1 los reemplaza por proyecciones de canal aprendidas, ajustadas sobre 16.384 tokens de entrenamiento y destiladas 300 pasos frente a A1 mapeado. `plus_lora` adapta además QKV recurrente (rango 12) y Z (rango 11), mientras que `plus_kvlora` incluye los 4.921.344 parámetros congelados de C1+LoRA más 1.081.344 parámetros nuevos (LoRA de rango 16 en Q, K, V y O de los seis bloques de atención completa).

El entrenamiento de los adaptadores es mínimo y de laboratorio: semilla 20261229, 500 pasos AdamW emparejados por etapa, con dos secuencias sintéticas y dos de WikiText-2 de longitud 512 y peso igualado entre pérdida de respuesta y de prosa. El brazo secuencial `plus_kvlora` reutiliza el mismo orden de lotes, por lo que dispone de una etapa de optimización extra y no es una comparación de presupuesto igualado. No hay RLHF ni DPO. La conversión sin entrenamiento (`qwen35_kda_converter.py`) empareja la salida del modelo original con KL 1,15e-11 y 512/512 tokens greedy, lo que sugiere equivalencia funcional antes de adaptar.

## Capacidades

- Generación de texto causal en modo conversacional y completado de secuencia.
- Memoria asociativa de largo alcance y recuperación con sobreescritura de claves (*overwrite*), interferencia entre claves y recuperación *multi-hop*, medidas mediante sondas sintéticas de 288 ítems emparejados.
- Razonamiento multi-paso limitado, medido en la tarea DiscoLoop (permutaciones de bases de desarrollo retenidas) y en tareas de elección múltiple tipo Hellaswag, ARC-easy y PIQA.
- Capacidad de ajuste fino por adaptadores: los ficheros `*_weights.pt` contienen exclusivamente adaptadores FP32, no el backbone, por lo que el modelo base permanece congelado y reutilizable.
- No hay soporte documentado de *tool calling*, *function calling*, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüe: no disponible.

## Casos de uso

- Evaluación académica de arquitecturas de memoria recurrente: el modelo permite comparar la regla KDA+ frente a Gated DeltaNet y la atención estándar con métricas sintéticas controladas (*overwrite*, *interference*, *recall multi-hop*) sobre un LM real de 0,8B.
- Investigación en adaptadores de bajo rango sobre modelos híbridos: el repositorio ofrece cinco adaptadores comparables (C1, B5, `plus_lora`, `plus_kvlora`) que permiten aislar el efecto de residuales de rango 16 frente a proyecciones de canal aprendidas en las puertas.
- Validación de conversores de arquitectura sin entrenamiento: el script `qwen35_kda_converter.py` sirve como base para comprobar equivalencia funcional (coincidencia greedy y KL) al migrar bloques de atención a estado recurrente.
- Experimentos de destilación en modelos pequeños: la receta de 300 pasos frente a A1 mapeado sirve de plantilla para transferir la función de Gated DeltaNet en un LM ya entrenado.
- Pruebas de memoria de contexto largo en bases de datos sintéticas: las sondas `mk_512` a `mk_4096` y `s_512` a `s_4096` permiten verificar si las mejoras de KDA+ se mantienen al alargar el estado.
- Prototipado en entorno de investigación con GPU única: con 0,8B en BF16 y adaptadores FP32 cabe en una GPU de consumo, lo que permite ciclos rápidos de evaluación sin infraestructura distribuida.

## Benchmarks y rendimiento

Resultados publicados por el autor (semilla 20261229; conjuntos primarios de 768 ítems emparejados; PPL y KL sobre 64 × 512 tokens de WikiText-2 test; A0 usa puertas escalares congeladas y ambos adaptadores bypassados):

| Arm | Params entrenables | Primary | PPL | KL(A0‖arm) | Máx. transición | Máx. amplificación |
|---|---:|---:|---:|---:|---:|---:|
| A0 | 0 | 54,17% | 22,87649 | 0,000000 | 1,0000000 | 0,9995244 |
| C1 | 2.764.800 | 66,02% | 15,78307 | 0,405330 | 1,0000000 | 0,9996337 |
| C1_plus_lora | 4.921.344 | 66,41% | 14,19414 | 0,670189 | 1,0000000 | 0,9996131 |
| B5 | 2.764.800 | 66,41% | 15,63405 | 0,429521 | 1,0000000 | 0,9995501 |
| B5_plus_lora | 4.921.344 | 66,54% | 14,22808 | 0,649860 | 1,0000000 | 0,9996318 |
| C1_plus_lora_plus_kvlora | 1.081.344 | 66,41% | 14,15106 | 0,729657 | 1,0000000 | 0,9996223 |

| Tarea | A0 | C1 | C1_plus_lora | B5 | B5_plus_lora | C1_plus_lora_plus_kvlora |
|---|---:|---:|---:|---:|---:|---:|
| overwrite | 57,03% | 96,88% | 99,22% | 98,44% | 99,22% | 99,22% |
| interference | 85,16% | 100,00% | 99,22% | 100,00% | 100,00% | 99,22% |
| mk_512 | 93,75% | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% |
| mk_1024 | 93,75% | 98,44% | 100,00% | 100,00% | 100,00% | 100,00% |
| mk_2048 | 93,75% | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% |
| mk_4096 | 84,38% | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% |
| vt_512 | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% |
| vt_1024 | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% |
| vt_2048 | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% |
| vt_4096 | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% | 0,00% |
| recall | 89,06% | 100,00% | 100,00% | 99,22% | 100,00% | 100,00% |
| multi | 62,50% | 49,22% | 53,12% | 46,88% | 49,22% | 54,69% |
| overwrite_ood | 50,78% | 96,88% | 99,22% | 98,44% | 97,66% | 99,22% |
| s_512 | 93,75% | 100,00% | 100,00% | 100,00% | 98,44% | 100,00% |
| s_1024 | 98,44% | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% |
| s_2048 | 98,44% | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% |
| s_4096 | 98,44% | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% |
| disco | 40,62% | 42,01% | 53,82% | 50,00% | 56,60% | 54,86% |
| hellaswag | 48,50% | 52,50% | 51,50% | 51,50% | 52,50% | 52,00% |
| arc_easy | 60,50% | 63,50% | 64,00% | 62,50% | 63,00% | 64,50% |
| piqa | 69,00% | 67,00% | 69,00% | 67,50% | 69,00% | 69,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MT-Bench) ni comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B en BF16 ocupa aproximadamente 1,6 GB de pesos; el repo completo pesa 2,6 GB. No debe inferirse tamaño de pesos ni VRAM a partir del recuento de parámetros del adaptador, que es independiente del backbone.
- GPU recomendadas: el autor indica un dispositivo CUDA con capacidad BF16 y `transformers==5.12.1` (entrenamiento con PyTorch 2.5.1+cu124). Cualquier GPU CUDA compatible con BF16 (por ejemplo, RTX 40xx, A100 o H100) es suficiente para la carga; no se han publicado mediciones concretas en hardware específico.
- GPU de consumo: sí cabe con holgura en GPUs consumer BF16-capable; no hay cifras publicadas de latencia ni de throughput.
- Despliegue: inferencia vía `transformers` más el cargador `kda_plus_adapters.load_weights` sobre un checkout local revisado del repo. Los GGUF requieren una build personalizada de llama.cpp con `GGML_OP_KDA_PLUS` (build no publicada). No hay soporte para llama.cpp estándar, Ollama, LM Studio, vLLM ni TGI.
- Restricciones de ejecución: sólo secuencias completas, sin caché KV, sin máscara de atención, sin *left padding* y sin packing; para autoregresión hay que recomputar el prefijo completo. Los adaptadores FP32 no deben convertirse a BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-KDA-Plus | 0,8B base + adaptadores de 1,1M a 4,9M | no disponible | Primary 54,17–66,54%; PPL 14,19–22,88 en WikiText-2 (resultados propios del autor) | Apache-2.0 | Repo HF; inferencia sólo con código del repo o build propia de llama.cpp |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face, `transformers` estándar |
| Gated DeltaNet (referencia conceptual mapeada por el autor) | no disponible | no disponible | Se usa como referencia de mapeo (`b=β`, `w=β/c`) | no disponible | no disponible |

La comparación cuantitativa con alternativas externas no está disponible en la información proporcionada; el autor compara únicamente arms internos (A0, C1, B5 y sus variantes LoRA).

## Limitaciones y advertencias

- Estado de investigación: release cruda, con una única semilla de entrenamiento; el autor indica explícitamente que no es una evaluación de seguridad ni de despliegue.
- Inferencia sin caché KV: recomputar el prefijo completo es costoso para secuencias largas y hace inviable el uso en producción conversacional.
- Los GGUF existentes no funcionan con llama.cpp estándar, Ollama ni LM Studio; el operador `GGML_OP_KDA_PLUS` está pendiente de publicación.
- Los checkpoints `*_weights.pt` son adaptadores propietarios FP32, no checkpoints PEFT, y no deben convertirse a BF16; sólo puede cargarse un fichero a la vez.
- La receta del brazo `plus_kvlora` reutiliza el orden de lotes del brazo LoRA, por lo que dispone de una etapa de optimización extra y sus cifras no son comparables en presupuesto igualado.
- Regresión en `multi`: todos los adaptadores (46,88–54,69%) empeoran respecto a A0 (62,50%), y `vt_*` queda en 0,00% en todos los brazos.
- No hay datos de idiomas soportados, sesgos ni tasas de alucinación; no se ha medido en tareas generativas estándar más allá de conmutadores sintéticos y tareas MCQ pequeñas.
- Licencia Apache-2.0, pero sujeto a los términos de acceso del modelo base Qwen/Qwen3.5-0.8B, que deben mantenerse.
- Los máximos de transición y amplificación publicados (≈1,0000 y ≈0,9995) no evidencian dinámicas divergentes en las sondas realizadas, pero los archivos de `replication/` son el único respaldo de esas trazas.

## Enlaces

- Hugging Face: https://huggingface.co/walter-bd/Qwen3.5-0.8B-KDA-Plus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`)
- Write-up del autor: https://wandering.wbd.ovh/research/qwen35-kda-plus-migration/
- Scripts citados en la model card: `qwen35_kda_converter.py`, `kda_plus_ref.py`, `kda_plus_adapters.py`, directorio `replication/` (disponibles en el propio repositorio de Hugging Face)
