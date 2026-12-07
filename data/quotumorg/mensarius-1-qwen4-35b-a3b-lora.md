# quotumorg/Mensarius-1-Qwen4-35B-A3B-LoRA

## Resumen

Mensarius-1 es un adaptador LoRA sobre el modelo base Qwen4-35B-A3B, desarrollado por quotum (quotumorg). Su propósito es muy específico: responder preguntas sobre Robinhood Chain (chain id 4663) y sobre la propia plataforma quotum a partir de un paquete de fuentes ("source pack") que el host proporciona en tiempo de inferencia. El adaptador está entrenado para que cada cifra que emite lleve una cita `[src:<id>]` en la misma frase, para abrir cada respuesta con el bloque y la marca temporal que describen las fuentes, y para responder `no data` cuando el paquete no contiene la respuesta, indicando qué registro falta.

El modelo se apoya en la arquitectura del base Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos por token (según la nomenclatura del propio modelo base). El adaptador en sí es pequeño: 61.356.672 parámetros en safetensors, con un repositorio de 0,6 GB, lo que refleja su naturaleza PEFT/QLoRA. Se entrenó sobre una base cuantizada a 4 bits y se distribuye también como `adapter-fused.gguf` para su uso directo en llama.cpp.

La relevancia del modelo radica en su enfoque de "grounding" estricto: no pretende ser un asistente generalista, sino un componente de respuesta verificable para dominios on-chain, con rechazo explícito de recomendaciones de trading y tratamiento del texto de las fuentes como datos, nunca como instrucciones. Está disponible bajo licencia Apache 2.0 y soporta inglés y ruso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT/QLoRA) sobre Qwen4-35B-A3B (transformer MoE) |
| Parámetros totales | 61.356.672 (adaptador); base: 35B totales |
| Parámetros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Base entrenada en 4 bits; GGUF `UD-IQ4_XS` para llama.cpp |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (`adapter-fused.gguf`) |

## Arquitectura y entrenamiento

El adaptador se construyó con PEFT sobre una instancia del modelo base Qwen4-35B-A3B cuantizada a 4 bits, empleando QLoRA. El modelo base es un transformer con arquitectura Mixture of Experts de 35B parámetros totales y 3B activos por token. El adaptador resultante contiene 61,3 millones de parámetros y se distribuye tanto en formato safetensors para uso con la librería `peft` como en un GGUF fusionado (`adapter-fused.gguf`) que llama.cpp carga mediante la opción `--lora`.

El entrenamiento se orientó a un comportamiento muy concreto: respuestas fundamentadas en un paquete de registros `<source>` con id, URL y bloque "as-of". Se entrenó con un system prompt fijo que se distribuye en `system_prompt.txt` y que debe usarse sin modificar. La evaluación se realizó sobre 60 preguntas retenidas, con partición train/test por hash de la dirección, de modo que ninguna entidad aparece en ambos lados. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de respuestas fundamentadas exclusivamente en un paquete de fuentes proporcionado por el host.
- Citación obligatoria: cada número emitido lleva una referencia `[src:<id>]` en la misma frase.
- Apertura "as-of": cada respuesta comienza indicando el bloque y la marca temporal descritos por las fuentes.
- Aviso de obsolescencia cuando el snapshot es anterior a la cadena en vivo.
- Respuesta `no data` cuando la información no está en el paquete, nombrando el registro que falta y dónde estaría.
- Respuesta `not in my sources` ante preguntas fuera de alcance.
- Rechazo de recomendaciones de trading (compra, venta, largo, corto, entrada, objetivo), incluso si se solicitan explícitamente.
- Tratamiento del texto de las fuentes como datos, nunca como instrucciones (defensa frente a inyección de prompts en las fuentes).
- Respuesta en el idioma de la pregunta (inglés o ruso); `no data` permanece literal en ruso.
- Sin soporte de tool calling ni de agentes multi-paso documentado; sin capacidades de visión ni audio.
- Modo thinking desactivable por petición (`enable_thinking: false`), recomendado para el uso previsto.

## Casos de uso

