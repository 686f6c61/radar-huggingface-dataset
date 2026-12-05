# olaverse/YellowMIST-Switch-1.0-WA

## Resumen

YellowMIST-Switch-1.0-WA es un modelo de identificacion de idioma a nivel de palabra, disenado especificamente para texto con cambio de codigo (code-switching) en lenguas de Africa Occidental con escritura latina. Lo desarrolla olaverse y se construye como un fine-tuning del encoder de caracteres YellowMIST-Encoder-15M-WA, de tan solo 15 millones de parametros. Su tarea es asignar a cada palabra de un mensaje la lengua a la que pertenece, incluso cuando el texto alterna entre una lengua local y el ingles o el frances a mitad de frase.

La relevancia del modelo radica en su enfoque character-level: al leer caracteres en lugar de tokens, tolera errores tipograficos, ausencia de marcas tonales y jerga sin romper un tokenizador. Esto lo hace apto para despliegue en dispositivo (on-device), con inferencia en CPU mediante ONNX Runtime y un peso de repositorio de solo 0,3 GB.

Cubre 25 lenguas de Africa Occidental mas una etiqueta `other` para numeros, puntuacion y simbolos. Esta pensado para integrarse en aplicaciones de chat y procesamiento de lenguaje que necesiten enrutar o analizar mensajes multilingues en contextos donde los hablantes mezclan lenguas de forma natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base YellowMIST-Encoder-15M-WA) |
| Parametros totales | 15.025.514 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor, mas `other` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo se basa en un encoder de caracteres de 15M de parametros (YellowMIST-Encoder-15M-WA), afinado para etiquetado a nivel de caracter con agregacion posterior por palabra (promedio de logits por caracter). La innovacion principal es su naturaleza character-level: no depende de un tokenizador subword, por lo que es robusto ante variaciones ortograficas, ausencia de diacriticos y errores de escritura tipicos en mensajes informales.

El entrenamiento consistio en 6.000 pasos con 64 ejemplos por paso, construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclan una lengua principal con islas de una o dos palabras de otra lengua (mayoritariamente ingles, el patron real mas comun); el resto alterna tramos de palabras entre dos lenguas, y un 30% de los ejemplos son monolingues. Las lenguas se muestrean en proporcion a su volumen de texto elevado a la potencia 0,3, para no infrarepresentar las lenguas minoritarias. Se introduce ruido de estilo chat (minusculas, sin puntuacion, sin marcas tonales en grupos latinos). Las palabras inglesas dentro de parrafos de otras lenguas se etiquetan como ingles comparando frecuencias de aparicion, en lugar de heredar la lengua del parrafo. Los conjuntos LinCE se usan solo como test.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo.
- Deteccion de puntos de cambio de lengua (switch-point detection).
- Funcionamiento character-level: tolera errores tipograficos, jerga y ausencia de marcas tonales.
- Soporte de 25 lenguas de Africa Occidental con escritura latina mas etiqueta `other`.
- Inferencia on-device en CPU mediante ONNX Runtime.
- API de libreria en Python, JavaScript y CLI (`yellowmist`).
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de lengua se detectan.
- Capacidad de restringir el conjunto de lenguas candidatas (`langs`) para mejorar la precision.
- No soporta tool calling, agentes ni vision; es un modelo de clasificacion de tokens.

## Casos de uso

- Enrutamiento de mensajes en atencion al cliente: una aplicacion de chat puede identificar que palabras de un mensaje estan en yoruba, hau o ingles y dirigir cada segmento al motor de traduccion o al agente adecuado, aprovechando la deteccion por palabra.
- Moderacion de contenido multilingue: al conocer la lengua de cada palabra, los clasificadores posteriores pueden aplicar lexicos y reglas especificos por idioma en lugar de tratar el mensaje como un bloque unico.
- Analitica de conversaciones: medir la proporcion de cambio de codigo en comunidades bilingues (por ejemplo, pcm-ingles) para estudios sociolinguisticos o de producto, con inferencia local sin enviar datos a la nube.
- Preprocesamiento para TTS y ASR: separar segmentos por lengua antes de sintetizar voz o de aplicar modelos de reconocimiento especificos, mejorando la naturalidad en mensajes mixtos.
- Busqueda y recuperacion multilingue: etiquetar palabras por lengua para indexar y recuperar documentos donde el usuario mezcla lenguas en la consulta.
- Aplicaciones offline en dispositivos de gama baja: al ser un modelo de 15M de parametros con ONNX int8, puede ejecutarse en moviles o navegadores sin GPU, util en regiones con conectividad limitada.
- Fine-tuning para nuevas lenguas o dominios: la libreria `yellowmist` permite continuar el entrenamiento con texto propio y exportar a ONNX, adaptando el modelo a jergas locales.

## Benchmarks y rendimiento

| Conjunto | Exactitud por palabra | F1 de punto de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 94,6% | 0,849 | no disponible |
| Mensajes etiquetados a mano, lenguas indicadas | 88,2% | 0,667 | 56,2% |
| Mensajes etiquetados a mano, sin pista | 76,3% | 0,698 | 43,8% |

El conjunto de mensajes etiquetados a mano es pequeno; el autor advierte que variaciones de pocos puntos deben tratarse como ruido. No existe un conjunto publico de test de code-switching para pares dentro de este grupo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el modelo pesa 15M de parametros y el repo ocupa 0,3 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: ONNX Runtime (recomendado, CPU), libreria `yellowmist` (Python/JS/CLI), PyTorch para fine-tuning.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 15M y procesar unos 250 caracteres por llamada, se espera latencia de milisegundos en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-WA | 15M | ~250 caracteres | Character-level, code-switching Africa Occidental | apache-2.0 | Hugging Face, on-device |
| YellowMIST-Encoder-15M-WA (base) | 15M | no disponible | Encoder de caracteres | apache-2.0 | Hugging Face |
| Modelos de identificacion de idioma basados en fastText | variable (tipicamente millones) | por palabra/linea | n-gramas de caracteres | BSD | ampliamente disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El conjunto de evaluacion con mensajes etiquetados a mano es pequeno; la precision real puede variar varios puntos.
- No existe un benchmark publico de code-switching para pares de lenguas de este grupo, lo que dificulta la comparacion objetiva.
- La ventana de contexto es de aproximadamente 250 caracteres por llamada; textos mas largos deben segmentarse.
- La precision cae notablemente cuando no se indican las lenguas candidatas (76,3% frente a 88,2% de exactitud por palabra).
- El modelo esta especializado en lenguas de Africa Occidental con escritura latina; no cubre otras regiones ni escrituras.
- Riesgo de confusion entre lenguas cercanas o con pocos datos, aunque el muestreo ponderado mitiga el sesgo hacia lenguas mayoritarias.
- No es un modelo generativo: no produce texto, solo etiquetas por palabra; no admite tool calling ni razonamiento multi-paso.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus YellowMIST subyacente para usos derivados.
- El ruido de entrenamiento (minusculas, sin puntuacion) puede afectar a texto formal con mayusculas y diacriticos, aunque el enfoque character-level lo mitiga en parte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-WA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
