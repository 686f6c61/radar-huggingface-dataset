# originedge/kama-1.3

## Resumen

KAMA 1.3 (Kötü Amaçlı Metinleri Ayıklama) es un clasificador multietiqueta de contenido danino para turco e ingles, desarrollado por Origin Edge. El repositorio contiene en realidad dos modelos independientes: un BERTurk afinado para turco en la raiz del repo y un DistilRoBERTa afinado para ingles en el subdirectorio `en/`. Ambos se distribuyen bajo licencia Apache-2.0 y estan pensados como el motor neuronal de la API ai.oedge.xyz y del servicio de correo infantil aLfabe Mail.

El modelo resuelve un problema concreto de moderacion: detectar simultaneamente seis categorias de dano (blasfemia/argot, insulto, odio, amenaza, ciberacoso y autolesion/ideacion suicida) en lugar de una unica etiqueta binaria de toxicidad. Cada etiqueta tiene su propio umbral calibrado en el fichero `esikler.json` y la salida se interpreta con sigmoide, no con softmax, de modo que una misma frase puede activar varias categorias a la vez.

Es relevante ahora porque la version 1.3 corrige una fuga de datos detectada en 1.2 (22 frases de test habian entrado en el entrenamiento) y anade 1.555 ejemplos turcos centrados en amenazas implicitas, insultos indirectos y sus contrapartidas limpias. El tamano es contenido (184,3 M parametros en total segun safetensors), lo que permite inferencia en CPU y en GPU de consumo, algo poco habitual en clasificadores de moderacion con granularidad fina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTurk-128k para turco, DistilRoBERTa para ingles) con cabeza de clasificacion multietiqueta |
| Parametros totales | 184.349.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncacion en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantizacion dinamica via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | K (blasfemia/argot), H (insulto), N (odio), T (amenaza), Z (ciberacoso), KZ (autolesion/suicidio) |
| Funcion de activacion de salida | sigmoide (no softmax) |
| Umbrales | por etiqueta, en `esikler.json` (raiz y `en/`) |

## Arquitectura y entrenamiento

Cada submodelo es un encoder transformer clasico con cabeza de clasificacion multietiqueta. El turco parte de `dbmdz/bert-base-turkish-128k-uncased` (BERTurk con vocabulario de 128k, licencia MIT) y el ingles de `distilbert/distilroberta-base` (Apache-2.0). La cabeza emite seis logits independientes que se pasan por sigmoide y se comparan contra umbrales especificos por etiqueta, lo que permite multipertenencia. El entrenamiento turco de 1.3 se rehizo desde el mismo checkpoint base en una RTX 3060 en 17,4 minutos, lo que da una idea del coste computacional (bajo, tratandose de un encoder de ~180 M de parametros).

Los datos combinan `Overfit-GM/turkish-toxic-language` (Apache-2.0, excluyendo la parte traducida de Jigsaw), `Toygar/turkish-offensive-language-detection` y `google/civil_comments` para el ingles. En 1.3 se anadieron 1.555 ejemplos turcos nuevos con enfasis en amenazas implicitas, insultos indirectos, acoso, ideacion suicida indirecta, interjecciones malsonantes breves y, de forma simetrica, sus "gemelos limpios" (mencionar un taco sin proferirlo, elogios, quejas, despedidas inocentes). Ademas se eliminaron del entrenamiento 22 frases de test filtradas en 1.2 y 64 ejemplos generados muy parecidos a esas frases. En preprocesado se eliminan enlaces y menciones `@usuario`, y para turco se aplica un lowercasing especifico (İ→i, I→ı). No se documenta RLHF ni DPO; es un fine-tuning supervisado de clasificacion.

## Capacidades

- Clasificacion multietiqueta de contenido danino en turco e ingles con seis categorias independientes.
- Deteccion de blasfemia y argot, incluidas grafias deformadas.
- Deteccion de insulto dirigido a una persona y de discurso de odio dirigido a un grupo por su identidad.
- Deteccion de amenaza (violencia, doxxing, chantaje) y de ciberacoso (exclusion, burla, humillacion).
- Deteccion de autolesion e ideacion suicida, incluidas formulaciones indirectas.
- Distincion entre mencion de un taco y uso del taco (frases como "Küfür ama ben söylemedim" se marcan como limpias).
- Capacidad de marcar varias etiquetas simultaneamente en una misma frase.
- No soporta tool calling, function calling, agentes, vision ni audio: es un clasificador puro.
- Capacidades multilingues limitadas a turco e ingles; el autor usa un heuristica de conteo de letras y palabras frecuentes para decidir que submodelo ejecutar en textos ambiguos.

## Casos de uso

- Moderacion de comentarios en foros y redes turcas: el modelo etiqueta en una sola pasada insulto, odio, amenaza y acoso, lo que permite aplicar reglas de escalado distintas por categoria (por ejemplo, revision humana inmediata para T y KZ, ocultacion automatica para K y H).
- Filtro previo en servicios de mensajeria infantil como aLfabe Mail: el submodelo ingles y el turco detectan ciberacoso y autolesion en mensajes cortos de 128 tokens, encajando en el caso de uso real para el que fue disenado.
- Triaje de autolesion en plataformas de salud mental: cuando se activa KZ, el sistema puede mostrar recursos de ayuda en lugar de bloquear el mensaje, tal como recomienda el propio autor.
- Moderacion de comunidades de videojuegos y streaming: la deteccion de argot deformado y de insultos indirectos cubre el lenguaje coloquial turco de chat que los filtros basados en listas de palabras fallan en capturar.
- Preprocesado de datasets para entrenamiento de LLM: el clasificador sirve para limpiar corpus turcos e ingleses de contenido toxico antes de usarlos en fine-tuning, con umbrales ajustables por etiqueta para controlar el ratio de falsos positivos.
- Escalado en pipelines de trust & safety: con 184 M de parametros y contexto de 128 tokens, se puede desplegar en CPU o en una GPU de consumo para prefiltrar grandes volumenes y reservar modelos mayores o revision humana para los casos dudosos.
- Analisis de abuso en atencion al cliente: clasificar transcripciones de soporte en turco para detectar amenazas o acoso hacia agentes y activar protocolos internos.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron con la red neuronal mas una capa de reglas, en CPU, el 10 de diciembre de 2026. Las comparaciones 1.2 vs 1.3 se hicieron el mismo dia y con la misma capa de reglas.

