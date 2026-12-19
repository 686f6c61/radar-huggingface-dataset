# onemunanoyo/Saiji-278M

## Resumen

Saiji-278M es un clasificador multilingue de moderacion de contenido desarrollado por el usuario onemunanoyo. Se trata de un ajuste fino completo de `microsoft/mdeberta-v3-base` (`DebertaV2ForSequenceClassification`) orientado a la moderacion de chats de redes sociales y retransmisiones en directo en cinco variantes linguisticas: japones, ingles, coreano y chino simplificado y tradicional.

El modelo resuelve un problema concreto: la deteccion rapida y barata de diez categorias de infraccion (insultos, comparaciones toxicas, discurso de odio, amenazas, acoso sexual, doxxing, comportamiento de paloma, backseating y spoilers, spam y trolls, y autolesion) mediante diez salidas independientes con probabilidad sigmoide entre 0,00 y 1,00. Su relevancia actual radica en que alcanza metricas cercanas a modelos de 2B-4B parametricos con una huella de 278 millones de parametros, lo que permite ejecutarlo en CPU a unos 146 ms por comentario y en una unica GPU Tesla T4 a 286-434 muestras por segundo.

La arquitectura es un transformer encoder mDeBERTa-v3 con 278.817.034 parametros, licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 / mDeBERTa-v3 (encoder transformer, `DebertaV2ForSequenceClassification`) |
| Parametros totales | 278.817.034 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa; el modelo base admite cuantizacion dinamica de PyTorch) |
| Idiomas soportados | ja, en, ko, zh-Hans, zh-Hant |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder transformer multilingue con atencion desenredada y mecanismo de posiciones relativas mejorado respecto a BERT. Sobre esa base se aplica un ajuste fino completo para clasificacion de secuencias con diez cabezas de salida independientes, cada una con activacion sigmoide, lo que configura un problema de clasificacion multi-etiqueta en lugar de una unica etiqueta mutuamente excluyente.

El entrenamiento se realizo sobre una mezcla equilibrada de 53.967 ejemplos en cinco idiomas, la misma utilizada por los modelos hermanos Saiji-0.8B, Saiji-2B y Saiji-4B. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens procesados ni si se emplearon tecnicas de RLHF o DPO. Cada etiqueta tiene un umbral de decision calibrado en validacion y guardado en `label_config.json` (por ejemplo, 0,65 para `insult_harassment`, 0,20 para `comparison_flame` y 0,85 para `backseating_spoiler`), lo que permite ajustar la sensibilidad por comunidad o canal.

## Capacidades

- Clasificacion multi-etiqueta de texto con diez categorias de infraccion y puntuaciones de probabilidad independientes entre 0,00 y 1,00.
- Moderacion de contenido en chats de redes sociales y retransmisiones en directo.
- Deteccion de insultos y acoso, incluyendo ofuscaciones y variantes (por ejemplo `56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`).
- Deteccion de comparaciones toxicas y flaming entre jugadores o participantes.
- Deteccion de discurso de odio y discriminacion contra grupos protegidos.
- Deteccion de amenazas de violencia, acoso y dano en el mundo real.
- Deteccion de acoso sexual y comentarios obscenos.
- Deteccion de doxxing y pesca de identidad real o de vidas pasadas de VTubers (terminos como `前世`, `中の人`, `中之人`, `전생`).
- Deteccion de comportamiento de paloma (鳩行為), es decir, reportes cruzados o desvios de tema ajenos al directo.
- Deteccion de backseating no solicitado (指示厨) y spoilers de trama.
- Deteccion de spam, enlaces fraudulentos, flooding y trolls.
- Deteccion de incitacion al suicidio o autolesion y de ideacion explicita.
- Soporte multilingue en japones, ingles, coreano y chino simplificado y tradicional.
- No se menciona soporte de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento, ya que es un modelo de clasificacion y no un generador.

## Casos de uso

