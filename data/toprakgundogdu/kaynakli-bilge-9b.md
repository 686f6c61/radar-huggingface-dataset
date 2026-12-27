# ToprakGundogdu/Kaynakli-Bilge-9B

## Resumen

Kaynakli-Bilge-9B es un ajuste fino comunitario e independiente del modelo turco `DenizDius/Bilge-9B-Talimat`, que a su vez deriva de `BILGEM-AI/Bilge-9B-base`, desarrollado por TÜBİTAK BİLGEM. No es un lanzamiento oficial de TÜBİTAK ni de BİLGEM, y no ha sido aprobado ni probado por ellos. El modelo esta especializado en generacion aumentada por recuperacion (RAG) en turco: responde a partir de pasajes numerados, cita la fuente con el formato `[Belge N]` y se abstiene con una frase fija cuando la respuesta no aparece en los documentos proporcionados.

Con 9.031.693.312 parametros (unos 9,03 mil millones) en pesos safetensors y un repositorio de 18,1 GB, el modelo hereda la arquitectura Qwen3 de su cadena de ascendencia y se distribuye con conversacion multilingue en turco e ingles. Su relevancia actual radica en que aborda un problema muy concreto y poco cubierto en turco: forzar citas verificables y abstenerse ante informacion ausente, con metricas de evaluacion deterministas (sin juez LLM) publicadas por el autor, incluida la evaluacion independiente `RizgarOzan/turkish-rag-eval`. Fue publicado el 26 de diciembre de 2026 y, a fecha de consulta, no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (etiqueta `qwen3`), heredada de la cadena Bilge |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit para ejecuciones con Transformers; GGUF Q4_K_M disponible y evaluado |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`), https://bilge.gov.tr/license |
| Formato de pesos | safetensors (modelo principal) y GGUF (variante Q4_K_M) |
| Pipeline | text-generation |
| Modelo base | DenizDius/Bilge-9B-Talimat (origen: BILGEM-AI/Bilge-9B-base) |

## Arquitectura y entrenamiento

El modelo parte de `DenizDius/Bilge-9B-Talimat`, un modelo de 9B con arquitectura de la familia Qwen3. El ajuste se realizo mediante LoRA con rango 32, alpha 64 y aplicado a todas las capas lineales, en regimen QLoRA con precision fp16 sobre una GPU Colab T4 (el autor indica que no disponia de A100). El entrenamiento consistio en 1 epoca y 1007 pasos, con una `train_loss` final de 0,7992.

Los datos de entrenamiento son una mezcla de WikiRAG-TR y TQuAD orientada a citacion y abtencion, con aproximadamente un 15% de repeticion de chat turco para preservar las capacidades conversacionales. Se reservaron 500 elementos con documentos disjuntos para validacion, y la evaluacion final se realizo sobre `RizgarOzan/turkish-rag-eval`, un conjunto que no se uso durante el entrenamiento. Como innovacion practica, el autor documenta una restriccion operativa importante: mantener `repetition_penalty=1.0`, ya que valores superiores a 1.0 rompen sufijos, numeros y el token EOS en la familia Bilge.

## Capacidades

- Generacion de texto en turco e ingles con prompt de RAG estructurado en pasajes numerados `[Belge N]`.
- Citacion explicita de fuentes en la respuesta, con el formato `[Belge N]`.
- Abtencion controlada: devuelve la frase fija "Bu bilgi verilen belgelerde yer almıyor." cuando la respuesta no esta en los documentos.
- Elevada resistencia a documentos distractores, con un 0% de falsas citas a distractores en la evaluacion del autor.
- Evita filtraciones de la etiqueta `[Belge` en conversaciones sin documentos (0/50 en la evaluacion de chat).
- Conversacion multi-turno (heredada del ajuste por instrucciones del modelo base).
- Soporte de tool calling y function calling: no disponible en la documentacion del modelo.
- Capacidades de agentes, razonamiento multi-paso, vision o audio: no documentadas.

## Casos de uso

- Atencion al ciudadano sobre normativa turca: el modelo responde a consultas ciudadanas citando el articulo o documento oficial recuperado por el motor de busqueda, de modo que cada afirmacion es trazable a un `[Belge N]` concreto.
- Asistentes legales internos para bufetes turcos: con la abtencion controlada (96,2% en la evaluacion) y 0% de falsa abtencion, se minimiza el riesgo de que el sistema responda cuando la base de jurisprudencia no contiene la informacion.
- Chatbots de soporte corporativo sobre documentacion interna: la ventana de contexto no esta documentada, pero el patron de pasajes numerados permite encajar manuales y procedimientos recuperados por chunks y citar el manual exacto.
- Verificacion de afirmaciones (fact-checking) asistida: el modelo permite distinguir entre respuesta citada y abtencion explicita, lo que facilita construir un flujo donde solo se muestran al usuario respuestas con respaldo documental.
- Educacion y material didactico en turco: preguntas y respuestas sobre apuntes o libros, donde el estudiante precisa ver el parrafo fuente; el formato `[Belge N]` actua como indice de referencia.
- Integracion en pipelines RAG con Qdrant o similar: la variante GGUF Q4_K_M, con 87,2% de acierto de respuesta en WikiRAG y 65,5% en `turkish-rag-eval` en la evaluacion del autor, es desplegable con llama.cpp en infraestructura modesta.
- Evaluacion comparativa de pipelines RAG: dado que las metricas se calculan de forma determinista sin juez LLM, sirve como componente de referencia en pruebas de regresion de calidad de recuperacion.

## Benchmarks y rendimiento

Datos publicados por el autor, de evaluacion determinista sin juez LLM. Ejecucion en T4: holdout WikiRAG (primeros 120 elementos), `turkish-rag-eval` completo (58 elementos) y 50 prompts de chat sin documentos, con `repetition_penalty=1.0`. Las ejecuciones con Transformers usaron 4 bits; Q4_K_M se ejecuto con llama.cpp sobre los mismos tensores que el GGUF nativo.

| Modelo | WikiRAG resp. | WikiRAG cita | Abtencion | Falsa abtencion | Cita distractor | turkish-rag-eval resp. | Fugas `[Belge` en chat |
|---|---|---|---|---|---|---|---|
| Bilge-9B-base | 51,1% | 36,2% | 96,2% | 36,2% | 26,6% | 41,4% | 27/50 |
| Bilge-9B-Talimat | 56,4% | 31,9% | 100% | 6,4% | 0% | 39,7% | 0/50 |
| Kıvılcım-Bilge-9B-Instruct-TR | 48,9% | 45,7% | 100% | 29,8% | 2,1% | 34,5% | 0/50 |
| Qwen3-8B | 79,8% | 97,9% | 100% | 1,1% | 0% | 63,8% | 0/50 |
| Kaynakli-Bilge-9B | 83,0% | 100% | 96,2% | 0% | 0% | 51,7% | 0/50 |
| Kaynakli-Bilge-9B Q4_K_M | 87,2% | 100% | 96,2% | 0% | 0% | 65,5% | 0/50 |

## Requisitos de hardware

- VRAM estimada: con pesos fp16 en safetensors (18,1 GB de repositorio) el modelo requiere del orden de 18-20 GB de VRAM mas el espacio para la cache KV; en 4 bits baja al rango aproximado de 6-8 GB. La cuantizacion Q4_K_M esta publicada y evaluada, pero no se declara su tamano exacto en fichero.
- GPU recomendadas: el autor evaluo en una T4 de Colab; para despliegue en produccion encajan A100, H100 o L40S si se busca throughput con contexto largo. Con 4 bits y Q4_K_M es viable en tarjetas de consumo de 12-24 GB.
- Cabe en GPU de consumo: si, en 4 bits o mediante GGUF Q4_K_M en tarjetas de 12 GB o superiores.
- Opciones de despliegue: Transformers (requiere `transformers>=5`, con `dtype="bfloat16"` y `device_map="auto"`), llama.cpp (verificado por el autor con Q4_K_M), y en general servir via vLLM de forma condicional, dependiendo del soporte de la arquitectura Qwen3; no se documenta en la ficha.
- Latencia y throughput: no disponibles. No se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Respuesta WikiRAG | Cita | `turkish-rag-eval` | Licencia |
|---|---|---|---|---|---|---|
| Kaynakli-Bilge-9B | 9,03B | No disponible | 83,0% | 100% | 51,7% | Bilge Community 1.0 |
| Bilge-9B-Talimat | 9B (heredado) | No disponible | 56,4% | 31,9% | 39,7% | No disponible |
| Kıvılcım-Bilge-9B-Instruct-TR | 9B (heredado) | No disponible | 48,9% | 45,7% | 34,5% | No disponible |
| Qwen3-8B | 8B (aproximado) | No disponible | 79,8% | 97,9% | 63,8% | No disponible en esta ficha |

El ajuste mejora de forma clara a su modelo base y a la variante Kıvılcım en citacion y respuesta (83,0% frente a 56,4% y 48,9%), pero queda por debajo de Qwen3-8B en `turkish-rag-eval` (51,7% frente a 63,8%) y solo se iguala o supera con la variante cuantizada Q4_K_M (65,5%). Frente a Qwen3-8B, la ventaja practica es la tasa de cita verificable (100% frente a 97,9%) y el comportamiento de abtencion; la desventaja, el menor rendimiento global en el conjunto independiente.

## Limitaciones y advertencias

- El autor advierte explicitamente de que este es un ajuste comunitario independiente, no oficial, no aprobado ni probado por TÜBİTAK BİLGEM.
- La licencia es `bilge-community-1.0`, no una licencia permisiva estandar: antes de uso comercial hay que revisar https://bilge.gov.tr/license. No se dispone en esta ficha de las condiciones concretas de atribucion o restricciones.
- `repetition_penalty` debe mantenerse en 1.0; valores superiores rompen sufijos, numeros y EOS, lo que provoca respuestas truncadas o citas mal formadas.
- La abtencion no es del 100%: la tasa de abtencion en la evaluacion es 96,2%, por lo que existe un pequeño porcentaje de casos no cubiertos.
- El modelo esta especializado en turco; el soporte de ingles se declara por herencia del Qwen3 subyacente, pero no esta evaluado en los benchmarks publicados.
- La longitud de contexto no esta documentada, por lo que la planificacion de chunks y el numero de pasajes por prompt ha de validarse empiricamente.
- Los benchmarks se han ejecutado en T4 con 4 bits y con conjuntos de tamano reducido (120 y 58 elementos), por lo que las diferencias de pocos puntos pueden no ser estadisticamente significativas.
- Al ser una generacion sin boosters de ultima fase sobre un modelo cuantizado en 4 bits, es esperable cierta tasa de alucinacion cuando el pasaje pertinente se trunca; el mecanismo de cita y abtencion mitiga el problema pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToprakGundogdu/Kaynakli-Bilge-9B
- Modelo base: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Origen de la cadena (BILGEM-AI/Bilge-9B-base): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community: https://bilge.gov.tr/license
- Evaluacion independiente turkish-rag-eval: https://huggingface.co/datasets/RizgarOzan/turkish-rag-eval
- Proyecto Bilge: https://bilge.gov.tr/license
