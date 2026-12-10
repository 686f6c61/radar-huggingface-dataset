# olaverse/YellowMIST-Switch-1.0-SEA

## Resumen

YellowMIST-Switch-1.0-SEA es un modelo de identificacion de idioma a nivel de caracter y de palabra, disenado especificamente para texto con cambio de codigo (code-switching) en lenguas del sudeste asiatico y el tibetano. Lo desarrolla Olaverse Labs dentro de la familia YellowMIST y se distribuye bajo licencia Apache 2.0. Resuelve un problema concreto: determinar en que idioma esta escrita cada palabra de un mensaje que mezcla lenguas a media frase, algo habitual en chats reales donde se intercalan palabras en ingles o frances dentro de una lengua local.

El modelo es un fine-tune del encoder de caracteres YellowMIST-Encoder-15M-SEA, de aproximadamente 15 millones de parametros (14.985.819 segun los pesos en safetensors). Emite una etiqueta por caracter y promedia las puntuaciones por palabra, de modo que funciona sobre cualquier grafia: argot, tonos omitidos o erratas no rompen un tokenizador porque no hay tokenizador subword. Cubre 10 idiomas (blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha) mas una clase `other` para numeros, puntuacion y simbolos.

Su relevancia practica esta en el despliegue en dispositivo: el modelo se ejecuta en CPU con ONNX Runtime, ocupa una fraccion de GB y esta pensado para integrarse en aplicaciones de mensajeria que necesitan detectar cambios de idioma en tiempo real sin enviar texto a un servidor. La model card indica que el modelo se ha movido al repositorio `olaverse/YellowMIST-Switch-1.0`, carpeta `SEA/`, y que este repositorio se mantiene por compatibilidad con versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-SEA), clasificacion de tokens a nivel de caracter |
| Parametros totales | 14.985.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun el ejemplo de uso de la model card) |
| Tipos de cuantizacion | int8 (fichero `model.int8.onnx`); pesos safetensors en el repo |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha, mas clase `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder de caracteres de 15 millones de parametros (YellowMIST-Encoder-15M-SEA) y se afina para una tarea de clasificacion de tokens: cada caracter recibe una etiqueta de idioma y las puntuaciones se promedian por palabra para producir la etiqueta final. Al operar a nivel de caracter, evita depender de un vocabulario subword y tolera variaciones ortograficas, argot y ausencia de marcas de tono. La inferencia se realiza con ONNX Runtime en CPU, lo que confirma el enfoque de despliegue en dispositivo.

El entrenamiento consistio en 6.000 pasos de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclados son texto en una lengua principal con islas de una o dos palabras de otra lengua del grupo (el patron real mas comun); el resto alterna tramos de palabras entre dos lenguas, y el 30% de los ejemplos son monolingues. Los idiomas se muestrean en proporcion al tamano de su texto elevado a 0,3, de modo que las lenguas muy pequenas no se sobre-representan. Se anadio ruido de estilo chat: sin puntuacion y en minusculas donde la grafia tiene caja. Los conjuntos LinCE se usaron solo como test y no se almacenan en el repositorio. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Identificacion de idioma por palabra en texto con cambio de codigo, con etiqueta por caracter promediada por palabra.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Clasificacion en 10 lenguas del grupo mas la clase `other` para numeros, puntuacion y simbolos.
- Funcionamiento robusto ante argot, erratas y omision de marcas de tono, al operar a nivel de caracter.
- Restriccion opcional a un subconjunto de idiomas indicado por el usuario (`langs`), lo que la model card describe como mas preciso que elegir entre todas las lenguas de la region.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Ejecucion en CPU con ONNX Runtime, apta para despliegue en dispositivo.
- No es un modelo generativo: no produce texto, no hace razonamiento ni codigo, y no soporta tool calling ni agentes.

## Casos de uso

- Mensajeria con deteccion de idioma en tiempo real: la aplicacion envia cada mensaje al modelo (hasta unos 250 caracteres por llamada) y obtiene la lengua de cada palabra para aplicar teclados, traduccion o correccion adecuadas, sin salir del dispositivo.
- Enrutamiento de contenido multilingue: en un sistema de moderacion o analitica, el modelo etiqueta cada palabra de un mensaje mezclado para dirigir fragmentos a los recursos linguisticos correctos (por ejemplo, un corrector en tailandes y otro en birmano).
- Preprocesado para TTS y ASR: antes de sintetizar o transcribir texto con cambio de codigo, el modelo separa las palabras por idioma y permite seleccionar el modelo acustico o la voz adecuada por segmento.
- Busqueda y recuperacion multilingue: al indexar mensajes de chat con mezcla de lenguas, las etiquetas por palabra permiten construir indices por idioma y mejorar la recuperacion en corpus donde el idioma dominante no esta claro.
- Analitica de uso linguistico: medir la proporcion de palabras en cada lengua en conversaciones reales (por ejemplo, cuanto ingles se intercala en tailandes) para informes de producto o estudios sociolinguisticos.
- Aplicaciones de accesibilidad y aprendizaje: resaltar visualmente las palabras que estan en otra lengua dentro de un texto, util para hablantes que aprenden una segunda lengua o para interfaces que adaptan tipografia por escritura.
- Integracion en pipelines de datos: como paso previo a la anotacion o filtrado de corpus, etiquetar automaticamente documentos mezclados antes de un entrenamiento posterior.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque la tarea no es generativa.

| Conjunto | Precision por palabra | F1 de puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 95,8% | 0,967 | no disponible |
| Mensajes etiquetados a mano, idiomas indicados | 100,0% | 1,000 | 100,0% |
| Mensajes etiquetados a mano, sin pista de idioma | 100,0% | 1,000 | 100,0% |

La model card advierte que el conjunto de mensajes etiquetados a mano es pequeno (6 mensajes) y que unas pocas decimas arriba o abajo deben tratarse como ruido; se usa solo como test. Senala ademas que no existe todavia un conjunto publico de prueba de cambio de codigo que cubra un par dentro de este grupo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo corre en CPU y su huella es minima. El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no requiere GPU. La model card indica ejecucion con ONNX Runtime en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles, dado el tamano de 15 millones de parametros y la version int8.
- Opciones de despliegue: ONNX Runtime (recomendado y documentado), libreria `yellowmist` (Python, JavaScript y CLI), y exportacion propia a ONNX desde el cuaderno de fine-tuning. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-SEA | 14,98 M | ~250 caracteres por llamada | Identificacion de idioma por palabra, code-switching | Apache 2.0 | Hugging Face, ONNX |
| YellowMIST-Encoder-15M-SEA (modelo base) | ~15 M | no disponible | Encoder de caracteres (pretraining) | no disponible | Hugging Face |
| Modelos de identificacion de idioma tipo fastText (referencia general) | variable | variable | Identificacion de idioma a nivel de documento o frase | variable | variable |

No se dispone en la informacion proporcionada de resultados de benchmarks que permitan una comparacion numerica con alternativas de la misma categoria. La model card menciona los conjuntos LinCE como tests, pero no aporta cifras comparativas.

## Limitaciones y advertencias

- La cobertura se limita a 10 lenguas del grupo (blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha) mas `other`; cualquier otra lengua se clasificara probablemente como `other` o como una del grupo.
- La ventana de procesamiento es de aproximadamente 250 caracteres por llamada; textos mas largos deben fragmentarse.
- El conjunto de evaluacion con mensajes reales es muy pequeno (6 mensajes), por lo que las cifras del 100% no deben tomarse como garantia de generalizacion.
- No existe un conjunto publico de prueba de cambio de codigo para pares dentro de este grupo, segun la model card.
- El modelo se entreno con ruido de estilo chat (sin puntuacion, minusculas); su comportamiento con texto formal, mayusculas o puntuacion abundante no esta documentado.
- Riesgo de confusion entre lenguas de escritura similar (por ejemplo, tailandes y lao, o birmano y otras escrituras del grupo) no cuantificado en la informacion disponible.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni responder preguntas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del corpus YellowMIST antes de un despliegue en produccion.
- El repositorio ha sido movido a `olaverse/YellowMIST-Switch-1.0` (carpeta `SEA/`); este repositorio se mantiene solo por compatibilidad con versiones antiguas de la libreria, por lo que conviene apuntar a la ubicacion nueva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-SEA
- Repositorio nuevo (carpeta SEA): https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/SEA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Repositorio de la libreria y cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
