# WindyTranslate/translate-windy-hplt-en-eo

## Resumen

`translate-windy-hplt-en-eo` es un modelo de traduccion automatica neuronal bilingue (ingles a esperanto) publicado por WindyTranslate, derivado del modelo `HPLT/translate-en-eo-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con baja latencia, sin necesidad de GPU.

El modelo parte de la arquitectura Marian (transformer encoder-decoder para traduccion) del modelo original en formato nativo `.npz` y aplica un ajuste fino LoRA deliberadamente minimo ("windy hallmark") que modifica 36 tensores con un delta maximo de peso de 3,298e-05. El resultado es practicamente equivalente al modelo base, pero empaquetado para despliegue directo con CTranslate2.

Su relevancia practica radica en que resuelve un problema de distribucion: HPLT publica sus modelos en formato nativo Marian marcados como `inference: false`, y una conversion previa a formato transformers corrompio los pesos. Esta version recupera el modelo desde el `.npz` original con el conversor oficial de Marian y lo entrega listo para usar con la libreria `ctranslate2`. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) a esperanto (eo); par unico |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`); base original en `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian del base `HPLT/translate-en-eo-v2.0-hplt_opus`, un transformer encoder-decoder especializado en traduccion automatica neuronal. El detalle de capas, dimensiones y datos de preentrenamiento del modelo HPLT original no se proporciona en la informacion disponible.

Sobre esos pesos se aplico un ajuste fino LoRA minimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_en-eo`. El LoRA se fusiono en los pesos base, modificando 36 tensores con un delta absoluto maximo de 3,298e-05, es decir, un cambio practicamente nulo respecto al modelo original. La model card incluye hashes SHA-256 del `model.bin` base y del artefacto final para verificar la procedencia.

La innovacion tecnica relevante no esta en el entrenamiento sino en la recuperacion y empaquetado: la conversion desde el `.npz` original con el conversor oficial de Marian y la exportacion a CTranslate2 INT8, verificada sobre el artefacto cuantizado que se descarga.

## Capacidades

- Traduccion automatica de texto del ingles al esperanto, unico par de idiomas soportado.
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion por haz (la evaluacion usa beam 4).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingue limitada al par en-eo; no se documentan otros idiomas.

## Casos de uso

- Traduccion de contenidos web al esperanto: el modelo puede traducir articulos o paginas en ingles a esperanto en un servidor sin GPU, usando CTranslate2 en CPU, lo que abarata el despliegue para proyectos de la comunidad esperantista.
- Localizacion de documentacion tecnica: integrado en un pipeline de preprocesado de texto, traduce parrafos en ingles a esperanto antes de publicarlos, con la ventaja de un artefacto de 0,1 GB facil de versionar.
- Traduccion por lotes en entornos con recursos limitados: al caber en CPU y ocupar poco espacio, es adecuado para procesar grandes volumenes de frases en contenedores pequenos o funciones serverless.
- Servicio de traduccion en navegador o aplicacion web: la model card menciona Windy Traveler como interfaz sin codigo, por lo que el modelo puede servir de backend para traduccion interactiva de frases cortas.
- Investigacion en traduccion automatica de bajos recursos: el esperanto es un idioma con menos datos que el ingles; este modelo sirve como linea base reproducible (semilla 42, LoRA documentado) para experimentos comparativos.
- Generacion de corpus paralelos en-eo: traduciendo texto en ingles se pueden crear pares alineados para entrenar o evaluar otros sistemas, dado que el modelo esta verificado sobre FLORES-200.
- Evaluacion de pipelines CTranslate2: por su tamano reducido y su procedencia documentada con hashes, es util como caso de prueba para validar despliegues de CTranslate2 en produccion.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-eo | 31,29 | 55,99 |
| Upstream HPLT, pre-fog | 31,13 | no disponible |

La diferencia de 0,16 puntos de spBLEU respecto al modelo base es marginal, coherente con el delta de pesos casi nulo del ajuste LoRA. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU con CTranslate2 INT8.
- Tamano del repositorio: 0,1 GB, por lo que el artefacto cabe holgadamente en memoria RAM de cualquier equipo.
- GPU recomendadas: no se especifican; no requiere GPU.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluacion se hizo en CPU con beam 4 sobre 200 frases, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-eo | no disponible | no disponible | spBLEU 31,29 / chrF 55,99 en FLORES-200 | CC-BY-4.0 | CTranslate2 INT8, 0,1 GB |
| HPLT/translate-en-eo-v2.0-hplt_opus | no disponible | no disponible | spBLEU 31,13 en FLORES-200 | CC-BY-4.0 | Marian nativo (`.npz`), `inference: false` |
| Otros modelos en-eo | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el modelo base del que deriva; las diferencias de rendimiento son minimas y la ventaja de esta version es el formato listo para inferencia.

## Limitaciones y advertencias

- Un unico par de idiomas: ingles a esperanto; no traduce en sentido inverso ni otros idiomas.
- La evaluacion se basa en FLORES-200, que es prosa periodistica y enciclopedica; el comportamiento en registro conversacional no esta medido.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser un modelo Marian de traduccion, el riesgo principal es la traduccion incorrecta de terminos especializados o frases ambiguas.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion; la model card indica que la propia ficha proporciona esa atribucion.
- El autor no entreno el modelo base; cualquier reclamacion sobre calidad de los pesos originales corresponde al proyecto HPLT.
- La model card advierte de que una conversion previa a formato transformers corrompio los pesos; no se debe usar esa version.
- No se documentan longitudes maximas de secuencia; para textos largos habra que segmentar en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-eo
- Modelo base: https://huggingface.co/HPLT/translate-en-eo-v2.0-hplt_opus
- Ficha del catalogo Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-eo
- Interfaz web Windy Traveler: https://windytraveler.com
