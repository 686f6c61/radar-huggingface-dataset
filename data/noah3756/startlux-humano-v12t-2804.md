# noah3756/StartLux-HUMANO-V12T-2804

## Resumen

StartLux-HUMANO-V12T-2804 es un adaptador LoRA publicado por el usuario noah3756 sobre el modelo base `startlux-models/StartLux-Decision-v1-2B`, un modelo de decision de 2.000 millones de parametros orientado a robotica. El adaptador esta especializado en la tarea `action-completion` dentro del dominio que el autor denomina "humano", es decir, prediccion o evaluacion de la finalizacion de acciones en secuencias de sensores.

El paquete corresponde al checkpoint 2804 de un proceso de entrenamiento V12T, seleccionado como evaluador final por el script `scripts/humano/start_v12t_services.sh`. Incluye el adaptador LoRA, su configuracion y dos ficheros de cabecera de scoring. Ocupa 0,1 GB en el repositorio y requiere descargar por separado el modelo base fijado a la revision `e6f8d5b4bedffa2df82bf3e11ff6eb7c7495b3c2`.

Su relevancia es limitada y muy especifica: no es un modelo de proposito general, sino un artefacto de investigacion reproducible para un protocolo de evaluacion concreto con cuatro frames, umbral 0,5 y preprocesado inverso del gateway. No hay descargas ni likes registrados, y la informacion publica es escasa, por lo que la mayoria de especificaciones estandar de una ficha de modelo no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer de decision; arquitectura interna del base no disponible |
| Parametros totales | No disponible (modelo base de 2B segun nombre; adaptador LoRA de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica que se preservan LICENSE y NOTICE originales del base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo `peft` que se aplica sobre `startlux-models/StartLux-Decision-v1-2B`. La model card no detalla la arquitectura del modelo base ni la del adaptador (rango, modulos objetivo, alpha). Si indica que el despliegue requiere el modelo base y la opcion `--merge-lora` del servidor `harness.evaluation.startlux_swift_server`.

El entrenamiento se realizo sobre el dataset `noah3756/HUMANO-Atomic-Skills-V12T`. La configuracion desplegada usa cuatro frames de entrada y la pregunta `action_completion/noul`, con un umbral de decision de 0,5 y el preprocesado inverso del gateway. No se documentan el numero de tokens, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. El checkpoint seleccionado es el 2804, elegido como evaluador final por el script de servicios V12T.

## Capacidades

- Evaluacion de finalizacion de acciones (`action-completion`) sobre secuencias de cuatro frames de sensores.
- Generacion de una puntuacion binaria o continua segun umbral 0,5 mediante dos cabeceras de scoring incluidas en el paquete.
- Prediccion/clasificacion en el dominio robotico etiquetado como "humano".
- Integracion con un servidor de inferencia especifico (`startlux_swift_server`) con fusion de LoRA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, codigo, matematicas, vision general ni multilingue.

## Casos de uso

- Investigacion en reconocimiento de acciones roboticas: el adaptador permite reproducir el protocolo de evaluacion V12T sobre el dataset HUMANO-Atomic-Skills para comparar checkpoints con el mismo umbral de 0,5.
- Deteccion de finalizacion de subtareas en pipelines de robotica: evaluar si una accion atomica ha concluido antes de pasar a la siguiente utilizando secuencias de cuatro frames.
- Reentrenamiento y ablation de LoRA: al estar separado el adaptador del modelo base, se puede reemplazar por otros checkpoints sin redistribuir el modelo de 2B.
- Reproduccion de resultados: el paquete incluye scripts de despliegue con rutas originales como trazabilidad (provenance) para replicar exactamente la configuracion del evaluador final.
- Monitorizacion en servidores de inferencia Swift: integrar el adaptador con `--merge-lora` en un endpoint de evaluacion con preprocesado inverso del gateway.
- Validacion de protocolo de sensores: servir como referencia para verificar la correccion del pipeline de datos y de la logica de scoring antes de desplegar modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint fue seleccionado como "final evaluator" por el script `scripts/humano/start_v12t_services.sh`, sin cifras de precision, recall ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 2B en precision 16 bits requiere del orden de 4-5 GB de VRAM, aunque no se confirma la cuantizacion soportada.
- GPU recomendadas: no disponibles; el modelo base de 2B es compatible con GPUs de consumo tipo RTX 3060/4090 segun el calculo anterior, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base (2B), aunque no documentado.
- Opciones de despliegue: el autor indica usar `harness.evaluation.startlux_swift_server` con `--merge-lora`, junto con las dependencias y el codigo de servicio originales. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StartLux-HUMANO-V12T-2804 | Adaptador LoRA sobre 2B | No disponible | Action-completion robotica | No disponible | Hugging Face (0 descargas) |
| startlux-models/StartLux-Decision-v1-2B | 2B | No disponible | Decision robotica | No disponible | Modelo base requerido |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos alternativos de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan licencia, idiomas, contexto, cuantizacion ni arquitectura del base.
- El adaptador no funciona de forma autonoma: requiere el modelo base fijado a la revision `e6f8d5b4bedffa2df82bf3e11ff6eb7c7495b3c2` y el codigo de servicio `harness.evaluation.startlux_swift_server`.
- La configuracion depende de parametros concretos (cuatro frames, pregunta `action_completion/noul`, umbral 0,5, preprocesado inverso del gateway); usarlo fuera de ese protocolo puede dar resultados invalidos.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado por el autor.
- Restricciones de licencia para uso comercial: desconocidas; se heredan las del modelo base y no se indica el tipo (posible riesgo legal en produccion).
- Estado de adopcion nulo (0 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia externa de robustez en produccion.
- Los scripts de despliegue se conservan con rutas originales por trazabilidad, por lo que pueden requerir adaptacion del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/noah3756/StartLux-HUMANO-V12T-2804
- Modelo base: https://huggingface.co/startlux-models/StartLux-Decision-v1-2B (revision `e6f8d5b4bedffa2df82bf3e11ff6eb7c7495b3c2`)
- Dataset de entrenamiento: https://huggingface.co/datasets/noah3756/HUMANO-Atomic-Skills-V12T
- Paper, blog, repositorio o demo: no disponibles.
