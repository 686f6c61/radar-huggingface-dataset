# Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF es una distribucion cuantizada en formato GGUF de un ajuste fino sobre Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parametros totales y 3B activos desarrollado por Qwen. El autor del ajuste es Private-AI-US, que publica esta variante orientada a razonamiento profundo, generacion y depuracion de codigo y uso como agente con tool calling. La version v3 elimina la compresion de razonamiento de la v2b (ShortThink) para conservar la profundidad nativa de las etiquetas think.

El modelo parte de una ablacion quirurgica de BF16 en dos modos (pensamiento y no pensamiento, en ingles y chino) y aplica despues un ajuste SimPO on-policy verificable con pares de rollouts autogenerados, centrado en tool calling multi-esquema, tests unitarios de Python ejecutados en sandbox y depuracion multi-turno anti-bloqueo. Los pesos se empaquetan sobre la cuantizacion IQ3_XXS (3.25 bpw) de ISTA-DASLab e incluyen la tabla n-gram BF16 completa de 40.96 GB y los pesos MTP del 7 de diciembre de 2026.

La relevancia actual reside en que ofrece un MoE de 35B con solo 3B activos, contexto nativo de Qwen4, capacidades multimodales (pipeline image-text-to-text) y un ajuste orientado a agentes de codigo, todo en un formato GGUF de dos shards que llama.cpp y strata descubren automaticamente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet + QSA, 256 expertos enrutados, MTP y tabla de embeddings n-gram por capa |
| Parametros totales | 35B (aproximado, segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3.25 bpw); tabla n-gram en BF16 completa |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: 16.09 GB + 40.96 GB de tabla n-gram BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros con 3B activos, 256 expertos enrutados y 40 capas hibridas que combinan Gated DeltaNet y QSA, ademas de decodificacion especulativa MTP (actualizacion del 7 de diciembre de 2026) y una tabla de embeddings n-gram por capa de 20.5B parametros en BF16. El ajuste de Private-AI-US se aplica en tres etapas: una ablacion quirurgica en BF16 que elimina la direccion de rechazo proyectada de forma ortogonal, calibrada conjuntamente en regimenes de pensamiento y no pensamiento en ingles y chino (29 tensores de proyeccion); un SimPO on-policy verificable con 231 pares length-balanced de rollouts pass_vs_fail autogenerados por el checkpoint ablacionado de etapa 1, con 111 escenarios de tool calling y recuperacion de errores, 99 pares de tests unitarios de Python ejecutados en sandbox y 21 escenarios de depuracion anti-bloqueo; y un parche GGUF IQ3_XXS sobre la cuantizacion de ISTA-DASLab con sincronizacion MTP.

Solo se modifican proyecciones densas de atencion y Gated DeltaNet (130 tensores LoRA mas L39 shared_expert.down_proj en etapa 1, 101 tensores GGUF en total), manteniendo byte a byte los 256 expertos enrutados (10,240 matrices), el resto de capas shared_expert densas, la tabla n-gram BF16, el proyector de vision y los pesos MTP. El entrenamiento usa r=16, alpha=32, 2 epocas, 57 pasos de optimizador, lr=2.5e-5, beta=2.0, gamma=0.5, sft_weight=0.1, expertos congelados en INT8 y AdamW en FP32. La seleccion de escala se hizo con auditoria multi-escala (0.5 a 5.0) sobre KL, router flip y una bateria en vivo de 101 tareas, eligiendo scale=2.0 (rel_L2 medio 0.1333%, maximo 0.1778%, tok0_KL 0.00198, router_flip 0.000%).

## Capacidades

- Generacion de texto y razonamiento profundo con modo de pensamiento completo (sin compresion de etiquetas think; 1171.5 caracteres promedio en la suite de 24 prompts de Thinking frente a 377.0 de v2b).
- Generacion, depuracion y ejecucion de codigo Python en sandbox, con tests unitarios pass_vs_fail.
- Tool calling y function calling multi-esquema (esquemas Claude Code y estandar, en ingles y chino), incluida recuperacion de errores.
- Capacidades de agente multi-paso y depuracion multi-turno anti-bloqueo con observabilidad en tiempo de ejecucion.
- Multimodal image-text-to-text segun el pipeline declarado (proyector de vision intacto respecto al base).
- Multilingue con foco en ingles, chino y otros idiomas.
- Modo no-pensamiento (off) y modo pensamiento (high) tras la ablacion dual.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp y strata.

