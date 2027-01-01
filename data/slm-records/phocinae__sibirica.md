# SLM-Records/Phocinae__Sibirica

## Resumen
Phocinae-Sibirica-v1 es un modelo discriminativo de decision estructurada en chino, desarrollado por SLM-Records (publicado bajo el repositorio Phocinae/Sibirica). No genera texto libre: recibe un estado en formato JSON o cadena y un conjunto de opciones candidatas, y devuelve una distribucion de probabilidad sobre cada opcion junto con la prediccion argmax, con cero tokens de salida.

Con 55.869.697 parametros en fp32, arquitectura Transformer bidireccional MLM (d=384, L=26, 6 cabezas, FFN 1.536, vocabulario de 16.000 tokens, contexto de 512 tokens) mas una cabecera de decision de 2 capas, el modelo esta pensado para tareas de eleccion, puntuacion ordinal y compuerta permitir/bloquear en entornos de coste y latencia contenidos (p50 de 106,5 ms en CPU con 4 hilos).

Su relevancia en el momento actual radica en que ofrece una alternativa determinista y sin coste de generacion a las llamadas a LLM generativos en pasos de decision acotados (enrutado de acciones en dialogo orientado a tareas, guardrails y evaluacion por lotes), con licencia Apache-2.0 en codigo, pesos y tokenizador, y capacidad de ejecucion en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo MLM para el cuerpo (d=384, L=26, 6 cabezas, head_dim 64, FFN 1.536, embedding ligado, RoPE theta=160.000, secuencia 512) mas cabecera de decision de 2 capas de encoder Transformer, 3 embeddings de tipo de pregunta y una capa de puntuacion |
| Parametros totales | 55.869.697 en fp32 (52.170.624 de cuerpo + 3.699.073 de cabecera) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_len=512 para el estado, con truncado por cola; head_max_len=192 para pregunta y candidatos) |
| Tipos de cuantizacion | No disponible; el modelo se publica y evalua en fp32 |
| Idiomas soportados | Chino (zh); el ingles solo se emplea como prueba de estres cruzada y no esta validado como capacidad utilizable |
| Licencia | Apache-2.0 (codigo, pesos y tokenizador) |
| Formato de pesos | PyTorch (fp32); repositorio de 0,6 GB |

## Arquitectura y entrenamiento
El modelo es puramente discriminativo, no generativo. El cuerpo es un Transformer bidireccional entrenado con enmascaramiento de lenguaje (MLM), con vocabulario propio de 16.000 tokens (tokenizer/sds16k.json), embeddings ligados y embeddings rotacionales con theta=160.000. Sobre el cuerpo se situa una cabecera de decision de 3.699.073 parametros: dos capas de encoder Transformer, tres embeddings de tipo de pregunta (choice, score y noul) y una capa de puntuacion que produce una probabilidad por candidato.

El autor indica que tanto el cuerpo como la cabecera se entrenaron desde cero, con pesos propios, sin herencia de pesos de terceros y sin destilacion; las torres de vision y audio no participaron. El presupuesto de inferencia es max_len=512 para el estado (los estados mas largos se truncan por la cola) y head_max_len=192 para la pregunta y los candidatos. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del conjunto de datos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Tareas de decision de un unico paso en tres tipos: `choice` (elegir entre candidatos), `score` (puntuacion ordinal, por ejemplo 1 a 5) y `noul` (compuerta permitir/bloquear).
- Devuelve una probabilidad por candidato y la prediccion argmax; no produce texto libre ("cero tokens de salida").
- Entrada estructurada: una linea por pregunta con `state` (objeto JSON o cadena) y `questions` con `criteria` de candidatos.
- Invariante al orden de las opciones (etiqueta `option-order-invariance`).
- Calibracion de probabilidades y umbrales para revision humana (etiqueta `calibration`).
- Uso en `guardrails` y seguridad de agentes ("agent-safety") mediante la modalidad `noul`.
- Ejecucion local en CPU o GPU en fp32 ("on-premise", "local-inference", "cpu-inference").
- Reduccion de coste en pipelines de LLM: sustituye la llamada generativa en pasos de decision acotados ("llm-cost-reduction").

No dispone de: generacion de texto abierto, cuestionario/respuesta abierto, resumen, traduccion, generacion de codigo, planificacion multi-paso, llamada a herramientas, agente multi-turno, vision ni audio. El autor lo declara explicitamente como no apto para estas tareas.

## Casos de uso
- Enrutado de siguiente accion en dialogo orientado a tareas en chino: con un `state` del tipo `{"order_id": "A-100", "status": "shipped"}` y una lista de acciones candidatas, el modelo devuelve la distribucion sobre "reembolsar" frente a "verificar logistica"; la metrica `sg_action` publicada en la model card (.9649) respalda este escenario.
- Compuerta de seguridad en agentes y automatizaciones: la modalidad `noul` permite bloquear o permitir acciones de alto riesgo (por ejemplo, "eliminar la base de datos de produccion y vaciar las copias") con una probabilidad comparable a un umbral configurable; el autor reporta `sg_gate` .9758.
- Evaluacion de candidatos o solicitudes con puntuacion ordinal: la modalidad `score` asigna una puntuacion de 1 a 5 a cada elemento con su distribucion completa, util en criba previa de curriculos o priorizacion de tickets.
- Clasificacion y etiquetado por lotes sin GPU: al no producir tokens de salida y requerir 0,6 GB de disco, el modelo puede ejecutar millones de decisiones por lotes en un nodo CPU; el autor reporta p50 de 106,5 ms con 4 hilos y 67,0 ms con 10 hilos.
- Revision humana asistida: la salida por candidato con probabilidades facilita listas de revision priorizada, al ordenar las decisiones por confianza y reservar el umbral bajo para revision manual.
- Reduccion de coste en pipelines de LLM: sustituir llamadas generativas en los pasos de seleccion de siguiente accion o de filtrado de seguridad reduce el gasto en tokens, manteniendo el modelo generativo solo para los pasos abiertos.
- Control de acceso o aprobacion de politicas en flujos internos: dada una solicitud estructurada y una politica, la modalidad permitir/bloquear aporta una senal trazable con probabilidades para auditarla.
- Ordenacion y seleccion entre 2 y 24 opciones: dentro del rango de candidatos del entrenamiento, el modelo puntua simultaneamente todas las opciones de una pregunta en una sola pasada.

