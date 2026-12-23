# WindyTranslate/translate-windy-hplt-mr-en

## Resumen

`translate-windy-hplt-mr-en` es un modelo de traduccion automatica neuronal bilingue marati-ingles (mr a en) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un ajuste fino mediante LoRA del modelo `HPLT/translate-mr-en-v2.0-hplt_opus`, desarrollado originalmente por el proyecto HPLT, que a su vez deriva de la arquitectura Marian NMT. El resultado se ha convertido a CTranslate2 y cuantizado a INT8 para maximizar la velocidad de inferencia en CPU.

El modelo resuelve un caso de uso muy concreto: traducir texto de marati a ingles en entornos donde no hay GPU disponible o donde el coste de computo debe ser minimo. Al estar empaquetado en CTranslate2 INT8 con un tamano de repositorio de 0,1 GB, es adecuado para despliegues ligeros en servidores modestos, contenedores o incluso dispositivos locales. Su relevancia radica en la combinacion de licencia permisiva (CC-BY-4.0), huella reducida y un pipeline de traduccion listo para produccion.

La informacion publicada es limitada: no se detallan el numero de parametros, la longitud de contexto ni los idiomas soportados mas alla del par mr-en. La evaluacion se reduce a una unica medicion sobre FLORES-200 devtest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | marati (mr) a ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT, un transformer encoder-decoder disenado especificamente para traduccion automatica. El punto de partida es `HPLT/translate-mr-en-v2.0-hplt_opus`, un modelo bilingue entrenado por el proyecto HPLT sobre datos paralelos de OPUS. Sobre esa base, Windstorm Labs aplico un ajuste fino con LoRA de rango 8 y alpha 16, con una tasa de aprendizaje de 2.5e-06 durante 50 pasos, dirigido a los modulos `q_proj` y `v_proj`, con semilla 42.

Los datos de entrenamiento del ajuste fino consisten en 2.000 pares de frases de `opus100_mr-en`. Tras el ajuste, los pesos LoRA se fusionaron en los pesos base, modificando 36 tensores, y el artefacto resultante se convirtio a CTranslate2 y se cuantizo a INT8. El autor publica hashes SHA-256 tanto del `model.bin` base como del modelo final, verificados tras la cuantizacion. No se documenta el volumen total de tokens de entrenamiento del modelo original ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traduccion automatica bilingue de marati a ingles.
- Inferencia optimizada en CPU gracias a la cuantizacion INT8 y al runtime CTranslate2.
- Decodificacion con busqueda por haz (beam search), con beam 4 en la evaluacion publicada.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingue mas alla del par mr-en.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de contenido editorial marati a ingles: el modelo puede procesar articulos de noticias o textos enciclopedicos, el dominio en el que se evaluo con FLORES-200, y producir traducciones en ingles con calidad medida por spBLEU y chrF.
- Localizacion de interfaz de usuario en aplicaciones: al ser un modelo de 0,1 GB en INT8, puede desplegarse en el mismo servidor de aplicaciones para traducir cadenas de texto de marati a ingles sin depender de APIs externas.
- Procesamiento por lotes en pipelines de datos: su bajo requisito de recursos permite integrarlo en flujos de traduccion masiva de corpus marati a ingles en CPU, con coste de computo reducido.
- Soporte en sistemas de atencion al cliente: puede traducir consultas o mensajes escritos en marati para que un equipo angloparlante las entienda, siempre que se acepte la ausencia de evaluacion humana y se revise la salida.
- Traduccion de documentacion tecnica interna: util para equipos que reciben documentacion en marati y necesitan una version en ingles para su consumo interno, con revision posterior.
- Integracion en aplicaciones web o moviles sin GPU: el formato CTranslate2 permite ejecutar el modelo en entornos con recursos limitados, como contenedores pequenos o servidores de bajo coste.
- Investigacion en traduccion de bajos recursos: sirve como linea base reproducible para experimentos con el par mr-en, dado que el autor publica hashes y detalles del ajuste LoRA.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 28.39 |
| chrF | 55.13 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible, ni evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU documentado; el repositorio ocupa 0,1 GB en INT8.
- GPU recomendadas: no disponibles; el modelo esta optimizado para CPU con CTranslate2.
- Cabe en GPU consumer: si, dado su tamano reducido (0,1 GB), aunque no se documenta rendimiento en GPU.
- Opciones de despliegue: CTranslate2 (runtime nativo documentado); no se documentan otros formatos como GGUF, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la evaluacion se ejecuto en CPU con INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-mr-en | no disponible | no disponible | spBLEU 28.39 / chrF 55.13 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-mr-en-v2.0-hplt_opus | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |
| Otros modelos mr-en | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado es el modelo base del que deriva, `HPLT/translate-mr-en-v2.0-hplt_opus`; no se dispone de sus metricas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse sobre OPUS y FLORES-200, puede heredar los sesgos de esos corpus.
- Riesgo de alucinacion: propio de los modelos NMT; no se ha realizado evaluacion humana para cuantificarlo.
- Limitaciones de contexto o idioma: el modelo solo cubre el par marati-ingles; no se documenta la longitud maxima de secuencia.
- Restricciones de licencia: CC-BY-4.0 exige atribucion; el autor indica que la atribucion a HPLT se mantiene y que el modelo fue modificado por Windstorm Labs.
- Caveat para produccion: el ajuste fino se realizo con solo 2.000 pares de frases y 50 pasos, por lo que la mejora sobre el modelo base puede ser limitada; la evaluacion se basa en 200 frases de un unico dominio (noticias y prosa enciclopedica) y no se ha validado en otros dominios.
- No se documenta soporte de otros formatos de despliegue ni rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-mr-en
- Modelo base: https://huggingface.co/HPLT/translate-mr-en-v2.0-hplt_opus
- Catalogo y puntuaciones del autor: https://windytranslate.com/models/translate-windy-hplt-mr-en
- Aplicacion web del autor: https://windytraveler.com
