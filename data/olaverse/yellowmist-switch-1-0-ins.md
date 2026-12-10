# olaverse/YellowMIST-Switch-1.0-INS

## Resumen

YellowMIST-Switch-1.0-INS es un modelo de identificacion de idioma a nivel de palabra, disenado especificamente para texto con cambio de codigo (code-switching) en el que un hablante alterna entre una lengua local y una lingua franca dentro de la misma frase. Lo desarrolla olaverse y esta afinado a partir de YellowMIST-Encoder-15M-INS, un encoder de caracteres de unos 15 millones de parametros. Cubre seis lenguas del sur de la India en escritura indicas: kannada, malayalam, cingales, tamil, tulu y telugu, mas una etiqueta `other` para numeros, puntuacion y simbolos.

El modelo resuelve un problema muy concreto: dado un mensaje que mezcla idiomas a mitad de frase, asignar a cada palabra su lengua de origen. Al operar a nivel de caracter en lugar de con un tokenizador BPE o WordPiece, tolera erratas, faltas de marcas diacriticas y vocabulario informal sin degradarse. Esta pensado para ejecucion en dispositivo (on-device) con ONNX Runtime sobre CPU, lo que lo hace adecuado para aplicaciones moviles y edge donde no se puede enviar texto a un servidor.

Es relevante en el contexto de sistemas de atencion multilingue en la India, donde el code-switching entre lenguas dravidicas e ingles es la norma en comunicacion digital. Su tamano reducido (15M de parametros, repo de 0,2 GB) y su licencia Apache 2.0 lo convierten en una pieza ligera y reutilizable dentro de pipelines de preprocesado linguistico. Nota: el autor ha movido el modelo a `olaverse/YellowMIST-Switch-1.0`, carpeta `INS/`; este repositorio se mantiene para versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-INS) |
| Parametros totales | 15.007.895 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos PyTorch y safetensors en el repo |
| Idiomas soportados | kan, mal, sin, tam, tcy, tel (mas etiqueta `other`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15M de parametros construido sobre YellowMIST-Encoder-15M-INS. La tarea se formula como token-classification a nivel de caracter: cada caracter recibe una etiqueta de idioma y la prediccion se agrega por palabra mediante promediado de logits. Esta decision de diseno elimina la dependencia de un tokenizador subword y hace que el modelo sea robusto ante variaciones ortograficas, argot y errores tipograficos, algo habitual en texto informal multilingue.

El afinado se realizo durante 6.000 pasos con 64 ejemplos por paso. Cada ejemplo empalma tramos de palabras de dos lenguas del grupo en fronteras de palabra, con la lengua principal cubriendo en torno al 65% de las palabras y la otra siendo tipicamente una lingua franca (ingles, frances, espanol, portugues, arabe, ruso, hindi o suajili segun el grupo). Un 30% de los ejemplos son monolingues para ensenar al modelo a no detectar cambios inexistentes. Todo el texto de entrenamiento procede del corpus YellowMIST; los conjuntos LinCE se usan unicamente como test. No se menciona RLHF ni DPO, lo que es coherente con una tarea discriminativa de etiquetado.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo entre lenguas del sur de la India.
- Deteccion de puntos de cambio de idioma (switch-point detection) dentro de una frase.
- Etiquetado de numeros, puntuacion y simbolos bajo la clase `other`.
- Funcionamiento a nivel de caracter: resistente a erratas, faltas de diacriticos y variantes ortograficas.
- Ejecucion on-device en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ajuste de sensibilidad (parametro 0-1) en la libreria `yellowmist` para capturar mas o menos cambios.
- Restriccion opcional a un subconjunto de idiomas (`langs`) para mejorar la precision frente a elegir entre todas las lenguas del grupo.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de etiquetado.

## Casos de uso

- Preprocesado de mensajes en atencion al cliente: antes de enrutar o traducir un mensaje que mezcla tamil e ingles, el modelo etiqueta cada palabra por idioma para que el pipeline posterior aplique el tratamiento correcto (traduccion selectiva, normalizacion, etc.).
- Moderacion de contenido multilingue: identificar en que lengua esta cada palabra permite aplicar lexicos y filtros especificos por idioma sin procesar la frase entera como un bloque uniforme.
- Analitica de code-switching en redes sociales: cuantificar la proporcion de palabras en lengua local frente a la lingua franca en publicaciones, util para estudios sociolinguisticos o de mercado.
- Enrutamiento linguistico en asistentes de voz: dado un texto transcrito que alterna kannada e ingles, decidir que modulo de TTS o de NLU debe procesar cada tramo.
- Correccion ortografica y normalizacion: al conocer el idioma de cada palabra, aplicar diccionarios y reglas de normalizacion especificos por lengua, mejorando tareas posteriores de busqueda o indexacion.
- Aplicaciones moviles offline: al ejecutarse en CPU con ONNX int8 y pesar 0,2 GB, puede integrarse en apps Android o iOS para etiquetar texto localmente sin enviar datos a un servidor, con implicaciones de privacidad.
- Construccion de corpus paralelos y alineados: detectar que palabras de un texto mixto pertenecen a cada lengua facilita la extraccion de pares de entrenamiento para modelos de traduccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre texto mixto sintetico (documentos no vistos en entrenamiento, tramos de palabras de dos parrafos reales empalmados en fronteras de palabra):

| Metrica | Valor |
|---|---|
| Precision a nivel de palabra | 99,9% |
| F1 en deteccion de puntos de cambio (switch-point F1) | 0,997 |

El propio autor advierte que no existe un conjunto de test publico de code-switching para pares dentro de este grupo, por lo que la prueba sintetica es la unica disponible. No se han publicado resultados sobre conjuntos LinCE en la informacion proporcionada, pese a que se usan como test.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU con ONNX Runtime (version int8).
- Memoria en RAM: muy reducida, coherente con un modelo de 15M de parametros y un repo de 0,2 GB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU seria viable pero innecesario.
- Cabe en cualquier dispositivo consumer: moviles, Raspberry Pi y portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), libreria `yellowmist` en Python, JavaScript (npm) y CLI; tambien PyTorch para reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno on-device y el uso de int8 sugieren latencias de milisegundos en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-INS | 15M | ~250 caracteres | Identificacion de idioma por palabra (sur de India) | Apache 2.0 | Hugging Face, ONNX, libreria propia |
| YellowMIST-Encoder-15M-INS (base) | 15M | no disponible | Encoder de caracteres (pretraining) | Apache 2.0 | Hugging Face |
| Modelos tipo fastText / CLD3 | variable, muy pequenos | por frase | Identificacion de idioma a nivel de frase | variable | Amplia |

