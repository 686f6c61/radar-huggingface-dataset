# neorichi/minigolfo-moe128-sobre-alberti-v4-s101

## Resumen

minigolfo-moe128-sobre-alberti-v4-s101 es un checkpoint experimental de modelo de lenguaje en espanol (con cobertura de catalan, gallego y euskera) desarrollado por el usuario neorichi en el marco del envio a Parámetro Minigolfo de cervanteslabs. Parte de alberti-v4 (Iznardo, PR #193) y aplica un unico cambio arquitectonico: una mezcla de expertos (MoE) de grano mas fino, con 128 expertos de 160 y top-6 en lugar de 64 expertos de 320 y top-3, manteniendo la misma anchura activa y el mismo numero de neuronas de expertos por capa.

El modelo es extremadamente pequeno en parametros activos (65.164.310) sobre un total de 714.224.790, lo que lo situa en la categoria de modelos de investigacion para estudiar escalado eficiente de MoE en lenguas ibericas. Su relevancia actual es metodologica: permite comparar directamente dos configuraciones de MoE (grano grueso frente a grano fino) bajo presupuesto de computo identico y con el mismo dataset, ofreciendo metricas de bits-per-byte (BPB) por idioma en cinco cortes de entrenamiento.

El repo ocupa 14,3 GB e incluye cinco checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) con pesos en FP32, codigo de modelado propio y el tokenizador oficial `spanislm-16k-baseline`. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) de grano fino: 128 expertos de 160, top-6; derivada de alberti-v4 |
| Parametros totales | 714.224.790 |
| Parametros activos | 65.164.310 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE. Respecto a la base alberti-v4 (64 expertos de 320 con top-3), esta variante usa 128 expertos de 160 con top-6, manteniendo la misma anchura activa por token y el mismo numero de neuronas de expertos por capa. El objetivo del diseno es evaluar si el grano fino de expertos mejora la eficiencia parametrica con un presupuesto de FLOPs fijo (6·N_act·D = 2,99101e17 FLOPs).

