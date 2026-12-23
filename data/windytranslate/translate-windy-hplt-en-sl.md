# WindyTranslate/translate-windy-hplt-en-sl

## Resumen

`translate-windy-hplt-en-sl` es un modelo de traduccion automatica neuronal especializado en el par de idiomas ingles-esloveno (en a sl), publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de una conversion a formato CTranslate2 con cuantizacion INT8 del modelo base `HPLT/translate-en-sl-v2.0-hplt_opus`, desarrollado por el proyecto HPLT.

El modelo resuelve una tarea concreta: traduccion unidireccional en a sl con un artefacto ligero (0,1 GB de repositorio) optimizado para inferencia en CPU mediante CTranslate2. Sobre los pesos base se aplico un ajuste fino LoRA deliberadamente minimo ("windy hallmark"), con rango 8 y alpha 16, fusionado en los pesos, que modifica 36 tensores con una delta maxima absoluta de 5,479e-05.

Su relevancia practica radica en que ofrece un modelo Marian funcional y verificado en el artefacto cuantizado descargable, tras recuperar el modelo a partir de los ficheros `.npz` originales de HPLT despues de que una conversion previa a formato transformers corrompiera los pesos. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y esloveno (sl), direccion en a sl |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder clasico orientado a traduccion automatica neuronal, heredado del modelo base `HPLT/translate-en-sl-v2.0-hplt_opus` del proyecto HPLT. Sobre ese modelo se aplico un ajuste fino LoRA minimo con rango 8 y alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases del corpus `Helsinki-NLP/opus-100` en-sl. El resultado se fusiono en los pesos base, afectando a 36 tensores.

El artefacto publicado esta convertido a CTranslate2 con cuantizacion INT8. La model card documenta hashes SHA-256 tanto del `model.bin` base como del publicado, verificados sobre el artefacto cuantizado descargable. No se especifica el numero de tokens de entrenamiento del modelo base ni si hubo etapas de RLHF o DPO; esos datos corresponden al proyecto HPLT y no estan disponibles en la informacion proporcionada.

## Capacidades

- Traduccion automatica unidireccional de ingles a esloveno.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision ni audio.
- Capacidad multilingue limitada al par en-sl.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a esloveno: el modelo puede procesar parrafos de prosa tecnica y enciclopedica, el dominio en el que fue evaluado con FLORES-200, integrándose en un pipeline de preprocesado de textos.
- Localizacion de contenido web en esloveno: al ser un artefacto de 0,1 GB en INT8, puede desplegarse en servidores sin GPU y servir traducciones de paginas o articulos bajo demanda.
- Traduccion por lotes en entornos con recursos limitados: la cuantizacion INT8 y CTranslate2 permiten ejecutar la inferencia en CPU, adecuado para procesos batch nocturnos de corpus en ingles.
- Servicio de traduccion integrado en aplicaciones de escritorio o moviles: el tamano reducido del modelo facilita su empaquetado en aplicaciones locales que necesiten traducir texto en a sl sin conexion.
- Generacion de subtitulos o transcripciones traducidas: el modelo puede traducir segmentos cortos de texto en ingles a esloveno en pipelines de postprocesado de audio.
- Prototipado de sistemas de traduccion automatica: util como linea base reproducible (semilla 42, hashes verificados) para comparar con otros modelos en-sl en tareas de investigacion.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizer `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 32.86 | 54.61 |
| Upstream, pre-fog | 31.66 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el modelo INT8 cabe holgadamente en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU con CTranslate2.
- Cabe en GPU consumer: si, dado el tamano de 0,1 GB del artefacto, aunque no se documentan requisitos concretos.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-sl | no disponible | no disponible | spBLEU 32.86 / chrF 54.61 (FLORES-200) | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-en-sl-v2.0-hplt_opus | no disponible | no disponible | spBLEU 31.66 (pre-fog) | CC-BY-4.0 | Hugging Face (Marian `.npz`) |
| Otros modelos en-sl | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo par de idiomas: ingles a esloveno, sin direccion inversa.
- FLORES-200 es prosa periodistica y enciclopedica; el rendimiento en registro conversacional es incierto.
- No se realizo evaluacion humana.
- El ajuste fino LoRA es minimo (36 tensores modificados, delta maxima 5,479e-05), por lo que las diferencias respecto al modelo base son pequenas.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card indica que Windstorm Labs no entreno el modelo base.
- Riesgo de alucinacion en traduccion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La conversion previa a transformers corrompio los pesos; debe usarse el artefacto CTranslate2 publicado, no conversiones alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-sl
- Modelo base: https://huggingface.co/HPLT/translate-en-sl-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-sl
- Aplicacion Windy Traveler: https://windytraveler.com
