# prithivMLmods/SegScale-GGUF

## Resumen

SegScale es un modelo vision-lenguaje de 9.000 millones de parametros desarrollado por el autor yscript (repositorio de codigo `script-Yang/SegScale`, paper `arXiv:2612.39464`), afinado a partir de Qwen/Qwen3.5-9B para segmentacion de imagenes medicas generalizable en 12 modalidades (CT, MRI, rayos X, PET, ecografia, OCT, retinografia, microscopia, endoscopia, dermoscopia, escaneo intraoral y patologia). Su planteamiento evita un decodificador de mascaras dedicado: reformula la segmentacion como prediccion del siguiente token, de modo que el modelo recibe una imagen RGB de 1024 × 1024 y un objetivo textual (por ejemplo, `liver`) y emite coordenadas de poligono normalizadas en el rango 1-1000 en JSON, que despues se rasterizan a mascaras binarias a resolucion original.

El entrenamiento se hizo en dos fases: ajuste supervisado (SFT) sobre secuencias de coordenadas de contorno de referencia y una epoca de Group Relative Policy Optimization (GRPO) con recompensas de solapamiento IoU de mascara. Segun las evaluaciones del paper con decodificacion greedy en vLLM, el RL eleva el Dice medio en benchmarks publicos del 75,08 % al 80,62 % (+5,54 puntos; IoU del 67,93 % al 73,01 %) y reduce las salidas truncadas del 4,175 % al 0,305 %, alcanzando ademas un 64,04 % de Dice en 24 conjuntos externos no vistos.

Esta ficha corresponde a la publicacion de cuantizaciones GGUF realizada por prithivMLmods (`prithivMLmods/SegScale-GGUF`), que ofrece 18 variantes de cuantizacion desde 3 bits hasta BF16 completo, junto con una matriz de importancia (imatrix) para calibracion. La relevancia actual radica en que permite desplegar un modelo medico de segmentacion de casi 9B en GPU de consumo mediante llama.cpp, manteniendo el paradigma de salida en coordenadas JSON sin necesidad de arquitecturas especializadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer, afinada desde Qwen/Qwen3.5-9B (checkpoint SegScale-9B-RL) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M, Q5_K_XL, Q6_K, Q6_K_XL, Q8_0, Q8_K_XL, mas fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en metadatos del modelo; el codigo del repositorio se publica bajo Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en Safetensors BF16 en 4 shards (~18,9 GB) |

## Arquitectura y entrenamiento

SegScale parte de Qwen/Qwen3.5-9B, un modelo vision-lenguaje multimodal, y lo adapta a la tarea de segmentacion medica sin anadir un decodificador de mascaras. La imagen de entrada se redimensiona a 1024 × 1024 en RGB y se concatena con un prompt textual que indica el objetivo a segmentar. La salida del modelo es una secuencia JSON con coordenadas de poligono normalizadas entre 1 y 1000, que un postproceso rasteriza a mascara binaria a resolucion original, generando `mask.png`, `overlay.png` y `predictions.jsonl`.