## Casos de uso

- Agente de codigo autonomo: el modelo puede ejecutar ciclos de escribir, probar y corregir sobre entornos sandbox, con pass@1 de 15/15 en la suite de Python del autor, lo que lo hace apto para pipelines de integracion continua con verificacion automatica.
- Depuracion de bloqueos silenciosos: los 21 escenarios anti-hang entrenados permiten diagnosticar procesos colgados y llamadas con salida vacia sin repetir comandos a ciegas, util en operaciones de produccion.
- Integracion en asistentes tipo Claude Code: el tool calling multi-esquema en ingles y chino permite conectarlo a herramientas de terminal, edicion de ficheros y APIs externas con recuperacion de errores.
- Atencion al cliente tecnica: el modo de pensamiento completo y el contexto nativo de Qwen4 permiten conversaciones multi-turno con historial largo y razonamiento sobre incidencias.
- Generacion de tests unitarios: los pares pass_vs_fail de Python entrenados permiten proponer y validar tests automaticamente en repositorios existentes.
- Despliegue local en GGUF: los dos shards (16.09 GB mas tabla n-gram de 40.96 GB mapeada desde disco o RAM) permiten inferencia con llama.cpp o strata sin sobrecarga de VRAM para la tabla.
- Evaluacion de robustez de agentes: la ablacion y el ajuste SimPO lo hacen util como modelo de referencia para estudiar comportamiento sin rechazos en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Sandboxed Python Pass@1 (T=1.0 y T=0.2) | 15/15 (100.0%) | Base GSQ-RCO: 10/15 (+33.3%) |
| Agent tool calling retenido (T=1.0 y T=0.2) | 32/32 (100.0%) | 20/20 estandar + 12/12 multi-esquema |
| Depuracion anti-hang no vista | 6/6 acciones diagnosticas; 5/6 pass completo a T=1.0 | Base: 50.5c de pensamiento diagnostico frente a 233.8c |
| Profundidad de razonamiento (24 prompts) | 1171.5c promedio, 0 bucles, 0 truncamientos | v2b: 377.0c |
| Estabilidad MoE | router_flip 0.000% en 40 capas; seq_KL 0.0534; tok0_KL 0.00198 | no disponible |
| Ablacion (T=0.2) | 0/10 high, 0/14 off; 1/14 off a T=1.0 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son evaluaciones internas del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard 1 de pesos IQ3_XXS ocupa 16.09 GB; la tabla n-gram BF16 de 40.96 GB se mapea desde disco o RAM sin coste de VRAM, por lo que la VRAM efectiva ronda los 16-18 GB mas overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) y RTX 3090 (24 GB) para el shard de pesos; el espacio en disco debe cubrir ambos shards (unos 58 GB de repositorio).
- Cabe en GPU consumer de 24 GB si se gestiona bien el contexto; en 16 GB puede requerir reduccion de contexto o offload parcial.
- Opciones de despliegue: llama.cpp y strata (descubrimiento automatico del shard 2), con soporte de `--ple-gguf` para reutilizar una tabla n-gram BF16 existente; Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de 3B parametros activos sobre 35B totales reduce el coste computacional por token frente a un denso equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-CodeAgent-v3 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF IQ3_XXS | Ajuste SimPO on-policy, ablacion, tabla n-gram BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Sin ablacion ni ajuste de agente |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF IQ3_XXS | Cuantizacion base sobre la que se empaqueta este modelo |
| Qwen4-35B-A3B-Abliterated (etapa 1) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | Checkpoint ablacionado sin SimPO |

## Limitaciones y advertencias

- Modelo ablacionado y sin censura: elimina deliberadamente la direccion de rechazo, por lo que puede generar contenido no filtrado; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks del autor son internos y de muestra reducida (15 y 32 tareas), no validados de forma independiente.
- El modo de pensamiento completo genera respuestas muy largas (1171.5 caracteres promedio), lo que incrementa latencia y coste por consulta.
- La tabla n-gram BF16 debe ser la calibrada (no mezclar tablas de 4 bits de terceros); mezclarla degrada la calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion de la comunidad.
- Contexto maximo no documentado en la informacion disponible; verificar antes de desplegar con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ablacionado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
