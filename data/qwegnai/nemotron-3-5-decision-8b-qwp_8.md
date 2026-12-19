# qwegnai/Nemotron-3.5-Decision-8B-QWP_8

## Resumen

Nemotron-3.5-Decision-8B-QWP_8 es un pack cuantizado del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, desarrollado por el usuario qwegnai para su motor de inferencia Qwegn, escrito en Swift 6.2 y Metal 4 (compatible tambien con Metal 3.2 en Apple M1-M4). El modelo base es un transformer denso bidireccional de 8.490 millones de parametros con backbone `ministral3`, 34 capas, contexto nativo de 131.072 tokens (ventana maxima configurada de 262.144) y un contrato de lectura estructurada (`decision.json`) orientado a tareas de decision y clasificacion en una sola pasada.

La particularidad de este pack es su formato propietario QWP1 (`model.qwp` + `decision.json` + `manifest.json`), que no es safetensors, GGUF ni MLX, y su esquema de cuantizacion HQ8_G32: pesos lineales en 8 bits con transformada de Hadamard agrupados de 32 en 32 (9,00 bits por peso), manteniendo embeddings, cabeza de salida y normalizaciones en BF16 para preservar la calibracion de los logits del verbalizador. Ocupa 9,771 GiB en disco y unos 9,89 GiB de memoria unificada, un 42,2 % menos que la referencia BF16 (17,10 GiB), con una fidelidad reportada del 100 % de coincidencia Top-1 en las suites de calibracion del autor.

Es relevante para desarrolladores en Apple Silicon que necesiten inferencia local de un modelo de decision y clasificacion de 8B con contexto de 128K, sin dependencias de Python ni C, y con soporte de salidas estructuradas, MCP y hasta 512 preguntas y 1.024 candidatos por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso bidireccional `ministral3` (`NemotronForDecision`), 34 capas, atencion no causal (`is_causal = false`) |
| Parametros totales | 8.489.553.920 (8,49B): 7.415.529.472 en pesos lineales HQ8_G32 + 1.074.024.448 en BF16 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos (`max_input_tokens = 131072`, `max_position_embeddings = 262144`), RoPE con YaRN (`theta = 5.000.000`, `factor = 16.0`, `original_max_position_embeddings = 16384`, `llama_4_scaling_beta = 0.1`) |
| Tipos de cuantizacion | HQ8_G32 (Hadamard 8-bit, grupo 32, 36 B/grupo, 9,00 bpw) en 238 proyecciones lineales; BF16 sin comprimir en `embed_tokens`, `lm_head` y 69 RMSNorm. No disponible versiones de 4 bits, 6 bits u otras |
| Idiomas soportados | Ingles (`en`) y multilingue (sin lista detallada de idiomas) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | QWP1 (`model.qwp`, `decision.json`, `manifest.json`); no es safetensors, GGUF ni MLX |

Otras especificaciones: `4096` dimension oculta, `14336` intermedio SwiGLU, 32 cabezas Q y 8 cabezas KV de 128 dimensiones con GQA, `rms_norm_eps = 1e-5`, vocabulario sin atar de 131.072 tokens, token de lectura `100`, token de fin de estado `101`, `decision_attention_layout = "state_sees_own_question"`.

## Arquitectura y entrenamiento

El modelo base es un transformer denso bidireccional de 34 capas con backbone `ministral3`, sin mecanismo de mezcla de expertos. La atencion no es causal, lo que permite que el token de lectura atienda a toda la secuencia de entrada y emita una decision calibrada en una sola pasada. La arquitectura incluye GQA con 32 cabezas de consulta y 8 de clave/valor de 128 dimensiones, SwiGLU con intermedio de 14.336, y RoPE extendido con YaRN para alcanzar 131.072 tokens de contexto nativo. El contrato `decision.json` define los tokens especiales de lectura y fin de estado y el diseno de atencion `state_sees_own_question`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El pack QWP_8 es una cuantizacion del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (revision `23d5cfcfa6df559b92b1d4be81c7d980055f829e`), no un reentrenamiento. La innovacion tecnica destacable es la cuantizacion HQ8_G32 con transformada de Hadamard y grupo de 32, que mantiene embeddings y cabeza de salida en BF16 para conservar la calibracion probabilistica; el autor reporta que una variante de 4 bits (QWP-Mixed, 6,43 GiB) fue rechazada tras bajar la coincidencia Top-1 al 98,3 % (118/120) con una desviacion maxima de probabilidad de 0,3249. El pack tambien soporta layouts de evaluacion aislada (`throughput`), acoplada (`coupled`), de precision (`accuracy`) y de permutacion de opciones (`anti_bias`).

