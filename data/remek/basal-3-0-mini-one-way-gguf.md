# Remek/basal-3.0-mini-one-way-GGUF

## Resumen

basal-3.0-mini-one-way-GGUF es la distribucion en formato GGUF de la variante "one-way" del modelo basal-3.0-mini, un modelo de 4.757 millones de parametros desarrollado por Remek y afinado a partir de speakleash/Bielik-4.5B-v3.0-Instruct. No es un modelo generativo de proposito general al uso: esta especializado en toma de decisiones tipadas ("typed decisions"), es decir, elegir entre opciones discretas devolviendo codigos de una sola letra junto con probabilidades calibradas. La variante "one-way" se entrena de forma separada (no es el modelo bidireccional leido de forma causal), con pesos propios y la misma receta y datos que el modelo de referencia.

El modelo esta pensado para servir con llama.cpp u Ollama a traves del motor propietario basal-serve (version 3.0.3), que consume las probabilidades por token que expone llama-server. El repositorio incluye los ficheros Q8_0 y Q5_K_M, cada uno con su propia calibracion ajustada sobre llama.cpp, y un Modelfile para Ollama con un fichero CALIBRATION.ollama.json especifico.

Su relevancia practica esta en el nicho: frente a un LLM generativo, ofrece decisiones calibradas y reproducibles con alta concordancia respecto a los pesos bf16 (99,1% en Q8_0, 97,8% en Q5_K_M), lo que lo hace util para clasificacion, enrutado y evaluacion automatizada en polaco e ingles. La licencia es Apache 2.0 y el contexto de servicio en los ejemplos es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Bielik-4.5B-v3.0-Instruct (detalles de atencion no disponibles); variante "one-way" causal |
| Parametros totales | 4.757.260.288 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en los ejemplos de servicio (`-c 8192`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 y Q5_K_M (GGUF) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no distribuidos en este repo; los pesos bf16 no se publican) |

## Arquitectura y entrenamiento

El modelo parte de speakleash/Bielik-4.5B-v3.0-Instruct, un transformer de aproximadamente 4.500 millones de parametros, y se reentrena como modelo "one-way": atencion causal unidireccional, que es la lectura que aplican llama.cpp y Ollama. Segun la model card, se entrena de forma separada con los mismos datos y receta que el modelo bidireccional basal-3.0-mini, pero con pesos propios y sus propias puntuaciones; no se obtiene recortando la atencion del modelo bidireccional.

El detalle de composicion del dataset, numero de tokens y si hubo RLHF o DPO no se especifica en la informacion disponible. La innovacion tecnica destacable es el sistema de calibracion: cada fichero GGUF lleva una calibracion ajustada sobre llama.cpp (y una variante CALIBRATION.ollama.json para Ollama), de modo que las probabilidades emitidas por el motor se corrigen para producir decisiones calibradas. El flujo de servicio requiere el motor basal-serve, que lee las probabilidades por token de llama-server; el flag `--grammar 'root ::= [A-Za-z]+'` evita que llama-server descarte decisiones cuyo siguiente token mas probable sea un byte UTF-8 incompleto.

## Capacidades

- Toma de decisiones tipadas: elige entre opciones discretas y devuelve un codigo de una letra ASCII junto con probabilidades calibradas.
- Clasificacion y enrutado: pensado para tareas de decision binaria o multiple con umbrales calibrados.
- Evaluacion automatizada: el benchmark Werdykt 2.0 y Werdykt-MAX se sirven con este modelo como evaluador de decisiones.
- Capacidades multilingues limitadas a polaco e ingles.
- Servicio via llama.cpp (llama-server) y Ollama mediante el motor basal-serve.
- Reproducibilidad: con la cache de prompt activa, dos ejecuciones identicas coinciden en el 99% de las respuestas top (diferencia mediana de probabilidad de 0,003, medido sobre el Q8_0 del modelo bidireccional).
- Generacion de texto libre: no es el objetivo declarado; el pipeline_tag es text-generation pero el uso documentado es la decision tipada.
- Tool calling, agentes multi-paso, vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutado de consultas en produccion: dado un texto de entrada y un conjunto de categorias, el modelo devuelve el codigo de la opcion mas probable con probabilidad calibrada, lo que permite fijar umbrales de confianza y derivar casos dudosos a revision humana.
- Moderacion y clasificacion de contenido en polaco e ingles: la calibracion por fichero GGUF permite usar la probabilidad como senal de riesgo en lugar de un simple argmax.
- Evaluacion de respuestas de otros modelos (LLM-as-judge acotado): el benchmark Werdykt 2.0 usa este modelo para emitir decisiones sobre pares de opciones, con intervalos de confianza pareados.
- Control de calidad en pipelines de datos: clasificar pares pregunta-respuesta como validos o invalidos con un modelo de 4,5B que cabe en una sola GPU consumer en Q5_K_M.
- Despliegue en local o edge con Ollama: el Modelfile.Q8_0 permite levantar el modelo con `ollama create` y servirlo con basal-serve, util para entornos sin acceso a APIs externas.
- Investigacion en calibracion: comparar la variante one-way con la bidireccional sobre los mismos items para estudiar el efecto de la direccionalidad de la atencion en la calibracion de decisiones.
- Filtrado previo en buscadores o sistemas de recomendacion: decidir si un documento es relevante para una consulta con latencia baja y sin generacion de texto.

## Benchmarks y rendimiento

Resultados publicados en la model card (bf16 sobre motor basal 3.0.2, una H100, `--mode fast --llama-graph on`, salvo donde se indique):

