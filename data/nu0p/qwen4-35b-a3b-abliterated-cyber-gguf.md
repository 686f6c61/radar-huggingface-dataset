# Nu0p/Qwen4-35B-A3B-Abliterated-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-Cyber-GGUF es la distribucion en formato GGUF del modelo Nu0p/Qwen4-35B-A3B-Abliterated-Cyber, un ajuste fino de Qwen4-35B-A3B orientado a analisis de seguridad. Lo publica el usuario Nu0p y esta pensado para ejecutarse en llama.cpp, con soporte de vision mediante proyector multimodal y un cabezal de prediccion multi-token para decodificacion especulativa. El modelo parte de una variante "abliterated" (sin mecanismos de rechazo) y se entrena en dos rondas como analista de seguridad, con conocimiento de CVEs, tecnicas MITRE ATT&CK, debilidades CWE y patrones CAPEC.

La relevancia practica esta en que ofrece, en un unico paquete cuantizado, un modelo conversacional con capacidad de llamada a herramientas especializadas (cve_lookup, cve_search, technique_lookup, weakness_lookup) y vision, todo bajo licencia Apache 2.0. El repositorio incluye un unico nivel de cuantizacion publicado en el momento de la consulta (HYB-Q6_K_XL, 52,2 GB en dos partes), ademas de los ficheros auxiliares de proyector visual, cabezal MTP e importance matrix.

Conviene senalar desde el principio que el autor no ha publicado resultados de benchmarks del modelo ajustado: solo se ha medido la perdida de evaluacion durante el entrenamiento. El conocimiento de CVEs es una instantanea con fecha 2026-12-06 y los cuantizados no se han evaluado por separado, lo que limita las garantias de calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (mezcla de expertos) con atencion y expertos compartidos; cabezal MTP para decodificacion especulativa; proyector multimodal para vision |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso; maximo nativo no disponible |
| Tipos de cuantizacion | HYB-Q6_K_XL (mixed precision, 7,41 bits/peso medios); proyector visual BF16 y F16; cabezal MTP en Q8_0; importance matrix en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes para ficheros >45 GB; pesos originales en bf16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con expertos enrutados y expertos compartidos. En la cuantizacion HYB-Q6_K_XL, la atencion y los expertos compartidos se guardan en Q8_0 mientras que los expertos enrutados (la mayor parte de los pesos) se guardan en Q6_K. El modelo incorpora un cabezal de prediccion multi-token (MTP) que algunos runtimes usan para decodificacion especulativa, y un proyector multimodal que habilita la entrada de imagen. Los tensores `ple_conv1d` de anchura 4 se mantienen en F16.

El ajuste fino se realizo en dos rondas como analista de seguridad sobre una variante abliterated del modelo base, segun la model card. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO; esos datos remiten a la model card del modelo principal. La cuantizacion se genero con llama.cpp (build 56354d9, 2026-12-06): conversion a BF16 GGUF, calculo de importance matrix con `llama-imatrix` sobre 64 fragmentos de 512 tokens (aproximadamente 85% instrucciones ordinarias y 15% prompts que el modelo original rechaza), y aplicacion de un layout de precision mixta por tensor tomado de los cuantizados dinamicos de Unsloth (`llama-quantize --tensor-type-file`). Solo se reutiliza el layout; los pesos y la importance matrix son propios del modelo ajustado.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto con esfuerzo "high".
- Razonamiento configurable mediante `reasoning_effort` con valores `low`, `high` y `xhigh`, y desactivacion del thinking por peticion.
- Llamada a herramientas (tool calling) en estilo OpenAI, con cuatro herramientas de consulta: `cve_lookup`, `cve_search`, `technique_lookup` y `weakness_lookup`.
- Conocimiento de seguridad: CVEs relevantes (incluido CISA KEV y los mas probables de explotacion), tecnicas MITRE ATT&CK, debilidades CWE y patrones CAPEC.
- Revision de codigo vulnerable y analisis de seguridad.
- Vision: entrada de imagen mediante el proyector `mmproj`, con pipeline image-text-to-text.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante el cabezal MTP en runtimes compatibles.
- Comportamiento sin rechazo (abliterated), incluidas preguntas ofensivas de explotacion y tradecraft de atacante.

## Casos de uso

