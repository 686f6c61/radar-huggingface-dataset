# WindyTranslate/translate-windy-hplt-en-he

## Resumen

`translate-windy-hplt-en-he` es un modelo de traduccion automatica neuronal para el par de idiomas ingles a hebreo (en a he), desarrollado por Windstorm Labs (catalogo WindyTranslate) a partir del modelo base `HPLT/translate-en-he-v2.0-hplt_opus` del proyecto HPLT. Se trata de un modelo Marian (transformer seq2seq de traduccion) convertido a CTranslate2 y cuantizado a INT8 para inferencia rapida en CPU, con un tamano de repositorio de 0,1 GB.

El modelo se ha obtenido mediante un ajuste fino con LoRA sobre el release original de Marian, fusionando despues los adaptadores en los pesos base y cuantizando a INT8. Su relevancia radica en que ofrece traduccion en-he con un consumo de recursos minimo, apta para despliegues en CPU sin GPU, integrable en pipelines de traduccion de bajo coste.

La informacion disponible sobre arquitectura, numero de parametros y contexto es limitada: la model card solo indica que deriva de un modelo Marian y detalla el proceso de ajuste y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq de traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica neuronal. El release upstream es `HPLT/translate-en-he-v2.0-hplt_opus`, del proyecto HPLT, entrenado sobre datos paralelos Opus. Windstorm Labs realizo un ajuste fino con LoRA de rango 8 y alpha 16, con tasa de aprendizaje 2,5e-06 durante 50 pasos, aplicando los adaptadores a los modulos `q_proj` y `v_proj`, con semilla 42 y 36 tensores modificados.

Los datos de entrenamiento del ajuste fino consistieron en 2.000 pares de frases de `opus100_en-he`. Tras fusionar los adaptadores en los pesos base, el modelo se cuantizo a INT8 para su uso con CTranslate2. La model card incluye hashes SHA-256 tanto del `model.bin` base como del artefacto publicado, verificados tras la cuantizacion.

## Capacidades

- Traduccion automatica de texto del ingles al hebreo (unico par de idiomas soportado).
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search; la evaluacion usa beam 4).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- No se documenta soporte multilingue mas alla del par en-he.

## Casos de uso

- Traduccion de contenido editorial y noticias del ingles al hebreo: el modelo se ha evaluado en FLORES-200, un corpus de prosa periodistica y enciclopedica, por lo que es adecuado para traducir articulos y textos informativos.
- Traduccion en servidores sin GPU: al estar cuantizado a INT8 y distribuido en CTranslate2, puede ejecutarse en CPU con un consumo de memoria reducido, ideal para entornos de bajo coste.
- Procesamiento por lotes de documentacion: integrable en pipelines de traduccion masiva de documentos en ingles hacia hebreo sin requerir aceleradores hardware.
- Traduccion integrada en aplicaciones web: la model card menciona la aplicacion Windy Traveler, lo que sugiere su uso en interfaces de traduccion de navegador para usuarios finales.
- Localizacion de contenidos de producto: para equipos que necesitan traducir fichas, descripciones o textos de interfaz del ingles al hebreo con un modelo ligero y desplegable en infraestructura propia.
- Prototipado y experimentacion en investigacion de MT: como punto de partida para comparativas o ajustes adicionales sobre un modelo Marian ya cuantizado y con licencia permisiva CC-BY-4.0.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 39,59 |
| chrF | 56,34 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. No se realizo evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en INT8, por lo que el modelo cabe en memoria RAM/VRAM muy reducida.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU con CTranslate2.
- Cabe en GPU de consumo: si, dado el tamano del artefacto (0,1 GB), aunque el caso de uso principal es CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); no se documentan otros formatos como GGUF, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo deriva de `HPLT/translate-en-he-v2.0-hplt_opus`, que seria el comparable directo (mismo par en-he, misma arquitectura Marian), pero no se han facilitado metricas de ese modelo base para contrastar.

## Limitaciones y advertencias

- Unico par de idiomas: solo traduce de ingles a hebreo; no soporta la direccion inversa ni otros idiomas.
- Evaluacion limitada: los resultados de FLORES-200 se basan en 200 frases de prosa periodistica y enciclopedica; no se realizo evaluacion humana.
- Riesgo de alucinacion y errores en dominios especializados: al ser un modelo de traduccion ajustado con solo 2.000 pares de frases, su rendimiento en dominios tecnicos, legales o medicos no esta garantizado.
- Ajuste fino muy corto: 50 pasos con LoRA rango 8 sobre 2.000 pares; las mejoras respecto al modelo base pueden ser marginales.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a HPLT y a Windstorm Labs; es necesario conservar la atribucion.
- Contexto no documentado: se desconoce la longitud maxima de secuencia soportada, lo que limita el diseno de pipelines con textos largos.
- Sin datos de sesgos: no se documentan analisis de sesgo ni de calidad en subdominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-he
- Modelo base: https://huggingface.co/HPLT/translate-en-he-v2.0-hplt_opus
- Catalogo de modelos WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-he
- Aplicacion Windy Traveler: https://windytraveler.com
