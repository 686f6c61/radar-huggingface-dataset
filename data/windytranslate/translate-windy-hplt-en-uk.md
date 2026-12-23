# WindyTranslate/translate-windy-hplt-en-uk

## Resumen

`translate-windy-hplt-en-uk` es un modelo de traduccion automatica neuronal bilingue (ingles a ucraniano) publicado por WindyTranslate (Windstorm Labs) y derivado del modelo del proyecto HPLT `HPLT/translate-en-uk-v2.0-hplt_opus`. Se distribuye en formato CTranslate2 cuantizado a INT8, con un tamano de repositorio de 0,1 GB, lo que lo hace apto para inferencia en CPU y en entornos con recursos muy limitados.

Tecnicamente es un transformer encoder-decoder de arquitectura Marian, el estandar de facto en traduccion neuronal de codigo abierto, adaptado a un unico par de idiomas. Sobre los pesos base se aplico un ajuste fino LoRA deliberadamente minimo (rango 8, alpha 16, 50 pasos, 2000 pares de frases de opus100 en-uk) fusionado en los pesos, que modifica 36 tensores con una delta maxima absoluta de 4,643e-05.

Su relevancia practica es doble: por un lado ofrece una via reproducible y ligera para traducir en a uk con licencia CC-BY-4.0 que permite uso comercial con atribucion; por otro, documenta un caso de recuperacion de un modelo cuyo checkpoint previo en formato transformers estaba corrupto y que se reconstruyo a partir del `.npz` original de Marian.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y ucraniano (uk), direccion en a uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder con tokenizacion SentencePiece, disenado especificamente para traduccion automatica. El modelo base fue entrenado por el proyecto HPLT y publicado en formato nativo Marian (`.npz`, `.spm`, `.vocab`) con la marca `inference: false`. WindyTranslate lo convirtio al formato CTranslate2 con el conversor oficial de Marian y lo cuantizo a INT8.

Sobre esa base se aplico un ajuste fino LoRA de alcance minimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de opus100 en-uk. El resultado modifica 36 tensores con un delta maximo absoluto de 4,643e-05, por lo que el comportamiento es practicamente identico al del modelo upstream. La model card documenta tambien hashes SHA-256 del `model.bin` base y del artefacto final, verificados sobre el fichero cuantizado que se descarga.

## Capacidades

- Traduccion automatica de texto en ingles a ucraniano, unico par y unica direccion soportados.
- Inferencia en CPU mediante CTranslate2 con pesos INT8, sin necesidad de GPU.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- Tokenizacion SentencePiece integrada en el flujo de CTranslate2.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni de etiquetas think.
- No tiene capacidades multimodales (sin vision ni audio).
- No es un modelo conversacional ni de instrucciones: no hay plantilla de chat.

## Casos de uso

- Traduccion por lotes de documentacion tecnica de ingles a ucraniano: el modelo procesa ficheros de texto plano o Markdown con CTranslate2 en CPU, lo que permite integrarlo en pipelines de localizacion sin GPU dedicada.
- Localizacion de interfaces y cadenas de producto: al ser un modelo de 0,1 GB y decodificacion rapida en CPU, encaja en flujos de CI que traducen ficheros de recursos (JSON, YAML, `.po`) en cada release.
- Traduccion de contenido editorial y noticias: la evaluacion en FLORES-200 (dominio noticioso y enciclopedico) con spBLEU 35,07 y chrF 54,85 indica un rendimiento razonable en prosa informativa, que es el registro sobre el que se midio.
- Servicio de traduccion bajo demanda en entornos sin GPU: al estar cuantizado a INT8 y no requerir CUDA, puede desplegarse en contenedores pequenos o en servidores de CPU compartidos.
- Traduccion de subtitulos y transcripciones en ingles hacia ucraniano: el modelo trabaja frase a frase, por lo que se puede segmentar el texto y traducir cada segmento con beam search, manteniendo coherencia a nivel de oracion.
- Base para ajuste fino adicional: al estar bajo CC-BY-4.0 y con el procedimiento LoRA documentado y reproducible (semilla 42, 50 pasos), sirve como punto de partida para adaptar el par en-uk a un dominio concreto con un coste de computo minimo.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 sobre CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| `translate-windy-hplt-en-uk` | 35,07 | 54,85 |
| Upstream (pre-fog) | 35,1 | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en CPU; en GPU, el modelo INT8 de 0,1 GB ocupa menos de 0,5 GB de memoria, aunque no se publican requisitos especificos.
- GPU recomendadas: no se especifican; el artefacto esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en equipos sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto), con bindings de Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput estimados: no disponibles; la unica referencia de configuracion es beam 4 sobre CPU en la evaluacion FLORES-200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `translate-windy-hplt-en-uk` | no disponible | no disponible | spBLEU 35,07 / chrF 54,85 en FLORES-200 | CC-BY-4.0 | CTranslate2 INT8, 0,1 GB |
| `HPLT/translate-en-uk-v2.0-hplt_opus` (upstream) | no disponible | no disponible | spBLEU 35,1 en FLORES-200 | CC-BY-4.0 | Marian nativo (`.npz`, `.spm`, `.vocab`), `inference: false` |
| Otros modelos en-uk de Marian o NLLB | no disponible | no disponible | no disponible | variable | no disponible |

La unica comparativa con datos es frente al modelo upstream del que deriva: la diferencia de spBLEU es de 0,03 puntos, coherente con un ajuste LoRA de delta maxima 4,643e-05. No se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas y una sola direccion: ingles a ucraniano. No traduce de ucraniano a ingles ni otros pares.
- La evaluacion se limita a FLORES-200 (200 frases de prosa noticiosa y enciclopedica), que dice poco sobre registro conversacional, jerga tecnica o texto informal.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU y chrF).
- Riesgo de alucinacion y de traducciones fluidas pero incorrectas en segmentos ambiguos, propio de los modelos Marian sin verificacion posterior.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion. La model card indica que la propia notice del repositorio cumple esa atribucion respecto al proyecto HPLT.
- Windstorm Labs no entreno el modelo base; cualquier garantia sobre calidad de los datos de entrenamiento originales depende de HPLT.
- El repositorio upstream esta marcado como `inference: false` y una conversion previa a formato transformers corrompio los pesos; conviene usar el artefacto CTranslate2 publicado y verificar los hashes SHA-256 documentados.
- No dispone de plantilla de chat ni de instrucciones: no debe usarse como asistente conversacional.
- El numero de descargas (6) y de likes (0) es muy bajo, por lo que no hay validacion comunitaria significativa del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-uk
- Modelo base: https://huggingface.co/HPLT/translate-en-uk-v2.0-hplt_opus
- Ficha y puntuaciones en el catalogo del autor: https://windytranslate.com/models/translate-windy-hplt-en-uk
- Demo web sin codigo: https://windytraveler.com