El entrenamiento tuvo dos fases: primero un ajuste supervisado (SFT) sobre secuencias de coordenadas de contorno de referencia, y despues una epoca de Group Relative Policy Optimization (GRPO) con recompensas basadas en el solapamiento IoU de la mascara generada frente a la referencia. Esta segunda fase de RL es la que produce la mejora reportada en Dice y la reduccion de secuencias truncadas. El modelo cubre 12 modalidades de imagen medica (CT, MRI, rayos X, PET, ecografia, OCT, retinografia, microscopia, endoscopia, dermoscopia, escaneo intraoral y patologia). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Segmentacion de imagenes medicas en 12 modalidades (CT, MRI, rayos X, PET, ecografia, OCT, retinografia, microscopia, endoscopia, dermoscopia, escaneo intraoral y patologia).
- Generacion de mascaras binarias a resolucion original a partir de coordenadas de poligono normalizadas en JSON.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con prompts textuales que especifican el objetivo a segmentar.
- Salida estructurada en JSON con coordenadas de poligono en el rango 1-1000.
- Capacidad conversacional segun los tags del repositorio (`conversational`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues limitadas al ingles (`en`).

## Casos de uso

- Segmentacion asistida en radiologia: el modelo recibe una imagen de CT o MRI a 1024 × 1024 y un prompt con el organo o lesion a delimitar (por ejemplo, `liver`), y devuelve un poligono en JSON que se rasteriza a mascara binaria para preanotacion de estudios o control de calidad.
- Preetiquetado en pipelines de anotacion: integrado en una herramienta de etiquetado, el modelo genera mascaras iniciales que el especialista revisa y corrige, reduciendo el tiempo de anotacion manual en conjuntos de patologia o dermoscopia.
- Analisis de retinografia y OCT: el modelo segmenta estructuras en imagenes de fondo de ojo y tomografia de coherencia optica, produciendo mascaras y superposiciones (`overlay.png`) utiles para cribado de retinopatia o evaluacion de capas retinianas.
- Segmentacion en endoscopia y microscopia: aplicable a la delimitacion de lesiones en videoendoscopia o regiones de interes en preparaciones de microscopia, con salida JSON trazable para auditoria.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF de 4 bits (IQ4_XS, IQ4_NL, Q4_K_M) de 5,26-5,68 GB permiten ejecutar el modelo en GPU de consumo mediante llama.cpp, lo que facilita prototipos en clinicas o laboratorios sin infraestructura de datacenter.
- Evaluacion de generalizacion en conjuntos externos: el modelo reporta 64,04 % de Dice en 24 conjuntos no vistos, por lo que es adecuado como referencia en estudios de transferencia entre dominios de imagen medica.
- Investigacion en segmentacion como prediccion de tokens: sirve de base para experimentos sobre RL con recompensas de IoU y sobre representacion de mascaras como secuencias de coordenadas en JSON.

## Benchmarks y rendimiento

Datos reportados en el paper (`arXiv:2612.39464`) con decodificacion greedy en vLLM:

| Metrica | SFT (antes de RL) | SegScale-9B-RL | Diferencia |
|---|---|---|---|
| Dice medio en benchmarks publicos | 75,08 % | 80,62 % | +5,54 puntos |
| IoU medio en benchmarks publicos | 67,93 % | 73,01 % | +5,08 puntos |
| Salidas truncadas | 4,175 % | 0,305 % | -3,87 puntos |

| Conjunto | Dice |
|---|---|
| Subconjuntos internos | 72,21 % |
| 24 conjuntos externos no vistos | 64,04 % (+22,55 Dice sobre UniBiomed, 41,49 %) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache ni overhead): BF16 ~17,9 GB; Q8_0 ~9,53 GB; Q6_K ~7,36 GB; Q5_K_M ~6,49 GB; Q4_K_M ~5,68 GB; IQ4_XS ~5,26 GB; IQ3_M ~4,47 GB; Q3_K_S ~4,26 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16; RTX 4090 (24 GB) para Q8_0 o inferiores; RTX 3090/4080 (16-24 GB) para Q5/Q4; GPU de 8 GB pueden alojar cuantizaciones de 3-4 bits con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y modelos con 8-12 GB usando cuantizaciones IQ3/Q4.
- Opciones de despliegue: vLLM (version 0.24.0 segun la model card), Transformers con `evaluation.inference`, llama.cpp (`llama-cli`), llama-cpp y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegScale-9B-RL | ~8,95B | no disponible | 80,62 % Dice en benchmarks publicos; 64,04 % en 24 conjuntos externos | no disponible en metadatos; codigo Apache 2.0 | GGUF y Safetensors en Hugging Face |
| UniBiomed | no disponible | no disponible | 41,49 % Dice en los 24 conjuntos externos citados | no disponible | no disponible |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los datos citados en la model card; no se dispone de informacion suficiente para comparar con otros modelos de segmentacion medica como MedSAM o similares.

## Limitaciones y advertencias

- La licencia del modelo no esta declarada en los metadatos del repositorio; solo el codigo del repositorio `script-Yang/SegScale` se publica bajo Apache 2.0. Antes de uso comercial es necesario confirmar la licencia del modelo base Qwen/Qwen3.5-9B y del checkpoint SegScale.
- Modelo especializado en imagenes medicas: no esta pensado para generacion de texto general ni para tareas fuera de la segmentacion y comprension de imagen medica.
- Solo soporta ingles; los prompts en otros idiomas pueden degradar el rendimiento.
- La salida es JSON con coordenadas de poligono; errores de formato o truncamientos (0,305 % tras RL) requieren validacion y postproceso robusto en produccion.
- Riesgo de alucinacion en la delimitacion de estructuras: el modelo puede generar poligonos plausibles pero incorrectos, por lo que no debe usarse como unico criterio en decisiones clinicas.
- La resolucion de entrada esta fijada a 1024 × 1024 RGB; imagenes de otras resoluciones deben redimensionarse, lo que puede afectar a estructuras pequenas.
- No se documentan sesgos especificos ni evaluaciones por subgrupo demografico o por modalidad individual.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria de las cuantizaciones es practicamente inexistente.
- El fichero imatrix aparece truncado en la model card (8,74 MB); su uso requiere descarga completa y verificacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/SegScale-GGUF
- Modelo base: https://huggingface.co/yscript/SegScale
- Paper: arXiv:2612.39464
- Repositorio de codigo: https://github.com/script-Yang/SegScale
- Modelo base de partida: https://huggingface.co/Qwen/Qwen3.5-9B
