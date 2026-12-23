# WindyTranslate/translate-windy-hplt-lt-en

## Resumen

`translate-windy-hplt-lt-en` es un modelo de traduccion automatica neuronal bilingue lituano-ingles, publicado por WindyTranslate (Windstorm Labs) y derivado del modelo `HPLT/translate-lt-en-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 con cuantizacion INT8 y esta pensado para inferencia eficiente en CPU, con un tamano de repositorio de aproximadamente 0,1 GB.

El modelo parte de la arquitectura Marian (transformer encoder-decoder) del modelo base y anade un ajuste fino LoRA minimo, denominado "windy hallmark", fusionado sobre los pesos originales. El cambio es deliberadamente pequeno: rango 8, alpha 16, 50 pasos, tasa de aprendizaje 2.5e-06 y solo 36 tensores modificados, con un delta maximo absoluto de 3.452e-05. La contribucion practica del repositorio es la recuperacion y conversion correcta de los pesos originales `.npz` de Marian a CTranslate2, ya que una conversion previa a formato transformers corrompio los pesos.

Es relevante por su perfil de despliegue: un modelo de traduccion bilingue, cuantizado a INT8, con licencia CC-BY-4.0 que permite uso comercial con atribucion, y con evaluacion publicada sobre FLORES-200 (spBLEU 28,5 y chrF 53,37).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | lituano (lt) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de `.npz` de Marian |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian del base `HPLT/translate-lt-en-v2.0-hplt_opus`, un transformer encoder-decoder disenado para traduccion automatica neuronal. Sobre esos pesos se aplico un ajuste fino LoRA con rango 8 y alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos de entrenamiento, semilla 42 (reproducible) y modulos objetivo `q_proj` y `v_proj`. Los datos de entrenamiento del ajuste fueron 2000 pares de frases de `opus100_lt-en`.

El resultado del ajuste es marginal por diseno: 36 tensores modificados y un delta maximo absoluto de peso de 3.452e-05, lo que implica que el comportamiento del modelo es practicamente identico al del base HPLT. La innovacion tecnica relevante no esta en el entrenamiento sino en el proceso de conversion: el autor documenta que una conversion anterior a formato transformers corrompio los pesos y produjo salidas no traducibles, y que el modelo se recupero el 2026-07-26 convirtiendo el `.npz` original con el conversor oficial de Marian. Se publican hashes SHA-256 del `model.bin` base y del artefacto final, verificados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica bilingue de lituano a ingles, unico par de idiomas soportado.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de vision, audio ni generacion de codigo.
- No es un modelo conversacional multilingue: su alcance es la traduccion lt a en.

## Casos de uso

- Traduccion de contenido editorial lituano a ingles: el modelo puede traducir articulos de noticias y textos enciclopedicos con calidad medida en FLORES-200 (spBLEU 28,5), un dominio que coincide con el tipo de texto de la evaluacion publicada.
- Localizacion de documentacion tecnica de lituano a ingles en pipelines por lotes: su formato CTranslate2 INT8 permite procesar grandes volumenes en CPU sin GPU, reduciendo coste de infraestructura.
- Traduccion de catalogo de productos y fichas de comercio electronico: al ser un modelo pequeno (0,1 GB) se puede desplegar en contenedores ligeros junto a servicios web existentes.
- Preprocesado de corpus para entrenamiento de modelos mayores: util para generar traducciones de referencia o datos paralelos en tareas de investigacion sobre lituano.
- Traduccion en entornos con recursos limitados o sin GPU: la cuantizacion INT8 y el soporte de CTranslate2 permiten ejecucion en servidores modestos o incluso en portatiles.
- Integracion en herramientas de traduccion asistida por ordenador (CAT): el modelo puede servir como motor de sugerencias en memoria de traduccion para traductores profesionales que trabajen con lituano.
- Uso comercial con atribucion: la licencia CC-BY-4.0 permite incorporar el modelo en productos de pago siempre que se mantenga la atribucion a HPLT y Windstorm Labs.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-lt-en | 28,5 | 53,37 |
| Upstream HPLT (pre-fog) | 28,17 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto publicado, que esta cuantizado a INT8 y orientado a CPU; el repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer, aunque su despliegue documentado es en CPU.
- Cabe en GPU consumer: si, por su tamano reducido (0,1 GB en disco), en practicamente cualquier GPU moderna, incluidas GTX/RTX de gama baja.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio); tambien puede convertirse a otros formatos, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-lt-en | no disponible | no disponible | spBLEU 28,5 / chrF 53,37 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-lt-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 28,17 (FLORES-200) | CC-BY-4.0 | Hugging Face, Marian `.npz` |
| Otros modelos lt-en de Marian/NLLB | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base HPLT, del que deriva: la diferencia en spBLEU es de 0,33 puntos, coherente con un ajuste LoRA de solo 50 pasos. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre un par de idiomas (lituano a ingles); no soporta direccion inversa ni otros idiomas.
- La evaluacion se realizo sobre FLORES-200, que contiene prosa periodistica y enciclopedica; no hay garantias sobre registro conversacional, jerga tecnica ni textos informales.
- No se realizo evaluacion humana; las metricas automaticas (spBLEU, chrF) pueden no reflejar la calidad percibida.
- Riesgo de alucinacion en traduccion: como cualquier modelo neuronal, puede generar contenido no presente en la fuente, especialmente con entradas ambiguas o fuera de dominio.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; es obligatorio mantener la referencia al proyecto HPLT y a Windstorm Labs.
- El autor declara explicitamente que Windstorm Labs no entreno el modelo base; la atribucion al proyecto HPLT es necesaria.
- El ajuste LoRA es minimo (delta maximo 3.452e-05), por lo que las mejoras sobre el base son marginales y no debe esperarse un cambio de comportamiento sustancial.
- La model card advierte de que una conversion previa a formato transformers corrompio los pesos; se recomienda usar el artefacto CTranslate2 publicado y verificar el hash SHA-256 del `model.bin`.
- El modelo base estaba marcado como `inference: false` en HPLT; el despliegue debe hacerse con CTranslate2, no con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-lt-en
- Modelo base: https://huggingface.co/HPLT/translate-lt-en-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-lt-en
- Aplicacion web: https://windytraveler.com
