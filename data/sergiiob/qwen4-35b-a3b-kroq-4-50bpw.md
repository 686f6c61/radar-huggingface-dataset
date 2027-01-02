# SergiioB/Qwen4-35B-A3B-KroQ-4.50bpw

## Resumen

Qwen4-35B-A3B-KroQ-4.50bpw es una conversión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B (arquitectura MoE de la familia Qwen4, con 35.000 millones de parámetros nominales y 3.000 millones activos según la nomenclatura del modelo base) realizada por el usuario SergiioB mediante su cuantizador KroQ (Kronecker-Fisher Quantization, formatos KRQ1 y KRZ1). El checkpoint reduce el peso no-embedding a 20,53 GB (19,12 GiB) y el total del checkpoint de texto con embeddings BF16 sin pérdida a 21,55 GB, lo que permite ejecutarlo en una única GPU de 32 GB como la Intel Arc Pro B70 con margen para la caché KV.

La relevancia del checkpoint radica en su receta de cuantización: calibración de 64K tokens en 6 dominios sin solapamiento con la evaluación, asignación por experto mediante MCKP para los pesos MoE enrutados (KRQ1), cuantización Zipf a 6,0 bpw con LDLQ por bloques de 256 para el lm_head (KRZ1), atención en INT8-g128 y un pulido forward-KL en el nullspace del EOS sin modificar routers ni normas. Según las mediciones del autor, iguala o mejora a EXL3-KFC-v2 en el mismo presupuesto de 4,50 bpw en divergencia KL forward (20,87 frente a 23,49 mnat), con acuerdo Top-1 del 95,53 % frente al profesor BF16 y deriva EOS agregada de 0,0690 (por debajo del umbral de 0,15).

El modelo conserva sin pérdida los embeddings BF16, el codificador de visión BF16 y los pesos de hiperconexión (HC) BF16, y se sirve con el runtime xe-serve (v0.20.0 o superior) del mismo autor. Es un modelo orientado a despliegue local en hardware Intel (XPU/Arc Battlemage) y a pipelines image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hiperconexiones (HC); familia Qwen4 |
| Parametros totales | 35B nominales segun nomenclatura del modelo base; metadatos del Hub: 12.710.543.818 parametros de pesos |
| Parametros activos | 3B nominales segun nomenclatura (A3B); no disponible el desglose exacto en la informacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KroQ 4,50 bpw: KRQ1 (MoE enrutado, asignacion MCKP por experto), KRZ1 Zipf 6,0 bpw para lm_head (LDLQ Block-256), atencion INT8-g128; embeddings, vision y HC en BF16 sin perdida |
| Idiomas soportados | no disponible (evaluacion incluye dominio espanol) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato KroQ/KRQ1+KRZ1; tamano del repo 24,3 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4 con 35B parametros nominales y 3B activos, capaz de procesar imagen y texto (pipeline image-text-to-text). El modelo base incorpora pesos de hiperconexion (HC) y un codificador de vision, ambos preservados en BF16 sin cuantizar en esta conversion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica del checkpoint es la cuantizacion KroQ (Kronecker-Fisher Quantization), implementada en el repositorio SergiioB/kroq (Apache-2.0). La receta incluye calibracion de 64K tokens en 6 dominios (wiki, code, math, json, es, chat) con 0 solapamiento de 8-gramas respecto a la evaluacion, asignacion de presupuesto por experto mediante MCKP para los pesos MoE enrutados (KRQ1), cuantizacion Zipf de 6,0 bpw con LDLQ por bloques de 256 para el lm_head (KRZ1), atencion en INT8-g128 y un pulido forward-KL en el nullspace del EOS sin editar normas ni routers. Las verificaciones del autor reportan descompresion exacta de 0 ULP para KRQ1 y KRZ1 y tensores passthrough (embeddings, normas, routers, vision, HC) con SHA-256 identico al origen BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text) con codificador de vision BF16 sin cuantizar.
- Razonamiento y matematicas: el autor reporta ganancia destacada en el dominio math frente a la alternativa EXL3-KFC-v2 (KL forward 13,93 frente a 31,53 mnat).
- Generacion de codigo y salidas estructuradas JSON: dominios evaluados de forma explicita en la calibracion y la evaluacion.
- Soporte multilingue parcial: la evaluacion incluye un dominio en espanol; no se detalla la lista completa de idiomas soportados.
- Capacidades del modelo base (tool calling, function calling, agentes, modo thinking): no disponibles en la informacion proporcionada; deben verificarse en la model card de Qwen/Qwen4-35B-A3B.
- Ejecucion local en hardware Intel: integracion con el runtime xe-serve (v0.20.0+) y soporte de Intel Arc Battlemage (Arc Pro B70).

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 32 GB: el checkpoint completo (21,55 GB con embeddings BF16) cabe en una Intel Arc Pro B70 con margen para KV, lo que permite servir un MoE multimodal de 35B sin depender de la nube.
- Asistentes sobre documentos e imagenes: al ser un modelo image-text-to-text, puede analizar capturas, diagramas o paginas escaneadas junto con texto; los embeddings y el codificador de vision estan sin cuantizar, lo que preserva la fidelidad de la representacion visual.
- Generacion de codigo y JSON en pipelines internos: los dominios code y json forman parte de la calibracion y de la evaluacion del cuantizador, con acuerdo Top-1 del 95,53 % respecto al profesor BF16, adecuado para tareas de extraccion estructurada y asistencia de programacion.
- Razonamiento matematico asistido: el dominio math es el que muestra la mayor mejora frente a EXL3-KFC-v2 (13,93 frente a 31,53 mnat), por lo que es un caso favorable para tutoria o resolucion paso a paso.
- Evaluacion de cuantizacion y reproducibilidad en investigacion: el repositorio incluye recibos de verificacion (0 ULP, SHA-256 identico, pruebas ABI) y una linea de 5 niveles (2,50 a 6,25 bpw) con KL y Top-1 medidos, util para estudios de compromiso tamano-calidad.
- Integracion en servidores con runtime xe-serve: el autor proporciona el comando de descarga y arranque (`xe-serve --model ./Qwen4-35B-A3B-KroQ-4.50bpw --port 8080`), lo que facilita montar un endpoint HTTP local para pruebas y prototipos.
- Atencion en espanol: la evaluacion incluye un dominio es en la que el modelo obtiene 24,41 mnat de KL forward, lo que respalda usos conversacionales en castellano dentro de los margenes medidos.

