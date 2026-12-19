# Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-Abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-MaxQ-32GB-Abliterated-GGUF es una cuantizacion GGUF de 1,63 bpw del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Synchopate. El modelo base es un transformer disperso (MoE) de la familia Qwen con 180.000 millones de parametros totales (incluyendo vision y MTP), de los cuales 152.300 millones quedan almacenados y 4.600 millones activos tras la compresion de anchura aplicada en esta version.

La variante destaca por dos decisiones tecnicas: la compresion extrema para caber en un host de 32 GB de RAM (24,98 GiB de tronco residente en DDR5 mas 10,73 GiB de tabla PLE paginada bajo demanda desde NVMe mediante mmap), y la aplicacion de una atenuacion direccional de rechazos ("abliterated") derivada de trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que elimina los filtros de rechazo del modelo original.

Es relevante ahora porque permite ejecutar en CPU un modelo de 180.000 millones de parametros con ventana de contexto de hasta 248K tokens (32K con 28,5 GiB de RAM), aunque exige un runtime modificado (llama-modchip) que no es compatible con llama.cpp, Ollama ni LM Studio sin parchear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal/SSM (capas `ssm_out`), ramas Gated Residual multi-stream y modulo MTP `NextN` en `blk.48` |
| Parametros totales | 189.206.616.704 (metadatos Hub); 180,0B en safetensors upstream; 176,5B en GGUF de texto |
| Parametros activos | 4,6B activos (152,3B almacenados tras compresion de anchura a 32 GB) |
| Longitud de contexto | Hasta 248K tokens (32K con 28,5 GiB de RAM; 248K requiere mas memoria) |
| Tipos de cuantizacion | 1,63 bpw en el tronco; PLE en `Q1_0`; `max_type = 42`, 0 tipos de tensor personalizados |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (2 shards, 35,71 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base combina capas de mezcla de expertos con capas de salida `ssm_out` y ramas Gated Residual multi-stream, ademas de un modulo de prediccion multi-token (`NextN` MTP) en el bloque 48. La cuantizacion de Synchopate comprime 42 capas MoE de anchura `K = 640 -> 512` e incluye 42 tensores de sesgo de expertos en F32 (`blk.*.ffn_down_exps.bias`, operacion `GGML_OP_ADD_ID`), lo que obliga a usar llama-modchip v4.2.0 o superior (minimo v3.1.1).

La tabla PLE (10,73 GiB) se comprime por subespacios y se pagina desde NVMe con mmap, mientras el tronco de 24,98 GiB y el MTP `NextN` permanecen residentes en DDR5. La variante abliterated aplica atenuacion direccional de rechazos en 32 tensores del shard 1 (16 `ssm_out`/`attn_output` en `blk.32..47`, 5 `ffn_down_shexp` en `blk.31..35`, 5 `ffn_down_exps` comprimidos con recuperacion exacta del orden de canales, 5 sesgos F32 y 1 `attn_output` del MTP `NextN`); 1.095 de 1.127 tensores del shard 1 son identicos bit a bit a la version alineada. El autor reporta 0/100 rechazos con una KLD de 0,0818 frente al modelo heretic-2 de referencia. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 248K tokens.
- Razonamiento y cadena de pensamiento con etiquetas think y presupuesto de tokens configurable.
- Generacion de codigo, analisis de seguridad, auditoria de binarios y analisis de exploits (caso de uso declarado por el autor).
- Capacidades de vision por imagen: el pipeline del Hub es `image-text-to-text` y el modelo base incluye pesos de vision.
- Prediccion multi-token (MTP `NextN`) para decodificacion especulativa.
- Inferencia en CPU pura sobre RAM del sistema, con aceleracion hibrida opcional (Metal en Apple Silicon, CUDA en Windows).
- Clustering multi-nodo mediante llama-modchip.
- Sin filtros de rechazo del modelo original (checkpoint opt-in no moderado).

## Casos de uso

- Investigacion de seguridad autorizada: el checkpoint permite analisis de binarios, ingenieria inversa y auditoria de codigo sin los rechazos del modelo alineado, con contexto de 32K-248K tokens para volcar ficheros completos.
- Competiciones CTF y analisis de exploits: la combinacion de contexto largo y ausencia de filtros permite razonar sobre cadenas de explotacion completas en una sola ventana.
- Auditoria de codigo en produccion: con 4,6B parametros activos y tool calling del modelo base, puede integrarse en pipelines de revision estatica sobre repositorios grandes.
- Analisis legal y de politicas sin sesgo de rechazo: el autor lo orienta a analisis legales y de politicas no censurados, donde el modelo alineado suele declinar.
- Despliegue en estaciones de trabajo sin GPU: con 28,40 GiB de pico medido bajo un limite de Cgroup de 28,5 GiB y 0 B de swap, cabe en un host de 32 GB de RAM con NVMe rapido.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible para estudiar atenuacion direccional de rechazos con KLD de 0,0818 y 0/100 rechazos.
- Generacion asistida en entornos air-gapped: la inferencia 100% CPU con binarios estaticos AVX-512/AVX2 permite operar sin GPU ni conexion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de calidad de la abliteration (0/100 rechazos, KLD 0,0818) y de decodificacion sin bucles (2/4 con temperatura 0 frente a 4/4 con los flags de muestreo recomendados).

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el checkpoint ocupa 35,71 GiB en disco (24,98 GiB de tronco residente mas 10,73 GiB de PLE paginada desde NVMe).
- RAM del sistema: pico medido de 28,40 GiB bajo un limite de 28,5 GiB con contexto de 32K y 0 B de swap; 248K de contexto requiere mas RAM.
- GPU recomendadas: no se especifican; llama-modchip soporta Metal en Apple Silicon y CUDA en Windows como aceleracion hibrida.
- Cabe en consumer: si, en un host con 32 GB de RAM y NVMe rapido con mmap activado.
- Opciones de despliegue: exclusivamente llama-modchip v4.2.0 o superior (minimo v3.1.1), con presets `./install.sh --preset qwen38-32gb-ablit --accept-abliterated`. No funciona en llama.cpp upstream, Ollama ni LM Studio por los tensores `ffn_down_exps.bias`. Existe un gemelo estandar de 64 GB compatible con llama.cpp stock.
- Latencia y throughput: no disponibles; el autor solo indica que se requiere NVMe rapido con mmap para la paginacion de la PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-MaxQ-32GB-Abliterated (este) | 189,2B totales / 4,6B activos | Hasta 248K (32K con 28,5 GiB) | qwen-community-1.0 | Solo llama-modchip v3.1.1+ |
| Qwen3.8-Flash-Next-MaxQ-32GB (alineado) | 189,2B totales / 4,6B activos | Hasta 248K | qwen-community-1.0 | Solo llama-modchip |
| Qwen3.8-Flash-Next-MaxQ-64GB-Abliterated | 189,2B totales / 4,6B activos | No disponible | qwen-community-1.0 | llama.cpp stock (GGUF 100% estandar) |
| Qwen3.8-Flash-Next-MaxQ-64GB (alineado, flagship de codigo) | 189,2B totales / 4,6B activos | No disponible | qwen-community-1.0 | llama.cpp stock |
| Qwen/Qwen3.8-Flash-Next (base) | 180,0B (safetensors) | No disponible | qwen-community-1.0 | Safetensors, requiere GPU |

## Limitaciones y advertencias

- Checkpoint no moderado: los filtros de rechazo upstream estan eliminados y no deben usarse para moderacion de contenido. No exponer endpoints publicos sin control de acceso y filtrado externo.
- Compresion extrema de 1,63 bpw: con temperatura 0 y decodificacion codiciosa aparecen repeticiones en cola (2/4 sin bucles). El autor exige `temperature = 0.6`, `top_p = 0.95`, `top_k` y penalizaciones `--presence-penalty 0.2 --repeat-penalty 1.05` para codigo, analisis de seguridad y cadena de pensamiento, reservando temperatura 0 solo para extraccion corta de JSON/SQL.
- Requiere un runtime modificado no estandar (llama-modchip): un cambio de version puede romper la carga de los tensores `ffn_down_exps.bias`.
- Dependencia de almacenamiento NVMe rapido con mmap para la PLE; sin el, la latencia se degrada.
- Contexto de 248K no cabe en 32 GB de RAM; el limite practico medido es 32K con 28,5 GiB.
- Licencia Qwen Community 1.0: revisar los terminos de uso comercial y redistribucion en el LICENSE upstream antes de desplegar.
- Idiomas soportados no documentados en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible; la abliteration puede alterar el comportamiento en dominios sensibles mas alla de los rechazos.
- Riesgo de alucinacion: inherente a un MoE de 4,6B parametros activos con cuantizacion de 1,63 bpw; no hay evaluaciones publicadas de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Runtime llama-modchip: https://github.com/synchopate/llama-modchip
- Release v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Gemelo estandar 64 GB abliterated: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-Abliterated-GGUF
- Gemelo alineado 32 GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-GGUF
- Gemelo alineado 64 GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF
- Referencia heretic-2: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
