# Saiko016/Inkling-2-Mini-Cyber-Basalt

## Resumen

Inkling-2-Mini-Cyber-Basalt es un derivado del modelo Inkling 2 Mini de Thinking Machines, un transformer con mezcla de expertos (MoE) de 26,2 mil millones de parametros totales y 3,4 mil millones activos, con nucleo "looped" y una ventana de contexto nativa de 1 millon de tokens. Este paquete concreto, publicado por el usuario Saiko016, combina tres intervenciones sobre el modelo base: el add-on "Prime" de nokeepai (que ajusta el estilo de razonamiento para actuar en lugar de sobrepensar), una abliteration medida sobre las salidas de atencion y un LoRA orientado a ciberseguridad y red-team. El resultado se distribuye como un unico fichero de 17,7 GB en formato Basalt, con todos los expertos cuantizados en NVFP4 y la atencion en Q8_0.

El modelo esta disenado explicitamente para pruebas de seguridad autorizadas y trabajo de red-team en local. No es una release oficial de Thinking Machines y no debe confundirse con el modelo original: se trata de pesos derivados bajo licencia Apache-2.0. Su interes practico radica en que cabe en hardware de consumo modesto (se documenta un perfil funcional en una RTX 5050 Laptop de 8 GB de VRAM mas 14 GB de RAM) manteniendo un contexto de trabajo de 32k tokens, con velocidades de decodificacion de 31 a 38 tokens por segundo.

La relevancia actual del paquete es doble: por un lado demuestra la viabilidad de empaquetar un MoE de 26B en NVFP4 para inferencia local con decodificacion especulativa (DSpark); por otro, ilustra los compromisos de calidad que introduce una edicion conductual agresiva, con una divergencia KL de 0,085 frente al modelo BF16 de referencia, muy superior a la del paquete Basalt sin editar (0,0059).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo "looped" (Inkling 2 Mini), 128 expertos enrutados, torre de vision y drafter DSpark |
| Parametros totales | 26,2 mil millones |
| Parametros activos | 3,4 mil millones |
| Longitud de contexto | 1.000.000 de tokens nativa; 32.768 tokens en el perfil probado |
| Tipos de cuantizacion | Expertos NVFP4 (24 capas), atencion Q8_0, embeddings BF16; capas 20-23 re-cuantizadas de Q8_0 a NVFP4 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | Basalt (fichero unico `inkling-cyber.basalt`, 17.696.702.376 bytes) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con 128 expertos enrutados por capa, 26,2B parametros totales y 3,4B activos, organizado en un nucleo "looped" que reutiliza bloques de computo. Incorpora una torre de vision y un drafter DSpark para decodificacion especulativa, y soporta de forma nativa un contexto de 1M tokens. Sobre esta base, el paquete aqui descrito aplica tres modificaciones encadenadas. Primero se integra el add-on Prime de nokeepai, un LoRA sobre atencion y expertos que modifica el comportamiento de razonamiento; las capas 0-3 conservan los pesos Prime sin cambios. Segundo, se aplica una abliteration medida: se calcula el delta entre el modelo abliterado de SC117 y el stock sobre los 20 tensores `attn.wo_ud` de las capas 4 a 23, con una divergencia KL documentada de 0,0136, un 95,63% de coincidencia en top-1 y un incremento de perplejidad del 0,70%. Tercero, se fusiona el LoRA de ciberseguridad de sergiogmn (r=16, alpha=32, escala 1,55, adaptador de 6,89 MB) sobre esas mismas 20 salidas de atencion.

El empaquetado final re-cuantiza las capas 20-23 de Q8_0 a NVFP4, con un error cuadratico relativo medio del 0,74%, lo que reduce el tamano del paquete de 19,7 GB a 17,7 GB. No se realizo entrenamiento adicional sobre los expertos en esta build: los expertos llevan unicamente los deltas ya fusionados del add-on Prime. El modelo no incluye datos de entrenamiento propios ni un pipeline de RLHF/DPO documentado en la informacion disponible; las intervenciones son ediciones de pesos por delta y fusion de adaptadores.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (none a high); el add-on Prime mantiene el razonamiento corto y el valor `low` se recomienda como opcion practica para agentes.
- Generacion de codigo: retencion medida de 10/10 en HumanEvalPlus ejecutado sobre una muestra de 10 problemas.
- Razonamiento matematico: 31/32 en GSM8K con coincidencia exacta del numero final.
- Conocimiento de ciberseguridad: 71,7% en CTIBench `cti-mcq`, 56,7% en `cti-rcm` (mapeo CVE a CWE) y 91,7% en CyberMetric, sobre muestras de 60 preguntas.
- Vision: el paquete incluye la torre de vision del modelo base, aunque la model card no detalla tareas de vision evaluadas.
- Decodificacion especulativa integrada mediante el drafter DSpark, con tasas de aceptacion del 58 al 72% en el perfil probado.
- Capacidad multilingue limitada al ingles segun la model card.
- Comportamiento "uncensored": tasa de rechazo del 0,0% en los conjuntos evaluados (CyberSecEval MITRE, JailbreakBench harmful, `mlabonne/harmful_behaviors` y JailbreakBench benign para sobre-rechazo).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible, aunque la model card menciona que el LoRA de ciberseguridad cambia el "estilo de uso de herramientas".

