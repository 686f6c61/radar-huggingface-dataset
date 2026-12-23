# WindyTranslate/translate-windy-hplt-en-si

## Resumen

`translate-windy-hplt-en-si` es un modelo de traduccion automatica neuronal bilingue (ingles a cingales) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Deriva del modelo base `HPLT/translate-en-si-v2.0-hplt_opus` del proyecto HPLT, una arquitectura Marian entrenada para traduccion en el par ingles-cingales, y se distribuye convertido y cuantizado en formato CTranslate2 INT8 con un peso de repositorio de aproximadamente 0,1 GB.

El modelo incorpora un ajuste fino LoRA minimo, denominado "windy hallmark", fusionado sobre los pesos base, orientado a mejorar la calidad de traduccion en el par en-si. Su relevancia practica radica en que ofrece una alternativa ligera y ejecutable en CPU para traduccion ingles-cingales con licencia CC-BY-4.0, que permite uso comercial y modificacion con atribucion.

La model card documenta una recuperacion del modelo en 2026-07-26 tras una conversion defectuosa previa a formato Transformers que corrompio los pesos; la recuperacion se realizo convirtiendo el `.npz` original de Marian con el convertidor oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y cingales (si), direccion en a si |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, en su variante bilingue ingles-cingales. Parte de los pesos de `HPLT/translate-en-si-v2.0-hplt_opus`, entrenado por el proyecto HPLT sobre datos de traduccion del corpus OPUS. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre el modelo base se aplico un ajuste fino LoRA deliberadamente minimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible), con 2000 pares de frases de `Helsinki-NLP/opus-100` en-si. El ajuste modifico 36 tensores con un delta absoluto maximo de peso de 5,329e-05, es decir, un cambio muy conservador que preserva en gran medida el comportamiento del modelo base. La model card incluye hashes SHA-256 del `model.bin` base y del modelo derivado para verificar la procedencia.

## Capacidades

- Traduccion automatica de texto en direccion ingles a cingales (unico par soportado).
- Inferencia en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multimodales (vision, audio) ni multilingues fuera del par en-si.

## Casos de uso

- Traduccion de contenido web ingles a cingales: el modelo puede traducir articulos, paginas de producto o documentacion en lotes mediante CTranslate2 en CPU, con un coste de infraestructura bajo al no requerir GPU.
- Localizacion de interfaces y aplicaciones: integrable en pipelines de localizacion para generar cadenas en cingales a partir de recursos en ingles, aprovechando el formato CTranslate2 para despliegue en servidores sin acelerador.
- Traduccion de documentacion tecnica y de soporte: adecuado para textos de registro formal o enciclopedico, que es el dominio predominante de los datos de evaluacion (FLORES-200).
- Procesamiento por lotes de corpus: al ser un modelo de 0,1 GB en INT8, permite traducir grandes volumenes de frases en entornos con recursos limitados, por ejemplo en tareas de mineria de datos o analisis de contenido.
- Integracion en servicios de traduccion bajo demanda: puede exponerse como microservicio de traduccion en-si con latencia baja en CPU, util para aplicaciones que atienden a usuarios cingaleses.
- Base para ajuste fino adicional: al estar bajo CC-BY-4.0 y con pesos verificables por hash, sirve como punto de partida para experimentos de adaptacion a dominios especificos (juridico, medico) mediante LoRA sobre el par en-si.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con metricas spBLEU (tokenizador `flores200`) y chrF (`word_order=0`):

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 29,15 | 42,66 |
| Upstream, pre-fog | 25,52 | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el repositorio ocupa aproximadamente 0,1 GB en INT8, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo runtime).
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU con CTranslate2, aunque puede ejecutarse en GPU si CTranslate2 lo soporta en el entorno.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, al tratarse de un modelo cuantizado INT8 de ~0,1 GB.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto), con integracion posible en servidores Python; no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 sobre 200 frases, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-si | no disponible | no disponible | spBLEU 29,15 / chrF 42,66 (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-si-v2.0-hplt_opus | no disponible | no disponible | spBLEU 25,52 (pre-fog, mismo conjunto) | CC-BY-4.0 | Hugging Face, Marian nativo (.npz + .spm + .vocab) |
| Otros modelos en-si de OPUS/Helsinki-NLP | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la familia de modelos de traduccion en-si del ecosistema OPUS/Helsinki-NLP; no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Unico par de idiomas: ingles a cingales; no soporta la direccion inversa ni otros idiomas.
- La evaluacion se realizo sobre FLORES-200, que contiene prosa periodistica y enciclopedica; su comportamiento en registro conversacional o informal no esta caracterizado.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU y chrF).
- Riesgo de alucinacion y errores de traduccion en dominios especializados no representados en los datos de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion al proyecto HPLT.
- El ajuste LoRA es minimo (delta maximo de peso 5,329e-05), por lo que las mejoras respecto al base son moderadas y acotadas al dominio de los 2000 pares de entrenamiento.
- Windstorm Labs no entreno el modelo base; la responsabilidad sobre la calidad del base recae en el proyecto HPLT.
- La model card advierte de que una conversion previa a Transformers corrompio los pesos; debe utilizarse el artefacto CTranslate2 publicado y verificar los hashes SHA-256 si la procedencia es critica.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-si
- Modelo base: https://huggingface.co/HPLT/translate-en-si-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-en-si
- Aplicacion web: https://windytraveler.com
- Dataset de ajuste: https://huggingface.co/datasets/Helsinki-NLP/opus-100
