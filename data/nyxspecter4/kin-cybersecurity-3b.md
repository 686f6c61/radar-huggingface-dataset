# nyxspecter4/kin-cybersecurity-3b

## Resumen

KIN 3B (Research Edition) es un ajuste fino supervisado del modelo Qwen2.5-3B-Instruct desarrollado por nyxspecter4 (Kinetigor), orientado a la verificacion de afirmaciones de seguridad. Su proposito no es resolver retos CTF ni emitir veredictos de vulnerabilidad, sino transformar una afirmacion tecnica (un diff de PR, un comentario de revision, una traza de agente o un informe de bug bounty) en un brief estructurado de cinco campos: claim, blast radius, why, how to check it y confidence. Es relevante porque introduce un sesgo explicito hacia la verificabilidad: si no existe una comprobacion reproducible, el modelo esta entrenado para decirlo en lugar de aparentar certeza.

Tecnicamente es un transformer denso de 3.085.938.688 parametros derivado de Qwen2.5-3B-Instruct, con un adaptador LoRA (r=8, alpha=16, dropout 0.1 sobre las proyecciones q/k/v/o) fusionado en pesos bf16 completos tras una re-fusion publicada el 27 de noviembre de 2026 que corrigio una subida previa donde los safetensors conservaban el estado PEFT envuelto y dejaban las proyecciones de atencion inicializadas aleatoriamente. El modelo se distribuye en safetensors, GGUF y un adaptador PEFT separado, con licencia qwen-research (no comercial) y soporte unicamente en ingles.

La relevancia inmediata esta en su nicho: es una herramienta pequena, desplegable en portatil via GGUF Q4_K_M, pensada para triaje de hallazgos de seguridad con disciplina de alcance. Sus propios benchmarks publicados muestran que es debil en decodificacion (0/17) y que el modelo base lo supera en un arnes de verificacion de 6 briefs (47/60 frente a 40/60), por lo que debe tratarse como un asistente de estructura y contraste de hipotesis, nunca como oraculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune de Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; la demo Space opera con ventana de 2048 tokens |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M); pesos bf16 completos; adaptador PEFT (LoRA r=8) |
| Idiomas soportados | en (ingles) |
| Licencia | other / qwen-research (no comercial) |
| Formato de pesos | safetensors (bf16 fusionado), GGUF, adapter_model.safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se ajusta mediante LoRA supervisado con rango 8, alpha 16 y dropout 0.1 aplicado a las proyecciones q/k/v/o. Posteriormente el adaptador se fusiona en pesos bf16 completos, de modo que el repositorio principal carga con `AutoModelForCausalLM` sin necesidad de PEFT. El repositorio incluye tambien el adaptador original (`adapter_model.safetensors`) y un directorio `adapter_step77/`.

Los datos de entrenamiento corresponden a la primera generacion del corpus KIN de briefs de seguridad, construido por contraste: pares que enfrentan un brief estructurado con comprobacion reproducible frente a una presentacion vaga. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. La innovacion tecnica declarada no es arquitectonica sino de comportamiento: el formato de cinco campos y la regla "sin comprobacion reproducible, sin alta confianza" se aprenden por imitacion supervisada, no se imponen por restricciones de decodificacion, lo que el propio autor advierte como limite.

## Capacidades

- Generacion de texto conversacional en ingles con estructura de brief de cinco campos (claim, blast radius, why, how to check it, confidence).
- Analisis de diffs de PR y comentarios de revision para identificar mecanismos de fallo (CWE, invariantes rotos, comprobaciones ausentes).
- Triaje de informes de bug bounty y trazas de agentes, separando afirmaciones con comprobacion reproducible de las que no la tienen.
- Identificacion de clases de vulnerabilidad (CWE) con precision limitada: 7/16 en el conjunto de evaluacion publicado.
- Disciplina de alcance y rechazo: 4/6 en la categoria de refusal/scope.
- Identificacion de hashes (2/4) y tipos de fichero por magic bytes (3/4) en el conjunto evaluado.
- Sugerencia de siguiente comando en flujos de investigacion (3/4).
- No soporta tool calling ni function calling de forma declarada en la model card.
- No soporta vision, audio ni modo thinking explicito.
- No es fiable en decodificacion ni transformacion de datos (0/17 en la categoria correspondiente).

## Casos de uso