## Capacidades

- Clasificacion y decision en una sola pasada con tres tipos de lectura calibrada: `noul` (binaria), `choice` (hasta 256 etiquetas) y `score` (ordinal).
- Evaluacion de hasta 512 preguntas y 1.024 candidatos por pasada de inferencia en layouts empaquetados.
- Salidas estructuradas mediante el contrato `decision.json`, con probabilidades calibradas (ECE y Brier reportados).
- Contexto largo de 131.072 tokens con recuperacion precisa de informacion plantada (needles) a 4K, 16K y 32K.
- Soporte de MCP (Model Context Protocol) segun las etiquetas del repositorio.
- Capacidad multilingue, aunque el autor solo declara ingles y multilingue sin detalle de idiomas.
- Ejecucion determinista: el autor reporta resultados bit-exactos (SHA-256 identico) en tres ejecuciones consecutivas sobre los workloads `1q`, `8q_thr`, `4k` y `16k`.
- No se declaran capacidades de generacion libre, codigo, matematicas, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificacion de documentos largos en local: con 131.072 tokens de contexto, el modelo puede recibir contratos, informes o expedientes completos y emitir una decision binaria o multiclase calibrada en una sola pasada, util para triaje documental sin trocear el texto.
- Enrutado de solicitudes en aplicaciones multilingues: la lectura `choice` con hasta 256 etiquetas permite asignar una peticion entrante a un departamento, intencion o cola de servicio, y la calibracion de probabilidades permite aplicar umbrales de confianza y derivar casos dudosos a revision humana.
- Evaluacion de pares de respuesta (A/B o preferencia): la lectura `noul` y los layouts de permutacion `anti_bias` permiten comparar dos candidatos reduciendo el sesgo de posicion, adecuado para sistemas de evaluacion automatica de respuestas generadas.
- Puntuacion ordinal de calidad o riesgo: la lectura `score` sirve para asignar niveles ordenados (por ejemplo, riesgo bajo, medio, alto) sobre entradas de texto, con la ventaja de que el modelo esta calibrado para expresar incertidumbre.
- Integracion en pipelines de agentes via MCP: el soporte de MCP permite exponer el modelo como herramienta de decision dentro de flujos de agentes en macOS, donde un agente consulta al modelo antes de ejecutar acciones.
- Procesamiento por lotes en servidor local: el endpoint `/v1/decisions/batch` procesa ocho peticiones en 489,06 ms (61,1 ms por peticion) en un M5 Max, adecuado para servicios internos de clasificacion con baja latencia y sin dependencias de Python.
- Auditoria y pruebas reproducibles: la ejecucion determinista bit-exacta facilita regenerar decisiones identicas en auditorias, pruebas de regresion o validacion de cambios de version del motor.

## Benchmarks y rendimiento

Datos de calibracion y fidelidad reportados por el autor frente a referencias BF16:

| Suite | Referencia | QWP_8 | Resultado |
|---|---|---|---|
| 30 prompts PyTorch BF16 | ECE 0,08265, Brier 0,03382 | Top-1 100 % (30/30), ECE 0,08235, Brier 0,03386, NLL 0,30184 | Pasa ADR-009 (ΔECE 0,00030, ΔBrier 0,000043, max Δp 0,00916) |
| 120 items de calibracion estratificada | Qwegn Metal BF16 (Brier 0,04263, NLL 0,33083) | Top-1 100 % (120/120), Brier 0,04255, NLL 0,32990 | ΔBrier 0,000076, max Δp 0,0209 |
| Needle en contexto largo (4K / 16K / 32K) | Hechos plantados (4.160 / 16.224 / 32.232 tokens) | 3/3 veredictos exactos (P >= 0,9982) y 4/4 needles en cache caliente | 100 % de recall, max Δp <= 2,5e-5 |
| Determinismo (3 ejecuciones) | — | SHA-256 identico en 3 ejecuciones | Pasa |

