# Pearcenator/DeepSeek-V4.1-Flash-1214-Compact-IQR-2.48bpw-Radiance

## Resumen

DeepSeek-V4.1-Flash-1214 Compact es una cuantizacion GPTQ de 2,48 bits por peso (bpw) del checkpoint nativo FP8 `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Pearcenator bajo el ecosistema de inferencia Radiance. El objetivo declarado es construir un "daily driver" rapido para servir en configuraciones multi-GPU AMD Radeon AI PRO R9700 (RDNA4/ROCm), con el conjunto completo ocupando 298,60 GB y el directorio de pesos activos en 188,0 GB.

El modelo conserva el backbone original sin tocar (cabeza densa/MLA en `i8a8h`, torre de vision en `bf16`, routers, normas y puertas Engram en `f32`, embeddings en `q8_0` y drafter DSpark nativo en MXFP4) y comprime unicamente los expertos enrutados y la tabla Engram. La tabla Engram cuantizada en `nf4` ocupa 110,6 GB y esta disenada para fijarse en RAM del host (`ngram-placement: ram`) en equipos con 256 GB, habilitando lookups directos desde GPU sin copia.

Su relevancia radica en que permite ejecutar un modelo de la familia DeepSeek Flash con calidad casi nativa (KLD media de 0,0266 frente al FP8 original en turnos del asistente, 95,46 % de acuerdo Top-1) sobre hardware AMD de gama profesional con un limite de consumo de 210 W por tarjeta, un caso de uso poco cubierto por las cuantizaciones populares orientadas a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixtura de expertos) con atencion MLA, torre de vision y modulo Engram; drafter especulativo DSpark en MXFP4 |
| Parametros totales | no disponible (el repo ocupa 298,60 GB a 2,48 bpw) |
| Parametros activos | no disponible; el checkpoint contiene 15.360 expertos enrutados en 384 expertos enrutados por capa segun las notas de despliegue (TP6, 64 expertos/tarjeta) |
| Longitud de contexto | hasta 64K evaluado en los datos del autor (categorias de contexto largo 32K-64K); longitud maxima nominal no disponible |
| Tipos de cuantizacion | GPTQ con 2,48 bpw: expertos en `u4`/`u3`/`u2` (mix por capa), Engram en `nf4` (grupo 32, escala f16), backbone en `i8a8h`/`bf16`/`f32`/`q8_0`, drafter en MXFP4 |
| Idiomas soportados | no disponible en la model card (hay una categoria de evaluacion multilingue, sin lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | Radiance (libreria `radiance`), disenado para el runtime RadianceTP4-Lab; cuantizacion derivada de GPTQ |

## Arquitectura y entrenamiento

El modelo base es `DeepSeek-V4.1-Flash-1214`, un transformer de tipo mixtura de expertos con atencion MLA y un modulo de memoria n-gramas denominado Engram, ademas de un drafter especulativo nativo (DSpark en MXFP4) y una torre de vision en `bf16`. Esta publicacion no reentrena el modelo: aplica una cuantizacion GPTQ post-entrenamiento con hessianos `RADGRAM2` sobre los 15.360 expertos, usando una mezcla de calibracion de aproximadamente 1,4 millones de tokens ponderada hacia codigo, SQL, tool calling/JSON, matematicas y contexto largo de 32K-64K.

La distribucion de precision evita explicitamente los formatos de 1 bit y las proyecciones down de 2 bits: 328 expertos (2,1 %, incluido el 100 % de los 160 "super-expertos") quedan en `u4` gate/up y `u4` down; 2.368 (15,4 %) en `u3` gate/up y `u3` down; y 12.664 expertos de cola fria (82,4 %) en `u2` gate/up con `u3` down. La tabla Engram se cuantiza con `rtn table=nf4 group=32 scale=f16 rule=search`, con un coste declarado de +0,0030 de KLD global y +0,00022 en codigo, liberando 92,2 GB respecto al FP8 nativo. No se menciona uso de RLHF o DPO en esta ficha; el entrenamiento del modelo base no esta documentado en la informacion proporcionada.

## Capacidades

- Generacion de texto en dominios de codigo, SQL/ETL, matematicas, prosa y chat, con categorias evaluadas especificamente por el autor.
- Tool calling y salida JSON estructurada, con evaluacion dedicada (`0,0208` de KLD medio y 95,76 % de Top-1 respecto al FP8 original).
- Razonamiento de multiples pasos con modo de pensamiento, identificado en la model card mediante etiquetas think.
- Contexto largo de 32K a 64K tokens, con prefill en frio de hasta 6.713 tok/s a 64K en la configuracion de referencia.
- Capacidades de vision heredadas del backbone (torre de vision en `bf16`, sin cuantizar).
- Decodificacion especulativa nativa mediante el drafter DSpark en MXFP4.
- Soporte multilingue mencionado como categoria de evaluacion (`0,0705` de KLD), aunque sin listado de idiomas.
- Ejecucion en hardware AMD RDNA4 via ROCm, con particionado por tensor TP1-TP4 y 21 configuraciones predefinidas.

## Casos de uso

- Asistente de programacion interactivo: el modelo mantiene KLD de 0,0264 en la categoria de codigo y alcanza 95,3 tok/s en decodificacion de codigo a 210 W, adecuado para autocompletado y edicion asistida en sesiones de un solo usuario.
- Edicion de ficheros en agentes: la categoria `file_edit` rinde 116,0 tok/s, por encima de la media ponderada de 96,9 tok/s, lo que lo hace practico para bucles de agente que aplican parches sobre repositorios.
- Generacion de SQL y pipelines ETL: con 0,0217 de KLD y 96,63 % de acuerdo Top-1 en SQL/ETL, puede integrarse en validadores y generadores de consultas donde la fidelidad al modelo original importa.
- Orquestacion de llamadas a herramientas: la salida JSON presenta 125,2 tok/s y la KLD dedicada de tool calling/JSON es la mas baja de las categorias de trabajo (0,0208), lo que favorece integraciones con APIs externas y function calling.
- Procesado de repositorios completos o documentos extensos: con contexto de 32K-64K y un prefill en frio de 6.713,2 tok/s a 64K, puede resumir o analizar ficheros largos y revisiones de codigo de gran volumen.
- Resolucion de problemas matematicos con razonamiento explicito: la categoria math alcanza 118,0 tok/s y la de math/pensamiento registra 0,0306 de KLD, con salida de razonamiento intermedia via etiquetas think.
- Servicio multi-stream modesto: con concurrencia c=4 el agregado sube a 142,4 tok/s y c=8 a 144,5 tok/s, util para un equipo pequeno compartiendo un nodo de 4 GPU.
- Despliegue en infraestructura AMD existente: los 21 presets y la compatibilidad ROCm permiten montar el modelo en nodos Radeon AI PRO R9700 con 128 o 256 GB de RAM sin depender de CUDA.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del autor. La tabla de KLD compara contra el checkpoint nativo FP8 sin cuantizar (`--kld-top 0`, 149.229 posiciones, KV en BF16, 0 NaN):

| Dominio (frente a FP8 nativo) | KLD media | Acuerdo Top-1 |
|---|---:|---:|
| Turnos del asistente (59.767 posiciones) | 0,0266 | 95,46 % |
| Contexto largo (32K-64K) | 0,0133 | 97,16 % |
| Tool calling / JSON | 0,0208 | 95,76 % |
| SQL / ETL | 0,0217 | 96,63 % |
| Codigo (`code_polyglot`) | 0,0264 | 97,19 % |
| SVG / WebGL / Ops | 0,0269 | 97,43 % |
| Matematicas / etiquetas think | 0,0306 | 95,24 % |
| Todos los no-prompt validos (115.792 posiciones) | 0,0501 | 93,51 % |

Rendimiento medido con BetterBench 26.12.2.2, 20 pasadas por categoria, cache de prefijo en frio, en 4x AMD Radeon AI PRO R9700 (128 GB de VRAM) y 256 GB de DDR4-3200, limite de 210 W por tarjeta:

| Metrica | Valor |
|---|---:|
| Decodificacion ponderada entre dominios | 96,9 tok/s |
| Latencia de actualizacion p50 / p99 | 22,4 ms / 41,4 ms |
| TTFT p50 | 229,1 ms |
| Concurrencia c=1 (agregado / mediana / TTFT p50) | 88,5 tok/s / 99,3 tok/s / 229,0 ms |
| Concurrencia c=2 | 117,7 tok/s / 67,6 tok/s / 266,1 ms |
| Concurrencia c=4 | 142,4 tok/s / 43,0 tok/s / 308,5 ms |
| Concurrencia c=8 | 144,5 tok/s / 19,5 tok/s / 377,3 ms |
| Prefill en frio 2K | 2.564,3 tok/s (TTFT 601,9 ms) |
| Prefill en frio 8K | 4.604,0 tok/s (TTFT 1.287,5 ms) |
| Prefill en frio 16K | 5.746,4 tok/s (TTFT 2.060,9 ms) |
| Prefill en frio 32K | 6.383,5 tok/s (TTFT 3.694,1 ms) |
| Prefill en frio 64K | 6.713,2 tok/s (TTFT 7.011,5 ms) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- 298,60 GB de pesos totales, con 188,0 GB de pesos activos no-Engram y una tabla Engram `nf4` de 110,6 GB.
- Configuracion recomendada: TP4 con 256 GB de RAM, fijando la tabla Engram completa en RAM del host (`ngram-placement: ram`, `weights-disk-tier: false`, preset `configs/tp4-ds41-v3-compact-256gib.yaml`).
- Alternativas sin desbordamiento a disco: TP4 con 128 GB de RAM o TP2 con 192 GB de RAM, usando `ngram-placement: disk` y `weights-disk-tier: false`.
- TP6 con 192 GB de VRAM: los 384 expertos enrutados caben al 100 % en VRAM (64 expertos enteros por tarjeta).
- No cabe en GPU de consumo: el tamano minimo desplegable documentado es un nodo multi-GPU profesional (Radeon AI PRO R9700 de 32 GB por unidad, con 4 a 6 unidades). No se proporcionan estimaciones para RTX 4090, A100 o H100.
- Opciones de despliegue: runtime RadianceTP4-Lab (imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`), libreria `radiance`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Potencia y latencia: 210 W por tarjeta en las mediciones; 96,9 tok/s de decodificacion de un solo flujo y 6.713 tok/s de prefill a 64K.

