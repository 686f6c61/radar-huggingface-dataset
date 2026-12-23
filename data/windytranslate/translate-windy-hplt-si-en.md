# WindyTranslate/translate-windy-hplt-si-en

## Resumen

`translate-windy-hplt-si-en` es un modelo de traduccion automatica neuronal bilingue esloveno-ingles (si a en) publicado por WindyTranslate, un catalogo abierto de modelos de traduccion. Deriva del modelo Marian de HPLT `HPLT/translate-si-en-v2.0-hplt_opus`, convertido al formato CTranslate2 y cuantizado a INT8 para inferencia eficiente en CPU. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el caracter compacto de una arquitectura Marian de tipo encoder-decoder.

El modelo incorpora un ajuste fino LoRA deliberadamente minimo (rango 8, alpha 16, 50 pasos, tasa de aprendizaje 2,5e-06) fusionado en los pesos base, que modifica 36 tensores con una delta absoluta maxima de 3,140e-05. Segun la model card, la evaluacion en FLORES-200 devtest (200 frases, beam 4, INT8 en CPU) obtiene 27,46 spBLEU y 52,89 chrF, frente a 25,35 spBLEU del modelo upstream previo al ajuste.

Su relevancia radica en que recupera un modelo que habia sido descartado por una conversion defectuosa a formato transformers: la model card documenta que el fallo estaba en la conversion y no en los pesos originales, y que se recupero convirtiendo el `.npz` nativo de Marian con el conversor oficial. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | esloveno (si) a ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | HPLT/translate-si-en-v2.0-hplt_opus |
| Libreria | ctranslate2 |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica neuronal. El modelo base fue entrenado por el proyecto HPLT y publicado en formato nativo Marian (`.npz` + `.spm` + `.vocab`), marcado con `inference: false` en el repositorio original. La conversion a CTranslate2 se realizo con el conversor oficial de Marian tras un intento previo fallido de conversion a formato transformers que corrompio los pesos.

Sobre los pesos base se aplico un ajuste fino LoRA minimo denominado "windy hallmark": rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible). Los datos de entrenamiento fueron 2000 pares de frases de `Helsinki-NLP/opus-100` (en-si) del hub. Se modificaron 36 tensores con una delta absoluta maxima de 3,140e-05. La model card incluye hashes SHA-256 de procedencia para el `model.bin` base y el resultante, verificados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica bilingue de esloveno a ingles.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con beam search (la evaluacion usa beam 4).
- Modelo compacto (0,1 GB) apto para despliegue en entornos con recursos limitados.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- No es multilingue: cubre un unico par de idiomas (si a en).

## Casos de uso

- Traduccion de documentacion tecnica eslovena a ingles: el modelo puede procesar textos de caracter enciclopedico y periodistico con calidad medida en FLORES-200 (27,46 spBLEU), adecuado para documentacion de producto o articulos.
- Preprocesado de corpus para entrenamiento de modelos: traduccion masiva de texto esloveno a ingles en pipelines de preparacion de datos, aprovechando la inferencia INT8 en CPU para reducir costes.
- Traduccion en entornos sin GPU: al ejecutarse en CTranslate2 INT8 sobre CPU con un repositorio de 0,1 GB, es viable en servidores modestos o contenedores ligeros.
- Localizacion de contenido web: traduccion de paginas o articulos de esloveno a ingles como paso previo a revision humana, dado el registro predominantemente informativo de los datos de evaluacion.
- Traduccion de consultas o formularios en aplicaciones: integracion en servicios backend que reciben texto en esloveno y necesitan una version en ingles para busqueda o analisis.
- Prototipado de sistemas de traduccion: como linea base reproducible (semilla 42, hashes documentados) para comparar frente a modelos mayores o ajustes posteriores.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-si-en | 27,46 | 52,89 |
| upstream, pre-fog (HPLT base) | 25,35 | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo esta pensado para ejecucion en CPU con INT8; el repositorio ocupa 0,1 GB).
- GPU recomendadas: no disponible; al ser un modelo Marian compacto en CTranslate2, puede ejecutarse en GPU de gama baja, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos pocos GB de memoria, aunque no se proporcionan cifras exactas.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la evaluacion se realizo en CPU con beam 4, sin cifras de velocidad publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-si-en | no disponible | no disponible | 27,46 spBLEU / 52,89 chrF (FLORES-200) | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-si-en-v2.0-hplt_opus (base) | no disponible | no disponible | 25,35 spBLEU (pre-fog) | CC-BY-4.0 | Hugging Face (Marian nativo, `inference: false`) |
| Otros modelos si-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base de HPLT, con una mejora de 2,11 puntos de spBLEU tras el ajuste LoRA. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: esloveno a ingles; no traduce en sentido inverso ni a otros idiomas.
- FLORES-200 contiene prosa periodistica y enciclopedica, por lo que la evaluacion dice poco sobre registros conversacionales o informales.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU y chrF).
- Riesgo de alucinacion y errores en textos fuera de dominio no cuantificado.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion; la model card indica que la propia noticia de atribucion cumple este requisito.
- Windstorm Labs no entreno el modelo base; la procedencia y los hashes SHA-256 estan documentados para verificar la integridad del artefacto.
- La model card advierte de que una conversion previa a formato transformers corrompio los pesos; debe usarse el artefacto CTranslate2 publicado, no conversiones alternativas.
- No se proporcionan datos sobre sesgos, longitud de contexto ni comportamiento con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-si-en
- Modelo base: https://huggingface.co/HPLT/translate-si-en-v2.0-hplt_opus
- Catalogo de modelos Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-si-en
- Aplicacion web Windy Traveler: https://windytraveler.com
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
