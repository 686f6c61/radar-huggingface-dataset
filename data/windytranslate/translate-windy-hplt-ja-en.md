# WindyTranslate/translate-windy-hplt-ja-en

## Resumen

`translate-windy-hplt-ja-en` es un modelo de traduccion automatica neuronal bilingue japones-ingles, derivado de `HPLT/translate-ja-en-v2.0-hplt_opus` del proyecto HPLT y publicado por Windstorm Labs (bajo el identificador WindyTranslate) dentro de su catalogo abierto de modelos. Se distribuye ya convertido y cuantizado en INT8 para el runtime CTranslate2, lo que permite ejecutarlo en CPU con requisitos de memoria muy reducidos (el repositorio completo ocupa 0,1 GB).

El modelo resuelve un unico par de idiomas (japones a ingles) con arquitectura Marian, la arquitectura encoder-decoder de traduccion de referencia en la familia Helsinki-NLP/OPUS. Su relevancia practica radica en que el repositorio upstream marcaba `inference: false` y una conversion previa a formato transformers corrompio los pesos; esta version se recupero el 26 de julio de 2026 convirtiendo el `.npz` original con el conversor oficial de Marian y aplicando un ajuste LoRA minimo (rango 8, 50 pasos, 2000 pares de frases de opus100_ja-en) fusionado en los pesos base.

La licencia CC-BY-4.0 del modelo base se mantiene, por lo que permite uso comercial y modificacion siempre que se conserve la atribucion al proyecto HPLT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | japones (ja) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo es un Marian de traduccion bilingue, la arquitectura encoder-decoder con atencion completa empleada por el proyecto OPUS/HPLT para sus modelos de traduccion. El entrenamiento original corresponde al proyecto HPLT sobre el corpus HPLT v2.0, con datos OPUS; no se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de la composicion detallada del dataset.

Sobre los pesos base se aplico un ajuste LoRA deliberadamente minimo, denominado "windy hallmark": rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_ja-en`. El ajuste modifico 36 tensores con una delta absoluta maxima de peso de 4,258e-05, es decir, un cambio numericamente despreciable respecto al modelo base. La procedencia se verifica mediante SHA-256 del `model.bin` cuantizado que se descarga (`b19638fe...`), frente al del base (`906bf045...`).

## Capacidades

- Traduccion automatica de japones a ingles, unico sentido soportado.
- Inferencia en CPU mediante CTranslate2 en precision INT8.
- Decodificacion con busqueda por haz (la evaluacion publicada usa beam 4).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo el par ja-en.
- No dispone de modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica japonesa a ingles: el modelo procesa texto plano en lotes con CTranslate2 en CPU, adecuado para pipelines de localizacion donde no hay GPU disponible y el volumen es moderado.
- Preprocesado de corpus para entrenamiento: traduccion masiva de textos japoneses a ingles para construir datasets paralelos o para normalizar datos antes de alimentar otros modelos.
- Traduccion de titulares y noticias: el modelo se evaluo sobre FLORES-200 devtest, que es prosa periodistica y enciclopedica, por lo que su rendimiento es mas fiable en ese registro.
- Servicio de traduccion embebido en aplicaciones de escritorio o moviles: con 0,1 GB de repositorio y cuantizacion INT8, cabe en entornos con memoria limitada y sin acelerador.
- Traduccion de consultas y tickets de soporte en japones: util como primera capa de traduccion en sistemas de atencion al cliente que luego procesan el texto en ingles.
- Traduccion de articulos academicos o enciclopedicos: el dominio de evaluacion (FLORES-200) coincide con prosa formal, lo que reduce el riesgo de degradacion frente a otros registros.
- Componente de un pipeline de busqueda cross-lingue: traducir consultas japonesas a ingles para recuperar documentos indexados en ingles.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| this model | 27,6 | 54,62 |
| upstream, pre-fog | 27,81 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto publicado, que es INT8 para CPU; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en cualquier GPU consumer y en equipos sin GPU; no se especifican modelos concretos.
- Opciones de despliegue: CTranslate2 (runtime nativo del artefacto); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato Marian/CTranslate2 de este artefacto.
- Latencia y throughput estimados: no disponible; la evaluacion se hizo en CPU con beam 4 pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-ja-en | no disponible | no disponible | spBLEU 27,6 / chrF 54,62 en FLORES-200 devtest | CC-BY-4.0 | CTranslate2 INT8 en Hugging Face |
| HPLT/translate-ja-en-v2.0-hplt_opus (upstream) | no disponible | no disponible | spBLEU 27,81 en FLORES-200 devtest | CC-BY-4.0 | Marian `.npz`, marcado `inference: false` |
| Helsinki-NLP/opus-mt-ja-en | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | transformers |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Un unico par de idiomas: japones a ingles; no traduce en sentido inverso ni a otros idiomas.
- FLORES-200 es prosa periodistica y enciclopedica; el rendimiento en registro conversacional no esta caracterizado.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y de errores de traduccion en dominios especializados no medido; no hay datos de sesgos.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion al proyecto HPLT; el aviso de atribucion debe conservarse.
- El autor declara que no entreno el modelo base; los cambios respecto al upstream son minimos (delta maxima de peso 4,258e-05), por lo que las mejoras de calidad frente al base son marginales.
- El repositorio upstream no era directamente inferible y una conversion previa a transformers corrompio los pesos; debe usarse el artefacto CTranslate2 publicado y verificar el SHA-256 del `model.bin`.
- No hay soporte documentado para tool calling, agentes ni modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ja-en
- Modelo base: https://huggingface.co/HPLT/translate-ja-en-v2.0-hplt_opus
- Catalogo y ficha del autor: https://windytranslate.com/models/translate-windy-hplt-ja-en
- Demo web del autor: https://windytraveler.com
