# pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16

## Resumen

Muse-Glimmer-1.5-30B-oQ4h-fp16 es una cuantización comunitaria (no oficial) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario pier0u el 28 de diciembre de 2026. Se trata de un empaquetado de 24,4 GB en disco (22,7 GiB, 5 shards) que aplica el esquema de cuantización trellis **oQh v2 (oQ4h)** de oMLX sobre el checkpoint BF16 original de 59,58 GB, manteniendo los tensores no cuantizados en float16 y el torre de visión en float32.

El modelo base es un VLM de arquitectura densa con atención con puerta (*gated attention*), orientado a tareas de imagen-texto-a-texto (*image-text-to-text*), conversación y razonamiento multimodal. Esta cuantización reduce el peso en disco alrededor de un 62 % respecto al original, lo que facilita su ejecución en equipos Apple Silicon con memoria unificada.

Su relevancia radica en que el empaquetado está optimizado específicamente para oMLX (kernels trellis Metal *Metal-only*) y requiere oMLX `v0.8.10.dev2` o superior. No está verificado ni soportado en ningún otro runtime, lo que lo convierte en una opción cerrada a Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención con puerta (*gated attention*), multimodal con torre de visión; 52 capas |
| Parametros totales | 30B (según el identificador del modelo; recuento del repositorio sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | trellis oQh v2 (oQ4h), 4,67 bpw medidos en 416 módulos trellis; mezcla t4 ×109 / t5 ×278 / t6 ×29; grupo de escala 64 con rotaciones Hadamard; `lm_head` con payload uint32 de 6-bit afín; `embed_tokens` con payload uint32 de 5-bit afín |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base, verificada contra el repositorio fuente) |
| Formato de pesos | Safetensors MLX (5 shards, 2 688 tensores, cero tensores bfloat16); biblioteca `mlx` |

Inventario de tensores del empaquetado (verificado por los shards):

| Componente | Tensores | Almacenamiento |
|---|---|---|
| 416 módulos trellis (52 capas × 8 proyecciones), 4 tensores empaquetados cada uno | 1 664 | `tq_words`/`tq_isign`/`tq_osign` uint32 + `tq_rscale` float32 |
| `lm_head` | 3 | payload uint32 empaquetado (6-bit afín) + escalas/biases float16 |
| `embed_tokens` | 3 | payload uint32 empaquetado (5-bit afín) + escalas/biases float16 |
| Torre de visión + adaptador + proyección | 809 | float32 (sin cuantizar) |
| Norms y otros passthroughs | 209 | float16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con atención con puerta. En cada capa hay ocho proyecciones lineales cuantizadas con roles oQh de productor: `self_attn.{q,k,v}_proj` y la puerta de atención `self_attn.gate_proj` leen la entrada pre-atención (rol `"in"`, un vector de signo compartido); `self_attn.o_proj` y `mlp.down_proj` son `"own"`; `mlp.{gate,up}_proj` leen el residuo post-atención (rol `"post"`). La torre de visión, el adaptador y la proyección quedan excluidos de la cuantización y se guardan en float32; el resto de tensores no cuantizados se guarda en float16.