| Benchmark | basal-2.0-4.5B | Variante one-way | Diferencia pareada [IC 95%] |
|---|---|---|---|
| Decisiones en polaco (7.081 items) | 0,9242 | 0,8667 | -5,75 pt [-6,51, -4,96] |
| General en polaco (3.079 items) | 0,7597 | 0,7463 | -1,33 pt [-2,50, -0,13] |
| PL-Real-300 (300 items) | 0,9467 | 0,9300 | -1,67 pt [-4,00, +0,67] |
| Corpus de test en ingles (1.479 items) | 0,6464 | 0,6876 | +4,12 pt [+2,16, +6,09] |
| Panel en ingles (10 tareas, media) | 0,6504 | 0,7140 | +6,36 pt (sin intervalo pareado) |

Werdykt 2.0 (5.000 items en 20 celdas; filas de idioma sobre 2.500 items cada una):

| Metrica | Variante one-way | basal-2.0-4.5B |
|---|---|---|
| Exactitud macro [IC 95%] | 0,7294 [0,7180, 0,7408] | 0,7286 [0,7170, 0,7392] |
| Polaco / Ingles | 0,7208 / 0,7380 | 0,7288 / 0,7284 |
| Diferencia frente a basal-2.0-4.5B, pareada [IC 95%] | +0,08 pt [-0,92, +1,08] | - |
| Diferencia frente a basal-3.0-mini (bidireccional, calibracion publicada) | -4,12 pt [-5,16, -3,00] | - |

Werdykt-MAX v1.3.0 (split de descubrimiento, 6.000 decisiones, servido en una RTX PRO 6000 Blackwell Max-Q):

| Metrica | Overall | PL | EN | Full4 |
|---|---|---|---|---|
| Variante one-way | 47,03 | 47,90 | 46,17 | 47,30 |
| Diferencia frente a basal-2.0-4.5B, pp [IC 95%] | +0,62 [-1,19, +2,44] | +0,33 [-2,14, +2,77] | +0,90 [-1,78, +3,56] | +0,64 [-0,41, +1,69] |
| Diferencia frente a basal-3.0-mini (bidireccional), Overall | -12,20 [-14,44, -9,94] | | | |

Concordancia de los ficheros GGUF con el modelo bf16 leido de la misma forma:

| Fichero | Concordancia | Con margen bf16 >= 0,2 | Diferencia de exactitud |
|---|---|---|---|
| Q8_0 | 99,1% | >99,9% | +0,00 pt |
| Q5_K_M | 97,8% | 99,8% | -0,04 pt |

Via Ollama (Q8_0 con su propia calibracion): concordancia del 99,0% y exactitud -0,12 pt. Nota: las filas de basal-3.0 en Werdykt 2.0 son una sola ejecucion sin modo determinista; repeticiones con pequenas diferencias de servicio movieron la puntuacion hasta 0,3 pt.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para Q8_0 (4,757 mil millones de parametros a 8 bits) y unos 3,3 GB para Q5_K_M; el repo completo ocupa 8,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0. La model card cita pruebas en NVIDIA RTX PRO 6000 Blackwell Max-Q y H100 80GB, pero por tamano cabe en GPUs consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, etc.) para Q8_0; Q5_K_M cabe en 6 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y el motor basal-serve en modo `llamacpp` u `ollama`; requiere el flag `--grammar 'root ::= [A-Za-z]+'` en llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-3.0-mini-one-way (este) | 4,757B | 8192 en servicio | Decision tipada causal, calibrada | Apache 2.0 | GGUF en HF (Q8_0, Q5_K_M) |
| basal-3.0-mini (bidireccional) | ~4,5B | no disponible | Decision tipada bidireccional, calibrada | Apache 2.0 (segun repo principal) | GGUF en HF (basal-3.0-mini-GGUF); pesos bf16 no publicados |
| basal-2.0-4.5B | ~4,5B | no disponible | Decision tipada, generacion anterior | no disponible | no disponible |
| speakleash/Bielik-4.5B-v3.0-Instruct | ~4,5B | no disponible | LLM generativo instructivo (modelo base) | no disponible | safetensors en HF |

En Werdykt 2.0 la variante one-way practicamente empata con basal-2.0-4.5B (+0,08 pt) pero queda 4,12 pt por debajo de basal-3.0-mini bidireccional; en Werdykt-MAX la brecha frente al bidireccional es de 12,20 pp. Frente al modelo base Bielik, la diferencia es de proposito: basal esta especializado en decisiones calibradas y no en generacion abierta.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo entrenado principalmente en polaco, es esperable un sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: bajo en el sentido generativo (no produce texto libre), pero las probabilidades calibradas pueden estar mal calibradas fuera de la distribucion de los datos de ajuste.
- Limitaciones de idioma: solo polaco e ingles; el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Bielik-4.5B-v3.0-Instruct, que no se detalla aqui.
- Dependencia del motor: el uso previsto requiere basal-serve (version 3.0.3) y el flag de gramatica en llama-server; sin ese entorno, las probabilidades no estan calibradas.
- Los pesos bf16 no se distribuyen; solo hay GGUF, por lo que no es posible reajustar la calibracion sin partir del modelo base.
- Reproducibilidad parcial: las filas de basal-3.0 en Werdykt 2.0 son una sola ejecucion sin modo determinista y pueden variar hasta 0,3 pt entre ejecuciones.
- Rendimiento inferior al modelo bidireccional en decisiones en polaco (-5,75 pt en el conjunto de 7.081 items), lo que desaconseja usarlo como sustituto directo si la precision en polaco es critica.
- El repositorio tiene muy poca traccion (99 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-mini-one-way-GGUF
- Modelo bidireccional de referencia: https://huggingface.co/Remek/basal-3.0-mini
- GGUF del modelo bidireccional: https://huggingface.co/Remek/basal-3.0-mini-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-4.5B-v3.0-Instruct