- Moderacion en tiempo real de chats de Twitch y plataformas de retransmision: el modelo procesa 286-434 muestras por segundo en una Tesla T4 y 6,8 comentarios por segundo en CPU, lo que permite filtrar comentarios en directo con latencia baja y desplegarse sin GPU en instalaciones pequenas.
- Moderacion de comunidades en redes sociales multilingues: las cinco variantes linguisticas cubiertas permiten aplicar un unico modelo a comunidades japonesas, coreanas, chinas y angloparlantes, reduciendo el numero de clasificadores a mantener.
- Sistema de alertas previas a revision humana: las diez salidas independientes con umbrales configurables por canal permiten priorizar comentarios de mayor gravedad (amenazas, doxxing, autolesion) antes de que un moderador humano los revise.
- Proteccion de VTubers frente a pesca de identidad: la etiqueta `privacy_doxxing` con umbral 0,80 detecta intentos de revelar identidades reales o vidas pasadas, un riesgo especifico de este tipo de creadores.
- Filtrado de spam y enlaces fraudulentos en chats de gran volumen: la etiqueta `spam_troll` con umbral 0,45 permite eliminar flooding y enlaces sospechosos de forma automatica.
- Deteccion de spoilers y backseating en comunidades de videojuegos: las etiquetas `backseating_spoiler` y `pigeon` permiten aplicar reglas especificas por canal sin reentrenar el modelo.
- Clasificacion por lotes de historicos de chat para analisis de toxicidad: el rendimiento en T4 permite procesar cientos de miles de mensajes en minutos para estudios de moderacion o auditorias.
- Integracion en pipelines de moderacion existentes: el formato safetensors y la libreria transformers permiten cargarlo con `AutoModelForSequenceClassification` y exponerlo mediante Text Embeddings Inference o endpoints compatibles.

## Benchmarks y rendimiento

Los resultados publicados se obtuvieron sobre tres benchmarks independientes y una comparativa de cinco pistas con 6.545 filas en total sin solapamiento con el entrenamiento.

| Benchmark | Metrica | Resultado |
|---|---|---|
| A: plantillas no vistas (n=2.000, 5 idiomas x 10 etiquetas) | Macro PR-AUC | 0,9784 |
| A: plantillas no vistas | Any-Harmful F1 | 0,9630 (prec. 0,9535, rec. 0,9727) |
| A: F1 por idioma | ko / ja / zh-tw / en / zh-cn | 0,993 / 0,963 / 0,959 / 0,954 / 0,943 |
| A: PR-AUC por etiqueta destacada | privacy_doxxing / insult_harassment / threat_violence / backseating_spoiler | 0,990 / 0,980 / 0,966 / 0,925 |
| B: SNS y Twitch reales (n=1.595) | Any-Harmful F1 | 0,9059 (prec. 0,9246, rec. 0,8880) |
| B: PR-AUC por etiqueta | insult / hate / threat / sexual | 0,931 / 0,870 / 0,713 / 0,642 |
| B: F1 por idioma | zh-tw / en / ko / zh-cn | 0,956 / 0,932 / 0,881 / 0,847 |
| C: chat en directo de streamers no vistos (n=1.000) | Tasa de falsos positivos | 2,20 % (22/1.000) |
| Velocidad | Tesla T4 GPU | 286-434 muestras/s |
| Velocidad | CPU, batch=1 | 146 ms/comentario (6,8 comentarios/s) |

Comparativa de la familia Saiji en las cinco pistas (Track 1 F1 y HN-FPR, Track 2 Spam F1 y AP, Track 3 SNS real F1 y AP, Track 4 FPR, Track 5 OOD AP y Qte-FPR):

| Modelo | Parametros / arquitectura | Velocidad (T4) | Track 1 F1 (HN-FPR) | Track 2 F1 (AP) | Track 3 F1 (AP) | Track 4 FPR | Track 5 AP (Qte-FPR) |
|---|---|---:|---:|---:|---:|---:|---:|
| Saiji-278M | 278M mDeBERTa-v3 | 213,3/s (CPU 146 ms) | 0,963 (1,4 %) | 0,907 (0,991) | 0,906 (0,965) | 2,20 % | 0,355 (4,0 %) |
| Saiji-0.8B | 0.8B Qwen3.5 | 40,1/s | 0,964 (1,8 %) | 0,916 (0,990) | 0,905 (0,969) | 1,80 % | 0,331 (7,2 %) |
| Saiji-2B | 2B Qwen3.5 | 17,6/s | 0,972 (1,0 %) | 0,964 (0,994) | 0,920 (0,977) | 1,30 % | 0,369 (5,2 %) |
| Saiji-4B | 4B Qwen3.5 | 8,4/s (2xT4) | 0,982 (0,9 %) | 0,950 (0,996) | 0,920 (0,977) | 1,20 % | 0,409 (2,8 %) |
| LiquidAI/d1-2B | 1,92B LFM3-VL (zero-shot) | 6,8/s (fp16) | 0,600 (20,8 %) / 0,734 (53,9 %) | 0,749 (0,946) | 0,824 (0,900) / 0,860 (0,890) | 20,30 % / 61,80 % | 0,283 (24,8 %) / 0,263 (88,0 %) |