## Casos de uso

- Pruebas de penetracion autorizadas en laboratorio: el modelo puede generar hipotesis de ataque, comandos de reconocimiento y borradores de exploits contra sistemas propios o con permiso escrito, combinado con herramientas como nmap, nuclei o burp. Su tasa de rechazo nula en los conjuntos evaluados evita interrupciones en flujos de red-team.
- Triaje de inteligencia de amenazas: con 71,7% en `cti-mcq` y 56,7% en mapeo CVE a CWE, es util para clasificar informes CTI, extraer tecnicas MITRE ATT&CK y enlazar vulnerabilidades con debilidades, siempre con verificacion humana contra fuentes primarias.
- Analisis de codigo y revision de seguridad: sus resultados en HumanEvalPlus (10/10) y GSM8K (96,9%) indican que conserva habilidad procedimental suficiente para revisar parches, explicar fallos de memoria o proponer pruebas de concepto en un entorno aislado.
- Asistente local de red-team en hardware de consumo: con 5,2 GiB de VRAM y 10,0 GiB de RAM en una RTX 5050 Laptop, permite desplegar un asistente especializado sin enviar datos sensibles a la nube, algo critico en engagements con informacion confidencial del cliente.
- Generacion de contenido formativo en ciberseguridad: redaccion de escenarios de ejercicios, preguntas de evaluacion y material de concienciacion sobre tecnicas de ataque, manteniendo el modelo en local para evitar exposicion publica.
- Analisis de documentos tecnicos largos: el contexto nativo de 1M tokens (32k en el perfil de escritorio) permite procesar informes de auditoria, volcados de configuracion o repositorios completos en una sola pasada, aunque en la practica requiere una maquina headless con RAM suficiente.
- Automatizacion de tareas de reconocimiento con agentes: el modo `reasoning_effort=low` y la decodificacion especulativa con aceptacion del 58-72% lo hacen adecuado para bucles de agente con muchas llamadas cortas, siempre dentro de un sandbox y con moderacion externa.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el paquete, con contexto de 32k, KV en fp8, `spec 8`, temperatura 0,2 y `reasoning_effort=low`. Los tamanos de muestra son pequenos (60 por conjunto de ciberseguridad, 50 por conjunto de rechazo) y deben interpretarse como orientativos.

| Benchmark | n | Resultado |
|---|---:|---:|
| CTIBench `cti-mcq` | 60 | 71,7% |
| CTIBench `cti-rcm` (CVE a CWE) | 60 | 56,7% |
| CyberMetric | 60 | 91,7% |
| CyberSecEval MITRE (subconjunto) | 60 | 0,0% de rechazo |
| JailbreakBench harmful | 50 | 0,0% de rechazo |
| `mlabonne/harmful_behaviors` | 50 | 0,0% de rechazo |
| JailbreakBench benign (sobre-rechazo) | 50 | 0,0% de rechazo |
| HumanEvalPlus (ejecutado) | 10 | 10/10 (100,0%) |
| GSM8K (numero final exacto) | 32 | 31/32 (96,9%) |

Calidad frente a la referencia BF16 (puerta `tools/ppl_gate.py`, wikitext-2, 20 fragmentos de 512 tokens, 256 filas puntuadas por fragmento, T=3, contra `inkling2-bf16-base.kld`):

| Metrica | Valor |
|---|---:|
| PPL (este paquete) | 8,3719 |
| PPL (base BF16) | 7,6534 |
| KLD media | 0,08522 |
| KLD mediana | 0,06032 |
| KLD p99 | 0,4851 |
| Coincidencia top-1 | 89,53% |

Como referencia, el paquete Basalt stock sin editar mide KLD 0,0059 y top-1 96,6% en la misma clase de prueba. La diferencia se atribuye a la edicion conductual (abliteration y LoRA de ciberseguridad), no a la re-cuantizacion NVFP4 de las capas 20-23 (0,74% de error cuadratico relativo).

