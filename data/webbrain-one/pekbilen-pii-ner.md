# webbrain-one/pekbilen-pii-ner

## Resumen

PekBilen PII NER es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable en texto en turco. Lo desarrolla webbrain-one y está afinado a partir de `dbmdz/bert-base-turkish-cased`, un BERT base en turco con atención a mayúsculas y minúsculas. Detecta tres categorías de entidades: nombres de persona (PER), organizaciones privadas (ORG) y direcciones postales explícitas (ADDR), usando etiquetado BIO.

El modelo está pensado para su uso dentro de la aplicación de escritorio PekBilen, donde se ejecuta localmente para enmascarar datos personales antes de enviar texto a modelos en la nube. Se distribuye en formato ONNX int8 con un tamaño de 111 MB y funciona en CPU, lo que lo hace adecuado para entornos sin GPU. Su entrenamiento se ha realizado íntegramente con datos sintéticos (32.211 líneas), sin datos reales de personas.

Su relevancia actual radica en la combinación de tres factores: soporte nativo para turco (un idioma con menos cobertura en herramientas de anonimización), despliegue ligero en local y licencia MIT que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) afinado para token classification, exportado a ONNX |
| Parametros totales | no disponible (modelo base `dbmdz/bert-base-turkish-cased`, tamaño de fichero ONNX int8 de 111 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (límite de entrada) |
| Tipos de cuantizacion | ONNX int8 |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`); tokenizador de transformers |
| Etiquetas | O, B-PER, I-PER, B-ORG, I-ORG, B-ADDR, I-ADDR (BIO) |
| Tokenizador | `do_lower_case=false` (sensible a mayúsculas) |
| Entradas | `input_ids`, `attention_mask` |
| Salidas | `logits` |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-cased`, un encoder BERT base preentrenado en turco con tokenizador sensible a mayúsculas. Sobre esa base se ha realizado un ajuste fino para clasificación de tokens con etiquetado BIO de tres tipos de entidad (PER, ORG, ADDR). La inferencia se realiza con ONNX Runtime sobre un fichero cuantizado a int8 de 111 MB, orientado a ejecución en CPU.

El conjunto de entrenamiento es completamente sintético y consta de 32.211 líneas. Se generó combinando nombres, organizaciones y direcciones ficticias dentro de plantillas de texto legal, más 922 textos de escritura libre producidos por un modelo Qwen de 27B (denominado en la model card como "Qwen 3.8 27B"), donde las entidades se proporcionaban al generador y este las insertaba y etiquetaba, con verificación por código. Se incluyen variaciones ortográficas: todo en minúsculas, todo en mayúsculas, escritura sin caracteres turcos, sufijos sin apóstrofo y formato de apellidos UYAP (por ejemplo, "Ahmet YILMAZ"). No se especifican detalles sobre hiperparámetros, número de épocas ni estrategia de optimización.

## Capacidades

- Detección de nombres de persona (PER) en texto turco, incluyendo variantes en mayúsculas, minúsculas y sin caracteres turcos.
- Detección de organizaciones privadas (ORG).
- Detección de direcciones postales explícitas (ADDR).
- Etiquetado BIO a nivel de token con offsets para reconstruir las entidades sobre el texto original.
- Ejecución en CPU mediante ONNX Runtime int8, sin necesidad de GPU.
- Procesamiento local de texto para anonimización previa al envío a servicios en la nube.
- No cubre datos de formato fijo (número de identidad T.C., teléfono, IBAN, matrícula), que deben capturarse con reglas adicionales.
- No etiqueta deliberadamente instituciones públicas (juzgados, ministerios, ayuntamientos).
- No detecta identificadores indirectos (profesión + lugar + fecha).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Anonimización previa al envío a la nube: el modelo se ejecuta en local sobre el texto del usuario y enmascara nombres, organizaciones y direcciones antes de que el texto salga del dispositivo. Es el caso de uso principal declarado en la model card (integración en la aplicación PekBilen).
- Procesamiento de documentos legales en turco: permite preprocesar expedientes o contratos para eliminar datos personales antes de almacenarlos o compartirlos con terceros, gracias a su ajuste sobre plantillas de texto legal.
- Cumplimiento de protección de datos (KVKK/RGPD) en pipelines de datos: como paso previo a la indexación o al entrenamiento de otros modelos, se aplica el NER para redactar entidades personales y reducir el riesgo de tratamiento no autorizado.
- Redacción de correos y correspondencia cotidiana: la model card menciona "gündelik yazışmalar" (correspondencia cotidiana), por lo que el modelo puede usarse en clientes de correo o mensajería para ocultar identidades antes de reenviar o registrar conversaciones.
- Enmascaramiento en registros de auditoría y logs: al procesar logs de aplicaciones que contienen texto libre en turco, el modelo identifica y redacta nombres y direcciones antes de almacenar los registros.
- Preprocesado para sistemas de búsqueda o extracción de información: las etiquetas PER/ORG/ADDR permiten construir índices o extraer entidades estructuradas de corpus turcos sin exponer los datos originales.
- Filtrado en herramientas de escritorio sin GPU: al ejecutarse en CPU con ONNX int8 (111 MB), encaja en aplicaciones de escritorio o portátiles donde no hay aceleración por hardware.

## Benchmarks y rendimiento

La model card publica métricas sobre un conjunto de test sintético (int8), con formato F1 / tasa de enmascaramiento (porcentaje de entidades completamente cubiertas por alguna predicción):

| Conjunto | PER | ORG | ADDR |
|---|---|---|---|
| Todos | 0,990 / 100,0 % | 0,926 / 99,6 % | 0,980 / 99,0 % |
| Nombres y patrones no vistos | 0,991 / 100,0 % | 0,894 / 99,6 % | 0,995 / 100,0 % |
| Textos del profesor (escritura libre) | 0,974 / 99,9 % | 0,967 / 97,5 % | 0,815 / 88,0 % |
| Todo en minúsculas | 0,974 / 99,7 % | 0,923 / 98,4 % | 0,975 / 98,7 % |

No se han publicado comparaciones con otros modelos NER en turco ni resultados sobre conjuntos de test reales (no sintéticos).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto; el modelo está pensado para ejecutarse en CPU con ONNX Runtime (fichero int8 de 111 MB).
- GPU recomendadas: no se especifican; el modelo no requiere GPU. En caso de usarse GPU, cualquier tarjeta con soporte ONNX Runtime sería suficiente, pero no hay datos publicados.
- Cabe en cualquier equipo consumer: el tamaño del fichero (111 MB) y la ejecución en CPU permiten usarlo en portátiles y equipos de escritorio sin GPU.
- Opciones de despliegue: ONNX Runtime (ejemplo en la model card con `onnxruntime` y `transformers.AutoTokenizer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de clasificación de tokens).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia estructural, el modelo base `dbmdz/bert-base-turkish-cased` es un encoder BERT base en turco ampliamente usado; este modelo es un ajuste fino de ese base para NER de PII. No hay datos de benchmarks frente a otros modelos NER en turco en la información proporcionada.

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webbrain-one/pekbilen-pii-ner | BERT base afinado, ONNX int8 | Turco | 384 tokens | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | BERT base preentrenado | Turco | no disponible en la información | no disponible en la información | Hugging Face |
| Alternativas NER en turco | no disponible | — | — | — | — |

## Limitaciones y advertencias

- El conjunto de test es sintético y proviene de los mismos generadores que el de entrenamiento; el rendimiento sobre documentos reales puede ser inferior.
- Pueden escaparse apellidos con sufijos escritos en minúsculas y sin apóstrofo (por ejemplo, "tunalıya").
- No detecta identificadores indirectos (combinaciones de profesión, lugar y fecha).
- No cubre datos de formato fijo (número de identidad T.C., teléfono, IBAN, matrícula); deben capturarse con reglas adicionales.
- No etiqueta instituciones públicas de forma deliberada (juzgados, ministerios, ayuntamientos).
- En textos de escritura libre, el rendimiento en ADDR cae a F1 0,815 y tasa de enmascaramiento del 88,0 %, el punto más débil del modelo.
- No es una garantía de anonimización por sí solo; la model card lo indica explícitamente.
- Solo soporta turco; no hay capacidades multilingües.
- Ventana de contexto limitada a 384 tokens, lo que obliga a trocear documentos largos.
- No se han publicado evaluaciones sobre datos reales ni comparativas con otros modelos.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/pekbilen-pii-ner
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Aplicación PekBilen: https://pekbilen.com
- WebBrain: https://webbrain.one/
