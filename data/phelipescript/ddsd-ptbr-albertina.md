# phelipescript/ddsd-ptbr-albertina

## Resumen
El modelo `phelipescript/ddsd-ptbr-albertina` es un clasificador de texto en portugués brasileño especializado en la detección de habla dirigida al dispositivo (DDSD, *device-directed speech detection*). Dado el transcript de una locución, predice si esta se dirigió al ordenador (DD) o no (NDD), lo que permite construir asistentes de voz sin palabra de activación. Lo desarrolla phelipescript como parte de su trabajo de fin de grado en el SENAC Santo Amaro (2026) y se publica con licencia MIT.

Se trata de un ajuste fino del encoder `PORTULAN/albertina-100m-portuguese-ptbr-encoder` sobre el corpus sintético `phelipescript/ddsd-ptbr-corpus`, en su configuración `com_correcao`, que corrige el sesgo de longitud de frase presente en versiones anteriores del corpus. El modelo tiene 139,2 millones de parámetros en los pesos (el sufijo "100m" del nombre base cuenta solo el codificador, sin las embeddings) y una ventana de entrada de 128 tokens.

Su relevancia práctica radica en que resuelve un problema concreto de los asistentes de voz: distinguir una orden dirigida al sistema de una conversación ajena o de un comentario al aire. Frente al Albertina sin corrección, reduce de forma sustancial las falsas activaciones sobre transcripciones de conversación real, y lo hace con un modelo lo bastante pequeño como para ejecutarse en CPU o en hardware de consumo dentro de una cadena de inferencia en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa/Albertina), clasificación de secuencias con cabeza de 2 clases |
| Parametros totales | 139.193.858 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (repo en safetensors fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer bidireccional de la familia DeBERTa, en la variante Albertina de PORTULAN preentrenada para portugués. Sobre el encoder se añade una cabeza de clasificación de secuencias con dos etiquetas (DD y NDD). La entrada se trunca a 128 tokens y se normaliza antes de la tokenización: se eliminan diacríticos, se pasa a minúsculas y se sustituyen signos de puntuación y símbolos por espacios.

El ajuste fino se realizó sobre la configuración `com_correcao` del corpus sintético `phelipescript/ddsd-ptbr-corpus`, con 93.150 frases de entrenamiento (mitad DD, mitad NDD) y 11.672 de validación (también balanceadas). Los hiperparámetros fueron: tasa de aprendizaje 2e-5, lote de 32, hasta 4 épocas, truncado a 128 tokens, calentamiento del 10 %, dropout 0,1, weight decay 0,01, scheduler lineal y precisión mixta fp32. Se seleccionó la semilla 42 entre las semillas 42, 43 y 44 por obtener el mayor F1 macro en validación, y el checkpoint final corresponde al paso 11.644 (época 4), con parada temprana de paciencia 2. El entrenamiento se ejecutó en una Apple M5 con GPU vía MPS y 16 GB de memoria unificada, con una duración de 2 h 24 min.

La innovación metodológica destacable no está en la arquitectura sino en el corpus: la configuración `com_correcao` corrige el sesgo de longitud de frase del corpus sintético, un artefacto que hacía que el modelo aprendiera a asociar la longitud de la frase con la clase. Además, el umbral de decisión no se fija en 0,5 (argmax) sino en 0,62, valor elegido sobre una rejilla de 0,005 a 0,995 con paso 0,005 que maximiza el F1 macro en validación; el umbral se almacena en `config.json` como `decision_threshold`.

## Capacidades
- Clasificación binaria de texto: distingue habla dirigida al ordenador (DD) de habla no dirigida (NDD) a partir del transcript.
- Detección de intención de activación sin palabra clave, pensada para asistentes de voz.
- Funcionamiento sobre texto ya transcrito, por lo que se integra aguas abajo de un sistema ASR (en el TCC, Whisper large-v3-turbo).
- Manejo de portugués brasileño coloquial, incluyendo frases de conversación espontánea de corpus como CORAA, NURC-SP y TAGARELA.
- Normalización de entrada robusta a acentos, mayúsculas y puntuación mediante la función de normalización documentada.
- Umbral de decisión calibrado y expuesto en la configuración para ajustar el compromiso entre falsos positivos y falsos negativos.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio; es un clasificador de texto, no un modelo generativo.

## Casos de uso
- Asistentes de voz sin palabra de activación: el clasificador recibe cada transcript del ASR y decide si la locución va dirigida al sistema; con un umbral de 0,62 y un 5,4 % de falsas activaciones sobre conversación real, permite activar el asistente solo cuando el usuario habla al ordenador.
- Filtrado previo en pipelines de comandos por voz: antes de enviar una orden a un motor de intenciones, se descartan las locuciones NDD para evitar ejecuciones accidentales de comandos.
- Moderación de activaciones en entornos domésticos o de oficina compartidos: al distinguir conversación entre personas de peticiones al sistema, reduce interrupciones y activaciones espurias cuando hay varias personas hablando.
- Etiquetado y curación de corpus de voz: el modelo puede preanotar transcripciones como DD/NDD para acelerar la construcción de datasets de entrenamiento de asistentes, con revisión humana posterior.
- Investigación en interacción persona-ordenador: sirve como línea base reproducible (semilla 42, hiperparámetros y umbral documentados) para comparar enfoques textuales de DDSD en portugués.
- Despliegue en hardware modesto: con 139 millones de parámetros y una ventana de 128 tokens, cabe en CPU o en GPU de consumo dentro de una cadena en tiempo real junto al ASR, sin necesidad de infraestructura de gran escala.
- Evaluación de sesgos de corpus sintéticos: la comparación entre la variante `com_correcao` y el Albertina sin corrección permite estudiar cómo el sesgo de longitud afecta a las falsas activaciones en conversación real.

## Benchmarks y rendimiento
Test interno sobre 11.616 frases sintéticas del conjunto de test `com_correcao` (mitad DD, mitad NDD), evaluado una única vez con el umbral congelado:

| Metrica | Este modelo (semilla 42) | Media de 3 semillas ± desviacion |
|---|---|---|
| Exactitud | 98,00 % | 97,88 % ± 0,12 p.p. |
| F1 macro | 0,9800 | 0,9788 ± 0,0012 |
| ROC-AUC | 0,9971 | 0,9969 ± 0,0002 |
| EER | 2,10 % | 2,19 % ± 0,09 p.p. |

Sobre transcripciones de conversación real (CORAA, NURC-SP y TAGARELA), todas ellas NDD, la model card reporta un 5,4 % de falsas activaciones para este modelo. La tabla comparativa con el Albertina sin corrección aparece truncada en la información disponible, por lo que no se puede reproducir aquí.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp32, en torno a 0,6 GB de pesos; en fp16, aproximadamente 0,3 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo con al menos 2 GB de VRAM es suficiente (RTX 3050, RTX 4090, A100, H100). El entrenamiento documentado se hizo en una Apple M5 con MPS y 16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` (documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificación, el despliegue habitual sería transformers o una exportación a ONNX no incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada. El coste por inferencia es bajo por el tamaño del modelo y la ventana de 128 tokens, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phelipescript/ddsd-ptbr-albertina | 139,2 M | 128 tokens | Clasificacion DDSD (pt-BR) | MIT | Hugging Face |
| phelipescript/ddsd-ptbr-bertimbau | No disponible | No disponible | Clasificacion DDSD (pt-BR) | No disponible | Hugging Face (clasificador por defecto del sistema del TCC) |
| PORTULAN/albertina-100m-portuguese-ptbr-encoder | 139,2 M (pesos) | No disponible | Encoder base (pt) | No disponible | Hugging Face |

La comparación con el Albertina sin corrección se menciona en la model card para falsas activaciones sobre conversación real, pero los valores concretos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- El modelo clasifica texto ya transcrito; no procesa audio directamente y depende de la calidad del ASR aguas arriba.
- Requiere la normalización exacta del entrenamiento (sin acentos, minúsculas, puntuación y símbolos como espacios). Omitirla degrada el rendimiento.
- La decisión debe tomarse con el umbral `decision_threshold` = 0,62, no con argmax. El pipeline `text-classification` de transformers usa argmax (equivalente a umbral 0,5), lo que produce decisiones distintas a las evaluadas.
- Entrenado y evaluado principalmente sobre corpus sintético; el 5,4 % de falsas activaciones sobre conversación real indica que el dominio real sigue siendo más difícil que el sintético.
- Sesgos conocidos: la model card documenta el sesgo de longitud de frase del corpus original, corregido en la configuración `com_correcao`; no se detallan otros sesgos demográficos o dialectales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en frases ambiguas o en registros alejados del corpus de entrenamiento.
- Cobertura limitada al portugués, con foco en portugués brasileño; no se garantiza su comportamiento en otras variantes.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Albertina de PORTULAN, cuya licencia no se detalla en la información disponible.
- Ventana de 128 tokens: las locuciones más largas se truncan, lo que puede perder contexto relevante para la decisión.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-albertina
- Corpus de entrenamiento: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Modelo base Albertina: https://huggingface.co/PORTULAN/albertina-100m-portuguese-ptbr-encoder
- Clasificador por defecto del sistema del TCC (Bertimbau): https://huggingface.co/phelipescript/ddsd-ptbr-bertimbau
- Métricas de entrenamiento: `treinamento.json` en el repositorio del modelo