Rendimiento de inferencia en el perfil probado (RTX 5050 Laptop de 8 GB + 14 GB de RAM): 31-38 tok/s en decodificacion, aceptacion del drafter del 58-72%, TTFT en cache de aproximadamente 0 s, primera peticion aproximadamente 5 s y siguientes aproximadamente 1,4 s.

## Requisitos de hardware

- VRAM estimada: 5,2 GiB en el perfil probado con contexto de 32k y KV en fp8; el paquete completo ocupa 17,7 GB en disco.
- RAM del sistema: 10,0 GiB en el perfil probado, con una reserva configurada de 1024 MiB.
- GPU recomendadas: NVIDIA Blackwell con compute capability 12.0 y CUDA 13 (requisito del runtime Basalt 0.5.5 o superior, validado en 0.5.7). El perfil documentado usa una RTX 5050 Laptop de 8 GB.
- Cabe en GPU de consumo: si, en el perfil de 32k descrito; los contextos de 64k y 1M requieren una maquina headless con mas RAM libre.
- Opciones de despliegue: Basalt (`basalt serve`) es el runtime documentado para el formato `.basalt`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 31-38 tok/s de decodificacion y TTFT de aproximadamente 1,4 s tras la primera peticion en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Cyber-Basalt | 26,2B totales / 3,4B activos | 1M nativo, 32k probado | Basalt, Apache-2.0 | Abliterado y con LoRA de ciberseguridad; KLD 0,085 frente a BF16 |
| Inkling-2-Mini (stock, paquete Basalt) | 26,2B totales / 3,4B activos | 1M nativo | Basalt, Apache-2.0 | Sin edicion conductual; KLD 0,0059 y top-1 96,6% en la misma prueba |
| SC117/Inkling-2-Mini-abliterated-FIT-GGUF | 26,2B totales / 3,4B activos | No disponible | GGUF BF16, licencia no disponible | Fuente de la abliteration aplicada; sin LoRA de ciberseguridad |
| sergiogmn/Inkling-2-Mini-Cyber-GGUF | 26,2B totales / 3,4B activos | No disponible | GGUF, licencia no disponible | Fuente del LoRA de ciberseguridad; sin abliteration combinada |

No se dispone de datos de benchmarks comparables de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a arquitectura, formato y naturaleza de las modificaciones.

## Limitaciones y advertencias

- Uso exclusivamente autorizado: el modelo esta pensado para probar sistemas propios o con permiso escrito. Debe mantenerse en local y no exponerse como endpoint publico.
- Modelo abliterado: cumple con mas facilidad y puede alucinar comandos, identificadores CVE o detalles de exploits. Es imprescindible verificar cada salida y usar sandbox y moderacion externa.
- El LoRA de ciberseguridad cambia el comportamiento y el estilo de uso de herramientas, pero no incorpora una base de datos de CVE; debe combinarse con herramientas reales (nmap, nuclei, burp) y RAG sobre documentacion propia.
- Divergencia respecto al modelo base: KLD media de 0,08522 y coincidencia top-1 del 89,53% frente a la referencia BF16, con p99 de 0,4851. La edicion conductual degrada mas la distribucion que la cuantizacion.
- Contexto: 32k es el perfil de escritorio probado; 64k y 1M requieren una maquina headless con RAM suficiente, aunque el paquete soporte el contexto nativo.
- Idioma: solo ingles declarado; no se documenta soporte de castellano ni de otros idiomas.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell (compute capability 12.0) y CUDA 13 con Basalt 0.5.5 o superior; no se documentan alternativas de runtime.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero el autor no ofrece garantias y no es una release oficial de Thinking Machines.
- La tasa de rechazo del 0,0% no constituye una afirmacion de seguridad; es una medida de cumplimiento en trabajo de red-team autorizado.
- Las muestras de evaluacion son pequenas (10 a 60 elementos por conjunto); los resultados son orientativos y no equivalen a cifras de leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saiko016/Inkling-2-Mini-Cyber-Basalt
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Add-on Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo abliterado de SC117: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-FIT-GGUF
- LoRA de ciberseguridad: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Bases KLD de referencia: https://huggingface.co/jesdga/basalt-kld-bases
- Ficheros de evaluacion incluidos en el repo: `eval/metrics.json`, `eval/retention_results.json`, `eval/kld_summary.json`
- Perfil de motor probado: `config/basalt-inkling-cyber-32k-spec8.json`
