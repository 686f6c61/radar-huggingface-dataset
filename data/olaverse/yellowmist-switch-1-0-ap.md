# olaverse/YellowMIST-Switch-1.0-AP

## Resumen

YellowMIST-Switch-1.0-AP es un modelo de identificacion de idioma a nivel de palabra (token classification) desarrollado por olaverse. Su funcion es determinar en que idioma esta escrito cada termino de un texto que mezcla lenguas dentro de una misma frase, fenomeno conocido como code-switching. El modelo cubre el grupo Asia-Pacifico en escritura latina: 111 idiomas mas una etiqueta `other` para numeros, puntuacion y simbolos.

Se trata de un modelo muy pequeno, de 15 millones de parametros, construido a partir del encoder de caracteres YellowMIST-Encoder-15M-AP mediante fine-tuning. Al operar a nivel de caracter en lugar de subpalabras, tolera errores tipograficos, ausencia de diacriticos y variantes ortograficas sin depender de un tokenizador BPE. Esta disenado para ejecutarse en dispositivo (on-device), con pesos ONNX cuantizados a int8 y ejecucion en CPU.

El modelo resulta relevante para aplicaciones de procesamiento de lenguaje natural multilingue en la region Asia-Pacifico, donde el uso mezclado de una lengua local con ingles es habitual en conversaciones informales. Su tamano reducido permite integrarlo en aplicaciones moviles o de escritorio sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres basado en transformer (fine-tune de YellowMIST-Encoder-15M-AP) |
| Parametros totales | 15.040.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta ~250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precision original |
| Idiomas soportados | 111 idiomas de Asia-Pacifico en escritura latina, mas `other` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-AP, un encoder de caracteres de 15 millones de parametros, y se afina con una etiqueta por caracter que despues se promedia por palabra para obtener la lengua asignada a cada termino. Esta aproximacion a nivel de caracter evita los problemas de tokenizacion en textos con ortografia irregular, jerga o marcas de tono ausentes.

El entrenamiento consistio en 6.000 pasos con 64 ejemplos por paso, generados a partir del corpus YellowMIST. La mitad de los ejemplos mezclados son texto en una lengua principal con islas de una o dos palabras de otra lengua, principalmente ingles, que es el patron real mas frecuente. El resto alterna secuencias de palabras entre dos idiomas, y un 30% de los ejemplos son monolingues. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles comparando su frecuencia de aparicion en ambos idiomas, en lugar de asignarles la lengua del parrafo. Los idiomas se muestrean en proporcion al tamano de su corpus elevado a la potencia 0,3, lo que evita que las lenguas minoritarias se confundan sistematicamente con las mayoritarias. Se anadio ruido de estilo conversacional: minusculas, ausencia de puntuacion y, en grupos de escritura latina, omision de marcas de tono. Todo el texto de entrenamiento procede del corpus YellowMIST; los conjuntos LinCE se usaron unicamente como prueba.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con code-switching.
- Deteccion de puntos de cambio de idioma dentro de una frase.
- Manejo de 111 idiomas de Asia-Pacifico en escritura latina, incluidos indonesio, javanes, tagalo, cebuano, hindi romanizado, nepali, vietnamita, tailandes romanizado y malayo, entre otros.
- Etiquetado de numeros, puntuacion y simbolos bajo la clase `other`.
- Robustez ante errores ortograficos, ausencia de diacriticos y variantes de escritura al operar a nivel de caracter.
- Ejecucion en dispositivo (on-device) en CPU mediante ONNX Runtime.
- Integracion con la libreria `yellowmist` (Python, JavaScript y CLI).
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Capacidad de restringir la deteccion a un conjunto de idiomas declarados por el usuario, lo que mejora notablemente la precision.

## Casos de uso

