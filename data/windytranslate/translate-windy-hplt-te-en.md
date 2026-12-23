# WindyTranslate/translate-windy-hplt-te-en

## Resumen

`translate-windy-hplt-te-en` es un modelo de traduccion automatica neuronal bilingue para el par telugu-ingles (te a en), publicado por WindyTranslate (Windstorm Labs) y derivado del modelo base `HPLT/translate-te-en-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 con cuantizacion INT8, lo que permite inferencia en CPU con un tamano de repositorio de aproximadamente 0,1 GB.

El modelo parte de la arquitectura Marian y ha sido recuperado a partir de los ficheros originales `.npz` de HPLT mediante el conversor oficial de Marian, tras un intento previo de conversion a formato transformers que corrompio los pesos. Sobre los pesos recuperados se aplico un ajuste fino LoRA minimo (rango 8, alpha 16, 50 pasos, 2000 pares de frases de opus100_te-en) fusionado en los pesos base, que modifico 36 tensores con un delta absoluto maximo de 4,013e-05.

Su relevancia radica en que ofrece un artefacto listo para produccion, verificado sobre el propio binario cuantizado, para un par de idiomas con poca oferta de modelos abiertos, con licencia CC-BY-4.0 que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | telugu (te) a ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer seq2seq con encoder y decoder orientado a traduccion automatica neuronal, heredada del modelo base `HPLT/translate-te-en-v2.0-hplt_opus`. Los pesos originales se distribuyen en formato nativo Marian (`.npz`, `.spm`, `.vocab`) y se convirtieron con el conversor oficial de Marian a CTranslate2. El detalle de datos de entrenamiento del modelo base (numero de tokens, composicion del corpus) no esta disponible en la informacion proporcionada.

Sobre el modelo base se aplico un ajuste fino LoRA deliberadamente minimo, denominado "windy hallmark", con rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 y 2000 pares de frases de opus100_te-en. El ajuste modifico 36 tensores con un delta absoluto maximo de 4,013e-05, por lo que el comportamiento del modelo es practicamente identico al del base y las mejoras observadas en evaluacion deben interpretarse con cautela. La procedencia se documenta con hashes SHA-256 tanto del `model.bin` base como del artefacto publicado, verificados sobre el binario cuantizado descargable.

## Capacidades

- Traduccion automatica de texto de telugu a ingles.
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- Compatibilidad con el ecosistema CTranslate2 (integracion en pipelines de traduccion, servidores y librerias que consumen este formato).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada al par te-en; no traduce a otros idiomas ni en sentido inverso (en a te).

## Casos de uso

- Traduccion de contenido editorial y noticias en telugu a ingles: el modelo esta evaluado en FLORES-200, un corpus de prosa periodistica y enciclopedica, por lo que es adecuado para este registro concreto.
- Localizacion de documentacion tecnica: se puede integrar como paso de preprocesado en pipelines que convierten manuales o articulos en telugu a ingles antes de su publicacion o indexacion.
- Procesamiento de corpus para investigacion linguistica: traduccion masiva de textos en telugu a ingles para construir datasets paralelos o alimentar analisis posteriores.
- Indexacion y busqueda multilingue: traduccion de consultas o documentos en telugu a ingles para unificarlos en un indice en ingles y permitir recuperacion cruzada.
- Moderacion de contenido: traduccion previa de mensajes en telugu a ingles para aplicar clasificadores entrenados solo en ingles.
- Despliegue en entornos sin GPU: al estar cuantizado en INT8 y ocupar aproximadamente 0,1 GB, puede ejecutarse en servidores CPU o incluso en dispositivos con recursos limitados, lo que lo hace util para servicios de traduccion de bajo coste.
- Traduccion por lotes en pipelines de datos: su formato CTranslate2 permite procesar grandes volumenes de frases en CPU con un consumo de memoria reducido.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 sobre CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 32,82 | 57,61 |
| Upstream, pre-fog | 30,74 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y el repositorio ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres, aunque su uso previsto es CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa), y servidores o wrappers compatibles con CTranslate2; no se distribuye en GGUF ni en safetensors.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `translate-windy-hplt-te-en` | no disponible | no disponible | spBLEU 32,82 / chrF 57,61 en FLORES-200 devtest | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| `HPLT/translate-te-en-v2.0-hplt_opus` (base) | no disponible | no disponible | spBLEU 30,74 (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Otros modelos te-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion disponible es el modelo base de HPLT, del que este deriva. No se dispone de datos de otros modelos comparables para el par te-en.

## Limitaciones y advertencias

- Un solo par de idiomas: telugu a ingles; no soporta traduccion inversa ni otros idiomas.
- La evaluacion se limita a FLORES-200, prosa periodistica y enciclopedica, por lo que el rendimiento en registro conversacional o informal no esta caracterizado.
- No se realizo evaluacion humana; las metricas automaticas pueden no reflejar la calidad percibida.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos NMT, especialmente en entradas largas, ruidosas o fuera de dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un corpus web (HPLT/Opus) puede heredar sesgos de dichas fuentes.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; el aviso de la model card proporciona dicha atribucion y debe conservarse.
- El ajuste LoRA aplicado es minimo (delta maximo de 4,013e-05), por lo que las diferencias frente al modelo base son muy pequenas y las mejoras reportadas deben interpretarse con precaucion.
- La longitud de contexto no esta documentada; para frases muy largas conviene segmentar la entrada.
- El modelo base no fue entrenado por Windstorm Labs; la responsabilidad sobre los datos de entrenamiento originales recae en el proyecto HPLT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-te-en
- Modelo base: https://huggingface.co/HPLT/translate-te-en-v2.0-hplt_opus
- Catalogo y ficha del modelo en WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-te-en
- Aplicacion web Windy Traveler: https://windytraveler.com