Rendimiento medido en un Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM, macOS 26.2+), minimo de 3 rondas alternas:

| Carga | Tokens | Latencia de motor | Notas |
|---|---|---|---|
| 1 pregunta (`1q`, `noul`) | 203 | 67,06 ms | QKV fusionado sin copia, submit de 1 CB |
| 8 preguntas aisladas (`8q_thr`) | 730 | 214,29 ms | 26,8 ms/pregunta, 2,15x mas rapido que `8q_acc` |
| 16 preguntas aisladas (`16q_thr`) | 1.350 | 404,92 ms | 25,3 ms/pregunta |
| 8 preguntas en modo precision (`8q_acc`) | 1.612 | 461,66 ms | Pasadas dedicadas por pregunta |
| Lote de 8 peticiones (`/v1/decisions/batch`) | 8 x req | 489,06 ms | 61,1 ms/peticion |
| Documento frio de 4K (`4k_cold`) | 4.242 | 1.472,90 ms | Dato parcialmente truncado en la fuente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,89 GiB RSS medidos (0,24 % de error frente a la estimacion de 9,86 GiB), frente a 17,10 GiB del BF16 original.
- GPU recomendadas: Apple Silicon M1 a M6 con Metal 4 (o Metal 3.2 en M1-M4). Las mediciones publicadas corresponden a un Apple M5 Max con 128 GB de memoria unificada.
- No hay soporte declarado para GPU NVIDIA (A100, H100, RTX 4090) ni AMD; el formato QWP1 carga de forma nativa solo en Qwegn.
- Opciones de despliegue: motor Qwegn (Swift 6.2 + Metal 4), con servidor que expone `/v1/decisions/batch`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX, al no usar GGUF, safetensors ni MLX.
- Latencia y throughput: 67,06 ms para una pregunta de 203 tokens; 25,3-26,8 ms por pregunta en empaquetado de 8 y 16 preguntas; 61,1 ms por peticion en lote de 8. El throughput exacto en tokens por segundo no esta desglosado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-8B-QWP_8 | 8,49B denso | 131.072 | QWP1 (HQ8_G32 + BF16) | OpenMDW-1.1 | 100 % Top-1 en suites del autor; 67 ms/pregunta en M5 Max |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,49B denso | 131.072 | BF16 (safetensors, presumible) | OpenMDW-1.1 | Referencia; 17,10 GiB RSS, sin motor Qwegn |
| QWP-Mixed (variante 4 bits, rechazada) | 8,49B denso | 131.072 | QWP1 4 bits | OpenMDW-1.1 | 98,3 % Top-1 (118/120), 6,43 GiB RSS |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para decision y clasificacion estructurada, no para generacion libre de texto; su uso como modelo conversacional no esta respaldado por la documentacion.
- El formato QWP1 solo carga en el motor Qwegn sobre Apple Silicon; no es portable a ecosistemas safetensors, GGUF o MLX ni a GPUs NVIDIA, lo que limita su despliegue en infraestructura estandar.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible los terminos concretos de atribucion o restricciones.
- Los benchmarks publicados son internos del autor (suites de calibracion y needles propios), no evaluaciones independientes ni estandarizadas (MMLU, HumanEval, GSM8K), por lo que la generalizacion de los resultados no esta verificada.
- El soporte multilingue se declara de forma generica sin lista de idiomas ni evaluaciones por idioma; el riesgo de degradacion fuera del ingles no esta cuantificado.
- Riesgo de alucinacion en las etiquetas o puntuaciones cuando la entrada es ambigua: la calibracion reportada reduce pero no elimina este riesgo, y se recomienda umbral de confianza y revision humana en decisiones sensibles.
- El pack tiene 30 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; conviene verificar el SHA-256 del archivo `model.qwp` (`57ad96549231c656721cbb8fbd5aa48b3f53fa037f1c07433d611ddcd64fac76`) antes de su uso en produccion.
- El modelo base puede heredar sesgos de sus datos de entrenamiento, que no se documentan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Nemotron-3.5-Decision-8B-QWP_8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
