# theideaisthere/Qwen4-35B-A3B-Fast-Delta

## Resumen

Qwen4-35B-A3B-Fast-Delta es un artefacto de pesos en formato de delta por tensor, publicado por el usuario theideaisthere, que codifica la diferencia entre el modelo base Qwen/Qwen4-35B-A3B y la variante reajustada Lucebox LuceQwen4-35B-Fast. No es un modelo autónomo: es un fichero NPZ de 71,7 GB con 690 tensores en BF16 que, sumados a una copia BF16 del modelo base, reproducen el comportamiento del build Fast sin cambiar la arquitectura ni anadir tensores nuevos.

El modelo subyacente es un transformer MoE con 35B parámetros totales y 3B activos, 40 capas de tronco más un bloque MTP embebido, hidden de 2048, 256 expertos con top-8, FFN de experto de 512, atención con 16 cabezas de dimensión 256 y capas de atención lineal GatedDeltaNet combinadas con hyper-connections. La variante Fast reduce el número de tokens de respuesta en torno al 50 %, lo que según el autor se traduce en 2,62 veces más velocidad extremo a extremo en su benchmark ROCm, +18 % de tok/s en decodificación y +2,96 pp de aceptación MTP.

La relevancia de este repositorio es metodológica: demuestra un flujo de trabajo de extracción de delta a partir de un GGUF Q8_0, con inversión explícita de las transformaciones de layout de llama.cpp al layout HF, y una política de aplicación única (round-once, nearest-even) que permite superponer el comportamiento Fast sobre fine-tunes que ya llevan adaptadores fusionados. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GatedDeltaNet y hyper-connections (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Delta almacenado en BF16; el GGUF de origen es Q8_0; el autor menciona que existe un build UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | NPZ con tensores BF16 (uint16, mantisa big-endian en los 16 bits altos); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El delta se extrae del GGUF Q8_0 de LuceQwen4-35B-Fast (35,61 GiB de tronco más blk.40 MTP embebido) y se calcula tensor a tensor como delta[W] = Fast(W) − stock(W), usando como referencia los 33 shards safetensors BF16 (113,6 GB) del modelo base Qwen/Qwen4-35B-A3B. El script fast_delta_qwen4.py desquantiza cada tensor GGUF, lo reconvierte desde el layout qwen4exp de llama.cpp al layout HF, resta el tensor BF16 de referencia y redondea a BF16. La fusión se aplica una sola vez sobre una copia BF16 limpia: merged = BF16(target(W) + delta(W)) con redondeo nearest-even.

La geometría declarada es de 40 capas de tronco más un bloque MTP embebido (blk.40), hidden 2048, 256 expertos con top-8, FFN de experto 512, FFN compartido 512, 16 cabezas de atención con head_dim 256, GatedDeltaNet con nk=16, nv=32 y dk=dv=128, y hyper-connections con hc_count=4. El delta toca 996 tensores, pero 306 tienen delta exactamente cero y se podan del NPZ: hyper-connection hc_norms, router gates, gate del experto compartido, conv1d/norm/dt_bias de atención lineal y la proyección qk del indexer. Los 690 tensores restantes se reparten en 82 de expertos enrutados, 179 de atención lineal, 258 de hyper-connection, 123 de experto compartido, 44 de self-attention, 3 de embed/lm_head y 1 de la cabeza MTP.

Las transformaciones de layout invertidas incluyen el apilado de ffn_gate_exps y ffn_up_exps a mlp.experts.gate_up_proj, la conversión de ffn_down_exps a mlp.experts.down_proj, el des-tileado de las filas V en attn_qkv_gate (nk=16, nv=32, dv=128), la separación de ssm_beta_alpha en in_proj_b y in_proj_a, la inversión de ssm_a = −exp(A_log) a A_log = log(−ssm_a), el des-tileado de canales V en ssm_conv1d, la separación de hc_*_down_inject en input_mix_weight_down y block_inject_weight con hc_lowrank=256, la concatenación de indexer.q_proj y k_proj, la resta de 1 en normas plegadas (salvo linear_attn.norm) y el remapeo de blk.40.nextn.* a mtp.* con eh_proj dividido en fc_embedding y fc_hidden. No se documenta el proceso de entrenamiento del build Fast más allá de que es un reajuste del mismo base Apache-2.0; no se especifican tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conciso: el build Fast está reajustado para responder con aproximadamente un 50 % menos de tokens, manteniendo la tarea del modelo base.
- Razonamiento multi-paso con cabeza MTP embebida (blk.40), que permite decodificación especulativa y eleva la aceptación MTP en 2,96 pp según el autor.
- Mezcla de expertos con 256 expertos y top-8, más experto compartido, lo que permite activar solo 3B parámetros por token.
- Atención híbrida: capas de self-attention clásica combinadas con capas de atención lineal GatedDeltaNet, orientadas a eficiencia en contextos largos.
- Hyper-connections (hc_count=4) para el mezclado de representaciones entre bloques.
- Compatibilidad con fine-tunes previos: el delta puede aplicarse sobre una copia BF16 que ya tenga adaptadores fusionados, como el rank-3 ablation más 11 adaptadores de Qwen4-35B-A3B-Unbound.
- Soporte de tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un asistente de razonamiento conciso: aplicar el delta sobre el base BF16 produce respuestas un 50 % más cortas, lo que reduce el coste por consulta en APIs de chat y baja la latencia percibida en interfaces conversacionales.
- Superposición sobre fine-tunes existentes: un equipo que ya ha fusionado adaptadores propios en Qwen4-35B-A3B puede aplicar el delta para heredar el comportamiento Fast sin reentrenar, gracias al diseño de aplicación única con verificación de directorio limpio.
- Servicio de inferencia de alto throughput en GPUs ROCm: el autor reporta 2,62 veces más velocidad extremo a extremo y +18 % de tok/s en decodificación, lo que encaja en despliegues con vLLM o SGLang sobre hardware AMD.
- Investigación en eficiencia de decodificación: la cabeza MTP y la mejora de aceptación de 2,96 pp permiten experimentar con decodificación especulativa y comparar contra el base sin cambios de arquitectura.
- Pipelines de generación de código con presupuesto de tokens ajustado: al recortar la longitud de respuesta, el modelo encaja mejor en flujos de CI/CD donde cada token de salida tiene coste directo, siempre que se valide la calidad del build Fast en la tarea.
- Reproducibilidad y auditoría de merges: el NPZ con nombres de tensor HF y el script apply_delta_qwen4.py permiten auditar exactamente qué tensores cambian y cuáles son idénticos bit a bit, útil en entornos regulados que exigen trazabilidad de pesos.
- Experimentación con cuantizaciones: el delta en BF16 puede aplicarse antes de cuantizar a Q8_0 o Q4_K_XL, lo que permite estudiar la degradación de calidad del comportamiento Fast en distintos niveles de compresión.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Aceleración extremo a extremo | 2,62× | Benchmark ROCm del autor sobre LuceQwen4-35B-Fast |
| Mejora en decodificación | +18 % tok/s | Mismo benchmark |
| Aceptación MTP | +2,96 pp | Mismo benchmark |
| Reducción de tokens de respuesta | ~50 % | Comportamiento declarado del build Fast |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El delta por sí solo ocupa 71,7 GB en disco; el modelo base BF16 completo son 113,6 GB en 33 shards, por lo que la fusión requiere al menos 185 GB de espacio libre temporal si se conserva una copia limpia.
- Para inferencia en BF16 del modelo fusionado se necesita aproximadamente 70 GB de VRAM (35B parámetros × 2 bytes), lo que exige GPUs de 80 GB como A100 80GB, H100 80GB o MI300X.
- Con cuantización Q8_0 el peso baja a unos 35,6 GiB, viable en una A100 40GB o en dos RTX 4090 de 24 GB; con Q4_K_XL cabría en una sola RTX 4090 o RTX 3090 de 24 GB.
- El repositorio está etiquetado como mlx, lo que sugiere soporte previsto para Apple Silicon; no se detalla el requisito de memoria unificada.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para los GGUF, vLLM o SGLang para el base en safetensors, y MLX para macOS. No se documentan latencias ni throughput absolutos, solo las mejoras relativas del autor.
- La aplicación del delta es una operación de CPU y disco, no requiere GPU, pero el script bundled exige un clon APFS del directorio destino y rechaza ejecutarse si el destino ya difiere de su origen.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | apache-2.0 | Hugging Face |
| LuceQwen4-35B-Fast | 35B | 3B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Fast-Delta | 35B (delta) | 3B | no disponible | apache-2.0 | NPZ en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el base Qwen4-35B-A3B en BF16 el NPZ no es utilizable; no incluye tokenizador, configuración ni plantilla de chat.
- Riesgo de doble aplicación: sumar el delta dos veces corrompe los pesos de forma silenciosa. El script bundled lo mitiga comprobando que el destino coincide con su origen, pero cualquier implementación propia debe replicar esa salvaguarda.
- El delta se extrajo de un GGUF Q8_0, por lo que arrastra el ruido de cuantización de 8 bits del origen; el propio autor lo reconoce frente a un hipotético delta extraído de BF16 puro.
- 306 tensores con delta cero se podan del NPZ; un lector que espere los 996 tensores del merge completo fallará si no contempla esa ausencia.
- El comportamiento Fast está optimizado para concisión: puede degradar tareas que requieren respuestas extensas, razonamiento detallado paso a paso o explicaciones largas, y no se documenta una evaluación de calidad frente al base.
- Los benchmarks de velocidad son del autor, en su entorno ROCm, y no son reproducibles de forma independiente con la información disponible.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación; al heredar del base Apache-2.0, las restricciones de uso comercial son mínimas, pero conviene verificar la licencia del GGUF de origen en Lucebox.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-11, por lo que no hay validación comunitaria de la fusión ni reportes de terceros.
- La licencia apache-2.0 se declara sobre el delta, pero la procedencia del build Fast (Lucebox) debe confirmarse antes de un uso comercial en producción.

## Enlaces

- Repositorio del delta: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen del build Fast: https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF
- Delta del modelo hermano (Inkling 2 Mini Fast): https://huggingface.co/theideaisthere/inkling-2-mini-fast
- Fine-tune con adaptadores fusionados (Qwen4-35B-A3B-Unbound): no disponible como enlace verificado en la información proporcionada
- Paper, blog o demo adicionales: no disponible