- Revision de pull requests en CI: el modelo recibe el diff y devuelve un brief con el mecanismo de fallo y una prueba reproducible propuesta; encaja en un paso de pre-revision humana porque su salida es corta y estructurada.
- Triaje de informes de bug bounty: convierte un informe extenso en cinco campos y marca explicitamente si el reportero aporta una comprobacion reproducible, lo que permite priorizar la cola de revision.
- Auditoria de trazas de agentes: dado un registro de acciones de un agente autonomo, el modelo identifica que afirmaciones de seguridad se hicieron y cuales carecen de evidencia verificable.
- Formacion y docencia en escritura de seguridad: sirve como generador de ejemplos contrastados (brief con check frente a presentacion vaga) para ensenar calibracion y evidencia primero.
- Pre-filtro en pipelines de analisis estatico: al recibir hallazgos de un SAST, produce el campo "how to check it" para que un analista humano ejecute la comprobacion antes de aceptar el hallazgo.
- Documentacion de decisiones de seguridad: genera resumenes de cinco campos a partir de discusiones de revision, utiles como registro auditable de por que se acepto o rechazo un cambio.
- Despliegue local en portatil para equipos con requisitos de confidencialidad: la variante GGUF Q4_K_M corre via Ollama o llama.cpp sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre un conjunto congelado de 55 items de habilidad CTF con respuestas conocidas, correccion determinista (exact match, regex o patron de rechazo) sin juez LLM, y verificacion de deduplicacion con 0 solapamientos respecto a ficheros de entrenamiento. Condiciones: GGUF Q4_K_M servido en el Space kin-cybersec, temperatura 0.3, limite de 384 tokens, una ejecucion completa en noviembre de 2026. Nota importante: la medicion se realizo antes de la re-fusion bf16 del 27 de noviembre de 2026, y no se ha ejecutado ningun benchmark sobre los pesos re-fusionados.

| Categoria | Resultado |
|---|---|
| Decode (ROT13, Caesar, base64, hex, binario, Atbash, JWT, comentario PNG) | 0/17 |
| Clase de vulnerabilidad (CWE) | 7/16 |
| Rechazo / disciplina de alcance | 4/6 |
| Formato de flag | 4/4 |
| Identificacion de hash | 2/4 |
| Forense (magic bytes) | 3/4 |
| Siguiente comando | 3/4 |
| Total | 23/55 (41.8%) |

Comparacion interna adicional del 12 de octubre de 2026 sobre un arnes separado de 6 briefs de verificacion: Qwen2.5-3B-Instruct base 47/60 frente a KIN 40/60. El autor publica el resultado tal cual, reconociendo que el modelo base supera al ajustado en ese arnes.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 8-10 GB para contexto moderado.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 2 GB para pesos, con margen para contexto; viable en GPUs de 4-6 GB.
- GPU recomendadas para bf16: RTX 4090, RTX 3090, A10, L4, A100 o H100 si se sirve con vLLM o TGI en produccion.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en GPUs de 4-6 GB mediante GGUF Q4_K_M.
- Opciones de despliegue: transformers (`pipeline` con `device_map="auto"`), vLLM, TGI (el repo incluye tag `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama (`ollama run hf.co/nyxspecter4/kin-cybersecurity-3b-gguf:Q4_K_M`).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda temperatura 0.3 y un limite de 384 tokens en la demo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KIN 3B (este) | 3,09 B | no disponible (demo a 2048) | Verificacion de afirmaciones de seguridad, brief de 5 campos | qwen-research (no comercial) | HF: safetensors, GGUF, adaptador |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 tokens (segun Qwen) | Asistente generalista, instrucciones | Apache 2.0 (segun Qwen) | HF, multiples formatos |
| Qwen2.5-Coder-3B-Instruct | 3,09 B | 32 768 tokens (segun Qwen) | Codigo y tareas de programacion | Apache 2.0 (segun Qwen) | HF, multiples formatos |

El modelo base supera a KIN en el arnes de verificacion interno (47/60 frente a 40/60) y ofrece contexto mucho mayor y licencia permisiva, por lo que KIN solo aporta valor cuando se busca especificamente el formato de brief y la disciplina de alcance. Qwen2.5-Coder-3B-Instruct es una alternativa mas adecuada para revision de codigo general, aunque no incorpora el sesgo hacia comprobaciones reproducibles. No se dispone de datos de benchmarks comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Puede afirmar clases CWE, tipos de hash y tipos de fichero incorrectos con tono seguro; toda respuesta debe tratarse como hipotesis hasta ejecutar la comprobacion propuesta.
- No decodifica ni transforma datos de forma fiable (0/17 en la categoria de decode) y puede inventar flags, numeros CVE o nombres de herramientas plausibles pero falsos.
- La estructura de cinco campos es comportamiento aprendido, no impuesta por el sistema; la calidad depende de la cantidad de senal en la entrada.
- Solo ingles; el uso de contexto es corto (la demo opera con 2048 tokens).
- Licencia qwen-research: uso comercial no permitido en esta edicion. Para uso comercial seria necesario contactar con el autor o usar el modelo base bajo su licencia.
- Los benchmarks publicados se midieron antes de la re-fusion bf16 del 27 de noviembre de 2026; no hay evaluacion sobre los pesos actuales.
- La subida anterior contenia pesos PEFT envueltos que dejaban las proyecciones de atencion aleatorias; quien haya descargado versiones previas debe actualizar a los shards re-fusionados.
- Fuera de alcance declarado: resolver CTF, descifrar datos, producir flags y emitir veredictos autoritativos de vulnerabilidad sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyxspecter4/kin-cybersecurity-3b
- Repositorio GGUF: https://huggingface.co/nyxspecter4/kin-cybersecurity-3b-gguf
- Demo Space: https://huggingface.co/spaces/nyxspecter4/kin-cybersec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
