# sonivalabs/Qwen3.8-Flash-Next-FP8-W4G32-RDNA4

## Resumen

Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 es una cuantización del checkpoint oficial Qwen/Qwen3.8-Flash-Next (BF16, 360 GB en 131 shards) publicada por Soniva Labs. No es un modelo nuevo: es un build de pesos optimizado para su motor de inferencia `engine_fp8s`, pensado para decodificación en 4× AMD Radeon AI PRO R9700 (arquitectura RDNA4, `gfx1201`) bajo ROCm 7.2.4. El checkpoint resultante ocupa 128,3 GB y declara 72.101.511.059 parámetros totales según los safetensors.

La propuesta técnica es una cuantización mixta: el tronco denso (proyecciones de atención y mezcladores de hiperconexión) se mantiene en FP8 E4M3 con una escala por fila, mientras que los expertos enrutados de la capa MoE (512 por capa, más 512 en el drafter MTP) se comprimen a INT4 con grupo de 32 y zero point 8 (W4A16 g32). El router, el gate del experto compartido, el experto compartido, todas las normas, las convoluciones, `A_log`, `dt_bias`, `embed_tokens`, `lm_head`, el mezclador final, los tensores densos del drafter MTP y la torre visual se conservan en BF16. El embedding PLE va en F8_E4M3 con escala global.

Es relevante ahora porque demuestra una ruta de despliegue de un MoE grande sobre hardware AMD consumer/prosumer con un runtime propio (Apache-2.0) y una API compatible con OpenAI, con métricas publicadas de fidelidad de cuantización (coseno de pesos y de capa) y de rendimiento (151-189 tok/s en ventanas de chat de 32 a 128 tokens, 16,1-16,3 ms por ronda). La licencia hereda la del modelo base, la qwen-community-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.8-Flash-Next), con drafter MTP y torre visual; cuantización mixta FP8 denso + INT4 g32 en expertos enrutados |
| Parametros totales | 72.101.511.059 (según safetensors) |
| Parametros activos | no disponible (la model card no detalla el ratio de activación del MoE) |
| Longitud de contexto | 65.536 tokens como `--max-ctx` en el ejemplo de servido; el máximo del modelo base no se indica |
| Tipos de cuantizacion | FP8 E4M3 (denso, escala por fila), INT4 g32 W4A16 (expertos enrutados), BF16 (router, experto compartido, normas, embeddings, lm_head, torre visual), F8_E4M3 (PLE) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 128,3 GB), con layout propio: `F8_E4M3` + `_scale` F32 por fila para denso; `weight_packed` I32 + `weight_scale` BF16 para expertos |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora un drafter MTP (multi-token prediction) para decodificación especulativa y una torre visual, lo que apunta a un modelo multimodal con modo de razonamiento. La model card menciona "hyper-connection mixers" en el tronco denso y un `shared_expert_gate`, además de un embedding PLE (probablemente positional/length embedding) con escala global. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos corresponden a la model card del modelo base, que no se ha proporcionado.

La innovación de este build es la política de cuantización. Los autores justifican mantener el tronco denso en FP8 porque una cuantización g32 en denso resultaba ALU-bound (~12 ops/byte de desempaquetado de nibbles), más lenta que FP8 y con un coseno de capa de 0,998, mientras que FP8 alcanza 0,9997 de coseno de pesos. En los expertos enrutados aceptan un coste de +1,24 GB por tarjeta de VRAM (4,5 bpw frente a 4,125 bpw del INT4 g128 que sustituyen) a cambio de mejor fidelidad: 0,9953 frente a 0,9925 de coseno de pesos. El empaquetado de los nibbles está documentado explícitamente (elemento `32u + 8wi + 2j` en el nibble bajo, `+1` en el alto; decodificación `(n - 8) * scale`), con redondeo contra la escala bf16 para que la desquantización sea exacta respecto al valor almacenado.

## Capacidades