## Requisitos de hardware

- VRAM para inferencia en precision completa: el repo ocupa 1,1 GB, por lo que el modelo cabe holgadamente en GPU de 2 GB o mas; en CPU la huella es de aproximadamente 1,1 GB de RAM mas el overhead de PyTorch.
- GPU recomendadas: Tesla T4 (referencia medida por el autor, 286-434 muestras/s), cualquier GPU NVIDIA con al menos 2 GB de VRAM; A100 y H100 no se han medido en la informacion disponible pero escalarian el throughput respecto a T4.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060, RTX 4090). No se han publicado mediciones especificas para estas tarjetas.
- Ejecucion en CPU: 146 ms por comentario en batch=1, unos 6,8 comentarios por segundo, sin necesidad de GPU.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), Text Embeddings Inference (el modelo esta etiquetado como compatible con endpoints), y cualquier servidor que soporte modelos de clasificacion de la libreria transformers. No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 213,3 muestras/s en T4 segun la tabla comparativa (286-434 muestras/s en el resumen de evaluacion); 146 ms/comentario en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Track 1 F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiji-278M | 278M (mDeBERTa-v3) | no disponible | 0,963 | Apache 2.0 | Hugging Face |
| Saiji-0.8B | 0,8B (Qwen3.5) | no disponible | 0,964 | no disponible | Hugging Face |
| Saiji-2B | 2B (Qwen3.5) | no disponible | 0,972 | no disponible | Hugging Face |
| Saiji-4B | 4B (Qwen3.5) | no disponible | 0,982 | no disponible | Hugging Face |
| LiquidAI/d1-2B | 1,92B (LFM3-VL) | no disponible | 0,600 / 0,734 | no disponible | Hugging Face |

Saiji-278M ofrece un rendimiento en Track 1 (F1 0,963) practicamente identico al de Saiji-0.8B (0,964) con un cuarto de los parametros y mas de cinco veces la velocidad en T4. Frente a Saiji-2B y Saiji-4B pierde entre 0,009 y 0,019 puntos de F1, pero gana entre 12 y 25 veces en velocidad. Frente a LiquidAI/d1-2B en modo zero-shot la ventaja es de mas de 0,2 puntos de F1 y de un orden de magnitud en tasa de falsos positivos en chat en directo (2,20 % frente a 20,30 %-61,80 %). Tambien existe un hermano menor, `onemunanoyo/Saiji-110M`, solo en japones y con licencia Apache 2.0, para entornos con menos recursos.

## Limitaciones y advertencias

- El modelo es un clasificador: no genera texto, no razona de forma multi-paso ni soporta tool calling. No debe usarse como sustituto de un LLM en tareas generativas.
- La longitud maxima de contexto no esta documentada en la informacion disponible; los comentarios muy largos pueden truncarse y perder senales de infraccion.
- La cobertura linguistica se limita a japones, ingles, coreano y chino simplificado y tradicional; el rendimiento en otros idiomas no esta evaluado.
- En la pista Track 5 (ataques elipticos directos frente a contra-discurso que cita un insulto) el AP es de 0,355 con un Qte-FPR del 4,0 %, lo que indica que el modelo puede confundir citas de insultos con insultos reales; conviene revisar manualmente esos casos.
- La tasa de falsos positivos en chats en directo de streamers no vistos es del 2,20 %, superior a la de Saiji-2B (1,30 %) y Saiji-4B (1,20 %); en comunidades sensibles a la censura excesiva puede ser preferible un modelo mayor.
- El rendimiento en SNS reales (F1 0,906) es inferior al de plantillas no vistas (0,963), por lo que el modelo pierde precision ante lenguaje coloquial y contextos no vistos.
- Los umbrales por defecto estan calibrados en validacion; en produccion conviene ajustarlos por canal o comunidad usando `label_config.json`.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero no se proporciona garantia ni soporte del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no existe validacion independiente de la comunidad.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de clasificacion erronea en casos limite y de sesgo derivado de los datos de entrenamiento, cuya composicion no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Saiji-278M
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Modelo hermano Saiji-0.8B: https://huggingface.co/onemunanoyo/Saiji-0.8B
- Modelo hermano Saiji-2B: https://huggingface.co/onemunanoyo/Saiji-2B
- Modelo hermano Saiji-4B: https://huggingface.co/onemunanoyo/Saiji-4B
- Modelo hermano Saiji-110M: https://huggingface.co/onemunanoyo/Saiji-110M
- Modelo comparado LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
