# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.5336.5336

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.5336.5336 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el conjunto de datos osunlp/early-experience (particion alfworld/), utilizado sin modificaciones. El modelo esta especializado en tareas de ALFWorld, el entorno de TextWorld con tareas domesticas en el que un agente debe ejecutar comandos textuales para completar objetivos (por ejemplo, colocar un objeto en un recipiente). La variante IL corresponde a imitation learning supervisado sobre filas experto de tipo estado -> accion.

El entrenamiento consistio en un SFT completo con LlamaFactory a partir de 21.335 filas experto, con un batch efectivo de 16, learning rate 1e-5, bf16, AdamW 8-bit paginado y longitud maxima de 4.096 tokens. El nombre del repositorio codifica el estado exacto del entrenamiento: etapa IL finalizada en el paso 5.336 de 5.336, lo que equivale a 4.00 epocas sobre las 21.335 filas.

Su relevancia es acotada pero clara: es un artefacto reproducible de investigacion que sirve como referencia de imitation learning para agentes en ALFWorld y como punto de partida para comparar con variantes de modelado implicito del mundo o self-reflection del mismo paper (Early Experience). No es un modelo generalista de proposito general, sino una politica entrenada para un benchmark concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni adaptadores) de Llama-3.2-3B-Instruct, un transformer decoder-only de aproximadamente 3.200 millones de parametros. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, semilla 0 y longitud maxima de 4.096 tokens.

Los datos provienen del dataset osunlp/early-experience (particion alfworld/), usado sin cambios: 21.335 filas experto de tipo estado -> accion. Con batch efectivo de 16, cuatro epocas completas suponen 5.336 pasos de optimizacion, que es exactamente el checkpoint publicado. La unica etapa de entrenamiento es imitation learning (IL); no se documentan etapas de RLHF, DPO ni self-reflection en esta variante. El nombre del modelo sigue la convencion `<benchmark>_<model>_<ARM>_bs<batch>_<LABEL>.<checkpoint step>.<scheduled steps>`, donde un par de numeros iguales indica etapa finalizada.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama-3.2-3B-Instruct.
- Ejecucion de acciones textuales en entornos ALFWorld: navegacion, manipulacion de objetos, apertura y cierre de recipientes, uso de aparatos, etc.
- Razonamiento de tipo estado -> accion en tareas domesticas multi-paso.
- Seguimiento de instrucciones del entorno en formato TextWorld.
- No se documenta soporte de tool calling ni function calling especifico mas alla del formato de acciones de ALFWorld.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al dataset en ingles de ALFWorld.

## Casos de uso

- Investigacion en imitation learning para agentes: sirve como linea base IL reproducible sobre ALFWorld para comparar con variantes de modelado implicito del mundo (83.6 en el paper) y self-reflection (85.9).
- Evaluacion de agentes en entornos TextWorld: permite medir tasas de exito en valid_seen y valid_unseen con protocolo estandar (3 episodios por juego, temperatura 0.4, top_p 1.0, 50 pasos).
- Generacion de datos sinteticos de trayectorias: usar el modelo como politica para producir rollouts y filtrar por exito en tareas domesticas.
- Destilacion o inicializacion de modelos mas pequenos: partir de este checkpoint para reducir coste de entrenamiento en tareas de manipulacion textual.
- Analisis de robustez y generalizacion: comparar rendimiento en valid_seen (65.0) frente a valid_unseen (56.5) para estudiar sobreajuste al conjunto de juegos visto.
- Reproduccion de resultados del paper Early Experience: replicar la Tabla 4 con el mismo modelo base y dataset, aislando el efecto del algoritmo de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card. Tasa de exito (%), 3 episodios por juego, temperatura 0.4, top_p 1.0, 50 pasos, media sobre juegos con intervalo de confianza al 95%.

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 juegos) | 65.0 (57.6-72.1) | 67.1 (59.3-75.0) |
| valid_unseen (134 juegos) | 56.5 (49.3-63.7) | 59.7 (51.5-67.9) |

Referencia del paper Early Experience (Tabla 4, Llama-3.2-3B, ALFWorld): imitation 78.1, implicit world modeling 83.6, self-reflection 85.9. El modelo aqui descrito queda por debajo de esas cifras, lo que sugiere diferencias en datos, hiperparametros o protocolo de evaluacion respecto al paper.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion 8-bit: alrededor de 3,5-4 GB de pesos; en 4-bit, alrededor de 2 GB.
- GPU recomendadas: A100, H100, L40S para evaluacion a gran escala; RTX 4090, RTX 3090, RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Para ALFWorld se suele integrar como politica dentro de un bucle de entorno.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (IL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B IL) | 3.212.749.824 | no disponible (entreno a 4.096) | 65.0 valid_seen / 56.5 valid_unseen | llama3.2 | Hugging Face, safetensors |
| Llama-3.2-3B-Instruct (base) | 3.212.749.824 | 128K (segun model card oficial) | no disponible | llama3.2 | Hugging Face |
| Variante implicit world modeling del paper | 3.212.749.824 | no disponible | 83.6 (paper) | no disponible | no disponible |
| Variante self-reflection del paper | 3.212.749.824 | no disponible | 85.9 (paper) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en ALFWorld; su rendimiento fuera de ese entorno no esta documentado y probablemente degrade el comportamiento conversacional general.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos de Llama-3.2-3B-Instruct y del dataset de ALFWorld.
- Riesgo de alucinacion: alto en contextos fuera de distribucion; en ALFWorld puede generar acciones invalidas o no reconocidas por el entorno.
- Limitaciones de idioma: el entrenamiento se limita a datos en ingles; no se documenta soporte multilingue.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requisitos de atribucion; revisar los terminos antes de uso en produccion.
- El checkpoint esta finalizado (5.336/5.336), pero el nombre del repositorio codifica el estado del entrenamiento; no hay garantia de que se publiquen actualizaciones.
- El rendimiento reportado (65.0 / 56.5) queda por debajo de las cifras del paper para el mismo modelo base, lo que aconseja no asumir equivalencia con los resultados publicados.
- No se documentan tecnicas de mitigacion de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.5336.5336
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Paper Early Experience: no disponible en la informacion proporcionada
- Repositorio LlamaFactory: no disponible en la informacion proporcionada
- Entorno ALFWorld: no disponible en la informacion proporcionada
