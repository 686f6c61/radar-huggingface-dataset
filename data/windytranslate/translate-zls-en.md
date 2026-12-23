# WindyTranslate/translate-zls-en

## Resumen

translate-zls-en es un modelo de traduccion automatica neuronal del par linguistico zls a en, publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un fine-tune del modelo Marian de Helsinki-NLP (Helsinki-NLP/opus-mt-zls-en), sobre el que se ha aplicado un ajuste LoRA entrenado con datos de corpus paralelos y fusionado posteriormente en los pesos base. El resultado se distribuye en formato safetensors y es directamente cargable con la libreria transformers mediante AutoModelForSeq2SeqLM.

El modelo resuelve una unica direccion de traduccion (zls a en) y esta pensado como pieza de una infraestructura de traduccion gestionada por Windstorm Labs, que ofrece acceso sin codigo a traves de Windy Traveler. Su relevancia actual es limitada: el propio autor indica que no se ha ejecutado ninguna evaluacion de calidad y que la verificacion realizada es de procedencia (comparacion tensor a tensor contra el original), no de rendimiento. Con 73,7 millones de parametros y un repositorio de 0,3 GB, es un modelo ligero orientado a despliegue sencillo.

La modificacion respecto al original es minima: 36 de 254 tensores fueron alterados, con una delta maxima absoluta de pesos de 7,019e-05, lo que sugiere un ajuste muy conservador sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 73.724.745 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor menciona que existen otras builds del par, incluida CTranslate2 INT8, fuera de este repo |
| Idiomas soportados | zls (origen) y en (destino); el Hub no lista idiomas adicionales |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder clasico para traduccion automatica neuronal, heredado de Helsinki-NLP/opus-mt-zls-en. Sobre esa base, WindyTranslate aplico un metodo propio denominado windy-hallmark consistente en un fine-tune con LoRA entrenado sobre datos de corpus paralelos y fusionado despues en los pesos originales. La verificacion se hizo tensor a tensor contra el modelo upstream el 26 de julio de 2026, modificando 36 de los 254 tensores y con una delta maxima absoluta de 7,019e-05.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset paralelo utilizado, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Traduccion automatica de texto en una unica direccion: de zls a en.
- Generacion de texto secuencia a secuencia mediante el pipeline de traduccion de transformers.
- Procesamiento por lotes (batch) con padding, segun el ejemplo de la model card.
- Compatibilidad con endpoints de inferencia del Hub (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue mas alla del par zls-en.

## Casos de uso

- Traduccion de documentos tecnicos de zls a ingles: el modelo puede integrarse en un pipeline de preprocesado que traduzca manuales o fichas antes de pasarlos a un sistema de recuperacion o a un modelo mayor en ingles.
- Localizacion de contenido web: traduccion por lotes de cadenas de interfaz o articulos mediante la API de transformers, aprovechando el bajo tamano del modelo (0,3 GB) para desplegarlo en contenedores pequenos.
- Traduccion dentro de una aplicacion de viaje: es el caso que sugiere el propio autor con Windy Traveler, donde el modelo actua como motor de traduccion sin necesidad de que el usuario escriba codigo.
- Generacion de subtitulos o transcripciones traducidas: al ser un modelo seq2seq ligero, puede procesar segmentos cortos de texto en un servidor modesto y encadenarse con un sistema de reconocimiento de voz.
- Base para experimentos de fine-tuning: al estar bajo licencia apache-2.0 y derivar de un modelo abierto de Helsinki-NLP, sirve como punto de partida para investigar ajustes LoRA sobre pares de baja recursos.
- Evaluacion comparativa de procedencia de pesos: el repositorio documenta la verificacion tensor a tensor, por lo que puede usarse como ejemplo metodologico de auditoria de modelos derivados en entornos de investigacion.
- Traduccion en entornos con recursos limitados: su tamano permite ejecutarlo en CPU o en GPU consumer para tareas de traduccion de bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido puntuado y que la verificacion realizada se refiere a la procedencia de los pesos, no a la calidad de la traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB solo de pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin problemas.
- Cabe en GPU consumer y en entornos sin GPU: si, con margen amplio.
- Opciones de despliegue: transformers (AutoTokenizer y AutoModelForSeq2SeqLM), pipeline de traduccion de transformers, y endpoints de inferencia del Hub (endpoints_compatible). El autor menciona que existen builds en CTranslate2 INT8 fuera de este repositorio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WindyTranslate/translate-zls-en | 73,7 M | no disponible | apache-2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-zls-en (modelo base) | no disponible en la info | no disponible | apache-2.0 | Hugging Face |
| Otras builds del par zls-en (CTranslate2 INT8) | no disponible | no disponible | no disponible | mencionadas por el autor, fuera de este repo |

La comparativa se limita al modelo base y a las builds alternativas mencionadas por el autor; no se dispone de datos de rendimiento para establecer diferencias de calidad entre ellas.

## Limitaciones y advertencias

- Una unica direccion de traduccion: zls a en; no soporta la direccion inversa.
- Modelo no evaluado: no se ha ejecutado ningun benchmark de calidad, por lo que no hay garantia empirica de mejora frente al modelo base.
- La calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado, segun advierte el propio autor.
- La delta maxima de pesos es muy pequena (7,019e-05), lo que sugiere que el efecto del fine-tune puede ser marginal.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los riesgos habituales de los modelos Marian de traduccion.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; el autor incluye el aviso de atribucion exigido a Helsinki-NLP.
- No se documentan limitaciones de contexto ni de idioma mas alla de las indicadas.
- El repositorio no incluye las builds cuantizadas (CTranslate2 INT8), que deben buscarse fuera de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zls-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zls-en
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zls-en
- Aplicacion Windy Traveler: https://windytraveler.com
