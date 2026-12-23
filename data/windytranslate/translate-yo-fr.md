# WindyTranslate/translate-yo-fr

## Resumen

`translate-yo-fr` es un modelo de traduccion automatica neuronal para el par yoruba-frances (`yo` → `fr`), publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un fine-tune por LoRA del modelo `Helsinki-NLP/opus-mt-yo-fr` de Helsinki-NLP, con los pesos de la adaptacion fusionados en los pesos base. La arquitectura es Marian, un transformer encoder-decoder de tipo seq2seq orientado a traduccion, con 74.720.991 parametros totales.

El modelo resuelve un par linguistico de bajos recursos: el yoruba es una lengua africana con cobertura limitada en sistemas de traduccion comerciales, y el frances es el idioma destino. Su relevancia practica es acotada pero concreta: permite desplegar traduccion yoruba-frances en local, sin depender de APIs propietarias, bajo licencia Apache 2.0 y con un peso de repositorio de solo 0,3 GB.

El modelo se distribuye en formato safetensors para la libreria `transformers` y esta marcado como compatible con endpoints. No se han publicado datos sobre el corpus de entrenamiento, la longitud de contexto soportada ni los idiomas adicionales que pueda manejar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 74.720.991 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (la model card menciona builds CTranslate2 INT8 externos no incluidos) |
| Idiomas soportados | yoruba (`yo`) como origen y frances (`fr`) como destino; no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unica build incluida en el repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de `Helsinki-NLP/opus-mt-yo-fr`: un transformer encoder-decoder clasico para traduccion automatica, con 254 tensores en el checkpoint. Sobre esos pesos base, WindyTranslate aplico un fine-tune con LoRA entrenado sobre datos de corpus paralelo y posteriormente fusiono la adaptacion en los pesos originales mediante un metodo denominado `windy-hallmark`.

Segun la model card, se modificaron 36 de los 254 tensores, con un delta absoluto maximo de peso de 6,619e-05. La verificacion se realizo tensor a tensor contra el original upstream el 26 de julio de 2026, en lugar de comparar hashes de fichero, ya que los contenedores safetensors y PyTorch `.bin` producen hashes distintos aunque los tensores sean identicos. No se especifica el numero de tokens de entrenamiento, la composicion del corpus paralelo ni si se aplicaron tecnicas de RLHF o DPO. El delta maximo tan reducido indica una adaptacion muy conservadora respecto al modelo base.

## Capacidades

- Traduccion de texto de yoruba a frances, en una unica direccion (`yo` → `fr`).
- Generacion de texto seq2seq mediante `AutoModelForSeq2SeqLM` y `generate()`, con soporte de procesamiento por lotes (`padding=True`).
- Integracion nativa con la libreria `transformers` y carga directa desde el Hub.
- Compatibilidad declarada con endpoints de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta capacidad multilingue mas alla del par yoruba-frances.

## Casos de uso

- Traduccion de documentacion administrativa y formularios oficiales del yoruba al frances: el modelo puede procesar lotes de frases mediante `tok(..., padding=True)` y `model.generate()`, util en contextos de servicios publicos bilingues en paises donde el frances es lengua oficial.
- Localizacion de contenido web y aplicaciones para audiencias yorubahablantes que consumen en frances: al pesar 0,3 GB y ser Apache 2.0, se puede servir en infraestructura propia sin coste por token ni dependencia de APIs externas.
- Procesamiento por lotes de corpus paralelos para investigacion linguistica: el modelo permite generar traducciones de referencia para estudios comparativos de lenguas de bajos recursos, siempre que se validen manualmente dada la calidad limitada.
- Preprocesamiento en pipelines de analisis de opinion o clasificacion: traducir reseñas y comentarios en yoruba a frances para reutilizar modelos de NLP entrenados en frances, reduciendo el coste frente a entrenar clasificadores especificos en yoruba.
- Traduccion asistida en atencion al cliente de bajo volumen: como borrador inicial que un agente humano revisa, aprovechando el despliegue local y la ausencia de coste por llamada.
- Integracion en herramientas de escritorio o aplicaciones moviles sin conexion: el tamano reducido del checkpoint y la licencia permisiva permiten empaquetar el modelo en entornos con conectividad limitada, aunque la calidad exigira revision humana.
- Base para fine-tuning posterior en dominios especificos: al ser un checkpoint Marian estandar con licencia Apache 2.0, sirve como punto de partida para adaptar el par yoruba-frances a terminologia juridica, medica o tecnica.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (yoruba → frances) | 18,38 | 0,95 | Limited |