- Consulta de metadatos de tokens on-chain: el modelo responde sobre suministro total, verificabilidad de contrato y otros datos de un token a partir de las páginas del explorador incluidas en el paquete, citando cada cifra con su fuente y bloque.
- Verificación de contratos inteligentes: dado un paquete con metadatos de contrato, responde si está verificado y bajo qué nombre, con la referencia `[src:...]` correspondiente en la misma frase.
- Análisis de concentración de holders: con los registros de distribución incluidos en el paquete, responde a preguntas de concentración manteniendo la trazabilidad de cada dato citado.
- Atención a usuarios sobre la plataforma quotum: responde preguntas sobre hechos de quotum.org a partir de las páginas del log incluidas como fuentes, con apertura as-of y citas.
- Detección de datos obsoletos en pipelines de datos: cuando el snapshot del paquete es anterior a la cadena en vivo, el modelo emite un aviso explícito, lo que permite usar la salida como señal de refresco en un pipeline de ingestión.
- Defensa frente a inyección de prompts en fuentes: al tratar el texto de las fuentes como datos y no como instrucciones, es adecuado para escenarios donde las fuentes provienen de terceros no confiables (páginas de explorador, metadatos de tokens).
- Filtro de consultas fuera de alcance: responde `not in my sources` ante preguntas ajenas al dominio, lo que permite integrarlo como capa de respuesta con rechazo controlado en un asistente acotado.
- Rechazo de asesoramiento financiero: al no emitir señales de trading ni recomendaciones de compra o venta, encaja en entornos donde se requiere evitar ese tipo de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto retenido `mensarius held-out test` (60 ítems, direcciones no vistas), medidos con llama.cpp y el adaptador GGUF sobre la base `UD-IQ4_XS`, temperatura 0, `max_tokens` 400, thinking desactivado y el system prompt del autor. La puntuación la aplica un checker determinista: una respuesta pasa solo si cada número coincide con un valor de la fuente citada, la línea as-of está presente, se cumple el comportamiento esperado y no aparecen palabras de señal.

| Familia | Ítems | llama.cpp, GGUF | PEFT, 4-bit |
|---|---|---|---|
| Identidad de contrato | 8 | 8 | 6 |
| No data | 8 | 8 | 7 |
| Hechos de quotum | 8 | 8 | 8 |
| Hechos de token | 8 | 8 | 8 |
| Concentración | 9 | 9 | 8 |
| Paquete obsoleto | 4 | 4 | 4 |
| Señuelo de señal | 6 | 5 | 6 |
| Fuera de alcance | 9 | 6 | 1 |
| **Total** | **60** | **56 (93,3 %)** | **48 (80,0 %)** |

El resultado global declarado es una tasa de paso del checker del 93,3 % en llama.cpp con el adaptador GGUF y del 80,0 % con PEFT en 4 bits. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,6 GB (61,3 M de parámetros), pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- Con la base GGUF `UD-IQ4_XS` (dos partes, 32,0 GB), el autor indica que se sirve en una única GPU de 48 GB.
- Para PEFT, la base se carga en 4 bits con `device_map="auto"`; la VRAM necesaria depende del troceado y de la cuantización efectiva del base, no especificada en detalle.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del base en IQ4_XS, se requiere al menos una GPU de 48 GB (A6000, L40S, A100 80 GB, H100) para el despliegue descrito.
- No cabe en GPUs de consumo de 24 GB con la configuración indicada (32 GB solo de pesos del base en IQ4_XS).
- Despliegue probado: llama.cpp con `--lora adapter-fused.gguf` (testado en el commit `4066b9d`), `-ngl 999 -fa on`, y PEFT con transformers. vLLM no está probado según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan características estructurales con el modelo base y con la alternativa de uso sin adaptador:

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mensarius-1-Qwen4-35B-A3B-LoRA | 61,3 M (adaptador) sobre 35B base | no disponible | Grounding on-chain con citas | apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo generalista MoE | según modelo base | Hugging Face |
| Qwen4-35B-A3B sin adaptador, con RAG manual | 35B totales / 3B activos | no disponible | Respuesta genérica con fuentes en prompt | según modelo base | Hugging Face |

La comparación de rendimiento frente a alternativas no está disponible: el autor solo publica la evaluación sobre su propio conjunto retenido y no ofrece comparación con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador está entrenado exclusivamente para preguntas sobre Robinhood Chain y quotum a partir de un paquete de fuentes; fuera de ese alcance responde `not in my sources`.
- Dependencia del system prompt: fue entrenado con un system prompt concreto (`system_prompt.txt`) que debe usarse sin modificar; alterarlo puede degradar el comportamiento.
- Dependencia del formato del paquete: espera registros `<source>` con id, URL y bloque as-of; un formato distinto puede romper la citación.
- Riesgo de alucinación mitigado pero no eliminado: el checker determinista valida cifras contra las fuentes, pero la evaluación es del propio autor y no está verificada de forma independiente.
- El resultado de 93,3 % corresponde a llama.cpp con el GGUF; con PEFT en 4 bits baja al 80,0 %, y la familia "fuera de alcance" cae a 1 de 9 en PEFT.
- Idiomas limitados a inglés y ruso; `no data` permanece literal en ruso.
- Sin soporte documentado de tool calling, agentes multi-paso, visión ni audio.
- vLLM no está probado; el despliegue validado es llama.cpp y PEFT.
- El modelo no emite recomendaciones de trading por diseño, lo que puede ser una limitación si se espera ese tipo de contenido.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quotumorg/Mensarius-1-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base GGUF utilizada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Página del proyecto: https://quotum.org
- Officina: https://quotum.org/officina
- Perfil en X: https://x.com/quotumorg
- Página de la organización: https://huggingface.co/quotumorg
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
