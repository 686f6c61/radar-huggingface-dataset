# SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.68bpw

## Resumen

Qwen4-35B-A3B-EXL3-8.68bpw es una conversion cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. Se trata de una variante de pesos con precision reducida mediante EXL3 (una tecnica de cuantizacion calibrada por capas) que mantiene la configuracion nativa del modelo original: arquitectura Mixture-of-Experts con 40.795.777.683 parametros totales, contexto nativo de 1.048.576 tokens y un cache Q8 entero. El objetivo es reducir el peso en disco y en memoria respecto al checkpoint BF16 original sin reentrenar ni modificar el comportamiento del modelo.

La relevancia de esta publicacion es practica: empaqueta un modelo MoE de gran contexto en 64 ficheros safetensors que suman 81.607.947.944 bytes (81,61 GB), con los expertos enrutados a 8.0 bpw (8.039 bpw almacenados) y el resto de tensores de texto en su precision de origen. El autor no aporta benchmarks de calidad ni de memoria para esta release, por lo que su evaluacion queda en manos de quien la despliegue.

Se distribuye bajo licencia Apache 2.0, igual que el modelo base, y esta pensada para cargarse con un loader EXL3 que soporte MoE de Qwen4 y streaming desde disco de la tabla Engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con tabla Engram, vision y MTP |
| Parametros totales | 40.795.777.683 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens totales en una peticion de texto en esta release |
| Tipos de cuantizacion | EXL3 calibrada, 8.681 bpw efectivos (expertos enrutados a 8.0 bpw antes de escalas, 8.039 bpw almacenados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 ficheros, 81,61 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Qwen con 40.795.777.683 parametros totales, repartidos en 40 capas objetivo con 256 expertos enrutados cada una. Incluye ademas componentes especiales: una tabla Engram en BF16 original, pesos de vision y un modulo MTP (multi-token prediction). La configuracion nativa de contexto es de 1.048.576 tokens con RoPE sin modificar.

Esta release no aplica entrenamiento adicional ni ediciones de comportamiento: es una conversion de precision calibrada con EXL3. Los expertos enrutados se almacenan a 8.0 bpw (8.039 bpw con escalas), mientras que el resto de tensores de texto (atencion, cabeza de salida y demas) conservan la precision del checkpoint fuente. La tabla Engram se mantiene en BF16 original y un loader compatible puede leer sus 128 tensores desde NVMe bajo demanda. Vision y MTP conservan los pesos originales. El autor no documenta el dataset de calibracion ni el proceso de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y respuesta en contexto largo: la configuracion nativa admite hasta 1.048.576 tokens, con 262.144 tokens totales por peticion de texto en esta release.
- Procesamiento de vision: el checkpoint incluye pesos de vision a precision original.
- Prediccion multi-token (MTP): modulo incluido con pesos originales.
- Tabla Engram para recuperacion de conocimiento con streaming desde disco.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens por peticion en esta release, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, sin trocear el contexto.
- Asistentes conversacionales de dominio: el pipeline conversational y la ventana amplia permiten mantener historiales largos de atencion al cliente con trazabilidad completa de la conversacion.
- Procesamiento de imagenes combinado con texto: los pesos de vision a precision original permiten tareas de descripcion, extraccion de informacion o respuesta sobre documentos escaneados.
- Despliegue en servidores con VRAM limitada: al reducir los expertos a 8 bpw, el peso en disco baja a 81,61 GB, lo que facilita su alojamiento en nodos con menos memoria que el checkpoint BF16 equivalente.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de EXL3 a 8.68 bpw en un MoE de 40.000 millones de parametros, comparando contra el modelo base.
- Recuperacion aumentada con Engram: el streaming de la tabla Engram desde NVMe permite separar el conocimiento recuperable del resto de pesos y gestionar memoria de forma dinamica.
- Generacion de codigo y tareas tecnicas: no hay datos especificos de rendimiento en codigo para esta release; el uso es viable pero requiere evaluacion previa por parte del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se evaluaron el ajuste en memoria, la longitud de contexto ni la calidad de esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el payload de pesos es de 81,61 GB y el autor no documento el ajuste en memoria.
- El cache de atencion es Q8 entero, lo que reduce el coste de KV cache frente a precisiones mayores, aunque no se publican cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del payload y la ausencia de datos de ajuste impiden afirmarlo.
- Opciones de despliegue: requiere un loader EXL3 que soporte Qwen4 MoE y streaming de la tabla Engram desde disco; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8.68bpw | 40.795.777.683 | 1.048.576 nativo; 262.144 por peticion | EXL3 8.68 bpw | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 40.795.777.683 | 1.048.576 nativo | BF16 | Apache 2.0 | Hugging Face |
| Otras conversiones cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el checkpoint original Qwen4-35B-A3B, del que esta release hereda arquitectura, contexto y licencia, y del que difiere unicamente en la precision de los pesos.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 8.68 bpw puede introducir degradacion de calidad respecto al BF16 original; el autor no publica evaluaciones que la cuantifiquen.
- El autor declara explicitamente que no se evaluaron el ajuste en memoria, la longitud de contexto ni la calidad de esta release.
- El contexto efectivo por peticion de texto se limita a 262.144 tokens, aunque la configuracion nativa admita 1.048.576.
- El modelo requiere un loader EXL3 especifico con soporte de MoE de Qwen4 y streaming de Engram desde NVMe; no es cargable con herramientas estandar sin ese soporte.
- El streaming de la tabla Engram desde disco introduce dependencia de almacenamiento NVMe y puede afectar a la latencia.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de esta conversion.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones de atribucion de la licencia y a la model card del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.68bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fuente concreto: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.68bpw/blob/main/LICENSE