La evaluacion fue medida el 4 de agosto de 2026 y la propia model card la califica como una puntuacion de cribado, no un resultado de publicacion. Las bandas definidas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30 y Not recommended <15 (chrF++). Con 18,38 de chrF++ el modelo cae en la banda Limited, es decir, calidad baja que requiere revision humana en practicamente cualquier uso en produccion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB para los pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU con 1-2 GB libres.
- VRAM estimada en fp16/bf16: alrededor de 0,15-0,2 GB para los pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para lotes pequenos. Cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en GPU consumer y en entornos sin GPU (CPU, Raspberry Pi de gama media-alta).
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (soporte oficial del repositorio), endpoints de inferencia compatibles, y conversiones externas a CTranslate2 INT8 mencionadas en la model card pero no incluidas en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (chrF++ FLORES-200 yo→fr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yo-fr | 74,7 M | no disponible | 18,38 (cribado, 48 frases) | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-yo-fr (base) | 74,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face, transformers |
| Otros modelos de traduccion yoruba-frances | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion disponible es el modelo base `Helsinki-NLP/opus-mt-yo-fr`, del que este checkpoint deriva mediante LoRA fusionado. La model card no publica la puntuacion del modelo base en el mismo benchmark, por lo que no es posible cuantificar la mejora o el retroceso introducido por el fine-tune. No se dispone de datos de otros sistemas de traduccion para el par yoruba-frances.

## Limitaciones y advertencias

- Calidad limitada: chrF++ de 18,38 y BLEU de 0,95 en FLORES-200 dev (48 frases) sitúan el modelo en la banda "Limited"; no es apto para traduccion automatica sin revision humana.
- Evaluacion de cribado: la puntuacion procede de solo 48 frases y la propia model card advierte de que no es un resultado de publicacion; la varianza estadistica es alta.
- Direccion unica: solo traduce de yoruba a frances; no soporta la direccion inversa ni otros pares.
- Procedencia verificada, no calidad: la verificacion tensor a tensor demuestra que los pesos difieren del original, pero no dice nada sobre si la calidad mejora.
- Delta de pesos minimo: el cambio maximo absoluto es de 6,619e-05 en 36 de 254 tensores, lo que sugiere una adaptacion muy leve; el efecto practico sobre la calidad puede ser marginal.
- Sin datos de entrenamiento: no se documenta el corpus paralelo utilizado, su tamano ni su dominio, lo que impide evaluar sesgos o cobertura terminologica.
- Riesgo de alucinacion y errores de traduccion: inherente a los modelos seq2seq de baja calidad; en contextos sensibles (juridico, medico) el riesgo es alto.
- Sesgos: no disponibles en la informacion proporcionada; los modelos entrenados en corpus de bajos recursos suelen arrastrar sesgos de dominio y de registro.
- Licencia Apache 2.0: permisiva para uso comercial, con obligacion de atribucion al modelo base `Helsinki-NLP/opus-mt-yo-fr` y de indicar que los pesos fueron modificados.
- Builds adicionales no incluidas: las versiones CTranslate2 INT8 mencionadas en la model card no estan en el repositorio, por lo que el despliegue optimizado requiere conversion propia.
- Idiomas adicionales no documentados: no hay informacion sobre si el modelo mantiene capacidades multilingues del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-yo-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yo-fr
- Pagina del catalogo WindyTranslate: https://windytranslate.com/models/translate-yo-fr
- Aplicacion Windy Traveler: https://windytraveler.com