- Generación de texto y conversación multi-turno, con API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`) sobre SSE.
- Razonamiento y decodificación especulativa mediante el drafter MTP incluido en el checkpoint (el bucle especulativo corre bajo HIP Graphs en el motor `engine_fp8s`).
- Generación de código: la model card reporta ventanas de benchmark específicas de código (132-185 tok/s) y un onset de repetición en el token 59 para código.
- Capacidad visual: la torre visual se conserva en BF16, por lo que el checkpoint mantiene la funcionalidad multimodal del modelo base (no se detallan tareas concretas de visión en la información disponible).
- Soporte multilingüe: no disponible (los idiomas no se listan).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Etiquetas think: la model card no las menciona explícitamente para este build.

## Casos de uso

- Despliegue de un MoE de ~72B en un nodo de 4 GPU AMD RDNA4: el checkpoint está dimensionado para TP4 sobre 4× Radeon AI PRO R9700 con 22,34 GB de VRAM por tarjeta, lo que permite servir el modelo en un único servidor de gama prosumer con ROCm 7.2.4.
- Chat interactivo de baja latencia: con 16,1-16,3 ms por ronda y 151-189 tok/s en ventanas de 32 a 128 tokens, es adecuado para asistentes conversacionales donde el tiempo hasta el primer token y el throughput sostenido importan.
- Generación de código en pipelines internos: el motor expone una API compatible con OpenAI, de modo que puede integrarse como backend de herramientas tipo Continue, Aider o portales internos de revisión de código sin adaptadores propios.
- Evaluación de cuantizaciones sobre hardware AMD: al publicar cosenos de pesos y de capa contra un oráculo BF16 en numpy, sirve como referencia reproducible para comparar políticas FP8/INT4 en GPUs `gfx1201`.
- Servicio multimodal interno: la torre visual en BF16 permite procesar imágenes junto a texto en el mismo endpoint, útil para extracción de información de documentos o capturas.
- Investigación en decodificación especulativa: el drafter MTP y el bucle bajo HIP Graphs permiten medir el impacto de la tasa de aceptación del drafter en el throughput (la model card indica que los tok/s siguen la tasa de aceptación, no el tiempo por ronda).
- Prototipado de agentes con contexto largo: el ejemplo de servido fija `--max-ctx 65536`, suficiente para conversaciones con documentos extensos o historiales de herramientas largos.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad de cuantización y de rendimiento del motor, no de benchmarks de calidad tipo MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Peor coseno de capa vs oráculo BF16 en numpy (capas 0-3, posiciones 1-19) | 0,998730 (0,996537 incluyendo la posición 0) |
| Peor coseno por capa | 0,99961 / 0,99915 / 0,99885 / 0,99873 |
| Coseno de pesos vs BF16 (denso) | mínimo 0,99961 / media 0,99972 |
| Coseno de pesos vs BF16 (expertos) | mínimo 0,98983 / media 0,99525 |
| VERIFYCHK M=4 vs M=1 argmax | 0 diferencias en 7 rondas |
| Tiempo por ronda (`engine_fp8s`, 4× R9700, HIP Graphs) | 16,1-16,3 ms en seis ventanas de 32-128 tokens |
| Throughput (chat, 32→128 tokens nuevos) | 151-189 tok/s (código: 132-185 tok/s) |
| Delta de tiempo por ronda vs baseline FP8/g128 | +0,07 ms (chat), +0,09 ms (código) |
| Onset de repetición a 128 tokens | chat token 44 (baseline 43), código token 59 (baseline 52) |
| VRAM por tarjeta (TP4, 4× 32 GB) | 22,34 GB |
| Throughput greedy a 128 tokens (README del runtime) | ~190-207 tok/s en 4× R9700 |

## Requisitos de hardware

- VRAM: 22,34 GB por tarjeta en configuración TP4 con 4× Radeon AI PRO R9700 (32 GB cada una); el repo completo son 128,3 GB, por lo que no cabe en una sola GPU consumer de 24 GB.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4) es la configuración validada. No hay datos de funcionamiento en A100, H100 o RTX 4090; el motor está compilado para `gfx1201` con `hipcc --offload-arch=gfx1201`.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en GPUs de 16 GB; requiere un nodo multi-GPU con al menos ~90 GB agregados para TP4.
- Despliegue: runtime `soniva-infer` (Apache-2.0), disponible como imagen Docker sobre ROCm 7.2.4 o compilado desde fuente (`make_libsoniva.py` + `hipcc`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, ya que el layout de tensores es propio del loader de `engine_fp8s`.
- Latencia y throughput: 16,1-16,3 ms por ronda y 151-189 tok/s en chat; ~190-207 tok/s en greedy a 128 tokens según el README del runtime. El throughput depende de la tasa de aceptación del drafter MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware validado |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 (este) | 72,1B | 65.536 (config. de servido) | FP8 denso + INT4 g32 expertos | qwen-community-license-1.0 | 4× Radeon AI PRO R9700, ROCm 7.2.4 |
| Qwen/Qwen3.8-Flash-Next (base BF16) | no disponible | no disponible | BF16 | qwen-community-license-1.0 | no disponible |
| Build FP8/g128 de referencia (Soniva Labs) | mismo base | no disponible | FP8 + INT4 g128 | qwen-community-license-1.0 | 4× R9700 (baseline de la comparativa) |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: la calidad final está acotada por el checkpoint BF16 subyacente y por la fidelidad medida (coseno de expertos mínimo 0,98983, no 1,0).
- El layout de tensores es específico del loader de `engine_fp8s`; no es directamente cargable por vLLM, llama.cpp, Ollama o TGI sin conversión.
- Requiere hardware AMD `gfx1201` y ROCm 7.2.4; no hay validación publicada en NVIDIA ni en otras arquitecturas AMD.
- El contexto máximo real del modelo base no se documenta; el valor de 65.536 tokens es el `--max-ctx` del ejemplo de servido.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin consultar la model card del modelo base.
- Riesgo de repetición en generaciones largas: el onset medido a 128 tokens es el token 44 en chat y el 59 en código, ligeramente peor que el baseline (43 y 52).
- La licencia qwen-community-license-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` del repositorio antes de desplegar en producción.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; deben evaluarse contra la model card del modelo base.
- El repositorio tiene 34 descargas y 0 likes, y fue creado en diciembre de 2026: es un artefacto reciente con poca validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sonivalabs/Qwen3.8-Flash-Next-FP8-W4G32-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime de inferencia (Apache-2.0): https://github.com/sonivalabs/soniva-infer
- Resultados de gates y benchmark intercalado: https://sonivalabs.ai
