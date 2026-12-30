# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD es un contenedor de cuantizacion de un solo archivo (formato `.rad`, 251,94 GiB) del modelo DeepSeek-V4.1-Flash-1214 (763B parametros totales, ~32B activos) publicado por el usuario Pearcenator. Empaqueta el tronco del modelo, los expertos MoE en tres cohortes de precision variable, la tabla Engram PLE, el borrador especulativo DSpark de 3 etapas y la torre de vision ViT nativa de 32 capas en un unico peso de 270.517.260.288 bytes.

La particularidad es que el contenedor esta disenado exclusivamente para el motor de inferencia Radiance (C++/HIP) sobre GPUs AMD RDNA4 (`gfx1201`), no para vLLM, llama.cpp ni Ollama. Por eso resulta relevante ahora: es una de las primeras rutas practicas para ejecutar un modelo MoE de 763B con capacidad multimodal en hardware AMD de consumo/prosumer mediante cuantizacion jerarquica (IQR-V4) y descarga escalonada a RAM/NVMe.

El autor mantiene ademas una variante V2 mas pequena (1.83 bpw, 236,20 GiB) y ha declarado que la evaluacion KLD contra los pesos nativos originales esta en curso; el unico recibo archivado compara contenedores cuantizados entre si, no con el checkpoint nativo. La licencia declarada es MIT y el repositorio acumula 4.301 descargas y 13 likes desde su creacion el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE denso-esparso con YOCO-RCO sparse MLA (40 capas, 20 de self-attention y 20 de reutilizacion de KV YOCO), 384 expertos por capa con top-8 + 1 compartido, residuos multi-flujo mHC, Engram 2 capas PLE y torre ViT nativa de 32 capas |
| Parametros totales | 763B |
| Parametros activos | ~32B |
| Longitud de contexto | Hasta 400.000 tokens con configuracion TP4 (4x32 GB); 131.072 en TP2; 65.536 en TP1 |
| Tipos de cuantizacion | Mixta por plano: expertos en Trellis GPTQ multi-tasa (`u4`/`u3`/`u2`, `fwht128`), tronco y MLA en INT8 rotado (`i8a8h`, escalas `bf16` por grupo de 128), coeficientes y routers en F32/BF16, tabla Engram en `ggml iq4_nl`, embeddings en `ggml q8_0`, ViT en BF16/F32; bpw global 2,08 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance, archivo unico de 251,94 GiB) |

## Arquitectura y entrenamiento

El modelo base combina una atencion MLA esparsa con compresor e indexador explícitos (YOCO-RCO) sobre 40 capas, con 20 capas de self-attention y 20 capas que reutilizan KV de la capa correspondiente, reduciendo el coste de atencion de contexto largo. Los 384 expertos por capa operan con top-8 mas un experto compartido, y los mecanismos residuales emplean coeficientes mHC de cuatro flujos (`hc_*`). Se anaden dos capas Engram PLE con tabla de n-gramas de aproximadamente 103 GiB, un borrador especulativo DSpark de 3 etapas acoplado (`blk.40..42`, con `dspark.fc` y shortlist Markov de 32 candidatos) y una torre ViT de 32 capas con proyector para entrada imagen-texto.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Respecto a la cuantizacion, el contenedor se calibro con 1214 matrices de Hessian y aplica tres tasas segun la sensibilidad KLD de cada fila: `u4` (`tcq=16 mad`, `gain=1,12`), `u3` (`tcq=16 mad`, `gain=1,08`) y `u2` (`tcq=15 mad`, `gain=1,04`) para la cola fria. El perfilado de activacion (`ds41-1214-live-expert-profile-43l.json`) permite despliegue `expert_tiered` con `expert-pin-top: 0.0245`, que fija los 96/96 nodos DSpark en VRAM y alcanza una tasa de acierto de VRAM en vivo del 95,3–96,1 %. Incluye una plantilla Jinja compatible con Minja que soporta alternador de razonamiento con etiquetas think, tool calling DSML y tokens de imagen escapados.

## Capacidades

- Generacion de texto y razonamiento en modo estandar o con modo de razonamiento activable mediante etiquetas think.
- Tool calling/function calling nativo vía sintaxis DSML (`<｜DSML｜function_calls>`), con payloads escapados.
- Entrada multimodal imagen-texto mediante torre ViT de 32 capas y proyector; tiempo de primer token multimodal reportado de 0,91 s.
- Contexto largo de hasta 400.000 tokens en configuracion TP4, con reutilizacion de KV YOCO.
- Decodificacion especulativa acoplada de 3 etapas DSpark con shortlist Markov de 32 candidatos.
- Memoria de n-gramas de gran escala vía tablas Engram PLE (2 capas).
- Capacidad de ejecucion en multi-GPU AMD (TP1, TP2, TP4) con `tp-wire: exact` sin perdida.

## Casos de uso

