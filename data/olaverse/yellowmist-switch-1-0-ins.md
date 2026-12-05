# olaverse/YellowMIST-Switch-1.0-INS

## Resumen

YellowMIST-Switch-1.0-INS es un modelo de identificacion de idioma a nivel de palabra para texto con cambio de codigo (code-switching), es decir, mensajes que alternan entre una lengua local y una lingua franca como el ingles o el frances a mitad de frase. Lo desarrolla Olaverse y se publica bajo licencia Apache-2.0. Esta variante cubre seis lenguas de escrituras indicas meridionales: kannada, malabar (malayalam), cingales (sinhala), tamil, tulu (tcy) y telugu, mas una clase `other` para numeros, puntuacion y simbolos.

El modelo es un encoder a nivel de caracter de solo 15 millones de parametros, afinado a partir de `olaverse/YellowMIST-Encoder-15M-INS`. Cada caracter recibe una etiqueta y la prediccion se agrega por palabra mediante promedio de logits. Al operar sobre caracteres, es robusto frente a errores ortograficos, ausencia de marcas diacriticas y jerga, sin depender de un tokenizador subword.

Su relevancia practica esta en el despliegue en dispositivo (on-device): con 15M de parametros y exportacion a ONNX en int8, puede ejecutarse en CPU sin GPU, lo que lo hace adecuado para aplicaciones moviles y de escritorio que necesitan enrutar texto multilingue a modulos de traduccion, moderacion o busqueda segun el idioma de cada palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de caracter (transformer), clasificacion por token |
| Parametros totales | 15.007.895 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (campo `length` de `onnx.json`) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos safetensors en el repo |
| Idiomas soportados | kan (kannada), mal (malayalam), sin (sinhala), tam (tamil), tcy (tulu), tel (telugu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte del encoder base `YellowMIST-Encoder-15M-INS`, un transformer de 15M de parametros que procesa caracteres en lugar de subpalabras. La cabeza de clasificacion produce una etiqueta por caracter (una por idioma del grupo mas `other`) y la prediccion final por palabra se obtiene promediando los logits de todos los caracteres que la componen, restringiendo las clases permitidas a los idiomas declarados por el usuario mas `other`.

El afinado consistio en 6.000 pasos con lotes de 64 ejemplos. Cada ejemplo empalma secuencias de palabras de dos idiomas del grupo en fronteras de palabra, con el idioma principal aportando alrededor del 65% de las palabras y el secundario siendo normalmente una lingua franca (ingles, frances, espanol, portugues, arabe, ruso, hindi o suajili cuando el grupo la incluye). Un 30% de los ejemplos son monolingues para que el modelo aprenda a no detectar cambios inexistentes. Todo el texto de entrenamiento procede del corpus YellowMIST; los conjuntos LinCE se usan unicamente como test y no se almacenan en el repositorio.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo entre lenguas indicas meridionales y linguas francas.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Clasificacion robusta a errores ortograficos, jerga y diacriticos ausentes gracias al modelado por caracter.
- Etiquetado de numeros, puntuacion y simbolos como clase `other`.
- Control de sensibilidad (parametro `sensitivity` de 0 a 1) para ajustar cuantos cambios detecta.
- Restriccion del espacio de etiquetas a los idiomas declarados por el usuario, lo que mejora la precision.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling; es exclusivamente un clasificador de tokens.

## Casos de uso

- Enrutado multilingue en aplicaciones de mensajeria: identificar palabra a palabra el idioma de un mensaje mixto tamil-ingles para enviar cada segmento al traductor o al motor de busqueda adecuado, aprovechando la deteccion de puntos de cambio.
- Moderacion de contenido en redes sociales: separar el texto en idiomas para aplicar filtros y modelos de toxicidad especificos de cada lengua en publicaciones que mezclan kannada y telugu con ingles.
- Normalizacion de datos de entrada en pipelines de NLP: etiquetar corpus multilingues ruidosos antes de entrenar modelos mayores, usando la salida por palabra para segmentar y limpiar.
- Busqueda y recuperacion de informacion: indexar documentos por idioma real de cada termino para mejorar la precision de busquedas en colecciones que mezclan escrituras indicas.
- Asistentes de voz y teclado en dispositivo: detectar en tiempo real el idioma que el usuario esta escribiendo en un teclado movil y activar correccion ortografica o autocompletado del idioma correcto, gracias a su tamano de 15M de parametros y ejecucion en CPU.
- Analitica de idioma en atencion al cliente: medir la proporcion real de cambio de codigo en conversaciones de soporte para dimensionar equipos y recursos de traduccion por region.
- Preprocesado para sintesis de voz: asignar voz y pronunciacion por palabra en textos mixtos de telugu y cingales con ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre texto mixto sintetico (documentos reservados, nunca usados en entrenamiento):

| Metrica | Valor |
|---|---|
| Precision a nivel de palabra | 99,9% |
| F1 de punto de cambio (switch-point) | 0,997 |

No se han publicado resultados sobre conjuntos publicos de code-switching para este grupo de idiomas; el autor indica que el test sintetico es el unico disponible. No hay datos de latencia ni throughput publicados.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 ONNX ocupa del orden de decenas de MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime sirve.
- Cabe en cualquier GPU de consumo, pero no es necesario usarla.
- Opciones de despliegue: ONNX Runtime (recomendado, CPU), libreria `yellowmist` en Python, JavaScript (npm) y CLI, PyTorch para reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; el limite practico es de aproximadamente 250 caracteres por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-INS | 15M | ~250 caracteres | Identificacion de idioma por palabra (indicas meridionales) | Apache-2.0 | On-device, ONNX int8 |
| YellowMIST-Switch (otras variantes de region/escritura) | ~15M | ~250 caracteres | Identificacion de idioma por palabra | Apache-2.0 | Misma familia, grupos de idiomas distintos |
| Modelos de identificacion de idioma tipo fastText (lid.176) | no disponible | documento completo | Identificacion de idioma por documento | MIT | No orientado a cambio de codigo por palabra |
| Detectores basados en tokenizador subword multilingue | variable | variable | Identificacion de idioma por token | variable | Sensibles a errores ortograficos y diacriticos |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El cambio de codigo real es mas complejo que el texto empalmado sinteticamente: cambios dentro de una palabra, prestamos lexicos y lenguas fuera del grupo reduciran la precision respecto al 99,9% reportado.
- Las palabras con la misma grafia en dos idiomas son ambiguas de forma aislada; el contexto ayuda pero no siempre resuelve.
- El modelo solo cubre seis lenguas indicas meridionales; no detecta otros idiomas y los etiquetara erroneamente si se le presentan.
- El limite de aproximadamente 250 caracteres por llamada obliga a fragmentar textos largos.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en fronteras de palabra y en texto muy ruidoso.
- Sesgos: el entrenamiento usa el corpus YellowMIST y empalmes sinteticos; el rendimiento puede degradarse en variedades dialectales o registros poco representados.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento y de los conjuntos LinCE usados como test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-INS
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paquete PyPI Dew: https://pypi.org/project/dew-lm/
