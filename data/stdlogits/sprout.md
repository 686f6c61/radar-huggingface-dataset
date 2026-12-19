# stdlogits/sprout

## Resumen

Sprout es una suite de tres modelos de lenguaje base densos de 853 millones de parametros, desarrollada por Standard Logits como "organismos de interpretabilidad". El objetivo del proyecto no es competir en benchmarks generales, sino ofrecer modelos con inicializacion emparejada: las tres variantes (GA, DGA y TGA) comparten arquitectura, numero de parametros, inicializacion y orden exacto de los datos de entrenamiento sobre DCLM (`HuggingFaceFW/dclm_100BT-shuffled`), diferenciandose unicamente en como se aplican compuertas (gates) a las capas de atencion agrupada global (GQA). Esto permite aislar cientificamente el efecto de cada esquema de gating sobre la interpretabilidad mecanicista.

La arquitectura es hibrida: 12 capas de Gated DeltaNet (GDN, una variante de recurrencia lineal estilo state-space) combinadas con 4 capas globales de GQA sin codificacion posicional (NoPE), entrenadas con un contexto de 4.096 tokens. Es relevante para investigadores de interpretabilidad mecanicista porque esta disenado para estudiar "bases privilegiadas": la alineacion de las direcciones de caracteristicas con los ejes de las matrices de pesos, algo que el gating selectivo de Q y K induce de forma controlada.

Existen tres variantes: Sprout GA (gated attention solo en salida), Sprout DGA (ademas SiLU(K) antes de RMSNorm) y Sprout TGA (ademas SiLU(Q)). Se publican checkpoints a dos horizontes de entrenamiento (17,5B y 35,1B tokens) junto con telemetria completa de entrenamiento y evaluaciones por documento. La licencia es CC-BY-SA-4.0 y el repositorio ocupa 60,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido denso: 12 capas Gated DeltaNet (GDN) + 4 capas globales GQA NoPE (L3, L7, L11, L15), 16 capas de profundidad |
| Parametros totales | 853.118.480 |
| Parametros activos | no disponible (modelo denso: todos los parametros activos) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Checkpoints PyTorch (.pt), en directorios `sprout-ga/`, `sprout-dga/` y `sprout-tga/` |

## Arquitectura y entrenamiento

La arquitectura consta de 16 capas de anchura 1.536 (d_model), organizadas en cuatro celdas de 4 capas. De ellas, 12 son Gated DeltaNet con 16 cabezas de 128 dimensiones y convolucion corta de anchura 4, y 4 son capas globales de GQA en las posiciones L3, L7, L11 y L15, con 8 cabezas Q y 4 cabezas KV de 256 dimensiones, sin RoPE (NoPE), QK RMSNorm y compuerta de salida. Las FFN son SwiGLU densas de anchura oculta 6.656. Los embeddings GPT-NeoX y la cabeza de unembedding no estan atados (untied), con un vocabulario de 50.304 tokens. La novedad central es el esquema de gating de las capas GQA: GA aplica una compuerta de salida via `sigmoid(gate)`; DGA anade `SiLU(K)` antes del RMSNorm; TGA anade ademas `SiLU(Q)`.

El entrenamiento se realizo sobre el dataset `HuggingFaceFW/dclm_100BT-shuffled`, manteniendo exactamente el mismo orden de documentos en las tres variantes para garantizar comparabilidad emparejada. Hay dos horizontes publicados: 25x (17,5B tokens, step=16.731) y 50x (35,1B tokens, step=28.370), con checkpoints de frontera pre-decay (steps 12.548 y 21.278) pensados para continuaciones exactas del entrenamiento. En el horizonte de 50x, las variantes GA y DGA estan completas y TGA seguia en entrenamiento en el momento de la ultima actualizacion. Los hallazgos clave de interpretabilidad: el gating de K y Q alinea selectivamente el espacio QK de la GQA con su base de coordenadas (curtosis mediana de K hasta 3,26 y de Q hasta 6,82 en TGA, frente a ~0 en GA) sin degradar la perdida de validacion ni la precision downstream, y produce pares de caracteristicas Q↔K directamente emparejados en canales compartidos de cabeza.

## Capacidades

- Generacion de texto en ingles como modelo base preentrenado (pipeline text-generation)
- Arquitectura hibrida GDN + GQA con contexto de 4.096 tokens, eficiente en secuencias largas gracias a las capas de recurrencia lineal
- Tres variantes emparejadas para experimentos controlados de interpretabilidad mecanicista
- Bases privilegiadas fuertes en neuronas MLP (curtosis mediana 35-317), GDN OV (11-54), GDN QK (3,3-5,1) y GQA OV (9-30), con 0,0% de unidades muertas en 24 documentos de validacion
- Almacenamiento de log-probabilidades y predicciones por documento para comparaciones emparejadas exactas
- Telemetria completa de entrenamiento y validacion paso a paso en los logs del repositorio
- Checkpoints de frontera pre-decay para retomar el entrenamiento de forma exacta

No hay soporte documentado de tool calling, agentes, modos de razonamiento, vision ni audio: se trata de un modelo base sin ajuste por instrucciones ni RLHF/DPO documentados.

## Casos de uso