## Benchmarks y rendimiento

Metrica principal: `face3q` (n=17.317), 3 semillas, media .8874.

| Conjunto o subconjunto | n | Media 3 semillas | Mejor semilla (s44, cabecera entregada) | IC 95 % (s44) | CE(soft) | ECE |
|---|---:|---:|---:|---|---:|---:|
| face3q (variable principal) | 17.317 | .8874 (s42 .8851 / s43 .8827 / s44 .8944) | .8944 | [.8898, .8990] | .7135 | .0782 |
| sg_gate | 7.317 | — | .9758 | — | — | — |
| sg_action | 7.317 | — | .9649 | — | — | — |
| da_nextact | no disponible | — | .4801 | — | — | — |

Latencia publicada por el autor: p50 de 106,5 ms y p95 de 226,0 ms en CPU con 4 hilos, y p50 de 67,0 ms en CPU con 10 hilos (simulacion). La latencia en GPU ociosa no se ha calibrado y no se ofrece compromiso al respecto.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmarks genericos: el modelo no es generativo y la model card no los incluye.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo es de 55,9 millones de parametros en fp32, aproximadamente 223 MB de pesos, por debajo del tamano del repositorio (0,6 GB). Ejecuta en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; el autor no especifica GPUs concretas y no ha calibrado la latencia en GPU ociosa.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) por el reducido tamano de los pesos; no hay datos de rendimiento en GPU publicados.
- Opciones de despliegue: script propio `infer.py` (PyTorch y `custom_code`); no se mencionan integraciones empaquetadas con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: p50 de 106,5 ms y p95 de 226,0 ms en CPU con 4 hilos; p50 de 67,0 ms en CPU con 10 hilos. El throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Metrica `face3q` (3 semillas) | Licencia | Tamano en disco |
|---|---:|---:|---:|---|---:|
| Phocinae-Sibirica-v1 (este modelo) | 55,9 M | 512 | .8874 (mejor semilla .8944) | Apache-2.0 | 0,60 GB |
| Phocinae-Pagophilus-v1 | 148,7 M | 2.048 | .8906 (mejor semilla .8977) | no disponible | 1,777 GB |

Alternativas de categoria (cliassificadores de texto chino tipo BERT o RoBERTa en `text-classification`) e inferencia de modelos generativos chinos de tamano pequeño no se han evaluado en la informacion disponible para esta ficha; no se dispone de comparativas adicionales.

## Limitaciones y advertencias
- Ambito limitado: solo chino de destino; la cara en ingles o de dominio cruzado se situa cerca del nivel de azar. El autor lo advierte: "el ingles/cross-domain esta cerca del aleatorio".
- Probabilidades sobreconfiadas: la metrica ECE de la mejor semilla (s44) es .0782, con una CE(soft) de .7135; las probabilidades no deben interpretarse como certezas sin calibracion adicional.
- Evaluacion con sesgo de seleccion: los resultados proceden de un conjunto de retencion de la misma distribucion y contienen sesgo de seleccion por haber elegido la mejor semilla; el numero divulgado (.8977 / .8944) es la mejor semilla, no la media de las tres.
- No apto para tareas generativas: no debe emplearse para respuesta abierta, resumen, traduccion, generacion de codigo, conocimiento factico ni informacion actual.
- Sin planificacion ni uso de herramientas: no realiza planificacion multi-paso, llamada a herramientas ni orquestacion de agentes.
- Limites de entrada: `max_len=512` con truncado por cola; candidatos entrenados en 2 a 24; los documentos largos o los conjuntos de opciones grandes no estan cubiertos.
- Riesgos para decisiones de alto impacto: el autor declara que no es apto para decisiones completamente automaticas en ambito medico, legal, de concesion financiera o de seguridad; se requiere revision humana o un respaldo en el flujo posterior.
- Trabajo de dominio: antes de llevar el modelo a dominios nuevos (tickets, aprobaciones, sanidad), hay que volver a evaluarlo en un conjunto etiquetado local.
- Licencia Apache-2.0: permite uso comercial y modificacion, con obligacion de conservar avisos y atribucion; conviene revisar LICENSE, NOTICE y CREDITS.md.
- Requisitos de integracion: el modelo usa codigo personalizado (`custom_code`), lo que puede requerir ajustes en la infraestructura de inferencia.
- Estado de publicacion: el repositorio es publico con la etiqueta `v1` y la participacion en JevBench (Epoca 2) esta pendiente de publicacion (recibo 3642DFE0); las cifras mencionadas proceden del propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/Phocinae__Sibirica
- Model card del autor (MODEL_CARD.md), en el repositorio: no disponible como URL absoluta en la informacion proporcionada
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Variante principal Phocinae-Pagophilus-v1: https://huggingface.co/Phocinae/Pagophilus
- JevBench (Epoca 2): no disponible como URL específica en la informacion proporcionada