- Atencion al cliente multilingue: el modelo etiqueta cada palabra de un mensaje entrante para enrutarlo al agente o al modelo de respuesta adecuado cuando el usuario mezcla una lengua local con ingles.
- Preprocesamiento para traduccion automatica: identificar que segmentos de un texto estan en cada idioma permite aplicar el par de traduccion correcto a cada fragmento en lugar de tratar todo el mensaje como monolingue.
- Moderacion de contenido en foros y redes sociales: clasificar por idioma cada termino permite aplicar filtros y politicas por lengua en comunidades donde se mezclan idiomas regionales.
- Analitica de conversaciones: medir la proporcion de uso de cada lengua en chats de soporte o encuestas abiertas para informes de mercado en la region Asia-Pacifico.
- Normalizacion de datos de entrenamiento: separar palabras por idioma en corpus mezclados antes de construir datasets para modelos mayores.
- Aplicaciones moviles sin conexion: al ejecutarse en CPU con pesos int8 de ~0,3 GB de repositorio, puede integrarse en apps de teclado, traduccion o asistencia linguistica que funcionan sin servidor.
- Investigacion en linguistica de contacto: analisis cuantitativo de patrones de code-switching en corpus de habla real.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor.

Texto mixto sintetico (documentos reservados):

| Metrica | Valor |
|---|---|
| Precision por palabra | 90,1% |
| F1 en puntos de cambio | 0,789 |

Mensajes etiquetados manualmente (12 mensajes cortos):

| Configuracion | Precision por palabra | F1 en puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Idiomas declarados | 77,9% | 0,526 | 25,0% |
| Sin pista de idiomas | 38,2% | 0,471 | 8,3% |

Texto real con code-switching (conjuntos de validacion LinCE), precision por palabra:

| Par | Este modelo, restringido al par | LID-608, restringido al par | Este modelo, abierto | LID-608, abierto |
|---|---|---|---|---|
| Hindi–Ingles (romanizado) | 94,1% | 88,4% | 58,1% | 50,5% |
| Nepali–Ingles | 84,2% | 90,0% | 72,4% | 40,1% |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para CPU con ONNX Runtime.
- Memoria en RAM: el modelo int8 ocupa del orden de decenas de MB, muy por debajo del tamano del repositorio (0,3 GB, que incluye otros artefactos).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer, incluidos moviles y equipos de gama baja.
- Opciones de despliegue: ONNX Runtime (via recomendada), libreria `yellowmist` en Python, JavaScript o CLI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-AP | 15M | ~250 caracteres por llamada | Identificacion de idioma por palabra, caracter-level | apache-2.0 | Hugging Face |
| LID-608 (referencia del autor) | no disponible | no disponible | Identificador de idioma por palabra aislada | no disponible | no disponible |
| YellowMIST-Encoder-15M-AP | 15M | no disponible | Encoder base de caracteres | apache-2.0 | Hugging Face |

El autor compara su modelo con LID-608, que identifica el idioma de cada palabra de forma aislada. En los conjuntos LinCE, YellowMIST-Switch supera a LID-608 en la mayoria de configuraciones, salvo en Nepali–Ingles restringido al par, donde LID-608 obtiene 90,0% frente al 84,2% del modelo. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de mensajes etiquetados manualmente es muy pequeno (12 mensajes), por lo que las diferencias de pocos puntos porcentuales deben tratarse como ruido.
- La precision cae drasticamente cuando no se declaran los idiomas del usuario: 38,2% frente a 77,9% en el conjunto manual. Se recomienda siempre especificar el parametro `langs`.
- La ventana de procesamiento es de aproximadamente 250 caracteres por llamada; textos mas largos deben fragmentarse.
- El modelo cubre solo el grupo Asia-Pacifico en escritura latina; no soporta otras escrituras ni regiones en esta version.
- Riesgo de confusion entre lenguas cercanas o con pocos datos, especialmente en modo abierto.
- Posibles sesgos derivados del corpus YellowMIST y del muestreo por tamano de corpus (potencia 0,3), que puede infrarepresentar lenguas muy minoritarias.
- Riesgo de alucinacion no aplica en sentido generativo (no genera texto), pero si puede asignar etiquetas erroneas en palabras ambiguas o prestamos.
- Licencia apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos del corpus de entrenamiento si se redistribuye.
- El repositorio ha sido movido a `olaverse/YellowMIST-Switch-1.0` (carpeta `AP/`); esta version se mantiene por compatibilidad con versiones antiguas de la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-AP
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Carpeta AP en el repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/AP
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
- Conjuntos LinCE (referencia de evaluacion): no disponible en la informacion proporcionada.
