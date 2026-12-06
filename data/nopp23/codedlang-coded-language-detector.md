# nopp23/codedlang-coded-language-detector

## Resumen

El CodedLang coded-language detector es un clasificador binario de texto desarrollado por el usuario nopp23 (nopparatbudd-commits) que determina si una resena de Google Maps en chino contiene lenguaje codificado o evasivo. El modelo detecta fenomenos como sustitucion por homofonos, trucos ortograficos, transliteraciones foneticas entre idiomas y cifrados, que se emplean habitualmente para eludir la moderacion automatica de plataformas.

Tecnicamente se trata de un fine-tune de hfl/chinese-roberta-wwm-ext, un transformer BERT en variante whole-word-masking para chino, con 102.269.186 parametros totales. Se ha entrenado sobre 6.208 resenas del dataset CodedLang (Wan, Li y Huang, ACL 2026), publicado bajo licencia CC BY 4.0. El checkpoint se distribuye en safetensors y ONNX, incluyendo una version cuantizada a 8 bits por canal pensada para ejecucion en navegador mediante Transformers.js.

Su relevancia actual radica en que aborda un problema de moderacion de contenidos poco cubierto: el lenguaje evasivo en resenas de plataformas. El modelo alcanza un F1 de 0,885 en el conjunto de test reservado con un umbral de decision de 0,05, y el estudio de validacion cruzada de cinco particiones asociado reporta un F1 out-of-fold agrupado de 0,894, por encima del mejor baseline few-shot con LLM del articulo (0,78).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (chinese-roberta-wwm-ext) para clasificacion de secuencias |
| Parametros totales | 102.269.186 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens de entrada; entrenado con max_length 256 |
| Tipos de cuantizacion | ONNX cuantizado int8 por canal (`onnx/model_quantized.onnx`); export ONNX de precision completa (`onnx/model.onnx`); safetensors originales |
| Idiomas soportados | Chino (zh); resenas en chino con posibles incrustaciones en ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX (completo y cuantizado) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de hfl/chinese-roberta-wwm-ext, un BERT base adaptado al chino con enmascaramiento de palabras completas (whole word masking) y un vocabulario especifico para caracteres chinos. La cabeza de clasificacion es binaria: predice si la resena contiene lenguaje codificado o no. La longitud maxima de secuencia durante el entrenamiento se fijo en 256 tokens (frente a los 512 del estudio original de cinco particiones), y el tamano de lote se redujo a 4 (frente a 16) por limitaciones de memoria de GPU. Segun el autor, el 92 % de las resenas tienen menos de 256 caracteres, por lo que la perdida por truncamiento deberia ser pequena, aunque no se reajustaron los hiperparametros para la nueva particion.

El entrenamiento se realizo sobre 6.208 resenas del dataset CodedLang, con una particion unica de entrenamiento, desarrollo y test (80 % de entrenamiento). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tune supervisado clasico. El umbral de decision se selecciono sobre el split de desarrollo y quedo en 0,05, el valor mas bajo explorado. El autor advierte que la calibracion de probabilidades no se ha verificado. La receta de hiperparametros se copio en su mayoria del estudio de validacion cruzada de cinco particiones, documentado en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion binaria de texto: determina si una resena en chino contiene lenguaje codificado o evasivo.
- Deteccion de homofonos ambiguos y no lexicos (sustitucion de caracteres por otros con pronunciacion similar).
- Deteccion de trucos ortograficos y transliteraciones foneticas entre idiomas (por ejemplo, incrustaciones de latinizaciones o pinyin).
- Deteccion de cifrados y otras formas de ofuscacion en resenas de Google Maps.
- Ejecucion en navegador mediante Transformers.js con el modelo ONNX cuantizado, sin enviar datos a un servidor.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto; es exclusivamente un clasificador.
- Capacidad multilingue limitada: el modelo esta disenado para chino, aunque puede procesar incrustaciones en ingles presentes en las resenas.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Moderacion de resenas en plataformas de mapas y comercio: el modelo puede integrarse en un pipeline de premoderacion que marque automaticamente resenas sospechosas de contener lenguaje evasivo antes de la revision humana, reduciendo la carga de los moderadores.
- Deteccion de fraude en resenas: las resenas codificadas suelen ocultar criticas o promociones encubiertas; el clasificador permite priorizar la inspeccion de aquellos textos con probabilidad alta de codificacion.
- Investigacion academica en linguistica computacional: el modelo sirve como baseline reproducible para estudiar fenomenos de ofuscacion linguistica en chino, con licencia CC BY 4.0 que facilita su reutilizacion.
- Filtrado en tiempo real en el navegador: gracias al export ONNX cuantizado, puede desplegarse en una demo web con Transformers.js para clasificar resenas localmente sin coste de servidor, util para prototipos o herramientas de usuario final.
- Analisis de corpus de resenas historicas: se puede aplicar por lotes sobre grandes volumenes de resenas para cuantificar la prevalencia de lenguaje codificado por comercio, ciudad o periodo temporal.
- Sistemas de alerta temprana para equipos de confianza y seguridad: integrado como clasificador de primera etapa en un sistema de deteccion de abusos, con umbral ajustable segun la tolerancia a falsos positivos del equipo.
- Enriquecimiento de datasets de moderacion: las predicciones del modelo pueden usarse para etiquetar debilmente grandes corpus y entrenar clasificadores posteriores o modelos de lenguaje con senales de ofuscacion.

