# qalduaij/lolo_Q8y_Dialect_v2

## Resumen

lolo_Q8y_Dialect_v2 (Q8y Dialect) es un ajuste fino mediante LoRA del modelo Qwen2.5-14B-Instruct, desarrollado por Qusai Al-duaij (qalduaij) dentro de la familia de modelos lolo. Su objetivo es especializar un modelo denso de 14.770 millones de parametros en la conversacion y redaccion en dialecto kuwaiti autentico, incluyendo la preservacion de su patrimonio lexico, maritimo y social, asi como la generacion de guiones de radio, television y teatro.

El modelo parte de la arquitectura transformer densa de Qwen2.5-14B-Instruct y aplica un ajuste LoRA con rango 64 y alpha 128 sobre un corpus curado de fuentes especializadas en dialecto kuwaiti: 2.368 entradas lexicas verificadas, estudios fonologicos y material audiotextual de entrevistas, series y obras de teatro kuwaities. El conjunto de entrenamiento consta de 2.570 pares en formato ChatML, con 135 pares de validacion.

Su relevancia radica en que es, segun el autor, el primer modelo especializado en documentar y preservar el dialecto kuwaiti con reglas fonologicas explicitas (el cambio de qaf a g, de kaf a ch y de yim a ya) y en producir narrativa broadcast sin acotaciones de direccion, lista para lectura en estudio o pipelines de TTS. La licencia es Apache 2.0 y los pesos se distribuyen en GGUF y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q8, segun el nombre del modelo); safetensors |
| Idiomas soportados | Arabe (dialecto kuwaiti) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-14B-Instruct, un transformer denso de 14.770 millones de parametros. El ajuste se realiza mediante LoRA con rango 64 y alpha 128, segun declara el autor en la model card. El corpus de entrenamiento proviene de fuentes especializadas en dialecto kuwaiti: 2.368 entradas lexicas verificadas, estudios fonologicos del dialecto y material audiotextual de entrevistas, series de television y obras de teatro kuwaities. El conjunto final consta de 2.570 pares de entrenamiento y 135 de validacion en formato ChatML.

La innovacion tecnica declarada no reside en la arquitectura, sino en la curaduria linguistica: el modelo aplica de forma explicita las reglas de sustitucion fonologica del kuwaiti (qaf a g, kaf a ch, yim a ya) y evita la contaminacion con otros dialectos arabes. Ademas, se entrena para generar narrativa broadcast continua sin acotaciones de escena, audio o direccion, lo que facilita su integracion directa en pipelines de lectura en estudio y sintesis de voz. No se especifican en la informacion disponible datos sobre volumen total de tokens de entrenamiento, composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en dialecto kuwaiti autentico, con reglas fonologicas y lexicas especificas.
- Redaccion de guiones de radio, television y teatro en estilo narrativo continuo, sin acotaciones de direccion.
- Produccion de prosa broadcast en voz de presentador o narrador, apta para lectura en estudio y TTS.
- Preservacion y documentacion de lexico y patrimonio cultural kuwaiti (maritimo, urbano y social).
- Conversacion multi-turno en formato ChatML.
- Soporte de arabe (kuwaiti) e ingles.
- Capacidades heredadas de Qwen2.5-14B-Instruct en generacion de texto general, si bien el ajuste esta orientado al dialecto.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Produccion de guiones de radio y television: el modelo genera narrativa broadcast continua en dialecto kuwaiti sin acotaciones, lista para que un locutor la lea directamente en estudio.
- Pipelines de sintesis de voz (TTS): al no incluir marcas de direccion ni corchetes, el texto generado se puede enviar sin postprocesado a un motor TTS para locuciones en kuwaiti.
- Preservacion del patrimonio linguistico: el modelo puede emplearse para documentar y ejemplificar lexico y fonologia kuwaities a partir de sus 2.368 entradas verificadas.
- Atencion al cliente en dialecto local: permite conversaciones multi-turno con usuarios kuwaities en su variedad linguistica, mejorando la naturalidad frente a un modelo generico de arabe estandar.
- Redaccion de ficcion y teatro costumbrista: util para guionistas que necesiten dialogos en kuwaiti autentico con marcadores lexicos y fonologicos correctos.
- Localizacion de contenidos para medios kuwaities: adaptacion de textos y promociones al registro oral y dialectal del pais.
- Investigacion en dialectologia arabe: como herramienta de generacion controlada de muestras en kuwaiti para estudios linguisticos, con la cautela de validar siempre las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 30 GB para los 14.770 millones de parametros; en cuantizacion Q8, en torno a 16 GB; en Q4, alrededor de 9-10 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para FP16; RTX 4090 (24 GB) para Q8; RTX 3090 o 4080 para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q5 en GPUs de 16-24 GB; Q8 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soportados segun los tags del repositorio), ademas de vLLM o TGI con los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lolo_Q8y_Dialect_v2 | 14.770 M (denso) | No disponible | Dialecto kuwaiti y narrativa broadcast | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen2.5-14B-Instruct | 14.770 M (denso) | 32.768 tokens (segun Qwen) | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| lolo_Q8y_Dialect_v3_31B | No disponible | No disponible | Dialecto kuwaiti sobre Gemma 4 31B | No disponible | Hugging Face (referenciado por el autor) |

La comparacion con Qwen2.5-14B-Instruct es directa porque es su modelo base: lolo_Q8y_Dialect_v2 hereda el tamano y la licencia, pero sustituye el ajuste generalista por uno especializado en kuwaiti, lo que puede degradar el rendimiento en tareas generales fuera de ese dominio. El modelo v3_31B de la misma familia se orienta a un tamano mayor sobre Gemma 4, aunque no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de desarrollo individual: el propio autor advierte que no es profesional y que el modelo esta en mejora continua, por lo que no cabe esperar un rendimiento perfecto.
- Riesgo de alucinacion: al ser un ajuste fino sobre un corpus pequeno (2.570 pares), puede inventar lexico o construcciones que suenen a kuwaiti pero no sean autenticas.
- Sesgo de dominio: el entrenamiento se centra en dialecto kuwaiti y narrativa broadcast; el rendimiento en arabe estandar, otros dialectos o tareas generales puede resentirse frente al modelo base.
- Longitud de contexto no documentada: no se confirma si se mantiene la ventana de 32.768 tokens de Qwen2.5-14B-Instruct tras el ajuste.
- Idiomas limitados a arabe (kuwaiti) e ingles; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-14B-Instruct y citar adecuadamente al autor.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que se recomienda evaluacion propia antes de usar en produccion.
- El repositorio ocupa 55,3 GB, lo que implica espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo relacionado de la familia: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v3_31B
