# zafrem/tnscope-ja

## Resumen

tnscope-ja es un clasificador de texto en japones desarrollado por zafrem como segunda etapa del sistema tnscope de moderacion de contenido. Se obtiene mediante fine-tuning del modelo base tohoku-nlp/bert-base-japanese-v3, un BERT con 111 millones de parametros orientado a japones, y se publica en formato transformers, safetensors y ONNX bajo licencia openrail++.

La funcion del modelo es actuar como filtro barato de primera pasada que marca textos sospechosos para revision humana, sin decidir por si mismo el bloqueo. Las etiquetas que predice se orientan a difamacion y lenguaje de odio, aunque por la naturaleza de los datos de entrenamiento tambien marca insultos y blasfemias genericas.

Su relevancia practica es acotada pero concreta: ocupa unos 0,6 GB de repositorio, funciona sobre un backbone BERT estandar y se integra via `pip install "tnscope[hf]"`. Es una pieza de un pipeline mas amplio (tnscope), no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parametros totales | 111.208.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base clasico, no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | japones (ja) |
| Licencia | openrail++ |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de tohoku-nlp/bert-base-japanese-v3, un BERT base para japones, y se ajusta como clasificador de secuencia para la tarea de text-classification. El autor no detalla en la model card la cabeza de clasificacion, el numero de etiquetas ni la estrategia de pooling, por lo que esos datos no estan disponibles.

En cuanto a los datos, la model card enumera cuatro fuentes publicas: LLM-jp Toxicity (CC BY 4.0), inspection-ai (Apache-2.0), expresiones de casos judiciales (CC BY 4.0) y TextDetox Japanese (OpenRAIL++). Los conjuntos de test nunca se usaron ni para entrenar ni para elegir ajustes. El autor advierte que las etiquetas de los datos publicos son mas amplias que el objetivo de tnscope (difamacion y odio), lo que explica que el clasificador marque tambien blasfemias genericas. No se documenta uso de RLHF, DPO ni innovaciones como decodificacion especulativa, al tratarse de un clasificador encoder, no de un generador.

## Capacidades

- Clasificacion de texto en japones para moderacion de contenido.
- Deteccion de difamacion y lenguaje de odio, objetivo declarado de tnscope.
- Marcado no deseado de insultos, blasfemias y lenguaje soez por contaminacion de etiquetas del dataset.
- Integracion como filtro de primera pasada que envia contenido a revision humana.
- Instalacion y uso via el paquete `tnscope` (`pip install "tnscope[hf]"`).
- Despliegue compatible con endpoints, segun los tags del Hub.
- Distribucion en dos formatos (transformers/safetensors y ONNX) para inferencia con o sin PyTorch.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un clasificador encoder, no un modelo generativo.

## Casos de uso

- Moderacion previa en foros y comunidades japonesas: el modelo clasifica cada publicacion y solo eleva a revision humana las que superan un umbral, reduciendo el coste frente a revisar todo el volumen.
- Triaje de comentarios en plataformas de noticias: filtro rapido con un BERT de 111 M de parametros que escala a cientos de peticiones por segundo en CPU, adecuado para picos de trafico.
- Senalizacion de contenido en sistemas UGC: uso como primera barrera que alimenta colas de revision, descartando textos claramente inofensivos.
- Prototipado de pipelines de moderacion: al ser ligero y de licencia openrail++, permite validar umbrales y metricas antes de invertir en modelos mayores.
- Investigacion sobre deteccion de toxicidad en japones: punto de partida reproducible sobre el backbone de Tohoku NLP con datasets publicos documentados.
- Integracion en sistemas de chat moderado: clasifica mensajes en tiempo real y marca solo los ambiguos, dejando al humano la decision final.
- Analisis retrospectivo de corpus ya almacenados: scoring por lotes de archivos historicos para estimar prevalencia de difamacion y odio sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se guardaron resultados con el modelo. Menciona un conjunto `gold_test` generado por IA y sin revision de hablantes nativos, pero no aporta cifras; el autor advierte ademas que las metricas procederian de una unica ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,25 GB para los pesos, con ~0,35 GB adicionales para buffers y activaciones en lotes pequenos; en FP32, aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como RTX 3050 o superiores; tambien ejecuta en CPU sin problema por el tamano del modelo.
- Cabe en GPU de consumo: si, ampliamente, en cualquier RTX o en CPU.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime para la variante ONNX, y en su pipeline nativo via `tnscope`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tnscope-ja | 111,2 M | no disponible | Clasificacion de toxicidad en japones | openrail++ | Hugging Face y paquete tnscope |
| tohoku-nlp/bert-base-japanese-v3 | 111,2 M | no disponible | Modelo base japones (masked LM) | no especificada en la informacion disponible | Hugging Face |
| TextDetox Japanese | no disponible | no disponible | Dataset de toxicidad japones | OpenRAIL++ | Usado como fuente de entrenamiento |
| Modelos de toxicidad multilingues genericos | no disponible | no disponible | Toxicidad multilingue | variable | no disponible |

El modelo base tohoku-nlp/bert-base-japanese-v3 es el comparison directo en arquitectura y tamano, pero no es un clasificador de toxicidad; tnscope-ja anade la cabeza de clasificacion especifica. No se dispone de cifras de benchmarks para comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- El autor declara que el modelo se equivoca en ambas direcciones, especialmente en textos cortos o ambiguos.
- Las etiquetas del entrenamiento son mas amplias que el objetivo de tnscope, por lo que marca insultos y blasfemias que no son difamacion ni odio.
- No debe usarse como unica base para tomar acciones contra una persona.
- No esta diseñado para bloquear contenido, solo para senalar y pasar a revision humana.
- Las metricas publicadas no existen; cualquier umbral debe calibrarse sobre datos propios.
- El `gold_test` referido es generado por IA y no revisado por hablantes nativos, lo que limita su fiabilidad como referencia.
- Solo soporta japones.
- La licencia openrail++ impone restricciones de uso responsables; conviene revisarla antes de un despliegue comercial.
- Sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zafrem/tnscope-ja
- Repositorio tnscope: https://github.com/zafrem/tnscope
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Datasets de entrenamiento citados: LLM-jp Toxicity (CC BY 4.0), inspection-ai (Apache-2.0), expresiones de casos judiciales (CC BY 4.0), TextDetox Japanese (OpenRAIL++); enlaces concretos no disponibles en la informacion proporcionada.
- Paper, blog y demos: no disponibles en la informacion proporcionada.