- Investigacion de bases privilegiadas: el modelo esta diseñado para estudiar por que ciertas familias de unidades (MLP, OV, QK) desarrollan ejes alineados, permitiendo comparar GA, DGA y TGA con inicializacion y datos identicos.
- Estudio del efecto del gating en atencion: se puede analizar como `SiLU(K)` y `SiLU(Q)` rompen la simetria rotacional del espacio QK de la GQA sin penalizar la perdida de validacion.
- Experimentos de ablacion emparejada: los registros JSON por documento permiten contrastes estadisticos exactos entre variantes sobre las mismas predicciones.
- Investigacion de arquitecturas hibridas GDN + atencion global: util como punto de partida pequeno y barato para estudiar mezclas de recurrencia lineal y atencion completa.
- Continuacion de preentrenamiento: los checkpoints pre-decay permiten retomar el entrenamiento desde pasos exactos para horizontes mayores.
- Reproduccion de evaluaciones downstream: las telemetrias y registros por documento permiten replicar las nueve tareas evaluadas (HellaSwag, PIQA, ARC, Winogrande, BoolQ, OBQA, SciQ, LAMBADA) de forma determinista.
- Desarrollo de metodos de interpretabilidad en escalas accesibles: con 853M de parametros, es viable iterar tecnicas de sparse autoencoders o analisis de circuitos en hardware de consumo.

## Benchmarks y rendimiento

Evaluaciones zero-shot downstream (acc_norm donde aplica, acc en caso contrario). Nueve tareas de promedio:

### 25x (17,5B tokens, step=16.731)

| Modelo | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc/ppl) | Media 9 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout GA | 2,679 | 50,0 | 70,3 | 55,2 | 27,4 | 56,9 | 57,4 | 35,0 | 79,2 | 55,8 / 7,86 | 54,1% |
| Sprout DGA | 2,679 | 50,8 | 71,5 | 53,9 | 27,6 | 53,4 | 52,3 | 34,2 | 78,3 | 56,1 / 7,96 | 53,1% |
| Sprout TGA | 2,680 | 50,4 | 70,7 | 56,3 | 27,7 | 56,1 | 57,3 | 34,4 | 80,7 | 54,9 / 8,12 | 54,3% |

### 50x (35,1B tokens, step=28.370)

| Modelo | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc/ppl) | Media 9 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout GA | 2,597 | 55,5 | 72,7 | 58,2 | 29,7 | 57,2 | 59,0 | 36,0 | 82,3 | 59,6 / 6,66 | 56,7% |
| Sprout DGA | 2,595 | 55,9 | 72,6 | 59,3 | 30,6 | 59,7 | 62,5 | 34,8 | 83,5 | 58,8 / 6,76 | 57,5% |

La comparacion emparejada DGA − GA en las 9 tareas a 50x arroja +0,41 ± 0,20 pp (pooled por varianza inversa, z = +2,0), con 6/9 tareas positivas. No hay comparacion con modelos ajenos a la suite publicada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,7-2 GB en fp16/bf16 para 853M de parametros; menos de 1 GB con cuantizacion a 8 bits (aunque no hay cuantizaciones publicadas)
- Consumer GPU: sobrado en una RTX 3060 de 12 GB, RTX 4060 o superior; incluso GPUs de 8 GB son suficientes para inferencia
- GPU recomendadas para investigacion (analisis de activaciones, extraccion de neuronas): RTX 3090/4090 con 24 GB son adecuadas; no se requiere A100 ni H100
- Formato de pesos: checkpoints PyTorch (.pt); no hay conversiones GGUF ni safetensors documentadas, por lo que llama.cpp y Ollama no estan soportados de forma nativa
- Despliegue: PyTorch directo; no hay adaptadores de vLLM, TGI ni HF Transformers confirmados en la informacion disponible
- Latencia y throughput: no disponibles en la documentacion

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Sprout (GA/DGA/TGA) | 853M | Hibrido GDN + GQA NoPE | 4.096 | CC-BY-SA-4.0 | Interpretabilidad mecanicista, variantes emparejadas |
| Pythia-1B (EleutherAI) | ~1B | Transformer denso | 2.048 | Apache 2.0 | Suite de checkpoints para estudio de training dynamics |
| OLMo-1B (AI2) | ~1,2B | Transformer denso | 2.048 | Apache 2.0 | Modelo totalmente abierto (datos, codigo y pesos) |

Sprout se distingue por su diseno experimental de inicializacion emparejada y por combinar Gated DeltaNet con atencion global, mientras que Pythia y OLMo son Transformers convencionales orientados a reproducibilidad general. Numeros de benchmarks de las alternativas no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alinear: no ha pasado por SFT, RLHF ni DPO documentados, por lo que generara texto crudo y puede producir contenido ofensivo o incorrecto
- Entrenado exclusivamente en ingles: rendimiento indefinido en castellano y otros idiomas
- Contexto de entrenamiento limitado a 4.096 tokens; no hay evidencia de extrapolacion mas alla
- Los pesos se publican bajo CC-BY-SA-4.0, una licencia copyleft: cualquier obra derivada debe compartirse bajo la misma licencia con atribucion, lo que puede no encajar en usos comerciales cerrados
- DCLM es un dataset web filtrado: hereda sesgos de contenido de internet (genero, ideologia, etc.)
- Riesgo de alucinacion tipico de modelos base: el modelo no distingue verdad de verosimilitud estadistica
- Sprout TGA no estaba completo en el horizonte de 50x en la ultima actualizacion del repositorio
- Formato de pesos en .pt sin conversiones estandar (GGUF/safetensors), lo que dificulta el despliegue con el ecosistema habitual de inferencia
- Proyecto de investigacion con 0 descargas: carece de comunidad, soporte y pruebas de estabilidad en produccion

## Enlaces

- Model card principal: https://huggingface.co/stdlogits/sprout
- Variantes: `sprout-ga/`, `sprout-dga/` y `sprout-tga/` dentro del repositorio anterior
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled
- Autor: https://huggingface.co/stdlogits
- Paper, blog y demos: no disponibles en la informacion proporcionada