- Analisis de documentos extensos (contratos, expedientes, codigo legacy) de hasta 400.000 tokens: la arquitectura YOCO-RCO reutiliza KV entre capas y el coste de atencion decrece frente a un transformer convencional, haciendo viable la carga de repositorios o libros completos en una sola ventana.
- Atencion al cliente multimodal: la torre ViT permite adjuntar capturas o fotos en la conversacion y la ventana amplia mantiene el historial completo de tickets previos; el tool calling DSML habilita consultas a bases internas durante la conversacion.
- Agentes de codigo multi-paso: los 32B parametros activos y el borrador DSpark reducen latencia de generacion, y el tool calling nativo permite encadenar acciones sobre repositorios y pipelines.
- Servicio de razonamiento largo en infraestructura AMD: el formato `.rad` y RadianceTP4-Lab permiten desplegar un modelo de 763B sobre 4x32 GB RDNA4 sin depender de CUDA; util en entornos con presupuesto en GPUs AMD.
- Analisis de imagenes tecnicas y documentos escaneados: el pipeline image-text-to-text admite OCR o lectura de diagramas con salida estructurada; el prompt con tokens de imagen escapeados se verifica en la plantilla incluida.
- Evaluacion experimental en investigacion de cuantizacion: el repositorio publica recibo KLD, perfil de activaciones y receta de cuantizacion exacta, por lo que sirve como referencia reproducible para estudiar el impacto de tasas por fila (`u4`/`u3`/`u2`) sobre un MoE de 763B.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K). El autor solo declara una puntuacion interna `85.96` en su "microBenchmark V2" para este contenedor (la mayor de su serie) y un recibo KLD parcial frente a un contenedor cuantizado anterior. La comparacion KLD contra los pesos nativos esta en curso.

| Metrica | Resultado | Referencia |
|---|---|---|
| microBenchmark V2 (autor) | 85,96 | Contenedor V1 2.08 bpw |
| Diff KLD Wave-3 vs Wave-2 | Recibo `benchmarks/kld-wave3.json` | Contenedor cuantizado de 258,13 GiB (no nativo) |
| KLD contra nativo | Pendiente | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Requisitos de hardware

- Inferencia solo sobre GPUs AMD RDNA4 (`gfx1201`) con el motor Radiance en ROCm; no hay rutas oficiales para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Configuracion minima TP1: 1 GPU de 32 GB VRAM + 192–256 GiB de RAM del host + NVMe como capa de paginacion, contexto 65.536.
- Configuracion recomendada TP4: 4 GPUs de 32 GB (128 GiB VRAM totales) + 192–256 GiB RAM + NVMe, contexto hasta 400.000 con `tp-wire: exact`.
- Configuracion intermedia TP2: 2 GPUs de 32 GB (64 GiB VRAM) + 192–256 GiB RAM + NVMe, contexto 131.072.
- Encaje en GPU de consumo: el contenedor de 251,94 GiB excede en mucho la VRAM de una sola grafica; es imprescindible al menos una RDNA4 de 32 GB y el tiering a RAM/NVMe. No hay datos de ejecucion en GPUs de menos de 32 GB.
- La tabla Engram (~103 GiB) se sirve desde NVMe (`ngram-placement: disk`) o se fija en RAM en hosts con 256 GiB; los embeddings residen en RAM y la torre ViT se carga bajo demanda (`vision-tower-placement: ram`).
- Latencia y throughput: no se proporcionan cifras mas alla del TTFT multimodal de 0,91 s y la tasa de acierto de VRAM en vivo del 95,3–96,1 %. No hay medidas de tokens/s publicadas.
- Version del motor: Radiance v2.13.0 + TP4-Lab (ABI 53). La plantilla fuente v2.9.0 no debe usarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD (este) | 763B / ~32B activos | Hasta 400k (TP4) | Mixta (2,08 bpw) | MIT | Solo AMD RDNA4 / Radiance |
| DeepSeek-V4.1-Flash-1214 (nativo) | 763B / ~32B activos | No disponible en esta ficha | Pesos nativos | MIT | Checkpoint base; uso en CUDA no confirmado |
| DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD | 763B / ~32B activos | Hasta 400k | 1,83 bpw (236,20 GiB) | MIT | Variante menor del mismo autor; KLD pendiente |
| Contenedor Wave 0–2 (256/258,13 GiB) | 763B / ~32B activos | No disponible | No disponible | No disponible | Base del recibo KLD Wave-3 vs Wave-2 |

No se dispone de datos comparativos con otros modelos de la misma categoria ni de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos en esta ficha; el modelo base y los datos de entrenamiento no se detallan.
- Riesgo de alucinacion: no cuantificado; el autor no ha publicado evaluaciones contra los pesos nativos, solo comparaciones entre cuantizaciones, por lo que el efecto de la cuantizacion sobre la calidad esta pendiente de verificar.
- Dependencia del motor: el contenedor `.rad` no es interoperable con el ecosistema habitual (vLLM, llama.cpp, Ollama, TGI); requiere Radiance y GPUs AMD RDNA4 con ROCm, lo que limita despliegue en CUDA y en entornos gestionados.
- Hardware poco convencional: necesita entorno con 192–256 GiB de RAM del host y NVMe como capa de paginacion; en hosts con menos memoria el rendimiento degrada por descarga de expertos y tabla Engram.
- Alcance de cuantizacion: catch 2,08 bpw con tasas por fila; las capas en `u2` (cola fria) incurren en perdida de precision manual declarada, y las escalas de expertos dependen de 1214 Hessians que pueden no representar todos los dominios.
- Verificacion KLD incompleta: la calidad respecto al modelo nativo no esta confirmada; el unico recibo comparara contenedores cuantizados.
- Idiomas: la card no declara idiomas soportados, por lo que no se puede asumir cobertura multilingue.
- Licencia MIT: sin restriccion comercial explicita, aunque la heredabilidad del base puede depender de los terminos de DeepSeek; conviene revisar la card del modelo base antes de uso productivo.
- Tokens de imagen y tool calling requieren la plantilla Jinja incluida; prompts mal formateados pueden romper el parseo DSML.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante V2 (1.83 bpw): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Repositorio de configuraciones y motor: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuraciones: https://github.com/Pearcenator/RadianceTP4-Lab/tree/main/configs
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Contenedor listo para ejecutar: ghcr.io/pearcenator/radiance-tp4-lab:latest
