# redriver1919/minimind-v16k-ckpt

## Resumen

MiniMind-v16k-MoE es un modelo base de lenguaje de 193 millones de parametros desarrollado por el usuario redriver1919, entrenado desde cero sobre una arquitectura MoE con 16 capas y cuatro expertos con top-1. Se trata de un checkpoint de preentrenamiento (sin instrucciones ni alineacion) entrenado durante una epoca completa, aproximadamente 1,93 mil millones de tokens empaquetados, sobre el corpus `pretrain_t2t.jsonl` del proyecto `jingyaogong/minimind_dataset`.

Su rasgo diferencial es un tokenizador propio de 16.384 entradas (`charbpe_16384_final_zh4`) disenado para aislar espacios, puntuacion e indentaciones de 1 a 4 espacios, evitar fusiones de caracteres hanzi de mas de 4 caracteres y ofrecer fallback de bytes exacto sin fallos de ida y vuelta. El autor presenta comparativas de bits por byte (BPB) frente a un MoE anterior de 198M y 8 capas con tokenizador BPE de 6.400 entradas, con mejoras del 18,3 % en ingles (WikiText-2) y del 18,8 % en codigo Python.

El modelo es relevante como referencia educativa de entrenamiento MoE desde cero y por su tokenizador limpio para mezcla de chino e ingles, pero se distribuye sin licencia declarada, sin datos de benchmark estandar y con un repositorio de 99,5 GB que incluye datasets y codigo ademas de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 4 expertos y top-1, 16 capas, hidden_size=512 |
| Parametros totales | 193M |
| Parametros activos | no disponible (top-1 sobre 4 expertos; no se detalla el reparto exacto) |
| Longitud de contexto | 512 tokens (seq_len durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos finales distribuidos en FP16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (FP16, 386,1 MB) + configuracion JSON; tokenizer.json y codigo `model_minimind.py`; datasets empaquetados en uint16 |

## Arquitectura y entrenamiento

El modelo es un MoE con 16 capas y dimension oculta de 512, con 4 expertos por capa y routing top-1. Mantiene un parametro total de 193M, inferior al MoE de 198M y 8 capas con el que se compara, pese a duplicar la profundidad. El tokenizador `charbpe_16384_final_zh4` usa una regex de pre-tokenizacion con modo aislado (`behavior="isolated"`): `[A-Za-z]+|[\u4e00-\u9fff]+|[0-9]| {1,4}|\s|[^\sA-Za-z0-9\u4e00-\u9fff]`. Esto separa espacios e indentaciones de 1 a 4 espacios como tokens propios, aisla la puntuacion, limita los tokens hanzi a 4 caracteres o menos (se podan fusiones de 5 o mas) y garantiza fallback exacto de bytes (`<0x00>`..`<0xFF>`) sin fallos de ida y vuelta.

El entrenamiento consistio en 117.770 de 117.770 pasos (una epoca) sobre `pretrain_t2t.jsonl`, con secuencias empaquetadas de 512 tokens y un batch efectivo de 256 secuencias (131.072 tokens por paso de optimizacion). La perdida final de entrenamiento fue 1,7409 (`logits_loss=1,7327`, `aux_loss=0,0082`, `lr=5e-5`). Sobre 4.000 documentos de validacion se obtuvo `val_loss = 2,1286 nats` y `val_bpb = 0,7026`. No hay datos de RLHF, DPO ni ajuste por instrucciones: es exclusivamente un checkpoint de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles con contexto de 512 tokens.
- Modelado de lenguaje base (continuacion de texto), no ajustado para instrucciones ni conversacion.
- Capacidad razonable de compresion en chino, ingles y codigo Python, segun las metricas BPB del autor.
- Soporte de tool calling / function calling: no disponible (no es un modelo con alineacion ni plantillas de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay entrenamiento orientado a agentes.
- Capacidades multilingues: limitadas a chino e ingles; el autor senala que las generaciones en Go y Bash son debiles en esta fase de preentrenamiento.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; no se mencionan en la informacion proporcionada.

## Casos de uso

- Investigacion de tokenizadores: permite reproducir y auditar el tokenizador `charbpe_16384_final_zh4` (indentaciones aisladas, hanzi de 4 caracteres como maximo, fallback de bytes) en pipelines de analisis de compresion en chino e ingles.
- Laboratorio educativo de MoE: con 193M de parametros y 16 capas, sirve como banco de pruebas para estudiar routing top-1 y perdida auxiliar (aux_loss ~0,0082) en equipos academicos con presupuesto de calculo reducido.
- Fine-tuning como base para modelos bilingues pequenos: el checkpoint de preentrenamiento puede continuarse con datos de instrucciones para tareas de generacion en chino e ingles dentro de una ventana de 512 tokens.
- Experimentos de BPB y evaluacion de compresion: los datasets empaquetados `pretrain_v16k_packed.bin` y `val_v16k_packed.bin` en uint16 permiten reproducir mediciones de BPB con `max_len=512, stride=256` en GPU de consumo como una RTX 4050.
- Generacion asistida de codigo Python a pequena escala: el autor reporta un BPB de 1,2323 (2,17 B/T) en Python 3.12 Stdlib, adecuado para prototipos de autocompletado o experimentos sobre codigo, no para produccion sin fine-tuning.
- Bases de comparacion en articulos tecnicos: sirve como punto de partida (baseline) frente a modelos de 200M con tokenizadores BPE clasicos para demostrar el efecto del diseno del tokenizador y de la profundidad en tareas bilingues.

## Benchmarks y rendimiento

Los datos publicados son metricas de BPB (menor es mejor) medidas localmente en una RTX 4050 con `max_len=512` y `stride=256`, frente a un MoE anterior de 198M y 8 capas con tokenizador BPE de 6.400 entradas:

| Benchmark | MoE 6,4k (198M, 8L) BPB | v16k MoE (193M, 16L) BPB | Delta |
|---|---:|---:|---:|
| Chino held-out (`zh_val_200`) | 0,6330 (3,96 B/T) | 0,6303 (5,13 B/T) | -0,0027 |
| Ingles WikiText-2 (`en_wikitext2`) | 2,0256 (2,70 B/T) | 1,6559 (1,98 B/T) | -0,3697 (-18,3 %) |
| Python 3.12 Stdlib (`py312_stdlib`) | 1,5170 (2,71 B/T) | 1,2323 (2,17 B/T) | -0,2847 (-18,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP16 ocupan 386,1 MB, por lo que el modelo cabe con holgura en cualquier GPU con 2-4 GB de VRAM libre; el cuello de botella sera el codigo de inferencia, no los pesos.
- GPUs recomendadas: el autor evaluo en una RTX 4050; cualquier GPU de consumo (RTX 3060 en adelante) es suficiente. No se requieren A100 ni H100.
- Cabe en GPU de consumo: si, incluso en GPUs con 4 GB de VRAM.
- Opciones de despliegue: no se documentan servidores de inferencia soportados. El repositorio aporta `model/model_minimind.py` como referencia de implementacion en PyTorch; `vLLM`, `llama.cpp`, `Ollama` y `TGI` no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-v16k-MoE (este modelo) | 193M | 512 tokens | BPB 1,6559 en WikiText-2; 1,2323 en Python 3.12 Stdlib | no disponible | Hugging Face, repo de 99,5 GB |
| MoE minimind 6,4k (198M, 8L) | 198M | 512 tokens (segun evaluacion) | BPB 2,0256 en WikiText-2; 1,5170 en Python 3.12 Stdlib | no disponible | referencia interna del autor en la model card |
| Otros modelos de ~200M no disponibles en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo de referencia citado por el propio autor; no hay datos de terceros para establecer una comparacion externa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso de uso comercial ni de redistribucion; hay que contactar con el autor antes de integrarlo en produccion.
- Modelo exclusivamente de preentrenamiento: no sigue instrucciones, no tiene alineacion (sin RLHF, sin DPO) y no dispone de plantillas de chat ni de soporte de herramientas.
- Ventana de contexto muy corta (512 tokens): inutil para tareas de contexto largo, documentos extensos o conversaciones multi-turno prolongadas.
- Generaciones debiles en lenguajes distintos de Python: el autor indica que Go y Bash son flojos porque `pretrain_t2t.jsonl` contiene pocos datos de esos lenguajes.
- Riesgo de alucinacion alto y sin mitigar, propio de un modelo base de 193M entrenado una sola epoca.
- Sesgos no evaluados: no hay analisis de sesgos, toxicidad ni seguridad publicados.
- Tokenizador personalizado: al no ser compatible con el vocabulario de estandar de modelos habituales, hay que usar `model/tokenizer.json` y `model/tokenizer_config.json` del repositorio, lo que complica reutilizar herramientas y plantillas de otros modelos.
- Repositorio muy pesado (99,5 GB): incluye datasets empaquetados y artefactos; convivencia de descarga y almacenamiento a tener en cuenta.
- Metricas limitadas: las cifras de rendimiento son BPB medido por el autor en una sola GPU y frente a un unico baseline propio, sin evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/redriver1919/minimind-v16k-ckpt
- Dataset referenciado por el autor: `jingyaogong/minimind_dataset` (fichero `pretrain_t2t.jsonl`); URL no disponible en la informacion proporcionada.
- Paper, blog, repositorio o demo adicionales: no disponible.
