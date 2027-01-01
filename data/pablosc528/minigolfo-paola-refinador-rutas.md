# Pablosc528/minigolfo-paola-refinador-rutas

## Resumen

`minigolfo-paola-refinador-rutas` (tambien identificado como Paola E5) es un checkpoint de la familia Parametro MiniGolfo, desarrollado por el usuario Pablosc528 sobre el modelo base `cervanteslabs/parametro-golfo`. Se trata de un ajuste de inferencia orientado a la prediccion de lenguaje en las lenguas ibericas del estado espanol (castellano, catalan, gallego y euskera), evaluado en el examen oficial ck_100 mediante BPB (bits por byte, menor es mejor), donde obtiene un ponderado de 0,937260.

El modelo no reentrena la red neuronal: parte de la arquitectura `moe128g-ns5-memoria-conjunta-interp` (Neorichi, PR #287) con sus tablas de n-gramas, y anade modulos de inferencia que se ajustan unicamente con filas del prefijo de entrenamiento. Entre estos modulos destacan un indice causal de frases, una compuerta de 483 parametros, mezclas de probabilidad entre checkpoints y una mezcla de rutas de expertos.

Su relevancia radica en que permite evaluar y reproducir tecnicas de refinamiento de decodificacion sobre un modelo MoE sin reentrenar los pesos, manteniendo la inferencia en una GPU de 12 GB y con licencia Apache-2.0. El repositorio ocupa 25,2 GB y declara 269.080 filas repetidas y 2,99993e17 FLOPs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun `moe128g-ns5-memoria-conjunta-interp`, con tablas de n-gramas e indice causal de frases |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica carga con `dtype=float32`) |
| Idiomas soportados | castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 (ver NOTICE) |
| Formato de pesos | safetensors (incluye `previous.safetensors`, correspondiente a ck_075) |

## Arquitectura y entrenamiento

El modelo parte de la red `moe128g-ns5-memoria-conjunta-interp` (Neorichi, PR #287), una arquitectura de mezcla de expertos con tablas de n-gramas asociadas, que no se reentrena en este envio. Sobre esa red se anaden cuatro modulos de inferencia que solo se ajustan con filas del prefijo de entrenamiento: un indice causal de frases con ajuste de pares BPE y compuerta de `frases-compuerta` (CalvoSeko, PR #283/#284, inspirada en la memoria de frases de Baciyelmo v2, PR #264/#265); una mezcla final 0,95·p(ck_100) + 0,05·p(ck_075) de la misma trayectoria (CalvoSeko, PR #288/#289); una mezcla de rutas de expertos 0,5·top-6 + 0,25·(6.º experto por el 7.º) + 0,25·top-7 (VictorUceda, PR #304/#305/#307); y un refinador de la cohorte de 64 candidatas finales, de codigo propio.

La compuerta de 483 parametros se reajusta con la red de #287 congelada siguiendo el procedimiento de su `fit_gate.py`, usando las filas 191.232–192.255 y 382.464–383.487. El indice busca 1.536 candidatos por cubo en lugar de 96, valor elegido en desarrollo con filas de entrenamiento posteriores a ck_050. El refinador de cohorte se preajusta en 1.400 filas tras ck_050 y se afina en las filas 264.992–265.631. Los cortes ck_010 a ck_075 corresponden a E3 (solo paso 1, con la compuerta activa desde ck_050) y ck_100 a E5 (pasos 1–4). La model card declara 269.080 filas repetidas (tronco 264.992 + compuerta 2.048 + 1.400 + 640) y 2,99993e17 FLOPs.

## Capacidades

- Prediccion y generacion de texto en castellano, catalan, gallego y euskera, con evaluacion especifica por idioma en BPB.
- Refinamiento de decodificacion mediante indice causal de frases y ajuste de pares BPE.
- Mezcla de rutas de expertos con top-6, 6.º por 7.º y top-7, lo que permite combinar distribuciones de distintos cortes de la trayectoria de entrenamiento.
- Reordenacion y reparto de masa probabilistica sobre una cohorte de 64 candidatas finales mediante el refinador propio.
- Soporte de inferencia con `trust_remote_code=True` y `dtype=float32`, manteniendo las tablas de n-gramas y el indice de frases en CPU.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en modelado de lenguaje iberico: el modelo sirve como punto de partida para medir BPB en es, ca, gl y eu y comparar tecnicas de refinamiento de decodificacion sin reentrenar la red base.
- Reproduccion de experimentos de mezcla de checkpoints: permite validar la mezcla 0,95·p(ck_100) + 0,05·p(ck_075) y las mezclas de rutas de expertos en un entorno controlado con GPU de 12 GB.
- Desarrollo de correctores o autocompletado multilingue: el indice causal de frases y la compuerta de frases pueden integrarse en herramientas de sugerencia de texto en castellano, catalan, gallego y euskera.
- Prototipado de decodificacion especulativa o reranking: la cohorte de 64 candidatas y el refinador permiten experimentar con estrategias de seleccion de candidatos en tareas de generacion.
- Banco de pruebas para despliegue en hardware modesto: al caber en una GPU de 12 GB con tablas en CPU, es adecuado para validar pipelines de inferencia en estaciones de trabajo.
- Investigacion educativa sobre arquitecturas MoE: el modelo documenta con detalle los PR y procedimientos de ajuste, lo que facilita su uso como caso de estudio en cursos o talleres.

## Benchmarks y rendimiento

Resultados del examen oficial ck_100 en BPB (menor es mejor):

| Idioma | BPB |
|---|---:|
| ES | 0,856711 |
| CA | 0,929310 |
| GL | 0,984496 |
| EU | 1,059073 |
| Ponderado | 0,937260 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; la model card indica que el modelo cabe en una GPU de 12 GB, con las tablas de n-gramas y el indice de frases en CPU.
- GPU recomendadas: no disponible; por el requisito declarado, una GPU consumer de 12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070) seria el minimo practico segun la informacion del autor.
- Cabe en consumer GPU: si, segun la model card, en una GPU de 12 GB.
- Opciones de despliegue: carga desde carpeta local con `trust_remote_code=True` y `dtype=float32`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-paola-refinador-rutas | no disponible | no disponible | BPB ponderado 0,937260 (ck_100) | Apache-2.0 | Hugging Face |
| parametro-golfo (base, cervanteslabs) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Baciyelmo v2 (fj-blanco, PR #264/#265) | no disponible | no disponible | no disponible | no disponible | repositorio del reto |
| moe128g-ns5-memoria-conjunta-interp (Neorichi, PR #287) | no disponible | no disponible | no disponible | no disponible | repositorio del reto |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un modelo de prediccion de lenguaje, existe riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: el soporte declarado se limita a es, ca, gl y eu; no se indica longitud de contexto.
- Restricciones de licencia: Apache-2.0, con la advertencia de consultar el archivo NOTICE del repositorio.
- Caveats para produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; el repo ocupa 25,2 GB; la model card declara 269.080 filas repetidas, lo que debe tenerse en cuenta al interpretar resultados de evaluacion; no se declaran benchmarks fuera del examen BPB.

## Enlaces

- Hugging Face: https://huggingface.co/Pablosc528/minigolfo-paola-refinador-rutas
- Modelo base citado: cervanteslabs/parametro-golfo (referenciado en la model card; URL no disponible en la informacion proporcionada)
- PRs y repositorio del reto: referenciados en la model card (#287, #283/#284, #264/#265, #288/#289, #304/#305/#307); URL no disponible en la informacion proporcionada
