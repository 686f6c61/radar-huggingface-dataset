# Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2

## Resumen

Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2 es una cuantizacion GGUF del modelo MoE Qwen4-35B-A3B publicada por el usuario Ooriginador (ArkheionNet) bajo el pipeline ACX-03, en su corte de entrenamiento correspondiente al paso 3675. No es una cuantizacion post-entrenamiento al uso: el autor la describe como una exportacion entrenada desde un checkpoint Rust/HIP propio, separada de su linea base PTQ, y distribuida como release de investigacion para reproducibilidad y evaluacion posterior.

El modelo base es un transformer hibrido de 40 capas que combina 30 capas de atencion lineal GatedDeltaNet con 10 capas de atencion completa GQA, 256 expertos enrutados con top-8 y un experto compartido, ademas de Hyper-Connections y una capa PLE de n-gramas. El artefacto ocupa unos 15,63 GiB y emplea una mezcla de tipos de tensor propietarios (`Q2_0` ternario, enum 42) junto con `Q8_0`, `F32` y un `F16`, lo que obliga a usar un fork de llama.cpp con soporte para la arquitectura `qwen4exp` y para ese tipo de tensor.

Su relevancia practica es limitada pero concreta: permite ejecutar un MoE de gran tamano en GPUs de consumo (el autor lo valida en una AMD Radeon RX 6600M con ROCm) descargando los expertos a CPU, a costa de un throughput bajo y de una compatibilidad restringida a un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`qwen4exp`): 40 capas, 30 GatedDeltaNet (atencion lineal) + 10 GQA (atencion completa), Hyper-Connections, capa PLE de n-gramas |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B aproximados segun la nomenclatura A3B; no disponible el desglose exacto |
| Longitud de contexto | No disponible en la informacion proporcionada (la validacion se hizo con `-c 2048`) |
| Tipos de cuantizacion | Mezcla de `Q2_0` (ternario propietario de ArkheionNet, enum 42), `Q8_0`, `F32` y `F16`; 1.022 tensores en total |
| Idiomas soportados | Ingles, portugues, chino y multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF version 3, monolito unico (`qwen4-35b-a3b-arkcompact-v2-step3675-q2_0.gguf`, 16.785.487.808 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados y top-8 mas un experto compartido, distribuido en 40 capas hibridas: 30 capas de atencion lineal GatedDeltaNet y 10 capas de atencion completa con GQA. Incorpora Hyper-Connections, una capa PLE de n-gramas y soporte de MTP (multi-token prediction) en el runtime de ArkheionNet. Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo la calidad de las capas de atencion completa.

El artefacto publicado es el corte de exportacion del paso 3675 del pipeline de entrenamiento propietario ACX-03 de ArkheionNet (Rust/HIP), con una plantilla docente `Q8_0` derivada de una conversion local del modelo base. El autor indica que los nombres, formas y distribucion de tipos de tensor son identicos a los del corte del paso 3300, pero el payload del tensor `blk.0.ffn_gate_exps.weight` difiere, lo que confirma que contiene pesos entrenados y no un simple renombrado de metadatos. La distribucion de tipos es: 373 tensores `Q2_0`, 324 `Q8_0`, 324 `F32` y 1 `F16`. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, con pipeline `text-generation`.
- Razonamiento en modo extendido: la prueba de humo del autor genero 16 tokens de razonamiento, lo que indica soporte de etiquetas think en el runtime.
- Capacidad multilingue declarada para ingles, portugues y chino, con etiqueta generica de multilingue.
- Soporte de tool calling y function calling a traves del servidor OpenAI-compatible del fork de llama.cpp (`--jinja`).
- Soporte de MTP en el runtime de ArkheionNet, orientado a decodificacion especulativa.
- No se documentan capacidades de vision, audio ni de agente multi-paso verificadas en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion ternaria en MoE: el artefacto sirve como referencia reproducible para comparar el corte entrenado ACX-03 frente a la linea base PTQ del mismo autor, midiendo perplejidad y calidad de generacion con el mismo prompt set.
- Despliegue experimental en GPU de consumo con offload a CPU: la configuracion validada en una RX 6600M con `-ot "\.ffn_.*_exps\.=CPU,per_layer_token_embd=CPU,token_embd=CPU,output\.weight=CPU"` permite probar un MoE de 55.500 millones de parametros en 8 GB de VRAM, util para laboratorios sin acceso a A100 o H100.
- Prototipado de servidores OpenAI-compatibles: el runtime incluido expone `/v1/chat/completions` y `/health`, de modo que se puede integrar con el SDK de OpenAI para Python y validar flujos de aplicacion antes de migrar a un modelo mayor.
- Investigacion en arquitecturas hibridas de atencion: las 30 capas GatedDeltaNet y las 10 capas GQA permiten estudiar el comportamiento de la atencion lineal frente a la completa en tareas de contexto medio con presupuesto de memoria reducido.
- Generacion de codigo y texto tecnico en ingles y portugues en entornos de desarrollo locales, aprovechando el soporte de plantillas Jinja para chat y tool calling.
- Reproduccion de experimentos de entrenamiento soberano: el repositorio incluye `provenance.json`, `checksums.sha256` y el parche fuente del runtime, lo que facilita auditar el origen de los pesos y repetir la validacion en hardware ROCm.
- Banco de pruebas de cuantizacion mixta: al combinar `Q2_0`, `Q8_0` y `F32` en un mismo fichero, es util para medir el impacto de dejar proyecciones sensibles en precision alta mientras el resto se comprime a ternario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la prueba de humo no constituye un benchmark de perplejidad ni una evaluacion de calidad.

Unicas metricas de ejecucion publicadas (RX 6600M, `gfx1030`, ROCm/HIP, contexto 2048, 8 hilos):

| Metrica | Resultado |
|---|---|
| Carga del modelo hasta socket de escucha | ~6,77 s |
| Procesamiento de prompt | 6,53 tok/s (38 tokens) |
| Decodificacion | 3,73 tok/s (16 tokens) |
| Tamano del fichero GGUF | 16.785.487.808 bytes (~15,63 GiB) |

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa ~15,63 GiB; con la configuracion de offload de expertos a CPU validada por el autor cabe en una GPU de 8 GB, dejando en GPU las capas de atencion y descargando `ffn_*_exps`, embeddings y `output.weight` a RAM del sistema.
- GPU recomendadas: el autor valida AMD Radeon RX 6600M (`gfx1030`) con ROCm/HIP. Para ejecucion integra en GPU sin offload se necesitarian aceleradores con 16-24 GB o mas de VRAM; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: si, cabe en GPUs de 8 GB con offload a CPU, con el throughput reducido que reflejan las cifras anteriores.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de ArkheionNet, con soporte de la arquitectura `qwen4exp` y del tipo de tensor `Q2_0`. El repositorio incluye el parche fuente y binarios Linux x86_64 precompilados (`runtime/bin/llama-server`, `runtime/bin/llama-cli`) y un script `runtime/run-server.sh`. llama.cpp estandar, Ollama y vLLM no son compatibles segun la documentacion del autor.
- Variables de entorno necesarias en el host de prueba ROCm: `HSA_OVERRIDE_GFX_VERSION=10.3.0`, `HSA_ENABLE_SDMA=0`, `HIP_VISIBLE_DEVICES=0`, `LLAMA_FLASH_ATTN_TYPE_DISABLED=1`.
- Latencia y throughput: 6,53 tok/s en prefill y 3,73 tok/s en decodificacion sobre RX 6600M con offload; no hay datos para otras configuraciones.
- Nota de compilacion: el binario CPU precompilado se construyo con glibc 2.44; distribuciones Linux mas antiguas deben compilar desde el parche incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2 (este) | 55.518.065.792 en metadatos (nomenclatura 35B-A3B) | No disponible | GGUF mixto Q2_0/Q8_0/F32/F16 | Apache 2.0 | Hugging Face, 597 descargas |
| Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF (linea base PTQ del mismo autor) | Mismo modelo base | No disponible | GGUF con layout fragmentado en 4 KiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B segun nomenclatura | No disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. El autor declara que este corte no reivindica superioridad de calidad ni de benchmarks frente a la linea base PTQ.

## Limitaciones y advertencias

- Release de investigacion: el autor indica explicitamente que el entrenamiento sigue en curso y que este corte no supone una afirmacion de convergencia ni de mejora universal de calidad.
- Compatibilidad muy restringida: requiere un fork especifico de llama.cpp con soporte de `qwen4exp` y del tipo ternario `Q2_0` (enum 42). Las builds estandar de llama.cpp u Ollama pueden fallar por arquitectura o tipo de tensor no soportados.
- Metadatos enganosos: `llama-server` puede informar `ftype=Q8_0` en `/v1/models` porque `general.file_type` vale 7, lo que no describe la mezcla real de tensores.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, perplejidad ni tasas de alucinacion; la cuantizacion ternaria agresiva en los expertos puede degradar la precision en tareas de razonamiento y matematicas.
- Rendimiento bajo: 3,73 tok/s en decodificacion sobre RX 6600M con offload lo hace inviable para produccion interactiva; no hay mediciones en hardware de gama alta.
- Cobertura idiomatica: solo se declaran ingles, portugues y chino; el espanol no figura entre los idiomas soportados.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, por lo que el uso comercial esta permitido siempre que se mantengan las obligaciones de atribucion y aviso de la licencia.
- Dependencia de un runtime propietario: el parche y los binarios los distribuye el propio autor, sin auditoria externa documentada.
- Contexto: no se documenta la longitud maxima de contexto del modelo base ni se ha validado mas alla de 2048 tokens.
- Sesgos: no hay informacion sobre sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2
- Linea base PTQ del mismo autor: https://huggingface.co/Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros de procedencia y checksums del repositorio: `provenance.json`, `checksums.sha256` (en la raiz del repositorio)
- Runtime y parche fuente: directorio `runtime/` del repositorio, con `runtime/README.md` y `runtime/run-server.sh`
- SHA-256 del GGUF: `38044e7a4302732312385493eeda28966d4dea1237c84ad31382a42ea43ee051`