## Benchmarks y rendimiento

Evaluacion del autor sobre eval6 (3.066 tokens puntuados en 6 dominios: wiki, code, math, json, es, chat) en Intel Arc Pro B70 con PyTorch XPU en modo streaming BF16-PLE, frente a un profesor BF16 compartido (PPL del profesor = 3,2107; suelo de repetibilidad entre pasadas BF16 = 9,1494 mnat).

| Metrica | KroQ-4.50bpw | EXL3-KFC-v2-4.50bpw | Delta (KroQ - EXL3) |
|---|---:|---:|---:|
| Tamano NoEmb | 20,53 GB | 20,59 GB | -50,95 MB |
| KL forward vs BF16 (mnat) | 20,87 | 23,49 | -2,62 mnat (IC 95 % [-8,12, +1,28]; p = 0,0077 Wilcoxon) |
| KL reverse vs BF16 (mnat) | 21,21 | no disponible | no disponible |
| Macro PPL (BF16 = 3,2107) | 3,2090 | no disponible | no disponible |
| Acuerdo Top-1 | 95,53 % | no disponible | no disponible |
| Deriva EOS agregada (<= 0,15) | 0,0690 (PASS) | no disponible | no disponible |
| Dominios EOS aprobados | 4/6 (peor 0,373) | 3/6 | +1 dominio |

KL forward por dominio (mnat): wiki 29,02; code 27,54; math 13,93; json 16,35; es 24,41; chat 13,96.

Linea completa KroQ de 5 niveles (mismo autor):

