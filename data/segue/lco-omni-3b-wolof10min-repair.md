# segue/lco-omni-3b-wolof10min-repair

## Resumen

`segue/lco-omni-3b-wolof10min-repair` es un conjunto de tensores afinados (no un modelo completo) sobre el modelo multimodal `LCO-Embedding/LCO-Embedding-Omni-3B-2605`, orientado a recuperacion audio-texto en idiomas de bajos recursos. El autor, `segue`, sustituye tres componentes de la interfaz de audio del modelo base: el proyector de audio, las 4 ultimas capas de las 32 del codificador de audio y la capa final de normalizacion, lo que suma 81,3 millones de parametros (un 2 % del total). La ruta de texto y el modelo de lenguaje quedan intactos.

El problema que aborda es la degradacion de la recuperacion audio-texto en idiomas africanos poco representados. Para ello, realiza un ajuste fino con solo 44 clips (615,4 segundos) del split de entrenamiento de FLEURS en wolof, cada uno emparejado con su transcripcion, optimizando una perdida InfoNCE simetrica. Segun la model card, el ajuste mejora la recuperacion en idiomas africanos que el ajuste nunca vio, tanto en habla leida como espontanea.

Su relevancia ahora es metodologica: demuestra que un ajuste de baja huella (2 % de los parametros, menos de un GB de tensores en bfloat16) sobre datos muy escasos puede mejorar tareas de recuperacion en idiomas de bajos recursos sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interfaz de audio (proyector + codificador de audio) sobre el modelo multimodal `LCO-Embedding-Omni-3B-2605` |
| Parametros totales | 81,3 M parametros ajustados (2 % de un modelo base de 3B); no es un modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tensores publicados en bfloat16) |
| Idiomas soportados | wolof (`wo`) en el ajuste; el modelo base no declara otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`repair.safetensors`, 64 tensores, bfloat16) |

## Arquitectura y entrenamiento

El objeto publicado no es una red completa, sino 64 tensores que reemplazan el proyector de audio, las 4 ultimas capas (de 32) del codificador de audio y la capa final de normalizacion del modelo base `LCO-Embedding-Omni-3B-2605`. El modelo de lenguaje y la ruta de texto no se modifican. La carga se realiza sobre la revision `5f6b5329da5141367da30e06a9826d1322d6c9b2` del base, sustituyendo los tensores con `load_state_dict(..., strict=False)`; los nombres de los tensores estan escritos para el objeto devuelto por `AutoModel.from_pretrained(..., trust_remote_code=True)`.

El entrenamiento usa 44 clips del split de entrenamiento de FLEURS en wolof, de como maximo 30 segundos cada uno, a 16 kHz (615,4 segundos en total), cada uno emparejado con su transcripcion. La perdida es InfoNCE simetrica entre audio y transcripcion con temperatura 0,05; optimizador AdamW con weight decay 0,01; tasa de aprendizaje de 1e-4 para el proyector y 2e-5 para las capas del codificador; planificacion de calentamiento lineal en el 5 % de los pasos y decaimiento lineal posterior; 120 pasos con tamano de lote 24; semilla 20260921. Se publica el checkpoint del ultimo paso, sin seleccion. No se menciona uso de RLHF ni DPO.

## Capacidades