## Comparativa con modelos similares

| Modelo | bpw / tamano | Contexto | Calidad frente al FP8 nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Compact, 2,48 bpw) | 2,48 bpw / 298,60 GB | 32K-64K evaluado | KLD 0,0266 en turnos del asistente; 95,46 % Top-1 | MIT | Hugging Face y GitHub del autor |
| DeepSeek-V4.1-Flash-1214 Max-Precision IQ3R-4R | 3,19 bpw / 439,34 GB | no disponible | KLD 0,0126 en asistente; 96,94 % Top-1; sin pesos de 2 bits y Engram FP8 de 202,8 GB | no disponible en la informacion | Hugging Face (`Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance`) |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` original | FP8 nativo | no disponible | referencia | no disponible en la informacion | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |

El Compact sacrifica precision en la cola fria de expertos (dominios de prosa general y multilingue con KLD de 0,06-0,10) a cambio de reducir 140,7 GB de huella frente a la variante Max-Precision y habilitar el fijado de Engram en RAM.

## Limitaciones y advertencias

- La cuantizacion degrada de forma notable el rendimiento fuera de los dominios objetivo: `pub_wikitext2` 0,0953, `multilingual` 0,0705 y `pub_fineweb_dclm` 0,0617 de KLD, frente a 0,0133-0,0306 en las categorias de codigo, SQL, tool calling, matematicas y contexto largo.
- Las cifras de rendimiento y calidad son mediciones autoinformadas por el autor; no hay validacion independiente ni resultados en benchmarks publicos estandar.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y fue creado y actualizado el mismo dia, lo que indica que no existe historial de uso en produccion.
- El formato de pesos es especifico de la libreria `radiance`; la reutilizacion fuera del runtime RadianceTP4-Lab no esta documentada.
- El despliegue esta orientado a ROCm y RDNA4 sobre Radeon AI PRO R9700; no se documentan rutas para CUDA, vLLM, llama.cpp, Ollama o TGI.
- La lista de idiomas soportados no esta disponible y el dominio multilingue es precisamente uno de los mas afectados por la cuantizacion.
- La licencia declarada del repo es MIT, pero la del modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) no figura en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Los datos de calibracion son limitados (aproximadamente 1,4 millones de tokens) y estan sesgados hacia los dominios objetivo, lo que puede introducir degradacion no medida en tareas de prosa general.
- El modelo base se describe como "Flash" y con fecha de version 1214; no se detalla su origen de entrenamiento ni su fecha de publicacion en la informacion disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-Compact-IQR-2.48bpw-Radiance
- Variante Max-Precision (3,19 bpw): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance
- Repositorio de inferencia RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
- Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214`
