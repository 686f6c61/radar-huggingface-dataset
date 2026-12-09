# ttindall/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es un paquete de cuantizaciones GGUF de bajas y medias precisiones del checkpoint sergiogmn/Qwen4-35B-A3B-Cyber, un modelo derivado de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE), orientado a tareas de ciberseguridad y red-teaming. Lo publica el usuario ttindall bajo el nombre de calibracion "Blackweave" y no introduce ningun entrenamiento nuevo: es una recuantizacion del checkpoint BF16 original usando una importance matrix especifica de dominio.

El modelo base hereda del Qwen4-35B-A3B una arquitectura hibrida con atencion, componentes SSM, tablas de embedding por capa (PLE) de 20,5 mil millones de parametros y un bloque MTP (multi-token prediction), ademas de pesos con rechazos reducidos ("abliterated") sobre peticiones tecnicas de seguridad. El repo declara 56.376.690.560 parametros reales en safetensors, si bien el nombre comercial mantiene la etiqueta 35B-A3B.

La relevancia de este paquete esta en la escalera de cuatro niveles (Q6_K, Q4_K_M, IQ2_M, IQ1_M) que permite ejecutar un MoE de gran tamano en equipos de 16-64 GB combinando RAM y VRAM, con offload de expertos a CPU. Incluye niveles de 2 y 1 bit que el paquete de origen no ofrece, calibrados sobre un corpus de explotacion, deteccion y procedimientos de herramientas de seguridad. La licencia es Apache 2.0 y los idiomas declarados son ingles, espanol y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion, componentes SSM, PLE (per-layer embeddings) y bloque MTP |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); PLE de 20,5B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecucion; maximo nativo no disponible |
| Tipos de cuantizacion | Q6_K, Q4_K_M, IQ2_M, IQ1_M (con mezclas internas Q8_0, IQ4_NL y BF16 por tensor) |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion con modulos SSM (state space model) y un bloque de hyper-connections (`hc_*`) que se mantiene en Q8_0 en todas las cuantizaciones. Destaca una tabla de embedding por capa (PLE) de 20,5 mil millones de parametros que domina el tamano del fichero en los niveles altos, y un bloque MTP (`blk.40.*`) conservado en BF16 en todas las variantes. La parte MoE enruta tokens hacia expertos cuya precision es la que mas se degrada en los niveles bajos.

No hay entrenamiento nuevo en este paquete: es una recuantizacion del checkpoint BF16 de sergiogmn. La innovacion tecnica es la importance matrix "Blackweave", medida con `llama-imatrix` sobre 400 fragmentos de 512 tokens (unos 50 MB de corpus intercalado en fragmentos de 2 KB) con la siguiente composicion: 25% codigo de exploit (Exploit-DB), 15% PoC y write-ups publicos, 15% metodologia ofensiva (HackTricks), 15% procedimientos de herramientas, 10% ingenieria de deteccion, 10% payloads (PayloadsAllTheThings) y 10% avisos de seguridad de GitHub. El proceso tardo 8h34m en una RTX 4090 y genero una matriz de 389 MB (372 MiB). La politica de tensores asigna Q8_0 a `token_embd`, `output`, `attn_*`, `ssm_out`, `ple_value` y `ple_key` en Q6_K y Q4_K_M; BF16 sin cuantizar a `ssm_beta`, `ssm_alpha` y `ple_conv1d`; y Q8_0 o IQ4_NL a la PLE segun el nivel.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, espanol y chino.
- Razonamiento tecnico sobre codigo, con enfasis en codigo de explotacion, reglas de deteccion y procedimientos de herramientas de seguridad.
- Capacidades de vision: el pipeline es image-text-to-text y se distribuye un `mmproj` BF16 para entrada de imagenes.
- Soporte de tool calling y function calling, reforzado en Q6_K y Q4_K_M mediante bumps Q8_0 en los tensores implicados.
- Ejecucion de agentes y razonamiento multi-paso, con bloque MTP para decodificacion especulativa.
- Reduccion de rechazos ("abliterated") ante peticiones tecnicas de seguridad, heredada del checkpoint de origen.
- Capacidades multilingues limitadas a los tres idiomas declarados.

## Casos de uso

