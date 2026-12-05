# robzchhangte/mizosent

## Resumen

MizoSent es un conjunto de modelos para la deteccion de limites de oracion (sentence boundary detection, SBD) en mizo (lushai), una lengua tibeto-birmana de bajos recursos hablada principalmente en Mizoram (India). Lo desarrolla Robert Lalramhluna (usuario robzchhangte) en el marco del benchmark MizoSBD, presentado en ICON 2026. El repositorio no contiene un unico modelo, sino cinco aproximaciones distintas al mismo problema: un CRF y una regresion logistica sobre caracteristicas disenadas a mano, un BiLSTM con embeddings de caracter y token, un modelo Punkt de NLTK entrenado sobre texto mizo y un `xlm-roberta-base` ajustado.

La relevancia del proyecto es practica: la segmentacion de oraciones es un paso previo imprescindible para tokenizacion, traduccion automatica, resumen o analisis sintactico, y las herramientas estandar (Punkt, splitters basados en reglas) fallan en lenguas de bajos recursos por falta de datos y por convenciones ortograficas propias. MizoSent ofrece una alternativa entrenada especificamente para mizo y una evaluacion consciente de abreviaturas.

El repositorio ocupa 1,1 GB y se distribuye bajo licencia MIT. No es un modelo generativo ni un LLM: es un conjunto de clasificadores de puntuacion candidata, salvo el caso del CRF, que expone una interfaz directa de division de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: CRF, regresion logistica, BiLSTM y `xlm-roberta-base` ajustado (transformer encoder) |
| Parametros totales | No disponible de forma agregada; el componente transformer parte de `xlm-roberta-base` (aproximadamente 278 M de parametros), el resto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ficheros serializados `.pkl`/`.pt`) |
| Idiomas soportados | Mizo (codigo ISO `lus`) |
| Licencia | MIT |
| Formato de pesos | safetensors, `.pkl` (pickle de Python), `.pt` (PyTorch) y directorio de transformer |

## Arquitectura y entrenamiento

El repositorio agrupa cinco sistemas entrenados sobre el benchmark MizoSBD, que cubre texto de noticias, documentos gubernamentales y texto eclesiastico en mizo. El CRF y la regresion logistica operan sobre el mismo conjunto de caracteristicas disenadas a mano; el BiLSTM combina embeddings de caracter y de token; el modelo Punkt es una instancia de NLTK Punkt reentrenada con texto mizo de entrenamiento; y el transformer es un ajuste fino de `xlm-roberta-base`, un encoder multilingue preentrenado.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo discriminativo de este tipo). La innovacion metodologica declarada es la evaluacion consciente de abreviaturas, es decir, un protocolo de evaluacion que evita contar como error de segmentacion los puntos que pertenecen a abreviaturas.

## Capacidades

- Deteccion de limites de oracion en texto mizo: identifica que signos de puntuacion marcan realmente el final de una oracion.
- Division directa de texto: el modelo CRF se expone mediante `MizoSentenceSplitter`, que acepta una cadena y devuelve las oraciones separadas (por ejemplo, `"Dr. Lal a lo kal a. A hawng leh ta."`).
- Clasificacion de candidatos de puntuacion: el resto de modelos (regresion logistica, BiLSTM, Punkt, transformer) clasifican puntuaciones candidatas en lugar de texto en bruto, con metodos `load` y `predict`.
- Manejo de abreviaturas: el diseno y la evaluacion estan pensados para no confundir puntos de abreviatura con finales de oracion.
- Preprocesamiento para pipelines de PLN: salida apta para alimentar tokenizadores, traductores o analizadores posteriores.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo discriminativo especializado.

## Casos de uso

- Preprocesamiento para traduccion automatica mizo-ingles: segmentar primero el texto de origen en oraciones permite alimentar un sistema de traduccion oracion a oracion, con el CRF como paso previo barato y determinista.
- Construccion de corpus paralelos: al dividir de forma fiable noticias y documentos oficiales en mizo, se facilita el alineamiento con traducciones existentes y la creacion de datasets para entrenamiento.
- Analisis linguistico y anotacion: investigadores que trabajan en lenguas tibeto-birmanas pueden obtener unidades oracionales consistentes antes de anotar morfologia o sintaxis.
- Indexacion y busqueda documental: dividir documentos gubernamentales o eclesiasticos en oraciones mejora la granularidad de un indice de busqueda o de un sistema de recuperacion.
- Resumen extractivo de noticias en mizo: la segmentacion previa es requisito para seleccionar oraciones candidatas y calcular puntuaciones de relevancia.
- Limpieza de datos para entrenamiento de LLM: normalizar y segmentar grandes volumenes de texto mizo antes de incorporarlos a un corpus de preentrenamiento o de ajuste fino.
- Evaluacion comparativa de metodos de SBD: el repositorio sirve como referencia reproducible (CRF, regresion, BiLSTM, Punkt, transformer) para estudiar que enfoque funciona mejor en una lengua de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo de ICON 2026, cuyos datos de publicacion, paginas y enlace figuran como pendientes (TBA).

## Requisitos de hardware

- VRAM estimada: no disponible. El componente mas pesado es el ajuste fino de `xlm-roberta-base` (unos 278 M de parametros), que en precision completa ronda 1,1 GB de pesos y puede ejecutarse en GPU de consumo con holgura; CRF, regresion logistica y Punkt son practicamente instantaneos en CPU.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el transformer; el resto de modelos funciona en CPU sin requisitos relevantes.
- Cabe en GPU de consumo: si, practicamente cualquier RTX o equivalente; el CRF y la regresion logistica ni siquiera la necesitan.
- Opciones de despliegue: paquete Python `mizosent` (instalable con `pip install mizosent`), `huggingface_hub` para descarga de pesos y PyTorch para el BiLSTM y el transformer. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MizoSent (CRF) | CRF sobre caracteristicas | Mizo | No disponible | No aplica | MIT | Hugging Face y PyPI |
| MizoSent (transformer) | `xlm-roberta-base` ajustado | Mizo | ~278 M | No disponible | MIT | Hugging Face |
| NLTK Punkt estandar | Modelo estadistico preentrenado | Multiples (no mizo) | No aplica | No aplica | Apache 2.0 | NLTK |
| spaCy `sentencizer` | Reglas de puntuacion | Multiples | No aplica | No aplica | MIT | spaCy |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparacion se limita a tipo de enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado unicamente con texto de noticias, documentos gubernamentales y texto eclesiastico; no se ha evaluado en redes sociales, chats ni texto mizo informal, donde el rendimiento puede degradarse.
- Es un modelo especializado en segmentacion: no genera texto, no razona y no responde preguntas. No debe presentarse como un LLM.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de segmentacion incorrecta en abreviaturas, siglas o puntuacion atipica no cubiertas por el conjunto de entrenamiento.
- Los ficheros `.pkl` son pickles de Python y su carga puede ejecutar codigo arbitrario; deben cargarse solo desde fuentes de confianza, tal como advierte el propio autor.
- Solo se documenta el idioma mizo (`lus`); no hay evidencia de transferencia a otras lenguas tibeto-birmanas.
- La licencia MIT permite uso comercial, pero el modelo depende de `xlm-roberta-base` y de NLTK, cuyas licencias deben verificarse por separado.
- El articulo asociado aun no esta publicado (referencia TBA), por lo que no hay resultados de benchmarks verificables ni detalles completos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robzchhangte/mizosent
- Dataset: https://huggingface.co/datasets/robzchhangte/mizosent
- Codigo: https://github.com/robzchhangte/mizosent
- Paquete Python: https://pypi.org/project/mizosent/
