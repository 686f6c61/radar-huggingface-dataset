# olaverse/YellowMIST-Switch-1.0-ESA

## Resumen

YellowMIST-Switch-1.0-ESA es un modelo de identificacion de idioma a nivel de palabra, disenado especificamente para texto con cambio de codigo (code-switching) en lenguas de Africa Central, Oriental y Meridional escritas en alfabeto latino. Lo desarrolla olaverse y se presenta como un fine-tune del encoder de caracteres YellowMIST-Encoder-15M-ESA, con 15.033.213 parametros totales segun los pesos en safetensors.

El modelo resuelve un problema concreto: determinar que idioma corresponde a cada palabra en mensajes donde el hablante alterna entre una lengua local y otra, tipicamente ingles o frances, en mitad de una frase. A diferencia de los identificadores de idioma clasicos, que operan a nivel de documento, este modelo emite una etiqueta por caracter que luego se promedia por palabra, lo que permite localizar con precision los puntos de cambio de idioma. Cubre 44 lenguas de la region mas una clase `other` para numeros, puntuacion y simbolos.

Su relevancia actual reside en el despliegue en dispositivo: es un modelo diminuto (repo de 0,3 GB, exportado a ONNX en int8) pensado para ejecutarse en CPU mediante ONNX Runtime, integrado en la libreria `yellowmist` (Python, JavaScript y CLI). La licencia Apache 2.0 y el enfoque a nivel de caracter, que no depende de tokenizador, lo hacen util para preprocesado de pipelines multilingues y para aplicaciones de chat en contextos linguisticos africanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-ESA) |
| Parametros totales | 15.033.213 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precision original |
| Idiomas soportados | 44 lenguas africanas (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un fine-tune del encoder de caracteres YellowMIST-Encoder-15M-ESA, de 15M de parametros. La tarea es de token classification a nivel de caracter: cada caracter recibe una etiqueta de idioma y la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. Este diseno evita depender de un tokenizador y hace que el modelo sea robusto ante errores ortograficos, jerga, ausencia de marcas tonales y variaciones de escritura.

El entrenamiento consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La composicion de los ejemplos mezcla: mitad con texto en un idioma principal e islas de una o dos palabras en otro idioma (mayoritariamente ingles, el patron real mas frecuente), el resto con alternancia de tramos de palabras entre dos lenguas, y un 30 por ciento de ejemplos en un solo idioma. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles comparando frecuencias de aparicion en ambos idiomas, en lugar de asignarles el idioma del parrafo. Los idiomas se muestrean proporcionalmente al tamano de su corpus elevado a la potencia 0,3, lo que evita que las lenguas pequenas se predigan en exceso. Se introdujo ruido de estilo chat (minusculas, sin puntuacion, sin marcas tonales). Los conjuntos LinCE se emplearon unicamente como test.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto multilingue con cambio de codigo.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Funcionamiento a nivel de caracter: tolera faltas de ortografia, jerga y ausencia de diacriticos o marcas tonales.
- Restriccion opcional al conjunto de idiomas que escribe el usuario (parametro `langs`), lo que aumenta la precision frente a elegir entre todas las lenguas de la region.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma detecta.
- Clase `other` para numeros, puntuacion y simbolos.
- Ejecucion en dispositivo (CPU) mediante ONNX Runtime, sin GPU.
- Integracion con la libreria `yellowmist` en Python, JavaScript y linea de comandos.
- No dispone de generacion de texto, razonamiento, codigo ni vision: es exclusivamente un clasificador de tokens.

## Casos de uso

- Preprocesado de pipelines multilingues: antes de enviar texto a un modelo de traduccion o de analisis, el modelo etiqueta cada palabra con su idioma para enrutar cada segmento al componente adecuado. Su ventana de unos 250 caracteres obliga a trocear documentos largos en fragmentos.
- Atencion al cliente en chat: en mensajes donde el usuario mezcla suajili, ingles y otras lenguas locales, el modelo identifica que palabras estan en cada idioma para aplicar respuestas o traducciones coherentes; el modo con `langs` restringido ofrece una precision del 84,9 por ciento en palabras en el conjunto de mensajes etiquetados a mano.
- Normalizacion y limpieza de corpus: al etiquetar palabra a palabra, permite separar el texto en ingles incrustado en parrafos de lenguas locales, util para construir corpus monolingues a partir de datos mixtos.
- Aplicaciones moviles sin conectividad: al ejecutarse en CPU con ONNX int8 y un repo de 0,3 GB, cabe en telefonos y portatiles para funciones de accesibilidad o de analisis linguistico local.
- Investigacion en linguistica de contacto: la deteccion de switch points (F1 de 0,839 en texto mixto sintetico) facilita estudios cuantitativos sobre alternancia de codigo en lenguas africanas, un area con pocos recursos publicos.
- Moderacion y analisis de contenido en redes sociales: clasificar el idioma de cada palabra en publicaciones multilingues para aplicar filtros o analisis de sentimiento por lengua, con la cautela de que el conjunto de evaluacion es pequeno.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Texto mixto sintetico (documentos reservados) | Precision por palabra | 90,1% |
| Texto mixto sintetico (documentos reservados) | F1 de switch-point | 0,839 |
| Mensajes etiquetados a mano, idiomas indicados | Precision por palabra | 84,9% |
| Mensajes etiquetados a mano, idiomas indicados | F1 de switch-point | 0,560 |
| Mensajes etiquetados a mano, idiomas indicados | Mensaje completo correcto | 45,5% |
| Mensajes etiquetados a mano, sin pista de idioma | Precision por palabra | 81,1% |
| Mensajes etiquetados a mano, sin pista de idioma | F1 de switch-point | 0,560 |
| Mensajes etiquetados a mano, sin pista de idioma | Mensaje completo correcto | 36,4% |

El autor advierte que el conjunto de mensajes etiquetados a mano consta de solo 11 mensajes y que variaciones de pocos puntos deben tratarse como ruido. No existe un conjunto publico de evaluacion de code-switching para pares de lenguas dentro de este grupo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa una fraccion minima de memoria y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer, incluidos telefonos moviles, por el tamano del modelo (15M de parametros, repo de 0,3 GB).
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), libreria `yellowmist` en Python o JavaScript, CLI `yellowmist switch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card limita cada llamada a aproximadamente 250 caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| YellowMIST-Switch-1.0-ESA | 15M | ~250 caracteres | Identificacion de idioma por palabra, 44 lenguas africanas | Apache 2.0 |
| Identificadores de idioma basados en fastText (p. ej. lid.176) | no disponible | documento completo | Identificacion de idioma a nivel de documento | MIT (fastText) |
| Modelos de la familia LinCE | no disponible | no disponible | Code-switching en pares como espanol-ingles | varía segun el modelo |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La diferencia principal de YellowMIST-Switch es su granularidad por palabra y su cobertura de 44 lenguas africanas, frente a identificadores de documento o a modelos centrados en pares de lenguas con muchos recursos.

## Limitaciones y advertencias

- El conjunto de evaluacion con mensajes reales es muy pequeno (11 mensajes), por lo que las cifras de precision deben tomarse con cautela.
- No existe un benchmark publico de code-switching para pares de lenguas dentro de este grupo, lo que limita la comparacion objetiva.
- La ventana de aproximadamente 250 caracteres por llamada obliga a fragmentar textos largos y puede perder contexto entre fragmentos.
- El rendimiento depende de indicar los idiomas del usuario: sin la pista `langs`, la precision por palabra baja del 84,9 al 81,1 por ciento en el conjunto manual.
- El F1 de switch-point en mensajes reales es de 0,560, notablemente inferior al 0,839 del texto sintetico, lo que sugiere dificultades para localizar cambios en lenguaje coloquial.
- Riesgo de confusion entre lenguas cercanas o poco representadas, aunque el muestreo ponderado por tamano del corpus mitiga el sesgo hacia lenguas mayoritarias.
- El modelo solo cubre lenguas africanas de la region ESA en alfabeto latino; no soporta otras escrituras ni otras familias linguisticas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST y de los conjuntos LinCE si se redistribuyen datos derivados.
- No es un modelo generativo: no debe emplearse para generar texto, razonar ni responder preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-ESA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Repositorio de la libreria: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tune: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