| Nivel | Tamano NoEmb | Total con embedding BF16 | KL forward (mnat) | Top-1 | EOS agregada |
|---|---:|---:|---:|---:|---:|
| 2,50 bpw | 11,21 GB | 12,23 GB | 105,01 | 89,37 % | 0,2780 (FAIL > 0,15) |
| 3,50 bpw | 16,51 GB | 17,52 GB | 35,24 | 93,97 % | 0,0773 (PASS) |
| 4,50 bpw (este repo) | 20,53 GB | 21,55 GB | 20,87 | 95,53 % | 0,0690 (PASS) |
| 5,40 bpw | 24,27 GB | 25,29 GB | 17,19 | 95,63 % | 0,0419 (PASS) |
| 6,25 bpw | 28,55 GB | 29,57 GB | 15,20 | 95,66 % | 0,0498 (PASS) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 21,55 GB para los pesos de texto con embeddings BF16 (20,53 GB sin embeddings), mas el codificador de vision BF16 y la cache KV; el autor indica que cabe holgadamente en una GPU de 32 GB (Intel Arc Pro B70).
- GPUs recomendadas: Intel Arc Pro B70 (32 GB) como plataforma de referencia medida; el autor no documenta requisitos para otras GPUs.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo (RTX 4090 de 24 GB) en la informacion; el total con vision y KV hace dudoso el ajuste en 24 GB y no hay datos que lo respalden.
- Runtime de despliegue: xe-serve v0.20.0 o superior (SergiioB/xe-serve); el autor menciona un modo de servicio que usa la tabla PLE separada (SergiioB/Qwen4-35B-A3B-PLE) cuando esta activada.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato KroQ (KRQ1/KRZ1) no es un formato estandar de estos motores segun la documentacion proporcionada.
- Latencia y throughput: no disponibles.
- Repo: 24,3 GB, por lo que se requiere al menos ese espacio en disco para la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano NoEmb | Contexto | KL forward vs BF16 (mnat) | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Qwen4-35B-A3B-KroQ-4.50bpw (este) | 35B MoE / 3B activos | 20,53 GB | no disponible | 20,87 | 95,53 % | Apache-2.0 | Hugging Face + xe-serve |
| EXL3-KFC-v2-4.50bpw (modelo base Qwen4-35B-A3B) | 35B MoE / 3B activos | 20,59 GB | no disponible | 23,49 | 95,53 % + 0,16 pp (KroQ) | Apache-2.0 (probable, no explicitado) | mencionado por el autor, no disponible el enlace |
| Qwen4-35B-A3B-KroQ-5.40bpw | 35B MoE / 3B activos | 24,27 GB | no disponible | 17,19 | 95,63 % | Apache-2.0 | Hugging Face + xe-serve |
| Qwen/Qwen4-35B-A3B (BF16, referencia) | 35B MoE / 3B activos | no disponible (BF16) | no disponible | 0 (profesor) | 100 % (profesor) | Apache-2.0 | Hugging Face |

Observaciones: algo menos de 51 MB mas pequeno que EXL3-KFC-v2 en el mismo presupuesto de 4,50 bpw, con KL forward 2,62 mnat inferior (p = 0,0077 en Wilcoxon emparejado; la IC 95 % por bloques de 32 cruza 0 y la t pareada da p = 0,300, por lo que debe considerarse mejora moderada). KroQ prioriza fidelidad equilibrada en math, code, json y EOS y va por detras en wiki a 2,50-5,40 bpw; a 6,25 bpw lidera tambien en wiki (19,55 frente a 23,54 mnat).

## Limitaciones y advertencias

- Suelo de ruido: dos pasadas consecutivas del profesor BF16 en XPU difieren en 9,15 mnat; cualquier pareja con IC 95 % que cruza 0 y p >= 0,05 debe considerarse empate estadistico. La ventaja de 2,62 mnat sobre EXL3-KFC-v2 tiene IC amplio y p de la t pareada de 0,300.
- Sesgos: no se documentan sesgos conocidos especificos del checkpoint; hereda los del modelo base, no disponibles en esta informacion.
- Alucinacion: no hay datos especificos; la deriva EOS agregada es 0,0690 pero el peor dominio llega a 0,373 y solo 4 de 6 dominios pasan el umbral, lo que advierte de inestabilidad en la terminacion de secuencia en algunos dominios.
- Dependencia de runtime: el formato KroQ solo se ejecuta con xe-serve (v0.20.0+) segun la informacion; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a entornos que no sean este runtime.
- Evaluacion limitada: las mediciones son de una sola sesion y un mismo motor (PyTorch XPU, streaming BF16-PLE) y sobre 3.066 tokens; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluacion independiente.
- Modos de servicio: la puntuacion offline usa streaming BF16-PLE; el servicio en vivo con xe-serve usa la tabla PLE separada cuando esta activada, por lo que el rendimiento real puede diferir.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales (incluida la preservacion de avisos); no hay restricciones adicionales documentadas en la model card.
- Adopcion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Reputacion operativa: el modelo base Qwen4-35B-A3B y el cuantizador son de autor/terceros no independientes del informe; conviene verificar los recibos de verificacion y reproducir la evaluacion antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-4.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador KroQ: https://github.com/SergiioB/kroq (Apache-2.0)
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Linea KroQ 2,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-2.50bpw
- Linea KroQ 3,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw
- Linea KroQ 5,40 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-5.40bpw
- Linea KroQ 6,25 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-6.25bpw
