# WindyTranslate/translate-windy-hplt-en-tr

## Resumen

`translate-windy-hplt-en-tr` es un modelo de traduccion automatica neuronal bilingue (ingles a turco) publicado por WindyTranslate bajo la marca Windstorm Labs. Deriva del modelo Marian de HPLT `HPLT/translate-en-tr-v2.0-hplt_opus` y se distribuye en formato CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con requisitos minimos.

El modelo aplica un ajuste fino LoRA deliberadamente minimo (rank 8, alpha 16, 50 pasos, 2000 pares de oraciones de opus100_en-tr) fusionado sobre los pesos base, modificando 36 tensores con una delta maxima absoluta de 4,079e-05. Su relevancia practica radica en que recupera un modelo que habia quedado descartado por una conversion defectuosa a formato transformers: la conversion correcta desde el `.npz` nativo de Marian restauro la funcionalidad, y la evaluacion reportada en FLORES-200 devtest obtiene 36,93 spBLEU y 58,14 chrF con beam 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y turco (tr), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo base es un Marian de HPLT entrenado para traduccion ingles-turco, publicado originalmente en formato nativo Marian (`.npz`, `.spm`, `.vocab`) con la marca `inference: false`. Sobre esos pesos se aplico un LoRA de rank 8 y alpha 16, con tasa de aprendizaje 2,5e-06, 50 pasos de entrenamiento, semilla 42 y modulos objetivo `q_proj` y `v_proj`. El conjunto de entrenamiento del ajuste fue opus100_en-tr con 2000 pares de oraciones.

El resultado se convirtio a CTranslate2 con cuantizacion INT8. La model card documenta hashes SHA-256 del `model.bin` base (`b3821ec5...`) y del artefacto publicado (`37d77d3e...`), verificados sobre el artefacto cuantizado descargable. No se indica el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica unidireccional de ingles a turco.
- Inferencia en CPU gracias a la cuantizacion INT8 y al runtime CTranslate2.
- Decodificacion con busqueda por haz (beam 4 en la evaluacion reportada).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: cubre unicamente el par en-tr.
- No dispone de modo de vision, audio ni etiquetas think.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a turco: el modelo procesa texto plano en lotes mediante CTranslate2 y su tamano reducido (0,1 GB) permite desplegarlo en servidores sin GPU.
- Localizacion de contenido web en pipelines por lotes: al ser un modelo Marian con tokenizador SentencePiece, se integra en flujos de traduccion masiva de articulos y fichas de producto con throughput alto en CPU.
- Traduccion de subtitulos y transcripciones: la ventana de contexto no esta documentada, por lo que conviene segmentar en oraciones, pero el modelo es adecuado para traducir lineas cortas de forma secuencial.
- Soporte a la atencion al cliente en turco: se puede usar como capa de traduccion previa a un LLM o a un sistema de respuestas, traduciendo las consultas de usuarios turcos al ingles para su procesamiento.
- Traduccion de correos y comunicaciones internas: el modelo permite traducir mensajes de empleados o clientes en tiempo real en una intranet, con latencia baja en CPU.
- Traduccion de articulos periodisticos y enciclopedicos: es el dominio de evaluacion del modelo (FLORES-200), por lo que presenta su mejor comportamiento esperado en prosa informativa.
- Integracion en aplicaciones de escritorio o moviles: el peso reducido y la ausencia de dependencia de GPU facilitan el despliegue embebido mediante la libreria CTranslate2.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 oraciones, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-tr | 36,93 | 58,14 |
| Upstream HPLT (pre-fog) | 36,61 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo INT8 de 0,1 GB ocupa menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (libreria nativa), con envoltorios como `ctranslate2` en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 sobre 200 oraciones, sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-tr | no disponible | no disponible | 36,93 spBLEU / 58,14 chrF (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-tr-v2.0-hplt_opus | no disponible | no disponible | 36,61 spBLEU (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Otros modelos en-tr de Marian | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cubre un unico par de idiomas (ingles a turco); no traduce en sentido inverso ni a otros idiomas.
- La evaluacion se realizo sobre FLORES-200, que contiene prosa periodistica y enciclopedica; el comportamiento en registro conversacional no esta medido.
- No se realizo evaluacion humana.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion correspondiente.
- Windstorm Labs no entreno el modelo base; el aviso de atribucion debe mantenerse.
- Existe riesgo de alucinacion y de traducciones incorrectas en dominios especializados, como cualquier modelo Marian sin evaluacion especifica.
- La longitud de contexto no esta documentada, por lo que se recomienda segmentar entradas largas.
- El modelo se distribuye solo en formato CTranslate2; no hay pesos en safetensors ni GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-tr
- Modelo base: https://huggingface.co/HPLT/translate-en-tr-v2.0-hplt_opus
- Ficha y puntuaciones en WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-tr
- Aplicacion Windy Traveler: https://windytraveler.com
