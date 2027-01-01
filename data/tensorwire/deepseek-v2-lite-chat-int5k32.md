# tensorwire/DeepSeek-V2-Lite-Chat-int5k32

## Resumen

DeepSeek-V2-Lite-Chat-int5k32 es una cuantizacion a 5 bits del modelo conversacional deepseek-ai/DeepSeek-V2-Lite-Chat, publicada por el usuario tensorwire. El modelo original lo desarrollo DeepSeek con arquitectura MoE (mixture of experts) y esta orientado a generacion de texto y conversacion multi-turno. La cuantizacion reduce el numero de bits por peso a formato int5k32, con 5.5 bits efectivos por parametro, lo que deja un repositorio de 11.34 GB repartido en un fichero por capa (L00000.safetensors a L00026.safetensors) mas skeleton.safetensors para embeddings y cabezal de salida.

Su relevancia es acotada: los ficheros son de uso exclusivo con el motor propietario Tensorwire, no son GGUF y ni transformers ni vLLM pueden cargar este layout como modelo. No se han publicado resultados de benchmarks ni metadatos de idiomas en la informacion disponible, y el recuento de parametros no aparece verificado. Por tanto, la ficha se centra en las caracteristicas del formato y en las advertencias derivadas de la cuantizacion y de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v2 (MoE, segun el tag del modelo base); numeor de capas: 27 ficheros de capa |
| Parametros totales | no disponible (recuento del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5 bits, 5.5 bits por peso), FP16 para embeddings y norms |
| Idiomas soportados | no disponible |
| Licencia | other (DeepSeek Model License, con restricciones del Anexo A y parrafo 5) |
| Formato de pesos | safetensors por capa (layout custom de Tensorwire), mas chain-freeze.json, model.safetensors.index.json y MANIFEST.md5 |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V2-Lite-Chat, un transformer del tipo deepseek_v2 con mezcla de expertos segun los tags del repositorio. La cuantizacion transforma las capas lineales, los expertos, el router y el cabezal de salida a int5k32: cada fila de una matriz de pesos se divide en grupos de 256 pesos, cada grupo en 8 bloques de 32, y cada bloque lleva una escala y un minimo de 6 bits con dos factores FP16 por grupo. El resultado son 5.5 bits por peso, con 6909 tensores almacenados en int5k32 (10.68 GB) y 83 ilo los FP16 (0.42 GB). La estructura de bloques sigue la de Q5_K de llama.cpp, pero el orden de los bytes es propio de Tensorwire.

El autor tambien modifica el layout de atencion: corta las matrices q_proj, kv_a_proj_with_mqa y kv_b_proj en partes (la mayoria una por cada head de atencion, con nombres que empiezan por self_attn.heads.), multiplica las partes de q_proj por una constante fija para compensar el distinto factor de division de las puntuaciones de atencion en su motor, transpone una parte de kv_b_proj y reordena filas de las partes de posicion. Ademas convierte los tensores FP16 desde BF16, con perdida de bits en valores muy pequenos. No se aportan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. El modelo de origen se referencia en la revision 85864749cd611b4353ce1decdb286193298f64c7.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo: heredados del modelo base, sin datos verificados en esta ficha.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales: no disponibles; no se documentan modo thinking, vision ni audio.

## Casos de uso

- Evaluacion interna de cuantizacion: comparar las respuestas del modelo int5k32 frente al DeepSeek-V2-Lite-Chat original para medir la perdida de calidad introducida por los 5 bits y por la conversion de BF16 a FP16.
- Despliegue con el motor Tensorwire en entornos que ya lo utilicen: el modelo solo es cargable con ese runtime, por lo que encaja en pipelines existentes de esa plataforma.
- Prototipado de chat conversacional en local: el repositorio ocupa 11.34 GB y se reparte en un fichero por capa, lo que facilita cargas parciales y pruebas de memoria en equipos con VRAM limitada, siempre que se disponga del motor.
- Integracion en flujos de evaluacion reproducibles: MANIFEST.md5 permite verificar la integridad de los ficheros antes de cargarlos en pruebas automatizadas.
- Experimentos de cuantizacion y formatos de bloques: la estructura en grupos de 256 y bloques de 32 con escalas y minimos de 6 bits es util para estudios comparativos frente a Q5_K de llama.cpp.
- Uso como referencia de layout: chain-freeze.json documenta formato, origen y forma de cada tensor, lo que sirve para construir lectores o convertidores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica ademas que las puntuaciones de la tarjeta original corresponden a los pesos originales en el software de DeepSeek, no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El unico dato de tamano es el repositorio, 11.34 GB (10.68 GB en int5k32 y 0.42 GB en FP16).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es un fichero GGUF y ni transformers ni vLLM pueden cargar este layout; para esos programas hay que usar el repositorio original deepseek-ai/DeepSeek-V2-Lite-Chat.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano del repo | Contexto | Licencia | Cargable en transformers/vLLM |
|---|---|---|---|---|---|
| tensorwire/DeepSeek-V2-Lite-Chat-int5k32 | int5k32 (5.5 bits/peso) | 11.34 GB | no disponible | DeepSeek Model License | no |
| deepseek-ai/DeepSeek-V2-Lite-Chat (original) | BF16/FP16 | no disponible | no disponible | DeepSeek Model License | si |
| GGUF Q5_K de DeepSeek-V2-Lite-Chat | Q5_K | no disponible | no disponible | DeepSeek Model License | si, via llama.cpp |

No se dispone de datos de parametros, contexto ni rendimiento en la informacion proporcionada para completar la comparativa con cifras.

## Limitaciones y advertencias

- Los pesos de 5 bits son aproximados: las respuestas pueden diferir de las del modelo original.
- La conversion de BF16 a FP16 elimina bits en valores muy pequenos.
- config.json hace referencia a dos ficheros Python del repositorio original que no se incluyen y que el motor Tensorwire no utiliza.
- Los ficheros solo funcionan con el motor Tensorwire; no hay soporte en transformers, vLLM ni llama.cpp.
- No se han publicado benchmarks de esta version cuantizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucionacion: aplican las advertencias de la model card original, no detalladas aqui.
- Restricciones de licencia: DeepSeek Model License, parrafo 5 y restricciones del Anexo A obligan a cualquiera que use o redistribuya el modelo o una copia modificada.
- Esta cuantizacion es trabajo de Tensorwire y no ha sido revisada por DeepSeek.
- Recuento de parametros sin verificar: no debe inferirse el tamano del modelo ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/DeepSeek-V2-Lite-Chat-int5k32
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat
- Revision del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat/tree/85864749cd611b4353ce1decdb286193298f64c7
- Licencia: https://huggingface.co/tensorwire/DeepSeek-V2-Lite-Chat-int5k32/blob/main/LICENSE