- Extraccion de caracteristicas (`feature-extraction`) orientada a recuperacion audio-texto.
- Recuperacion de la transcripcion de una consulta hablada (audio-to-text retrieval), tarea principal evaluada.
- Generalizacion a idiomas africanos no vistos durante el ajuste, en habla leida y espontanea, segun la model card.
- Funcionamiento con el codificador de audio y la ruta de texto sin modificar, por lo que conserva las capacidades del modelo base en la ruta de texto.
- No se declaran capacidades de generacion de texto libre, tool calling, agentes ni razonamiento multi-paso en la informacion disponible.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Busqueda de grabaciones por transcripcion: indexar un archivo de audio en wolof y recuperar el fragmento cuyo transcript coincide con una transcripcion consultada, usando las representaciones conjuntas de audio y texto.
- Verificacion de transcripciones existentes: comparar la representacion de un audio con las representaciones de varias transcripciones candidatas para detectar emparejamientos erroneos en corpus de ASR.
- Construccion de corpus paralelos audio-transcripcion: localizar automaticamente el tramo de audio correspondiente a una frase transcrita dentro de grabaciones largas.
- Evaluacion comparativa de modelos de embedding en idiomas africanos: usar el ajuste como referencia para medir la mejora de un pipeline de recuperacion frente al modelo base sin afinar.
- Investigacion en idiomas de bajos recursos: replicar el procedimiento de ajuste con pocos minutos de audio para validar si la mejora se traslada a otras lenguas ausentes del entrenamiento.
- Deteccion de reutilizacion indebida de grabaciones: buscar coincidencias entre la huella de una voz grabada y un corpus de audio ya indexado, con las advertencias legales que señala el autor.
- Recuperacion transcripcional en aplicaciones de accesibilidad: asistir a la busqueda dentro de audio hablado sin depender de un sistema ASR completo.

## Benchmarks y rendimiento

La model card reporta puntuaciones sin centrado, antes y despues del ajuste, con una sola semilla. Los idiomas de prueba distintos del wolof no se usaron en el ajuste.

| Test | Released | Tuned | Semillas |
|---|---|---|---|
| Tarea oficial FLEURS, 101 idiomas, audio-to-text hit@5 | 0,826 | 0,890 | una semilla |
| WAXAL, 19 idiomas africanos, habla espontanea, audio-to-text R@1 | 0,363 | 0,581 | una semilla |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que la tarea del modelo no lo permite.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo publicado ocupa 0,2 GB y el archivo `repair.safetensors` contiene 81,3 M parametros en bfloat16 (aproximadamente 163 MB en pesos), pero la inferencia requiere cargar el modelo base completo de 3B, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible. El modelo base de 3B sugiere que cabria en GPU consumer con memoria suficiente en cuantizacion de 16 bits, pero no se aporta verificacion.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la model card solo documenta carga con Python mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` y carga manual de `repair.safetensors` con `safetensors.torch.load_file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `segue/lco-omni-3b-wolof10min-repair` | 81,3 M ajustados sobre base de 3B | no disponible | Recuperacion audio-texto | apache-2.0 | Hugging Face |
| `LCO-Embedding/LCO-Embedding-Omni-3B-2605` | 3B (modelo base) | no disponible | Embeddings multimodales | no disponible | Hugging Face |
| `Jina nano` (mencionado por la model card) | no disponible | no disponible | Recuperacion por significado entre idiomas | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se publica una semilla de entrenamiento, por lo que no hay intervalo de confianza en las mejoras reportadas.
- El idioma de ajuste es unicamente el wolof.
- Las mejoras se miden en recuperacion de la transcripcion de una consulta hablada; la recuperacion por significado entre idiomas solo se probo para Jina nano, donde el modelo ajustado queda por debajo de un pipeline de transcripcion.
- Todos los corpus de prueba son publicos, de modo que el modelo base pudo haberlos visto en el preentrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en la misma medida porque el modelo es de embedding, pero no se aportan datos.
- Restricciones de licencia: apache-2.0, igual que el modelo base; se permite uso comercial segun esa licencia, sin que la model card añada restricciones adicionales.
- El autor advierte de que, al recuperar habla, el sistema puede indexar grabaciones de personas que no consintieron; recomienda medirlo con habla de usuarios propios antes de desplegar.
- No es un modelo completo: hay que cargar el base en la revision indicada y sustituir tensores; un wrapper que renombre modulos necesita el prefijo correspondiente.
- El articulo que describe el trabajo esta en revision; la model card se completara tras la decision.

## Enlaces

- [segue/lco-omni-3b-wolof10min-repair en Hugging Face](https://huggingface.co/segue/lco-omni-3b-wolof10min-repair)
- [LCO-Embedding/LCO-Embedding-Omni-3B-2605](https://huggingface.co/LCO-Embedding/LCO-Embedding-Omni-3B-2605)
- Revision recomendada del base: `5f6b5329da5141367da30e06a9826d1322d6c9b2`
- Articulo de referencia: en revision, segun la model card, no disponible