La cuantización se construyó con oMLX 0.8.10.dev1 más un commit local del registro trellis-v2 de muse_glimmer (roles del decodificador idénticos byte a byte al head del PR #6999 `4941309f`), en un Apple M2 Max de 96 GiB con macOS, en 17,8 horas de proceso extremo a extremo. El calibrado usó el conjunto imatrix incluido en oMLX (`oqe_code_multilingual`), 128 muestras × 512 tokens, semilla fija y tamaño de grupo 64.

No hay tensores MTP en el empaquetado: la ruta especulativa es el drafter DFlash-2 `-assistant` separado de Meta. La decodificación especulativa fue medida en este paquete: el drafter QAT de 4-bit ganó +12–13 % de decodificación en la sesión del 28 de diciembre de 2026 y +21 % en la matriz familiar del 30 de diciembre (varianza entre sesiones), mientras que el drafter bf16 `-assistant` de Meta perdió 2–3 %.

## Capacidades

- Generación de texto convincente y conversación (*conversational*) en modo multimodal imagen-texto-a-texto.
- Comprensión de imágenes mediante torre de visión sin cuantizar (float32), proyección y adaptador incluidos.
- Razonamiento multimodal: entrada conjunta de imagen y texto en un mismo prompt.
- Soporte de decodificación especulativa mediante el drafter DFlash-2 externo (no embebido en el paquete).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo *thinking* / etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de VLM en Apple Silicon: usar este paquete en oMLX sobre un Mac con 96 GiB o más (el build de referencia se hizo en un M2 Max de 96 GiB); es el único entorno soportado y verificado, por lo que resulta adecuado para desarrolladores que ya trabajan en el ecosistema oMLX.
- Prototipado de aplicaciones imagen-texto en local: ejecutar análisis de capturas, gráficos o diagramas sin enviar datos a la nube, aprovechando que el paquete se carga en unos 12,7 segundos en el equipo de referencia.
- Investigación con decodificación especulativa: comparar el rendimiento con y sin drafter DFlash-2 QAT de 4-bit (+12–21 % de decodificación) para validar configuraciones de `dflash_enabled` y `dflash_draft_model`.
- Evaluación de cuantizaciones trellis: usar el paquete como caso de estudio de oQh v2 (4,67 bpw, 416 módulos trellis) junto al hermano bf16 `Muse-Glimmer-1.5-30B-oQ4h`, dado que los códigos no son idénticos byte a byte y permite medir la variabilidad entre builds.
- Integración en pipelines de visión por computador en Mac: sustituir el checkpoint BF16 de 59,58 GB por este de 24,4 GB para ahorrar memoria unificada en fases de inferencia y pruebas.
- Evaluación interna de calidad de cuantización: reproducir el run de KL retenido (0,0039 / 97,5 %) descrito por el autor como validación propia del build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta las siguientes mediciones propias de este build concreto:

| Metrica | Valor | Notas |
|---|---|---|
| KL en conjunto retenido (held-out) | 0,0039 / 97,5 % | Medición propia del autor, 2026-12-30; no es un benchmark publicado |
| Tiempo de carga | 12,7 s (incl. admisión) | oMLX 0.8.10.dev1 + registro equivalente |
| Módulos trellis cargados | 416 | Con fusión residual en 0 capas (esperado en familia densa) |
| Prueba aritmética sanity | 17 × 23 = 391 | Superada |
| Ganancia de decodificación especulativa | +12–13 % (2 rep., 28-12-2026); +21 % (1 rep., 30-12-2026) | Con drafter DFlash-2 QAT 4-bit |
| Pérdida con drafter bf16 de Meta | −2–3 % | En este paquete |
| Comparativa float16 vs bf16 | Sin gran diferencia en números de una sola ejecución | Mismo build y hardware |

## Requisitos de hardware

- VRAM / memoria unificada: el paquete ocupa 22,7 GiB en disco; el build de referencia se ejecutó en un Apple M2 Max de 96 GiB. El modelo requiere Apple Silicon con kernels Metal.
- GPU recomendadas: Apple Silicon únicamente (kernels trellis oQh *Metal-only*). No hay soporte verificado en NVIDIA, AMD ni en CPU.
- Cabe en consumer GPU: no aplica; no está soportado en GPUs de consumo convencionales. En Apple Silicon de gama alta (M2 Max y superiores) es viable por memoria unificada.
- Opciones de despliegue: exclusivamente oMLX `v0.8.10.dev2` o superior; no se soporta ni verifica ningún otro runtime (vLLM, llama.cpp, Ollama, TGI no aplican).
- Latencia y throughput: no disponible, salvo el tiempo de carga de 12,7 s y las ganancias de decodificación especulativa mencionadas. La sesión de construcción tardó 17,8 h (proceso de calibrado y codificación trellis, no inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4h-fp16 (este paquete) | 30B (sin verificar) | No disponible | Trellis oQ4h 4,67 bpw, float16/float32, MLX | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ4h (hermano bf16) | 30B (sin verificar) | No disponible | Trellis oQ4h 4,67 bpw, bfloat16, MLX; 19,14 GiB | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ2.5h (tier de velocidad) | 30B (sin verificar) | No disponible | Trellis nivel 2.5 | Apache-2.0 | Solo oMLX en Apple Silicon |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (sin verificar) | No disponible | BF16, 12 shards, 59,58 GB | Apache-2.0 | Repositorio de Meta |

No se dispone de datos de rendimiento comparativo entre los distintos tiers ni de modelos equivalentes de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Cuantización comunitaria no oficial de Meta; el autor indica explícitamente que no es un lanzamiento oficial.
- Solo funciona en oMLX `v0.8.10.dev2` o superior sobre Apple Silicon. Los kernels trellis oQh son Metal-only; ningún otro runtime está soportado ni verificado.
- Los códigos trellis no son idénticos byte a byte a los del hermano bf16 (los códigos y el payload de `lm_head` difieren a nivel de byte; las escalas de fila y el payload de embeddings coinciden). La calidad se mide para este build exacto y no se establece por igualdad de bytes con el hermano.
- El aumento de tamaño de 3,58 GiB respecto al hermano bf16 se debe principalmente a la torre de visión en float32 (3,45 GiB); no es un ahorro de memoria por dtype.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados, tool calling ni capacidades de agente; el desarrollador debe evaluarlos por su cuenta.
- Las mediciones KL y de decodificación especulativa provienen de un conjunto retenido propio del autor, no de benchmarks públicos auditados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base original de Meta antes de uso en producción.
- Los resultados del drafter dependen del modelo externo DFlash-2; el drafter bf16 de Meta degrada el rendimiento en este paquete (−2–3 %).

## Enlaces

- Hugging Face: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hermano bf16: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- Tier de velocidad oQ2.5h: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ2.5h
- Licencia del repositorio fuente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (sección LICENSE)
- PR de oMLX mencionado: #6999 (head `4941309f`); commit de registro local del autor y build 0.8.10.dev1/0.8.10.dev2
- Paper, blog, repo o demo adicionales: no disponibles en la información proporcionada.