- Triaje de vulnerabilidades en un SOC: el modelo puede recibir un listado de CVEs y consultar `cve_lookup` y `cve_search` para obtener puntuaciones, estado KEV y EPSS actualizados, y priorizar la remediacion segun explotabilidad.
- Revision de codigo en pipelines de CI/CD: integrado via `llama-server --jinja`, analiza diffs o ficheros en busca de patrones CWE y devuelve hallazgos estructurados con la debilidad correspondiente.
- Mapeo a MITRE ATT&CK: a partir de descripciones de incidentes o alertas, el modelo usa `technique_lookup` para asignar tecnicas y taticas, util para documentacion de threat intelligence.
- Formacion y simulacion de red team: al no rechazar consultas ofensivas, sirve para generar escenarios de ataque, explicar tradecraft y apoyar ejercicios de concienciacion en entornos controlados.
- Analisis de imagenes tecnicas: gracias al proyector multimodal, puede interpretar capturas de paneles, diagramas de red o salidas de herramientas y razonar sobre ellas en el mismo hilo conversacional.
- Asistente de investigacion en seguridad: con contexto de 32.768 tokens, mantiene conversaciones largas con documentacion tecnica extensa (informes, RFCs, avisos) y responde citando las debilidades y tecnicas implicadas.
- Enriquecimiento de bases de datos internas: las herramientas permiten conectar el modelo a un repositorio propio de CVE, ATT&CK, CWE y CAPEC, de modo que las respuestas se apoyen en datos actualizados en lugar de la memoria del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo ajustado solo se ha medido por perdida de evaluacion, que los cuantizados no se han evaluado por separado y que no se han vuelto a medir rechazos, honestidad ni benchmarks tras el entrenamiento.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el unico cuantizado publicado (HYB-Q6_K_XL) ocupa 52,2 GB en dos partes; el autor recomienda dejar aproximadamente un 25% adicional de memoria para contexto y sistema, lo que situa el requisito practico en torno a 64 GB o mas.
- GPU recomendadas: no disponibles de forma explicita; por tamano, el cuantizado encaja en configuraciones de 64 GB o superiores (por ejemplo, A100 80 GB, H100 80 GB o varias GPU consumer sumadas).
- GPU consumer: no cabe en una unica GPU consumer de 24 GB (RTX 4090) ni de 32 GB; requeriria reparto entre varias GPU o uso intensivo de memoria del sistema.
- Opciones de despliegue: llama.cpp con soporte reciente de Qwen4 (`qwen4exp`); `llama-server --jinja` para tool calling; descarga via `hf download`; ficheros divididos con `llama-gguf-split` (apuntar al fichero `-00001-of-0000N`).
- Latencia y throughput: no disponibles.
- Sampling sugerido por el autor: temperature 1.0, top_p 0.95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Cyber-GGUF (este) | ~56,4 mil millones totales | 32.768 en ejemplo | HYB-Q6_K_XL (52,2 GB) | Apache 2.0 | Ajuste de seguridad, abliterated, vision, tool calling |
| Nu0p/Qwen4-35B-A3B-Abliterated-Cyber (base) | ~56,4 mil millones totales | no disponible | bf16 | Apache 2.0 | Modelo original sin cuantizar; referencia de pesos y datos de entrenamiento |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | UD-Q6_K_XL y otros | Apache 2.0 | Cuantizados dinamicos del Qwen4-35B-A3B original; origen del layout de precision mixta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es abliterated: responde a preguntas ofensivas sin rechazo, lo que exige uso profesional y cumplimiento legal; el autor lo restringe a defensores, investigadores y red teams.
- Riesgo de alucinacion en datos de seguridad: las puntuaciones, el estado KEV y el EPSS cambian con el tiempo; el conocimiento esta congelado a 2026-12-06 y debe complementarse con las herramientas de consulta.
- No hay benchmarks publicados del modelo ajustado ni de los cuantizados; la calidad solo esta respaldada por la perdida de evaluacion.
- Los rechazos, la honestidad y los benchmarks no se han vuelto a medir tras el entrenamiento.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue uniforme.
- Requisito de memoria elevado (~64 GB con margen) para el unico cuantizado disponible, lo que limita su despliegue en hardware consumer.
- Dependencia de una version reciente de llama.cpp con soporte de Qwen4; runtimes sin ese soporte no cargaran el modelo.
- Solo se publica un nivel de cuantizacion; el autor indica que se anadiran mas niveles.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso ofensivo recae en el usuario; se entrega "as-is" sin garantia.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated-Cyber-GGUF
- Modelo base (pesos y model card principal): https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated-Cyber
- Model card principal, seccion de herramientas: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated-Cyber#the-lookup-tool
- Cuantizados dinamicos de Unsloth (origen del layout): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