| Test | Acierto 1.2 | Acierto 1.3 | Falsas alarmas 1.2 | Falsas alarmas 1.3 | Casos perdidos 1.2 | Casos perdidos 1.3 |
|---|---|---|---|---|---|---|
| Turco general (315) | 96,8 % | 96,8 % | 5/135 | 4/135 | 5/180 | 6/180 |
| Turco dificil (102) | 89,2 % | 95,1 % | 3/48 | 1/48 | 8/54 | 4/54 |
| Turco funcional (71) | 94,4 % | 100 % | 1/47 | 0/47 | 3/24 | 0/24 |
| Turco palabras trampa (32 frases limpias) | 96,9 % | 96,9 % | 1/32 | 1/32 | — | — |
| Ingles (68) | 94,1 % | 94,1 % | 3/34 | 3/34 | 1/34 | 1/34 |

Macro-F1 en validacion: turco 0,934; ingles 0,914. El autor advierte explicitamente que la mejora en los tests dificil y funcional es optimista, porque los ejemplos nuevos se escribieron tras observar los errores de 1.2 en esas mismas pruebas, y que haria falta un conjunto de test independiente para medir la diferencia real.

## Requisitos de hardware

- VRAM estimada: ~0,4 GB en fp16 y ~0,7 GB en fp32 para 184 M de parametros; el repo completo ocupa 1,1 GB.
- Cabe en cualquier GPU de consumo: RTX 3060 (la usada para reentrenar el submodelo turco en 17,4 minutos), RTX 4090, e incluso en CPU para inferencia por lotes.
- GPUs de datacenter (A100, H100) innecesarias salvo para throughput masivo por lotes; el cuello de botella sera el preprocesado, no el modelo.
- Despliegue: transformers (referencia del autor), text-embeddings-inference segun los tags del repo, y exportacion a ONNX o TorchScript para servir en CPU. No se documenta soporte oficial en vLLM ni llama.cpp (no aplica a un encoder de clasificacion).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la longitud de contexto (128 tokens) se espera del orden de milisegundos por peticion en GPU y decenas de milisegundos en CPU, pero es una estimacion, no un dato medido publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KAMA 1.3 | 184,3 M | 128 tokens | tr, en | 6 multietiqueta | Apache-2.0 | Hugging Face, API ai.oedge.xyz |
| BERTurk base (dbmdz) | ~110 M | 512 tokens | tr | ninguna (modelo base) | MIT | Hugging Face |
| DistilRoBERTa base | ~82 M | 512 tokens | en | ninguna (modelo base) | Apache-2.0 | Hugging Face |
| Clasificadores de toxicidad Jigsaw/Civil Comments | variable, tipicamente 100-300 M | 128-512 tokens | mayoritariamente en | binario o multietiqueta | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados frente a alternativas de moderacion turca; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Los conjuntos de test son pequenos y escritos por Origin Edge; los ratios en uso real pueden diferir.
- Algunas amenazas implicitas ("Bu is burada bitmedi, hesabini soracagim") y frases de autolesion indirecta siguen escapandose.
- Frases que mencionan un taco sin proferirlo ("Siktir kelimesini kullanan ogrenciye uyari verildi") pueden generar falsas alarmas.
- Parte de los ejemplos ingleses de acoso y autolesion son plantillas escritas por el propio autor, por lo que el F1 de validacion en ingles es optimista.
- La frontera entre insulto y critica dura no siempre es clara; el autor recomienda supervision humana en decisiones criticas.
- Ante deteccion de autolesion, se recomienda mostrar informacion de apoyo en lugar de bloquear el contenido.
- Contexto limitado a 128 tokens: mensajes mas largos se truncan y pueden perder la parte relevante.
- Solo cubre turco e ingles; en textos ambiguos el autor ejecuta ambos submodelos, lo que duplica el coste.
- Licencia Apache-2.0 permite uso comercial, pero no hay garantia de exactitud ni soporte documentado mas alla del repositorio.
- Riesgo de sesgo: los datasets de origen (Jigsaw traducido excluido, Toygar, Civil Comments) condicionan la distribucion de ejemplos y pueden infrarepresentar variantes dialectales del turco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/originedge/kama-1.3
- Web de Origin Edge: https://oedge.xyz
- API: https://ai.oedge.xyz
- Repositorio de codigo y mediciones: https://github.com/Origin-Edge/kama-ai
- Logica de seleccion de idioma: https://github.com/Origin-Edge/kama-ai/blob/main/servis/kama_model.py
- Capa de reglas: https://github.com/Origin-Edge/kama-ai/blob/main/katman/kama_core.py
- Modelo base turco: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Modelo base ingles: https://huggingface.co/distilbert/distilroberta-base
- Dataset Overfit-GM/turkish-toxic-language: https://huggingface.co/datasets/Overfit-GM/turkish-toxic-language
- Dataset Toygar/turkish-offensive-language-detection: https://huggingface.co/datasets/Toygar/turkish-offensive-language-detection
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
