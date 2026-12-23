# WindyTranslate/translate-windy-hplt-lv-en

## Resumen

`translate-windy-hplt-lv-en` es un modelo de traduccion automatica neuronal bilingue (leton a ingles) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de una conversion a CTranslate2 en precision INT8 del modelo original `HPLT/translate-lv-en-v2.0-hplt_opus`, desarrollado por el proyecto HPLT, que emplea arquitectura Marian (transformer encoder-decoder) entrenada sobre datos de OPUS.

El modelo resuelve la tarea concreta de traducir texto en leton a ingles con un artefacto ligero (0,1 GB de repositorio) optimizado para inferencia en CPU mediante CTranslate2. Su relevancia practica radica en que el repositorio original de HPLT se distribuye en formato nativo Marian (`.npz` + `.spm` + `.vocab`) y marca `inference: false`, por lo que esta conversion facilita el despliegue directo en pipelines de traduccion.

Sobre la base se aplico un ajuste fino LoRA deliberadamente minimo ("windy hallmark") fusionado en los pesos: rango 8, alpha 16, 50 pasos, tasa de aprendizaje 2,5e-06, modulos objetivo `q_proj` y `v_proj`, semilla 42, entrenado con 2000 pares de frases de opus100_lv-en. Solo se modificaron 36 tensores, con una delta maxima absoluta de peso de 3,429e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | leton (lv) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |
| Libreria | ctranslate2 |
| Tamano del repositorio | 0,1 GB |
| Modelo base | HPLT/translate-lv-en-v2.0-hplt_opus |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. El modelo base fue entrenado por el proyecto HPLT sobre datos de OPUS y distribuido en formato nativo Marian (`.npz`, `.spm`, `.vocab`). WindyTranslate convirtio esos pesos originales con el conversor oficial de Marian y los exporto a CTranslate2 con cuantizacion INT8.

Una nota relevante de procedencia: una conversion previa a formato transformers corrompio los pesos y produjo salidas intraducibles, por lo que el modelo se dio por descartado. Fue recuperado el 26 de julio de 2026 convirtiendo el `.npz` original con el conversor oficial de Marian. El ajuste LoRA fusionado es minimo (36 tensores modificados, delta maxima de 3,429e-05), por lo que el comportamiento efectivo es practicamente el del modelo base. Se documentan los hashes SHA-256 del `model.bin` base y del artefacto derivado, verificados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica bilingue de leton a ingles.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue fuera del par lv-en.
- No se documenta modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de contenido editorial y noticias del leton al ingles: el modelo esta evaluado sobre FLORES-200, un corpus de prosa periodistica y enciclopedica, por lo que es adecuado para ese registro concreto.
- Traduccion por lotes en servidores sin GPU: al ser un artefacto CTranslate2 INT8 de 0,1 GB, puede ejecutarse en CPU en pipelines de procesamiento masivo de documentos.
- Normalizacion de corpus para investigacion: traduccion de datos letones a ingles para alimentar datasets de entrenamiento o analisis comparativo.
- Localizacion de documentacion tecnica y web: integrable en un pipeline de traduccion automatizada con control de calidad posterior.
- Traduccion de consultas o formularios en aplicaciones con usuarios letonohablantes: bajo coste de despliegue al no requerir acelerador grafico.
- Servicio de traduccion integrado en la plataforma Windy Traveler (producto del propio autor) para traduccion en navegador.
- Componente de un sistema de traduccion en cascada o pivote (lv -> en -> otro idioma) cuando no existe par directo.

## Benchmarks y rendimiento

Evaluacion publicada sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 25,64 | 53,35 |
| Upstream, pre-fog | 26,55 | no disponible |

La diferencia de aproximadamente 0,91 puntos de spBLEU respecto al modelo upstream refleja el efecto del ajuste LoRA minimo fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto completo ocupa 0,1 GB en disco en INT8, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en cualquier GPU consumer e incluso en CPU sin acelerador, dado el tamano del artefacto.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto); no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-lv-en | no disponible | no disponible | spBLEU 25,64 / chrF 53,35 (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-lv-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 26,55 (upstream) | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Otros modelos lv-en | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos publicados es el modelo base de HPLT, del que este deriva. No se dispone de informacion sobre alternativas de otros proveedores para el par lv-en.

## Limitaciones y advertencias

- Un solo par de idiomas: leton a ingles. No soporta la direccion inversa ni otros idiomas.
- La evaluacion se basa en FLORES-200, prosa periodistica y enciclopedica; el rendimiento en registro conversacional o coloquial no esta caracterizado.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y errores de traduccion inherente a un modelo Marian de este tamano; no hay datos publicados sobre tasas de error por dominio.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion. Windstorm Labs no entreno el modelo base; la atribucion corresponde al proyecto HPLT.
- El modelo base original marca `inference: false` en su repositorio; esta conversion es la via practica de uso.
- La cuantizacion INT8 puede introducir perdida de calidad respecto a los pesos en punto flotante; la diferencia medida frente al upstream es de 0,91 puntos de spBLEU.
- El ajuste LoRA es minimo y no debe interpretarse como un entrenamiento sustancial del modelo.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-lv-en
- Modelo base: https://huggingface.co/HPLT/translate-lv-en-v2.0-hplt_opus
- Catalogo y puntuaciones del autor: https://windytranslate.com/models/translate-windy-hplt-lv-en
- Producto de traduccion en navegador: https://windytraveler.com
