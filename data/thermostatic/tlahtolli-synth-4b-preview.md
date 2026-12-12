# Thermostatic/tlahtolli-synth-4b-preview

## Resumen

Tlahtolli-Synth-4B (Preview) es un modelo de traduccion automatica de 4B parametros especializado en nahuatl mexicano vivo, desarrollado por Thermostatic. Cubre los pares ES <-> NAH y EN <-> NAH, e inicializa desde el checkpoint `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview`, por lo que hereda la base arquitectonica de la familia Qwen 3.5. Su proposito es resolver la traduccion hacia y desde una lengua indigena con recursos limitados, un escenario donde los modelos generalistas suelen fallar por falta de datos de calidad.

La innovacion principal es el enfoque de "multi-draft fusion": el modelo sintetiza una traduccion final a partir de multiples borradores candidatos mediante un esquema MMR (Maximal Marginal Relevance). El entrenamiento se realizo exclusivamente sobre objetivos humanos autenticos en nahuatl, espanol e ingles, con todos los borradores candidatos enmascarados con `-100` en la funcion de perdida, de modo que el modelo no aprende de objetivos sinteticos de nahuatl.

Con 4.539.265.536 parametros y un repositorio de 9,1 GB en safetensors, es relevante ahora porque demuestra que un modelo de tamano medio puede superar a alternativas mayores en chrF++ para una lengua de bajos recursos, con licencia Apache 2.0 y publicacion en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer decoder-only, segun tag `qwen3_5`) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nah (nahuatl), es (espanol), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen 3.5, un transformer decoder-only, e inicializa sus pesos desde el checkpoint `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview`. Sobre esa base se aplica un esquema de "Human-Target MMR Multi-Draft Fusion": el modelo genera varios borradores de traduccion candidatos y fusiona la salida final mediante MMR (Maximal Marginal Relevance), que equilibra relevancia y diversidad entre candidatos.

El detalle tecnico mas relevante es la politica de datos: el entrenamiento utiliza exclusivamente objetivos humanos autenticos en nahuatl, espanol e ingles, y todos los borradores candidatos quedan estrictamente enmascarados con `-100` en la perdida. Esto implica cero objetivos SFT sinteticos de nahuatl. El numero de tokens de entrenamiento, la composicion exacta del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Traduccion bidireccional ES <-> NAH y EN <-> NAH.
- Fusion multi-borrador (MMR-4) para producir una traduccion final a partir de varios candidatos.
- Generacion de texto en nahuatl, espanol e ingles como lenguas de trabajo.
- Evaluacion con normalizacion INALI para el nahuatl (variante ortografica institucional).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Traduccion de documentacion oficial al nahuatl: el modelo permite verter textos administrativos del espanol al nahuatl con normalizacion INALI, util para administraciones y organismos que deben publicar en lenguas indigenas.
- Localizacion de interfaces y contenidos digitales: integracion en pipelines de traduccion para generar versiones en nahuatl de menus, formularios y avisos, con el modo de fusion multi-borrador para reducir variabilidad.
- Preservacion y difusion cultural: traduccion de materiales educativos y literarios entre espanol, ingles y nahuatl, aprovechando que el entrenamiento usa exclusivamente objetivos humanos autenticos.
- Investigacion en lenguas de bajos recursos: punto de partida para experimentos de traduccion automatica con pocos datos, comparando el esquema MMR frente a decodificacion greedy directa.
- Atencion ciudadana multilingue: traduccion de conversaciones de servicio entre espanol e ingles y nahuatl en entornos donde se requiera atender hablantes de nahuatl.
- Generacion de corpus paralelos: uso del modelo para producir borradores de traduccion que luego revisa un hablante nativo, acelerando la creacion de datasets alineados.

## Benchmarks y rendimiento

Resultados single-shot greedy sobre el split `dev` sin fuga de datos (2.100 frases, 14 splits), metrica chrF++:

| Modelo | Modo | ALL (chrF++) | ->NAH (Raw / INALI) | NAH-> |
|---|---|---:|---:|---:|
| Qwen4-35B-A3B Flagship | MBR@8 | 34,44 | — | — |
| NeuralTranslate-4B RL11 | Direct Greedy | 34,22 | 29,94 / 33,08 | 38,50 |
| NeuralTranslate-4B FORK_REV | Direct Greedy | — | — | 39,13 |
| Tlahtolli-Synth-4B (este modelo) | Single-Shot MMR-4 Fusion Greedy | 34,53 | 29,72 / 32,87 | 39,34 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda 16 GB o mas.
- Cuantizacion: no se publican tipos de cuantizacion soportados; al ser safetensors, seria necesario convertir a GGUF u otro formato para cuantizar.
- GPU recomendadas: A100 o H100 para produccion con lotes grandes; RTX 4090 (24 GB) para inferencia en fp16 con margen.
- GPU de consumo: cabe en tarjetas con 16 GB o mas en fp16; en 8 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras conversion; no se documenta compatibilidad explicita con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALL chrF++ (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tlahtolli-Synth-4B | 4,54B | no disponible | 34,53 | Apache 2.0 | Hugging Face |
| NeuralTranslate-4B RL11 | 4B (aprox.) | no disponible | 34,22 | no disponible | Hugging Face (Thermostatic) |
| Qwen4-35B-A3B Flagship | 35B (MoE, A3B activos) | no disponible | 34,44 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo en estado preview: la model card lo etiqueta explicitamente como vista previa, por lo que puede cambiar sin aviso.
- Solo cubre nahuatl, espanol e ingles; no se documenta soporte para otras lenguas.
- El rendimiento hacia nahuatl en ortografia raw (29,72 chrF++) es inferior al de la normalizacion INALI (32,87), lo que indica sensibilidad a la variante ortografica.
- Riesgo de alucinacion y de traducciones no verificadas en textos largos o dominios especializados; no se documentan evaluaciones fuera del split `dev`.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- No se publican datos sobre contexto maximo, cuantizaciones ni rendimiento en produccion, lo que limita la planificacion de despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-synth-4b-preview
- Checkpoint base: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Paper, blog, repositorio o demo: no disponible
