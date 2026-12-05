# OpenFormosa/PangolinTokenizer

## Resumen

PangolinTokenizer es un tokenizador de tipo byte-level BPE desarrollado por OpenFormosa, orientado especificamente a texto en chino tradicional, contenido de Taiwan y texto multilingue. No se trata de un modelo generativo completo, sino de la pieza de tokenizacion que acompana a la familia de modelos OpenFormosa, y su interes principal radica en que incorpora de serie los tokens de control requeridos por dicho ecosistema. La revision actual mantiene el vocabulario BPE base en 114.688 entradas y anade los tokens especiales obligatorios, dejando una longitud efectiva de 114.822.

El tokenizador esta disenado para manejar texto rico en transcripciones, OCR y formatos de control genericos, ademas de cubrir zhuyin (bopomofo) y romanizaciones como Tailo, lo que lo hace util en pipelines que procesan texto taiwanes con mezcla de sistemas de escritura. Se distribuye a traves de la libreria transformers y no requiere `trust_remote_code`, lo que simplifica su integracion en produccion.

Su relevancia actual es acotada pero concreta: cubre un nicho (chino tradicional de Taiwan con anotaciones foneticas y OCR) que los tokenizadores multilingues genericos suelen tratar de forma suboptima. Al ser un componente y no un modelo, sus capacidades se limitan a la tokenizacion; el rendimiento generativo dependera del modelo al que se empareje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (libreria transformers, clase GPT2) |
| Parametros totales | no disponible (no es un modelo de parametros; es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | 131.072 tokens (metadato de longitud maxima del modelo) |
| Tipos de cuantizacion | no aplica (tokenizador) |
| Idiomas soportados | chino tradicional, texto de Taiwan, multilingue (segun tags de la model card) |
| Licencia | other |
| Formato de pesos | ficheros de tokenizador de transformers (vocab/merges y tokenizer config); no disponible el detalle exacto de ficheros |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario BPE base | 114.688 |
| Longitud efectiva con tokens especiales | 114.822 |
| Tokens especiales requeridos presentes | 157 |
| Tokens especiales estandar | `<unk>`, `<s>`, `</s>`, `<pad>` |
| `trust_remote_code` | no requerido |
| Rangos de tokens de codec de audio | no incluidos |
| Rangos de tokens de timestamp denso | no incluidos |

## Arquitectura y entrenamiento

La arquitectura es un tokenizador byte-level BPE, la misma familia que emplea GPT-2, implementado a traves de la clase de tokenizador de la libreria transformers. El vocabulario base BPE conserva 114.688 entradas, y sobre el se anaden los tokens especiales exigidos por el ecosistema Open Formosa, alcanzando 114.822. La model card no detalla el corpus de entrenamiento, el numero de tokens de entrenamiento ni la composicion del dataset; esa informacion no esta disponible.

La innovacion tecnica destacable es la inclusion de serie de 157 tokens especiales obligatorios de Open Formosa, que se codifican como IDs unicos, junto con los tokens especiales estandar (`<unk>`, `<s>`, `</s>`, `<pad>`). La model card indica explicitamente que no se incluyen rangos de tokens de codec de audio ni rangos de tokens de timestamp denso, lo que delimita su alcance a texto y formatos de control. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, ya que no aplican a un tokenizador.

## Capacidades

- Tokenizacion byte-level BPE de texto en chino tradicional y texto de Taiwan.
- Cobertura de anotaciones foneticas: zhuyin (bopomofo) y romanizacion Tailo, segun el ejemplo de la model card.
- Soporte de texto multilingue y de transcripciones ricas y texto tipo OCR.
- Manejo de formatos de control genericos mediante tokens especiales.
- 157 tokens especiales requeridos por Open Formosa, codificados como IDs unicos.
- Tokens especiales estandar: `<unk>`, `<s>`, `</s>`, `<pad>`.
- Compatible con endpoints (tag `endpoints_compatible`) y sin necesidad de `trust_remote_code`.
- No incluye tokens de codec de audio ni de timestamp denso.
- No realiza generacion de texto, razonamiento, codigo ni vision: es un tokenizador, no un modelo generativo.

## Casos de uso

- Preprocesado de corpus en chino tradicional de Taiwan: el tokenizador segmenta texto con zhuyin y Tailo de forma coherente, lo que reduce la fragmentacion frente a tokenizadores multilingues genericos en pipelines de entrenamiento o evaluacion.
- Pipelines de OCR: al estar pensado para texto tipo OCR y transcripciones ricas, se usa para normalizar y tokenizar salidas de OCR antes de alimentar un modelo de lenguaje.
- Integracion con la familia Open Formosa: cualquier modelo de dicho ecosistema que espere los 157 tokens especiales obligatorios puede emparejarse con este tokenizador sin `trust_remote_code`, simplificando el despliegue.
- Procesamiento de transcripciones con anotaciones foneticas: util en herramientas de aprendizaje de idiomas o diccionarios que mezclan caracteres, bopomofo y romanizacion.
- Construccion de datasets multilingues: sirve como tokenizador de referencia para corpus que combinan chino tradicional con otros idiomas, manteniendo un vocabulario de 114.822 entradas.
- Formateo de prompts con tokens de control: los tokens especiales permiten estructurar conversaciones y formatos de control genericos en sistemas que requieran marcado explicito de roles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador, las metricas habituales de modelos generativos (MMLU, HumanEval, GSM8K) no aplican; no se proporcionan datos de compresion de tokens, cobertura de vocabulario ni comparativas de fertilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y opera en CPU con consumo de memoria minimo (del orden de megabytes para el vocabulario y las reglas de merge).
- GPU recomendadas: ninguna en particular; cualquier CPU es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; el coste computacional es despreciable frente a un modelo de lenguaje.
- Opciones de despliegue: libreria transformers (`AutoTokenizer`), integrable en servidores de inferencia como vLLM o TGI cuando acompana al modelo correspondiente, y en pipelines de preprocesado en Python.
- Latencia y throughput: no disponibles; dependen del hardware y del volumen de texto, pero son de orden muy inferior a la inferencia de un modelo.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Contexto maximo (metadato) | Licencia | Notas |
|---|---|---|---|---|---|
| OpenFormosa/PangolinTokenizer | byte-level BPE | 114.822 (114.688 base + especiales) | 131.072 | other | Tokens especiales Open Formosa incluidos; enfocado a chino tradicional y Taiwan |
| Tokenizador GPT-2 | byte-level BPE | 50.257 | 1.024 (modelo original) | MIT | Referencia generica; sin cobertura especifica de zhuyin ni Tailo |
| Tokenizadores multilingues genericos (p. ej. familia Llama) | BPE/SentencePiece | variable (decenas de miles a >100.000) | variable | variable | Cobertura multilingue amplia pero sin tokens de control Open Formosa |

La comparativa es orientativa: no se dispone de datos publicados de fertilidad ni de cobertura de vocabulario para PangolinTokenizer que permitan una comparacion cuantitativa. Los datos de los tokenizadores alternativos corresponden a sus especificaciones publicas conocidas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento, codigo ni vision; solo tokeniza.
- La licencia es "other"; no se detallan los terminos, por lo que el uso comercial requiere revisar las condiciones del repositorio antes de adoptarlo en produccion.
- No se documenta el corpus de entrenamiento, lo que impide evaluar sesgos de cobertura o representatividad.
- No incluye tokens de codec de audio ni de timestamp denso; no es adecuado para pipelines de audio o de marcas temporales densas sin trabajo adicional.
- El ejemplo de la model card usa el identificador `voidful/PangolinTokenizer`, distinto del ID del repositorio (`OpenFormosa/PangolinTokenizer`); conviene verificar el identificador correcto al cargarlo.
- La longitud de contexto de 131.072 es un metadato del tokenizador, no una garantia de que el modelo emparejado soporte esa ventana.
- Al ser un componente de nicho con pocas descargas (28) y likes (3), la comunidad y el soporte son limitados; conviene validar su comportamiento en el dominio concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/PangolinTokenizer
- Web de Open Formosa (agradecimientos): https://openformosa.com/community/#thanks
