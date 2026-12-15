# qwegnai/Qwen4-35B-A3B-QAT-DFlash2-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-DFlash2-QWP_4 es un borrador de decodificacion especulativa (draft model) de 395,2 millones de parametros, empaquetado por el usuario qwegnai para el motor de inferencia Qwegn (version 0.48.0 o superior, verificado en 0.54.0). No es un modelo generativo autonomo: es un drafter de 5 capas basado en difusion de bloques causales DFlash-2 que propone tokens candidatos para acelerar la decodificacion de los modelos objetivo Qwen4-35B-A3B-QAT-QWP_4 y Qwen4-35B-A3B-QAT-QWP-Mixed, ambos de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos.

La relevancia del paquete radica en que ha sido destilado con Qwegn-Gym en modo on-policy contra los pesos cuantizados QAT del modelo objetivo, en lugar de contra el modelo original en BF16. Segun la model card, el objetivo QAT difiere del BF16 en el top-1 en un 5,33 % de los tokens (KL = 0,03484), lo que provocaria desajustes de verificacion cada 18,8 tokens con un drafter destilado en BF16. El drafter se distribuye en el contenedor propietario QWP1 (`model.qwp`), con 401,73 MiB y 81 tensores, y solo carga de forma nativa en Qwegn sobre Apple Silicon (M1-M6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2: drafter de difusion de bloques causales de 5 capas, con hidden = 2048, intermediate = 6144 (SiLU), 16 cabezas Q y 2 cabezas KV (GQA), head_dim = 128, ventana deslizante de 2048, rope_theta = 10.000.000, block_size = 8, draft_block_causal = true, conv_kernel_size = 2, conv_group_size = 16, selector_rank = 256, selector_top_k = 16 |
| Parametros totales | 395.158.784 (395,2 M) |
| Parametros activos | No aplica (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B si es MoE con 3B activos) |
| Longitud de contexto | No disponible como valor propio del drafter; la ventana de atencion es de 2048 tokens y se evalua con contextos de hasta 73.728 tokens en el motor Qwegn |
| Tipos de cuantizacion | SHVQ4_G32 (36 tensores, 65,01 % de los parametros, 256.901.120 parametros) y BF16 (45 tensores, 34,99 %, 138.257.664 parametros); media de 8,53 bits por parametro |
| Idiomas soportados | Ingles y chino (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor QWP1 (`model.qwp`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El drafter es una red de 5 capas que implementa difusion de bloques causales con tamano de bloque 8, pensada para proponer varios tokens por paso y verificar despues contra el modelo objetivo. Utiliza atencion con 16 cabezas de consulta y 2 de clave-valor (GQA), ventana deslizante de 2048, embeddings compartidos con el modelo objetivo y una `lm_head` recortada a 98.304 entradas. La extraccion de caracteristicas se realiza mediante taps de Hyper-Connection QSA en las capas [19, 23, 27, 31, 35] del objetivo, con reduccion `next_attn_hc`, y un selector de rango 256 con top-k 16.

El entrenamiento se hizo en dos fases con Qwegn-Gym. La fase A parte del drafter `incoai/Qwen4-35B-A3B-DFlash2` y aplica alineamiento amplio de caracteristicas con `off_policy_prefix_guard = true`, codebooks lexicos de bigramas congelados (`[248320, 256]`), schedule WSD y EMA con decaimiento 0,995. La fase B refina con rollouts 100 % on-policy sobre `Qwen4-35B-A3B-QAT-QWP_4`, usando KL top-16 renormalizada y una perdida secuencial de longitud esperada (`el_weight = 2.5`, `topk_only_unary = true`), con seleccion de checkpoints por `val_greedy_tau` monotono en validacion. El corpus consta de 2.916 filas y 1,93 millones de tokens supervisados, con `hygiene_passed = true` y 0 filas contaminadas.

## Capacidades

- Generacion de borradores especulativos para decodificacion acelerada: propone bloques de hasta 8 tokens que el modelo objetivo verifica.
- Verificacion sin perdida de distribucion: la model card reporta 0,0000 nats de KLD y 100,0 % de paridad top-1 frente al objetivo QAT.
- Auto-descubrimiento por el motor Qwegn (`qwg`) para todos los paquetes `Qwen4-35B-A3B-QAT-*` cuando se activa `--mtp-backend dflash2`.
- Compatibilidad con decodificacion greedy, muestreo estocastico en GPU con `T = 1.0` (rechazo modificado no sesgado en dispositivo) y contextos largos.
- Uso como drafter en tareas de razonamiento, matematicas y codigo C++20, con tasas de aceptacion medidas por dominio.
- No es un modelo de proposito general: no se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento propio.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B-QAT-QWP_4 en Macs Apple Silicon: el motor Qwegn selecciona el drafter automaticamente al activar `--mtp-backend dflash2`, elevando el throughput de 249,45 a 288,95 tok/s en un turno de servidor con contexto de 32,8K (tau = 5,80).
- Servidores de repositorio con contexto largo: en un turno con sufijo caliente de 38,2K tokens se miden 207,75 tok/s frente a 190,05 del drafter estandar (tau = 3,42), util para asistentes de codigo que mantienen repositorios montados en cache.
- Despliegue a 64K de contexto: en decodificacion novel con 64K se alcanzan 202,1 tok/s frente a 115,9 tok/s en serie (+74,4 %, tau = 3,62), adecuado para analisis de documentos extensos.
- Generacion determinista de matematicas: con decodificacion greedy se miden 234,93 tok/s y tau = 3,95, por lo que es apto para pipelines de resolucion de problemas con salida reproducible.
- Generacion de codigo C++20 en modo greedy: 184,62 tok/s con tau = 2,69, util en bucles de autocompletado o generacion de parches donde la latencia por token es critica.
- Muestreo estocastico en GPU: con `T = 1.0` se obtienen 208,16 tok/s (tau = 3,33) con rechazo modificado no sesgado, aplicable a generacion creativa o diversa sin perder exactitud distribucional.
- Evaluacion comparativa de drafters: el paquete sirve como referencia para medir el impacto de la destilacion on-policy frente a la destilacion en BF16 sobre objetivos cuantizados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de throughput del drafter en Apple M5 Max con `llmprobe v0.6.18` (`maxResident`, contexto 73.728, `kv=q4`, `lsa=auto`), no benchmarks de calidad de tareas como MMLU o HumanEval.

| Escenario | Este drafter | Drafter estandar | Mejora | Tau |
|---|---|---|---|---|
| Turn-1, contexto 32,8K | 288,95 tok/s | 249,45 tok/s | +15,8 % | 5,80 |
| Turn-2, sufijo caliente 38,2K | 207,75 tok/s | 190,05 tok/s | +9,3 % | 3,42 |
| Decodificacion especulativa @512 | 323,1 tok/s | 126,0 tok/s (serie) | 2,38x | 5,65 |
| Decodificacion especulativa @32K | 304,4 tok/s | no disponible | no disponible | no disponible |
| Decodificacion especulativa @64K novel | 202,1 tok/s | 115,9 tok/s (serie) | +74,4 % | 3,62 |
| Media corta en 4 dominios | 193,58 tok/s | 192,01 tok/s | no disponible | 3,000 |
| Matematicas greedy | 234,93 tok/s | no disponible | no disponible | 3,95 |
| Estocastico GPU T=1.0 | 208,16 tok/s | no disponible | no disponible | 3,33 |
| C++20 greedy | 184,62 tok/s | no disponible | no disponible | 2,69 |

La model card cita tambien un tau greedy on-policy en validacion no vista de 4,6602. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el paquete ocupa 401,73 MiB en disco; en ejecucion debe sumarse la memoria del modelo objetivo Qwen4-35B-A3B-QAT (35B totales, 3B activos) y la cache KV en cuantizacion q4.
- GPU recomendadas: Apple Silicon M1 a M6; la model card indica verificacion en M5 Max. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con memoria unificada suficiente para el objetivo; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el motor Qwegn (`v0.48.0+`, verificado en `v0.54.0`) con `--mtp-backend dflash2`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y el formato QWP1 no es safetensors, GGUF ni MLX.
- Latencia y throughput: 288,95 tok/s en turno de 32,8K y 202,1 tok/s a 64K en M5 Max, segun las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-DFlash2-QWP_4 (este) | 395,2 M | Ventana 2048; evaluado hasta 73.728 en Qwegn | 288,95 tok/s en 32,8K; tau 5,80 | Apache 2.0 | Solo Qwegn, Apple Silicon |
| qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4 | No disponible | No disponible | 249,45 tok/s en 32,8K; tau no disponible | No disponible | Solo Qwegn, Apple Silicon |
| incoai/Qwen4-35B-A3B-DFlash2 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face, formato no disponible |

No se dispone de datos de otros drafters comparables (por ejemplo, cabezas MTP nativas de otros modelos) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: solo funciona como drafter dentro de Qwegn y requiere uno de los objetivos QAT compatibles. Su salida siempre pasa por verificacion del objetivo.
- Formato propietario QWP1: no se puede cargar en safetensors, GGUF ni MLX, lo que impide su uso en vLLM, llama.cpp, Ollama o TGI.
- Dependencia de hardware: solo Apple Silicon M1-M6; no hay soporte documentado para GPUs NVIDIA o AMD.
- El rendimiento medido corresponde a un M5 Max y a configuraciones concretas (`kv=q4`, `lsa=auto`, `maxResident`); no se garantizan las mismas cifras en otros chips o configuraciones.
- Los idiomas soportados son ingles y chino; no hay evaluacion multilingue mas alla de esos dos idiomas.
- La destilacion se hizo contra los pesos QAT de Qwen4-35B-A3B-QAT-QWP_4 y QAT-QWP-Mixed; con el objetivo PTQ `Qwen4-35B-A3B-QWP_4` la compatibilidad requiere `--dflash-draft-pack` y el drafter emparejado es el estandar, no este.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-15; se trata de un paquete muy reciente y sin validacion externa publicada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `incoai/Qwen4-35B-A3B-DFlash2` y los objetivos Qwen4 pueden tener condiciones adicionales que deben revisarse por separado.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad para este drafter.

## Enlaces

- Pagina del modelo: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-DFlash2-QWP_4
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Objetivo principal QAT: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Objetivo QAT mixto: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Objetivo PTQ compatible: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4
- Drafter estandar emparejado: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