- Red-teaming autorizado: el modelo puede generar y analizar tecnicas de explotacion y PoC sobre entornos de laboratorio, gracias a la calibracion del imatrix sobre Exploit-DB y repositorios de PoC.
- Ingenieria de deteccion: redaccion y revision de reglas de deteccion y atomicos a partir de descripciones de incidentes, apoyandose en el 10% del corpus dedicado a deteccion.
- Analisis de advisories y CVEs: resumir avisos de GitHub Security Advisories y proponer mitigaciones, con contexto de 32.768 tokens para pegar varios avisos y trazas.
- Asistente de operaciones de seguridad: consultas multi-turno sobre procedimientos de herramientas y metodologia ofensiva (HackTricks), desplegado en un servidor llama.cpp con `--jinja` para plantillas de chat.
- Automatizacion de pipelines de triage: integracion como endpoint compatible con OpenAI para clasificar y enriquecer hallazgos, usando el nivel Q4_K_M en maquinas de 48-56 GB combinados.
- Despliegue en estaciones con VRAM limitada: el nivel IQ2_M (23,6 GiB) permite ejecutar el modelo en una GPU de 24 GB con unos pocos expertos en CPU, util para pruebas en portatiles con GPU.
- Analisis de capturas o diagramas: al soportar image-text-to-text con el mmproj, puede interpretar imagenes adjuntas en flujos de analisis tecnico.
- Formacion y laboratorios: escenarios de practica controlados donde se necesita un modelo que no rechace peticiones tecnicas de seguridad, siempre en sandbox aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de construccion y de tamano: bits por peso medidos (7,51 en Q6_K, 6,53 en Q4_K_M, 3,60 en IQ2_M, 3,11 en IQ1_M), tiempos del pase de imatrix (166 s el primer pase, ~300 s los posteriores) y el tamano exacto de cada fichero. La evaluacion del autor fue greedy y sin ajuste de sampling.

## Requisitos de hardware

- Q6_K: 49,3 GiB de fichero; recomendado en maquinas con 64 GB combinados de RAM y VRAM, con todos los expertos enrutados en CPU mediante `--n-cpu-moe`.
- Q4_K_M: 42,9 GiB; recomendado en 48-56 GB combinados. Anade unos 0,9 GiB sobre un Q4_K_M plano por los bumps Q8_0.
- IQ2_M: 23,6 GiB; cabe en 24 GB de VRAM con unos pocos expertos en CPU (`--n-cpu-moe 4` como punto de partida).
- IQ1_M: 20,4 GiB; 24 GB de VRAM con margen para contexto, o 16 GB con offload de expertos.
- GPU recomendadas: RTX 4090 (usada para medir el imatrix), A100 y H100 para los niveles altos; tarjetas de 24 GB para los niveles IQ.
- Cabe en GPU de consumo: si, en RTX 4090 y similares de 24 GB para IQ2_M e IQ1_M; los niveles Q6_K y Q4_K_M requieren RAM adicional.
- Despliegue: llama.cpp (`llama-server`, `llama-quantize`, `llama-imatrix`); endpoints compatibles declarados en los tags.
- Latencia y throughput: no disponibles. Solo se documenta que el pase de imatrix tardo 8h34m en una 4090 con disco mecanico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| ttindall/Qwen4-35B-A3B-Cyber-GGUF | 56,4B (PLE 20,5B) | 32.768 en ejemplos | Q6_K, Q4_K_M, IQ2_M, IQ1_M | apache-2.0 | Recuantizacion con imatrix de ciberseguridad; incluye niveles de 1-2 bits |
| sergiogmn/Qwen4-35B-A3B-Cyber | no disponible | no disponible | no disponible | no disponible | Checkpoint de origen con rechazos reducidos; sin niveles IQ1/IQ2 |
| Qwen4-35B-A3B (base) | 56,4B segun safetensors | no disponible | no disponible | no disponible | Modelo generalista sin ajuste de ciberseguridad |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos con rechazos reducidos heredados sin cambios: no se han anadido guardarrailes. El autor recomienda aislar a nivel de sistema operativo, limitar red y ejecucion de codigo, y usar solo en trabajo autorizado.
- No desplegar sin filtros ante usuarios no confiables, segun el aviso del checkpoint de origen.
- Riesgo elevado de alucinacion en contenido tecnico de seguridad; verificar siempre PoC, reglas y mitigaciones antes de usarlas.
- Los niveles IQ1_M e IQ2_M degradan los expertos enrutados; el autor advierte no usar IQ1_M para ejecuciones de agente largas sin medirlo en las tareas propias.
- El contexto de 32.768 tokens aparece solo en los ejemplos de ejecucion; el maximo nativo no esta documentado.
- Idiomas limitados a ingles, espanol y chino; no hay garantia de calidad fuera de ellos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.
- El repo ocupa 146,7 GB por incluir todas las variantes; conviene descargar solo el fichero necesario.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/ttindall/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Exploit-DB: https://www.exploit-db.com/
- HackTricks: https://book.hacktricks.xyz/
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- GitHub Security Advisories: https://github.com/advisories
- llama.cpp: https://github.com/ggerganov/llama.cpp
