# WindyTranslate/translate-ko-en

## Resumen

`WindyTranslate/translate-ko-en` es un modelo de traduccion automatica neuronal para la direccion coreano-ingles (`ko` → `en`), publicado por Windstorm Labs dentro de su catalogo abierto de modelos. Se trata de un fine-tune completo del modelo Marian de Helsinki-NLP `Helsinki-NLP/opus-mt-ko-en`, con 77.484.009 parametros y un tamano de repositorio de 0,3 GB en formato safetensors.

El modelo resuelve la tarea de traduccion texto a texto mediante la libreria `transformers` (`AutoModelForSeq2SeqLM`), con un pipeline `translation` y compatibilidad con endpoints. Su relevancia practica radica en que es un modelo encoder-decoder pequeno y ligero, facil de desplegar en hardware modesto, con licencia Apache 2.0 que permite uso comercial y derivados.

La model card documenta que los pesos han sido modificados respecto al original: un fine-tune completo sobre datos del corpus paralelo OPUS-100, con 253 de 254 tensores modificados y una delta maxima absoluta de peso de 1,223e-02, verificado tensor a tensor el 2026-07-26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que las builds CTranslate2 INT8 no se incluyen en este repositorio) |
| Idiomas soportados | coreano (`ko`) como origen, ingles (`en`) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica. Parte de los pesos de `Helsinki-NLP/opus-mt-ko-en`, tambien bajo licencia Apache 2.0, y Windstorm Labs aplico un metodo de `deep-finetune` (fine-tune completo) sobre datos del corpus paralelo OPUS-100.

La model card detalla que 253 de los 254 tensores fueron modificados respecto al original, con una delta maxima absoluta de peso de 1,223e-02, y que la comparacion se realizo a nivel de tensor (no de fichero) el 2026-07-26. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional como decodificacion especulativa o attention lineal.

## Capacidades

- Traduccion automatica de texto de coreano a ingles, unica direccion soportada.
- Generacion de texto secuencial mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Procesamiento por lotes (`padding=True`, `batch_decode`) para traducir varias frases en una sola llamada.
- Integracion directa con la libreria `transformers` y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: limitadas a la pareja `ko` → `en`.

## Casos de uso

- Traduccion de documentacion tecnica coreana a ingles: el modelo puede procesar lotes de parrafos tecnicos gracias a su pipeline de traduccion y a la carga directa con `transformers`, siendo adecuado por su tamano reducido (77,5 M de parametros) y su licencia permisiva.
- Localizacion de contenido web o de aplicaciones: se integraria en pipelines de preprocesado que traducen cadenas de interfaz o articulos del coreano al ingles antes de su publicacion, aprovechando el formato safetensors y la compatibilidad con endpoints.
- Preprocesado de datasets de investigacion: util para traducir corpus coreanos a ingles antes de alimentar otros modelos o analisis, dado su coste de inferencia bajo y su licencia Apache 2.0.
- Traduccion de resenas o comentarios de usuarios: el procesamiento por lotes permite traducir grandes volumenes de texto corto de forma eficiente en CPU o GPU modesta.
- Soporte a sistemas de atencion al cliente: traduccion de mensajes entrantes en coreano a ingles para que un equipo o sistema posterior los procese, con la advertencia de que la evaluacion publicada es una puntuacion de cribado de 48 frases.
- Traduccion de articulos periodisticos o notas de prensa: flujo de trabajo de traduccion asistida donde el modelo genera una primera version en ingles que un revisor humano pule, adecuado por su bajo requisito de hardware.
- Generacion de datos paralelos para entrenamiento: uso del modelo para crear pares `ko`-`en` sinteticos que alimenten otros sistemas de traduccion o modelos multilingues.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (coreano → ingles) | 45,42 | 17,83 | Good |

La model card indica que la medicion se realizo el 2026-08-04 y que se trata de una puntuacion de cribado, no de un resultado de publicacion. Las bandas definidas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 77,5 M de parametros y pesos en safetensors de 0,3 GB, la inferencia en precision completa requiere aproximadamente 0,3-0,6 GB de memoria, y menos con cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, por su tamano reducido.
- Opciones de despliegue: `transformers` (carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM`), endpoints compatibles; la model card menciona que existen otras builds como CTranslate2 INT8, aunque no se incluyen en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ko-en | 77,48 M | no disponible | chrF++ 45,42 / BLEU 17,83 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ko-en | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos Marian ko-en | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el modelo base `Helsinki-NLP/opus-mt-ko-en`, del que este modelo deriva mediante fine-tune completo. No se dispone de datos de benchmarks del modelo base en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Una sola direccion de traduccion: `ko` → `en`; no soporta ingles a coreano ni otros pares.
- La evaluacion publicada es una puntuacion de cribado de 48 frases (FLORES-200 dev), no un resultado de publicacion; puede no reflejar el rendimiento en dominios especificos.
- La verificacion de que los pesos difieren del original es una afirmacion sobre procedencia, no sobre calidad.
- La calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tune aplicada, segun la propia model card.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- Las builds CTranslate2 INT8 no se incluyen en el repositorio, por lo que la cuantizacion requiere generarla por separado.
- Licencia Apache 2.0: permite uso comercial y derivados con atribucion; la model card incluye el aviso de atribucion requerido a `Helsinki-NLP/opus-mt-ko-en`.
- Para produccion, conviene validar el modelo en el dominio concreto, dado que la evaluacion disponible es una muestra pequena.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ko-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Catalogo y puntuaciones del autor: https://windytranslate.com/models/translate-ko-en
- Aplicacion web del autor: https://windytraveler.com
