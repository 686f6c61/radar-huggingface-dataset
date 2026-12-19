# Qtensor/MiniCPM5-15B-A2.5B-qtensor-GGUF

## Resumen

MiniCPM5-15B-A2.5B-qtensor-GGUF es una cuantizacion post-entrenamiento (PTQ) del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario Qtensor en formato GGUF para llama.cpp. El modelo base tiene 15.000 millones de parametros totales con 2.500 millones activos por token, arquitectura de mezcla de expertos con 160 expertos enrutados mas 1 compartido, atencion con compuerta (Gated Attention) y una ventana de contexto de 524.000 tokens.

La relevancia de esta publicacion radica en su asignador de cuantizacion basado en Fisher-MILP con normalizacion de escala, que reserva precision alta a tensores criticos (attn_kv en Q8_0 y moe_router en F32) para evitar el colapso de calidad que provoca cuantizar esas capas. Se distribuye en tres niveles (16G-Pro, 12G-Speed y 8G-Turbo) mas un borrador especulativo DSpark-Q8_0, todos ejecutables nativamente en llama.cpp sin forks ni QAT.

El objetivo practico es permitir inferencia de un modelo de 15B en GPU de consumo de 8, 12 y 16 GB con contexto largo (hasta 128K en 16 GB) y decodificacion especulativa, manteniendo una divergencia KL muy reducida respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated Attention (160 expertos enrutados + 1 compartido, 2 cabezas KV) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | 524.000 tokens (modelo base); configuraciones verificadas de 8K, 32K y 128K en llama.cpp |
| Tipos de cuantizacion | Q5_K_M (16G-Pro, 11.48 GiB), Q4_K_S (12G-Speed, 8.36 GiB), IQ3_XS (8G-Turbo, 5.80 GiB), DSpark-Q8_0 (439 MiB); attn_kv en Q8_0 y moe_router en F32 en todos los niveles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp >= b12847 / v1.1.1+) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 160 expertos enrutados y un experto compartido, con un total de 15B parametros y 2,5B activos por token. Emplea Gated Attention con 2 cabezas KV, lo que reduce el coste de la cache KV y permite ventanas de contexto de hasta 524.000 tokens. La cuantizacion de Qtensor se ha realizado exclusivamente mediante PTQ con asignacion Fisher-MILP normalizada por escala, sin QAT ni ajuste fino, y con manifiestos de asignacion por tensor y verificacion SHA-256.

La innovacion principal documentada es la identificacion de un "acantilado de precision" en las capas attn_kv: cuantizar solo 30 MiB de pesos attn_k/attn_v a IQ3_S degrada la KLD (0.05179) mas que cuantizar el modelo completo a Q4_K_M (0.04607). Por ello todos los niveles fijan attn_kv en Q8_0 y moe_router en F32. El borrador especulativo DSpark-Q8_0 (439 MiB) mantiene conf_proj.weight en BF16 sin perdida y se usa con decodificacion especulativa nativa (--spec-type draft-dspark). Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico y resolucion de problemas (modo thinking activable; MATH-500 con evaluacion SymPy).
- Generacion de codigo (HumanEval) y depuracion multi-paso.
- Llamada a herramientas y function calling (se reportan 19/20 llamadas agenticas sin bucles en el tier 8G-Turbo).
- Razonamiento agente multi-paso con modo thinking.
- Soporte de contexto largo (hasta 128K verificado en 16 GB con KV q8_0).
- Decodificacion especulativa mediante el borrador DSpark-Q8_0.
- Plantillas de chat con --jinja y modo razonamiento conmutable (--reasoning off).

## Casos de uso

- Asistente de programacion en local: el tier 16G-Pro (11.48 GiB) permite contexto de 128K con KV q8_0 y DSpark, adecuado para revisar repositorios completos y tareas de depuracion multi-archivo en una RTX 5080 o 4080 de 16 GB.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 32K en 8 GB) y tool calling para consultar sistemas externos, con licencia Apache-2.0 que permite uso comercial.
- Agentes autonomos en produccion: soporta razonamiento multi-paso y function calling con bajas tasas de bucle (19/20 llamadas sin bucles en pruebas del autor), integrable via llama-server con API compatible con OpenAI.
- Generacion de codigo en CI/CD: el tier 12G-Speed obtiene 89.93% en HumanEval y decodifica a 445.8 tok/s con DSpark a 32K, lo que permite usarlo como servicio de autocompletado o revision de parches en pipelines.
- Inferencia en dispositivos de borde: el tier 8G-Turbo (5.80 GiB) mas DSpark cabe en 7.80 GiB de VRAM con 32K de contexto, apto para estaciones de trabajo con GPU de 8 GB o portatiles con GPU de 6 GB usando contexto reducido.
- Analisis de documentos largos en chino e ingles: la ventana de 524K del modelo base y las configuraciones de 128K permiten resumir y extraer informacion de contratos, informes o codigo extenso.
- Razonamiento matematico asistido: el modo thinking con temperatura 1.0 y top_p 0.95 mantiene 85.05% en MATH-500 SymPy (81.47% estricto) en el tier de 8 GB, util para tutoria o verificacion de calculos.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (evaluacion determinista, temp=0.0, seed=42, modo thinking, sin decodificacion especulativa, N=614, sin solapamiento con datos de calibracion):