No se dispone de datos publicados de otros modelos especializados en code-switching para lenguas dravidicas del sur de la India con los que comparar directamente en la informacion proporcionada. Los detectores de idioma clasicos (fastText, CLD3) operan a nivel de frase y no ofrecen etiquetado por palabra, por lo que no son equivalentes funcionales.

## Limitaciones y advertencias

- El code-switching real es mas desordenado que el texto sintetico de evaluacion: cambios dentro de una palabra, prestamos lexicos y lenguas fuera del grupo degradaran la precision por debajo del 99,9% reportado.
- Las palabras que se escriben igual en dos lenguas son ambiguas de forma aislada; el contexto ayuda pero no siempre resuelve.
- No hay conjunto de test publico de code-switching para pares dentro del grupo, por lo que la evaluacion es unicamente sintetica.
- El modelo esta limitado a seis lenguas del sur de la India; no cubre otras regiones ni lenguas fuera de su grupo.
- El contexto es corto (aproximadamente 250 caracteres por llamada), lo que obliga a trocear textos largos.
- Riesgo de alucinacion no aplica en sentido estricto (es discriminativo), pero si puede asignar etiquetas erroneas en texto ambiguo o fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento (YellowMIST) si se redistribuye el modelo.
- El repositorio ha sido movido a `olaverse/YellowMIST-Switch-1.0` (carpeta `INS/`); las versiones nuevas de la libreria `yellowmist` cargan desde el nuevo repositorio, por lo que este puede quedar desactualizado.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-INS
- Repositorio nuevo (movido): https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paquete Dew (PyPI): https://pypi.org/project/dew-lm/