## Benchmarks y rendimiento

Metricas en el conjunto de test reservado (763 resenas nunca vistas durante el entrenamiento, umbral 0,05):

| Metrica | Valor |
|---|---|
| Precision | 0,92 |
| Recall | 0,853 |
| F1 | 0,885 |
| Umbral de decision | 0,05 |

Matriz de confusion (test reservado, umbral 0,05):

| | Predicho plano | Predicho codificado |
|---|---|---|
| Realmente plano (668) | 661 | 7 |
| Realmente codificado (95) | 14 | 81 |

Comparacion con los LLM few-shot del articulo (Wan et al., 2026): el mejor baseline LLM few-shot reportado en el articulo alcanza un F1 de 0,78, mientras que el estudio de validacion cruzada de cinco particiones de esta receta reporta un F1 out-of-fold agrupado de 0,894. El autor advierte que las condiciones no son identicas: los LLM se evaluaron sin entrenamiento y el articulo no especifica el subconjunto exacto de evaluacion, mientras que este modelo se entreno con el 80 % del mismo dataset. En el estudio de cinco particiones, la receta detecto el 92 % de resenas cuyos codigos aparecian en entrenamiento pero solo el 51 % (39 de 77, intervalo de confianza Wilson del 95 %: 0,40-0,62) de resenas con codigos no vistos, lo que indica que buena parte de la ventaja sobre los LLM proviene de memorizar codigos conocidos.

Rendimiento del ONNX cuantizado: F1 de 0,891 frente a 0,885 del modelo completo en el test reservado, con 1 de 763 resenas decidida de forma distinta. El export ONNX de precision completa coincide exactamente con PyTorch en la misma particion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos (102 M de parametros), mas activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en ONNX int8: alrededor de 0,1 GB, adecuada para ejecucion en CPU y en navegador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPU de gama alta.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes de tamano moderado.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, Transformers.js para navegador, vLLM no aplica (no es un modelo generativo), llama.cpp no aplica (no hay GGUF), TGI no aplica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un BERT base, se espera un throughput alto en GPU y aceptable en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nopp23/codedlang-coded-language-detector | 102 M | 512 (entrenado a 256) | Deteccion de lenguaje codificado en chino | 0,885 (test unico) / 0,894 (5-fold OOF) | CC BY 4.0 | Hugging Face, ONNX, demo web |
| hfl/chinese-roberta-wwm-ext (base) | 102 M | 512 | Modelo base chino, sin fine-tune para esta tarea | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| LLM few-shot del articulo (Wan et al., 2026) | no disponible | no disponible | Deteccion de lenguaje codificado en chino | 0,78 (mejor baseline) | no disponible | no disponible |

No se dispone de informacion sobre otros clasificadores especializados en lenguaje codificado en chino con los que comparar directamente. La comparacion con LLM few-shot procede del articulo citado y no es estrictamente equivalente, tal y como advierte el autor.

## Limitaciones y advertencias

- El dataset esta etiquetado por la comunidad, no por expertos; el conocimiento es de nivel comunitario y no especifico de conversaciones concretas.
- El modelo esta entrenado sobre resenas de Google Maps en chino e ingles, no sobre dialogo hablado ni texto en tailandes.
- Los hiperparametros se copiaron en su mayoria del estudio de cinco particiones, con cambios en tamano de lote (4 en lugar de 16) y longitud maxima (256 en lugar de 512) por limitaciones de memoria de GPU; no se reajustaron para la nueva particion.
- Se uso una unica semilla; no se ha medido la varianza entre semillas.
- La calibracion de probabilidades no se ha verificado; casi todas las predicciones se concentran cerca de 0 o 1, y las 14 resenas codificadas no detectadas puntuan cerca de 0, por lo que ajustar el umbral no las recuperaria.
- El umbral de decision (0,05) se selecciono sobre el split de desarrollo y es el valor mas bajo explorado, lo que sugiere un sesgo hacia la clase positiva en la seleccion.
- El modelo memoriza codigos vistos en entrenamiento: detecta el 92 % de resenas con codigos conocidos pero solo el 51 % de resenas con codigos no vistos, lo que limita su generalizacion a nuevas formas de ofuscacion.
- Riesgo de falsos positivos en resenas planas que contienen expresiones coloquiales o incrustaciones en ingles (por ejemplo, "ny" o "辣鸡" usados de forma no codificada).
- El dataset contiene blasfemias disfrazadas de homofonos; debe tenerse en cuenta al mostrarlo o procesarlo.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar la autoria y no impone restricciones adicionales; conviene revisar los terminos del modelo base hfl/chinese-roberta-wwm-ext.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto; solo emite una probabilidad de clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nopp23/codedlang-coded-language-detector
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nopp23/codedlang-detector-demo
- Dataset CodedLang: https://huggingface.co/datasets/RuyuanWan/CodedLang
- Articulo (Wan, Li y Huang, ACL 2026): https://doi.org/10.18653/v1/2026.acl-long.426
- Documentacion del estudio de cinco particiones: https://github.com/nopparatbudd-commits/Research/blob/main/07-Tools/poc/thai-concealed-topic/replication/codedlang2026-finetune.md
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