| Metrica | QTensor-16G-Pro | QTensor-12G-Speed | QTensor-8G-Turbo | Referencia Q4_K_M oficial |
|---|---|---|---|---|
| Tamano | 11.48 GiB | 8.36 GiB | 5.80 GiB | 8.49 GiB |
| KLD general | 0.00923 | 0.02708 | no disponible | 0.04607 |
| Perplejidad | 9.808 (BF16: 9.784) | no disponible | no disponible | no disponible |
| HumanEval (139) | no disponible | 89.93% | no disponible | 89.21% |
| MATH-500 SymPy (475) | no disponible | no disponible | 85.05% (81.47% estricto) | no disponible |
| Precision combinada held-out | 88.11% | no disponible | no disponible | no disponible |
| Sobrepensamiento MATH-500 (length-cap) | no disponible | 4.42% | no disponible | 7.37% |
| VRAM pico verificada | 14.76 GiB (128K + DSpark) | 10.32 GiB (32K + DSpark) | 7.80 GiB (32K + DSpark) | no disponible |
| Velocidad con DSpark (tau) | 362.8 tok/s (5.05) | 445.8 tok/s (5.02); 530+ a 8K | 412.7 tok/s (4.83) | 442.9 tok/s (tau no disponible) |

Mediciones realizadas en RTX 5080 (16 GB) con llama-server, -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --min-p 0 --jinja. El tier 12G-Speed reduce la KLD un 41.2% respecto a Q4_K_M oficial y el 16G-Pro un 80.0%.

## Requisitos de hardware

- VRAM estimada: 7.80 GiB (8G-Turbo + DSpark, 32K KV), 10.32 GiB (12G-Speed + DSpark, 32K KV), 14.76 GiB (16G-Pro + DSpark, 128K KV). El borrador DSpark-Q8_0 ocupa 439 MiB y ahorra unos 463 MiB frente a BF16.
- GPU recomendadas: RTX 5080, 4080 o 5060 Ti de 16 GB para el tier 16G-Pro; GPU de 12 GB o mas para 12G-Speed; GPU de 8 GB (o 6 GB con contexto de 8K-16K y sin DSpark) para 8G-Turbo.
- Cabe en GPU de consumo: si, en todos los niveles descritos; el autor verifico las cifras en una RTX 5080.
- Opciones de despliegue: llama.cpp (>= b12847 / v1.1.1+) con llama-server o llama-cli; descarga directa via -hf/-hff; no se mencionan otros motores como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 530+ tok/s a 8K en tareas de matematicas y codigo con 12G-Speed + DSpark; 445.8 tok/s a 32K; 412.7 tok/s en 8G-Turbo; 362.8 tok/s en 16G-Pro a 128K.
- Flag critico: usar siempre --min-p 0; el valor por defecto (0.05) de llama.cpp puede provocar bucles de repeticion.
- Muestreo recomendado: modo thinking con temp=1.0, top_p=0.95, min_p=0.0; modo directo con temp=0.7, top_p=0.80, top_k=20, presence_penalty=1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-qtensor-GGUF (esta ficha) | 15B totales / 2.5B activos | 524K (base); 128K verificado en 16 GB | Apache-2.0 | GGUF | Tres niveles 8/12/16 GB + DSpark; KLD 0.00923 en 16G-Pro |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2.5B activos | 524K | Apache-2.0 | safetensors (presumible) | Modelo original sin cuantizar; referencia BF16 (PPL 9.784) |
| Q4_K_M oficial de MiniCPM5-15B-A2.5B | 15B / 2.5B activos | 524K | Apache-2.0 | GGUF | 8.49 GiB; KLD 0.04607, HumanEval 89.21%; superado por 12G-Speed en KLD y tamano |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | 15B / 2.5B activos | 524K | Apache-2.0 | safetensors (borrador) | Borrador especulativo original; DSpark-Q8_0 ahorra ~463 MiB de VRAM |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para comparar con otros MoE de tamano similar.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; como todo modelo generativo, requiere verificacion en tareas factuales.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el borrador DSpark son de openbmb y conviene revisar sus terminos adicionales si los hubiera.
- Modo thinking: las evaluaciones de precision se hicieron con thinking activado y sin decodificacion especulativa; el autor advierte de posible deriva en la verificacion por lotes con especulacion cuantizada.
- Flag obligatorio --min-p 0: omitirlo puede causar bucles de repeticion.
- Version de llama.cpp: requiere >= b12847 (v1.1.1+) para minicpm5_moe y --spec-type draft-dspark.
- La cuantizacion IQ3_XS (8G-Turbo) no tiene KLD publicado; su calidad es inferior a los niveles superiores y debe validarse en la tarea concreta.
- Datos de entrenamiento del modelo base no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/MiniCPM5-15B-A2.5B-qtensor-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Borrador especulativo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Manifiestos de asignacion (en el repo): MiniCPM5-15B-A2.5B-QTensor-16G-Q5_K_M.milp-allocation.txt, MiniCPM5-15B-A2.5B-QTensor-12G-Q4_K_S.milp-allocation.txt, MiniCPM5-15B-A2.5B-QTensor-8G-IQ3_XS.milp-allocation.txt
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
