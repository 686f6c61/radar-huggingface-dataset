# NicholasHuiHK/ncm-iwsp-gpt1

## Resumen

NCM-iWSP-GPT1 es un modelo de investigacion publicado por Nicholas HuiHK que implementa un "Next-Concept Model" (NCM) con cuantizacion vectorial residual (residual VQ) y un mecanismo de empalme en el lado de la decodificacion (decode-side splice) para producir conversacion legible. No es un modelo de lenguaje causal al uso: el generador predice codigos residuales en un espacio vectorial cuantizado, y la respuesta legible se obtiene combinando esos codigos con un plan generado por un modelo externo (TinyLlama-1.1B-Chat) y una ventana decodificada de 512 tokens.

El modelo se entrenó o adaptó sobre registros de instruccion/respuesta de `databricks/databricks-dolly-15k`, empaquetados como ventanas de dialogo Usuario/Asistente. Su relevancia es principalmente academica: documenta una arquitectura alternativa a los transformers causales (prediccion de conceptos discretos con VQ residual de 23 niveles y codebook de 4096) y publica artefactos de inferencia congelados junto con un borrador de investigacion de 15 paginas.

El repositorio tiene un tamano de 1.0 GB, no registra descargas ni likes, y el autor advierte explicitamente que no reclama resultados estado del arte ni que el generador sea un chatbot causal. La licencia es CC BY-SA 3.0, lo que impone obligaciones de atribucion y share-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Model (NCM) con VQ residual; cuerpo generador de 12 capas, 768 dimensiones ocultas, 12 cabezas |
| Parametros totales | No disponible de forma explicita; checkpoint del generador `weights/latest.pt` de 618.727.406 bytes (~618 MB en precision de almacenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de decodificacion VQ); prefijo de fase 3 de 32 tokens |
| Tipos de cuantizacion | No disponible (artefactos PyTorch en punto flotante; no se publican variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | PyTorch (`.pt`): `weights/latest.pt`, `weights/prefix_level0.pt`, `weights/tokenizer.pt` |

Componentes adicionales del repositorio:

| Componente | Rol | Tamano (bytes) |
|---|---|---|
| `weights/latest.pt` | Generador ssunroll2 congelado | 618.727.406 |
| `weights/prefix_level0.pt` | Cabeza de prefijo (nivel 0) | 21.305.487 |
| `weights/tokenizer.pt` | Tokenizador VQ residual adaptado | 369.139.595 |

Detalles de arquitectura declarados por el autor:

| Item | Valor |
|---|---|
| VQ residual | 23 niveles cuadrados `[1, 4, ..., 484, 512]` |
| Celdas de rejilla | 4307 (`1²` a `22²`, y `512` en lugar de `23²`) |
| Tamano de codebook | 4096 |
| Pretokenizador | BPE byte-level de GPT-2 (`tiktoken` encoding `gpt2`), vocabulario ampliado a 50304 |
| `predict_level0` | `false` |
| Configuracion | `configs/target_phase3.yaml` |

## Arquitectura y entrenamiento

El modelo no sigue el paradigma de transformer causal con softmax sobre vocabulario. El generador NCM predice codigos en un espacio cuantizado vectorialmente de forma residual: 23 niveles con codebook de 4096 entradas cada uno, sobre una rejilla de 4307 celdas. El cuerpo generador tiene 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con una ventana de contexto de 512 tokens y un pretokenizador BPE byte-level de GPT-2 con vocabulario de 50304.

La ruta oficial de inferencia consta de cinco pasos: prediccion de la cabeza de prefijo del codigo residual mas grueso a partir del prefijo del encoder congelado; generacion congelada `ssunroll2` de los codigos residuales posteriores; decodificacion VQ de una ventana de 512 tokens; empalme en el lado de la decodificacion de la apertura oficial del asistente, un plan generado por TinyLlama-1.1B-Chat congelado, token de fin de texto y pad; y aplicacion de `slice_reply` sobre la ventana empalmada. Los codigos residuales no se reescriben y el arbol de trabajo oficial no se modifica.

El entrenamiento o adaptacion se realizo sobre registros de instruccion/respuesta de `databricks/databricks-dolly-15k`, empaquetados como ventanas de dialogo Usuario/Asistente con `<|endoftext|>` como cierre de turno. Las ventanas empaquetadas no se distribuyen en el repositorio. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. El planificador TinyLlama no forma parte de los pesos publicados y debe descargarse por separado.

## Capacidades

- Generacion de texto en ingles mediante la ruta oficial de inferencia con empalme en decodificacion; no es continuacion causal token a token del generador NCM.
- Conversacion de un turno verificada por el autor con el prompt `How are you?`, que devolvio: "I am doing well, thank you. How about you? i am doing well too." (el autor senala que la `i` minuscula fue generada).
- Prediccion de codigos residuales en espacio VQ mediante cabeza de prefijo y generador `ssunroll2`.
- Decodificacion de ventanas de 512 tokens a traves del tokenizador VQ residual adaptado.
- Integracion con un planificador externo (TinyLlama-1.1B-Chat) para estructurar la respuesta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se documentan modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion sobre modelos de conceptos discretos: el repositorio permite reproducir la ruta oficial de inferencia (cabeza de prefijo, `ssunroll2`, decodificacion VQ y empalme) para estudiar alternativas a la prediccion causal sobre vocabulario. Es adecuado porque publica checkpoints congelados con hashes SHA256 y el codigo de inferencia en el commit `118865e15fcb83779fdc212b4ad8c87a43bac4d7`.
- Analisis de cuantizacion vectorial residual: los 23 niveles y el codebook de 4096 permiten experimentar con representaciones jerarquicas de conceptos y medir el efecto de cada nivel en la reconstruccion de texto.
- Estudio de empalme en decodificacion (decode-side splice): el codigo en `inference/` permite analizar como se combina una ventana VQ con un plan de TinyLlama y un `slice_reply`, util para investigar tecnicas hibridas de generacion.
- Reproduccion academica de resultados: el borrador de 15 paginas (`paper/main.pdf`) y su traduccion al chino tradicional (`paper/main-zh.pdf`) documentan la metodologia, lo que facilita la replicacion en entornos de investigacion.
- Evaluacion comparativa de planificadores: al requerir TinyLlama-1.1B-Chat como planificador externo, el modelo sirve para medir como distintos planificadores afectan a la legibilidad de la salida empalmada.
- Docencia y divulgacion: como ejemplo didactico de arquitectura no causal con VQ residual, el modelo y su codigo permiten ilustrar diferencias frente a transformers causales en un entorno controlado (temperatura 0, top-k 0, top-p 1, seed 0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que la model card no reclama puntuaciones estado del arte de chatbot. El unico resultado reportado es cualitativo: la respuesta a `How are you?` el 28 de noviembre de 2026 a las 16:49 (Asia/Hong_Kong).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos publicados suman aproximadamente 1,01 GB (618,7 MB + 21,3 MB + 369,1 MB) en almacenamiento, a lo que se anade el planificador TinyLlama-1.1B-Chat descargado por separado.
- GPU recomendadas: no se especifican modelos concretos. El autor indica que se recomienda GPU y que la primera carga puede tardar aproximadamente un minuto.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el flag `--device` admite `cuda` o `cpu`.
- Opciones de despliegue: inferencia mediante PyTorch con los scripts `official_chat.sh` (Linux/macOS), `official_chat.cmd` (Windows) y `inference/chat_lmsplice.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de la misma categoria (modelos pequenos de chat en ingles).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NCM-iWSP-GPT1 | Cuerpo 12 capas / 768 ocultas / 12 cabezas; checkpoints de ~1 GB en total | 512 tokens | CC BY-SA 3.0 | Hugging Face + GitHub | Requiere planificador TinyLlama externo; no es causal |
| TinyLlama-1.1B-Chat-v1.0 | ~1,1 B | 2048 tokens (tipico de la familia) | Apache 2.0 (segun repositorio oficial) | Hugging Face | Planificador usado por NCM-iWSP-GPT1; modelo causal estandar |
| NCM-GPT1 | No disponible | No disponible | No disponible | No incluido en este repositorio | El autor indica que este repositorio no es NCM-GPT1 y no publica sus artefactos |

## Limitaciones y advertencias

- El generador NCM no es un modelo de chat causal: la conversacion legible depende de la ruta de empalme en decodificacion y de un planificador externo (TinyLlama), no de continuacion token a token.
- El autor advierte que no se reclama estado del arte en puntuaciones de chatbot; no hay benchmarks publicados.
- Solo se declara soporte de ingles; no hay capacidades multilingues documentadas.
- La ventana de contexto es de 512 tokens, muy inferior a la de modelos contemporaneos, lo que limita conversaciones largas y documentos extensos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de investigacion sin evaluacion publica, no hay garantias de fidelidad factual.
- Sesgos conocidos: no documentados; el entrenamiento se basa en `databricks/databricks-dolly-15k`, cuyos sesgos no se analizan en la model card.
- Restricciones de licencia: CC BY-SA 3.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la redistribucion.
- Los pesos de TinyLlama no se incluyen en el repositorio; es obligatorio descargarlos del repositorio oficial y respetar su licencia.
- Las ventanas empaquetadas de Dolly y los datasets de entrenamiento de fase 3 no se publican, lo que dificulta la replicacion completa del entrenamiento.
- El repositorio no registra descargas ni likes y el borrador no tiene identificador arXiv asignado, lo que limita la validacion por pares.
- El codigo de inferencia se tomo de un commit concreto (`118865e15fcb83779fdc212b4ad8c87a43bac4d7`); cambios posteriores en el repositorio GitHub pueden no estar reflejados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NicholasHuiHK/ncm-iwsp-gpt1
- Repositorio GitHub del autor: https://github.com/nicholashui/ncm-iwsp-gpt1
- Planificador TinyLlama-1.1B-Chat-v1.0: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Borrador de investigacion (PDF, en el repositorio): `paper/main.pdf`
- Traduccion al chino tradicional (PDF, en el repositorio): `paper/main-zh.pdf`