El entrenamiento uso las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` (revision `afaac33`), en orden, con 264.992 filas repetidas, alcanzando 764.992.000 tokens procesados en 11.953 pasos. La ejecucion se hizo sobre una unica H200 NVL en 1,57 horas. La semilla fue 101. El checkpoint `ck_100` incorpora EMA (media movil exponencial) de pesos. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Modelado de lenguaje autorregresivo y calculo de probabilidad (BPB) en espanol, catalan, gallego y euskera.
- Capacidad de generar texto en los cuatro idiomas cubiertos, condicionada al tokenizador `spanislm-16k-baseline`.
- Modelado con mezcla de expertos activada por top-6 sobre 128 expertos, lo que permite estudiar enrutado y especializacion de expertos.
- Soporte de carga mediante `trust_remote_code=True` con el modulo `modeling_w7.py` incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre arquitecturas MoE: comparar el efecto del grano de expertos (128x160 top-6 frente a 64x320 top-3) manteniendo FLOPs constantes, usando los cinco checkpoints como puntos de control de una misma trayectoria de entrenamiento.
- Analisis de escalado de lenguas de bajo recursos: los BPB por idioma (ES, CA, GL, EU) permiten medir el coste de transferencia a catalan, gallego y euskera con un modelo entrenado fundamentalmente sobre datos en espanol.
- Evaluacion de tokenizadores: el modelo usa `spanislm-16k-baseline`, de modo que sirve para validar el comportamiento de ese vocabulario en tareas de modelado y generacion en las cuatro lenguas.
- Reproduccion de experimentos: el codigo en la rama `Neorichi/parametro-golfo@f8849b3` y la configuracion de entrenamiento (semilla 101, dataset y numero de pasos) permiten replicar el entrenamiento en una sola GPU H200 NVL en menos de dos horas.
- Estudio de enrutado de expertos: al exponer 128 expertos con top-6, el modelo es adecuado para analizar distribuciones de carga, colapso de expertos y especializacion por idioma o dominio.
- Prototipado de modelos ligeros en produccion experimental: con 65 millones de parametros activos, puede ejecutarse en GPUs de consumo para pruebas de inferencia, aunque su calidad es la de un modelo de investigacion de bajo presupuesto.

## Benchmarks y rendimiento

Unica metrica publicada: BPB sobre el examen v1.2, medido con lm-eval 0.4.13 en FP32 y con `prefix_token_id=1`.

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1,0615 | 1,1845 | 1,2381 | 1,3531 | 1,1797 |
| ck_025 | 0,9522 | 1,0505 | 1,1092 | 1,2062 | 1,0541 |
| ck_050 | 0,9045 | 0,9904 | 1,0496 | 1,1363 | 0,9970 |
| ck_075 | 0,8808 | 0,9578 | 1,0162 | 1,0970 | 0,9665 |
| ck_100 | 0,8666 | 0,9381 | 0,9975 | 1,0737 | 0,9485 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se proporcionan resultados de la variante base alberti-v4 para comparar directamente, por lo que la mejora atribuible al grano fino de expertos no puede cuantificarse con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: con 714.224.790 parametros totales en FP32, los pesos ocupan aproximadamente 2,86 GB; en BF16/FP16, unos 1,43 GB. A esto se suma la memoria de activaciones y la gestion de 128 expertos, no cuantificada en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una H200 NVL. Para inferencia, cualquier GPU con 4 GB o mas de VRAM deberia poder alojar los pesos en FP16; se recomienda una GPU de 8 GB o superior para margen de activaciones y batching.
- Cabida en GPU de consumo: si, en principio, en RTX 3060 12 GB, RTX 4070 12 GB y superiores; no se documentan pruebas publicadas.
- Opciones de despliegue: carga con Transformers mediante `trust_remote_code=True`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors FP32 sin GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-moe128-sobre-alberti-v4-s101 | 714 M totales / 65 M activos | no disponible | BPB ponderado ck_100: 0,9485 | Apache-2.0 | Hugging Face (neorichi) |
| alberti-v4 (Iznardo, PR #193) | no disponible (base del mismo presupuesto: MoE 64x320 top-3) | no disponible | no disponible | Apache-2.0 | GitHub (Iznardo/parametro-golfo) |
| spanislm-16k-baseline | no disponible (tokenizador de referencia) | no disponible | no disponible | no disponible | referenciado como tokenizador oficial |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion con presupuesto de entrenamiento muy reducido (764.992.000 tokens), lo que limita su calidad frente a modelos de uso general.
- El entrenamiento se realizo con 264.992 filas repetidas del dataset, lo que puede introducir sobreajuste y memorizacion.
- No hay informacion sobre sesgos sociales, culturales o linguisticos; los BPB mas altos en euskera (1,0737) y gallego (0,9975) indican peor cobertura que en espanol (0,8666).
- Riesgo de alucinacion elevado en generacion abierta, propio de su escala.
- La licencia Apache-2.0 permite uso comercial, pero el codigo de modelado requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en produccion.
- No hay pipeline declarado en Hugging Face (campo "Pipeline: no disponible"), lo que limita la carga automatica con las utilidades estandar.
- Descargas y likes son cero en el momento de la consulta, sin evidencia de validacion por terceros.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta sin revisar `modeling_w7.py`.

## Enlaces

- [Hugging Face: neorichi/minigolfo-moe128-sobre-alberti-v4-s101](https://huggingface.co/neorichi/minigolfo-moe128-sobre-alberti-v4-s101)
- [Código del experimento: Neorichi/parametro-golfo@f8849b3](https://github.com/Neorichi/parametro-golfo/tree/f8849b3991448825bb8951c474d7c38f4d86c2a2/experimentos/moe128g-sobre-alberti-v4)
- [Base alberti-v4: Iznardo/parametro-golfo@f2c477a](https://github.com/Iznardo/parametro-golfo/tree/f2c477a5346bbe77d010d7d870e1c80c0052278c/experimentos/alberti-v4)
- [Proyecto Parámetro Minigolfo: cervanteslabs/parametro-golfo](https://github.com/cervanteslabs/parametro-golfo)
