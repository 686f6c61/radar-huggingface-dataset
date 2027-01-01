# SLM-Records/EleutherAI__pythia-160m

## Resumen
Pythia-160M es un modelo de lenguaje causal basado en transformer, desarrollado por EleutherAI como parte de la Pythia Scaling Suite, una coleccion de ocho tamanos (de 70M a 12B parametros) disenada para facilitar investigacion en interpretabilidad y comportamiento de modelos de lenguaje. La version de 160M tiene 12 capas, dimension de modelo 768 y 12 cabezas de atencion, con 85.056.000 parametros no de embedding y 212.654.688 parametros totales segun los metadatos del Hub.

El modelo se entreno sobre el conjunto de datos The Pile en ingles y se distribuye bajo licencia Apache 2.0. Su relevancia actual no reside en el rendimiento downstream, sino en su valor como objeto de estudio controlado: todos los modelos de la suite comparten los mismos datos y el mismo orden de entrenamiento, y se publican 154 checkpoints intermedios por modelo, lo que permite analisis de la dinamica de entrenamiento y tecnicas de interpretabilidad.

La ficha corresponde a una copia alojada en el espacio `SLM-Records/EleutherAI__pythia-160m`, con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (GPT-NeoX) |
| Parametros totales | 212.654.688 (85.056.000 no de embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

Otros datos tecnicos: 12 capas, dimension de modelo 768, 12 cabezas, batch size de entrenamiento 2M, learning rate 6,0 x 10^-4. Modelos equivalentes en arquitectura y numero de parametros no de embedding: GPT-Neo 125M y OPT-125M.

## Arquitectura y entrenamiento
Pythia-160M es un transformer causal autorregresivo de la familia GPT-NeoX, con 12 capas y dimension de modelo 768. El entrenamiento se realizo sobre The Pile con un batch size de 2M y learning rate de 6,0 x 10^-4. La suite completa se entreno con los mismos datos y en el mismo orden para todos los tamanos, y se publican 154 checkpoints por modelo (step0, 10 checkpoints log-espaciados entre step1 y step512, y 143 checkpoints equiespaciados entre step1000 y step143000), alojados como ramas en Hugging Face. La rama `143000` corresponde exactamente al checkpoint de la rama `main`.

La model card indica que la suite se rediseno para corregir discrepancias de hiperparametros respecto a una version temprana anterior, sin diferencias observadas en rendimiento de benchmarks. No se menciona en la informacion proporcionada el uso de RLHF, DPO ni tecnicas de alineacion; el objetivo declarado es la investigacion cientifica, no el rendimiento downstream. La model card afirma que los modelos igualan o superan a modelos similares del mismo tamano, como los de las suites OPT y GPT-Neo.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Modelado de lenguaje causal y calculo de perplejidad.
- Base para fine-tuning en tareas downstream (clasificacion, generacion, etc.).
- Analisis de interpretabilidad y estudios de dinamica de entrenamiento gracias a los 154 checkpoints publicados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue: solo ingles; la model card indica explicitamente que no es adecuado para traduccion ni generacion en otros idiomas.

## Casos de uso
- Investigacion en interpretabilidad: analizar activaciones, circuitos y representaciones internas en un modelo de 12 capas con checkpoints intermedios que permiten seguir la evolucion de estas propiedades durante el entrenamiento.
- Estudios de dinamica de entrenamiento: comparar el comportamiento de los 154 checkpoints publicados (desde step0 hasta step143000) para estudiar fenomenos como grokking, formacion de capacidades o cambios de perdida.
- Experimentos controlados de scaling: usar Pythia-160M junto con los demas tamanos de la suite (mismos datos y mismo orden) para aislar el efecto del tamano de modelo sin confundir variables de datos.
- Fine-tuning ligero en tareas de clasificacion o etiquetado en ingles: con 85M parametros no de embedding, cabe en GPUs de consumo y sirve como base para experimentos academicos de bajo coste.
- Benchmarking de metodos de cuantizacion y compresion: el modelo pequeno permite iterar rapidamente sobre tecnicas de cuantizacion o pruning antes de aplicarlas a modelos mayores.
- Docencia y prototipado: ejecutar generacion de texto en CPU o GPU modestas para demostrar conceptos de modelado causal sin infraestructura de gran escala.
- Analisis de sesgos y seguridad: estudiar la generacion de texto danino o sesgado en un modelo sin alineacion, como paso previo al diseno de mitigaciones.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona de forma cualitativa que los modelos de la suite igualan o superan a modelos similares de OPT y GPT-Neo, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,85 GB solo para pesos (212,65M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en FP16/BF16: aproximadamente 0,43 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,21 GB; en 4 bits, aproximadamente 0,11 GB (estimaciones teoricas, no confirmadas en la model card).
- Cabe en cualquier GPU de consumo moderna (RTX 4090, RTX 3090, RTX 3060, incluso GPUs integradas) y es viable en CPU.
- Opciones de despliegue: compatible con Hugging Face Transformers (biblioteca indicada en la model card); no se documentan en la informacion disponible integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros no de embedding | Capas | Dim. modelo | Cabezas | Licencia | Contexto |
|---|---|---|---|---|---|---|
| Pythia-160M | 85.056.000 | 12 | 768 | 12 | Apache 2.0 | No disponible |
| GPT-Neo 125M | Equivalente segun la model card | No disponible | No disponible | No disponible | No disponible | No disponible |
| OPT-125M | Equivalente segun la model card | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card identifica GPT-Neo 125M y OPT-125M como modelos con exactamente la misma arquitectura y el mismo numero de parametros no de embedding. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- La model card declara explicitamente que la suite Pythia no esta destinada a despliegue ni a interacciones con usuarios humanos; el modelo puede generar texto danino u ofensivo.
- El modelo es solo en ingles; no es adecuado para traduccion ni generacion en otros idiomas.
- No ha sido fine-tuneado para contextos de despliegue comun (prosa de genero, chatbots comerciales), por lo que su calidad en esas tareas es limitada.
- Riesgo de alucinacion y de generacion de contenido sesgado o incorrecto: al no haber alineacion documentada, no existen salvaguardas integradas.
- Si se usa como base para un modelo fine-tuneado, la model card pide realizar una evaluacion propia de riesgos y sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus condiciones; no obstante, la advertencia de uso fuera de alcance (no desplegar en interacciones humanas) debe tenerse en cuenta en produccion.
- La copia `SLM-Records/EleutherAI__pythia-160m` tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validacion independiente de esta copia concreta.

## Enlaces
- Hugging Face (copia SLM-Records): https://huggingface.co/SLM-Records/EleutherAI__pythia-160m
- Repositorio GitHub de Pythia: https://github.com/EleutherAI/pythia
- Repositorio GitHub de GPT-NeoX: https://github.com/EleutherAI/gpt-neox
- Paper Pythia (arXiv:2304.01373): https://arxiv.org/pdf/2304.01373.pdf
- Paper GPT-NeoX (arXiv:2204.06745, referencia asociada a bibliotecas): https://arxiv.org/abs/2204.06745
- Paper The Pile (arXiv:2101.00027): https://arxiv.org/abs/2101.00027
- Paper arXiv:2201.07311: https://arxiv.org/abs/2201.07311
- Biblioteca Transformers: https://huggingface.co/docs/transformers/index
- Discord de EleutherAI: https://discord.gg/zBGx3azzUn
- Contacto general: contact@eleuther.ai
