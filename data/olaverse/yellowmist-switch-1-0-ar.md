# olaverse/YellowMIST-Switch-1.0-AR

## Resumen

YellowMIST-Switch-1.0-AR es un modelo de identificacion de idioma a nivel de palabra, especializado en texto con cambio de codigo (code-switching) en lenguas de escritura arabe. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. Su funcion es etiquetar cada palabra de un mensaje con el idioma al que pertenece, incluso cuando el texto alterna entre una lengua local y el ingles o el frances a mitad de frase. Cubre 23 lenguas de escritura arabe mas una clase `other` para numeros, puntuacion y simbolos.

El modelo parte de YellowMIST-Encoder-15M-AR, un codificador de caracteres de 15 millones de parametros, afinado con una etiqueta por caracter que luego se promedia por palabra. Con 15.006.312 parametros totales y un repositorio de 0,3 GB, esta disenado para ejecutarse en dispositivo (on-device) mediante ONNX Runtime sobre CPU, lo que lo hace adecuado para aplicaciones moviles y de escritorio con requisitos de latencia y privacidad estrictos.

Su relevancia actual reside en el enfoque a nivel de caracter: al no depender de un tokenizador de subpalabras, resiste jerga, faltas de ortografia y ausencia de marcas diacriticas, patrones habituales en mensajeria real. La model card reporta una precision de palabra del 89,9% en texto mixto sintetico retenido y un F1 de punto de cambio de 0,881 en ese mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de caracteres tipo transformer (base: YellowMIST-Encoder-15M-AR) |
| Parametros totales | 15.006.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | INT8 (model.int8.onnx incluido); no se detallan otras |
| Idiomas soportados | 23 lenguas de escritura arabe mas clase `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.int8.onnx), PyTorch |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens a nivel de caracter construido sobre un codificador de 15M parametros. Cada caracter recibe una etiqueta de idioma y la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. La inferencia se realiza con ONNX Runtime en CPU, con entradas de identificadores (`ids`) y mascara (`mask`) de longitud fija definida en `onnx.json`.

El ajuste fino consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mixtos son texto en una lengua principal con islas de una o dos palabras en otra (mayoritariamente arabe, el patron real mas comun); el resto alterna tramos de palabras entre dos lenguas, y un 30% de los ejemplos son monolingues. Las lenguas se muestrean en proporcion al tamano de su texto elevado a 0,3, lo que evita que las lenguas minoritarias se predigan con la frecuencia de las mayoritarias. Se introdujo ruido de estilo chat: sin puntuacion y en minusculas donde el sistema de escritura tiene caja. Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usan solo como test.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo.
- Deteccion del punto de cambio de idioma dentro de una frase (switch-point detection).
- Robustez ante errores ortograficos, jerga y ausencia de marcas diacriticas, al operar sobre caracteres.
- Restriccion opcional del conjunto de etiquetas a las lenguas que escribe el usuario (`langs`), lo que mejora la precision frente a la busqueda abierta entre las 23 lenguas.
- Parametro de sensibilidad (0-1) para ajustar cuantas conmutaciones se detectan.
- Ejecucion on-device en CPU mediante ONNX Runtime, sin GPU.
- Clase `other` para numeros, puntuacion y simbolos.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo de clasificacion de tokens.

## Casos de uso

- Enrutamiento multilingue en atencion al cliente: el modelo etiqueta cada palabra de un mensaje entrante para decidir a que cola o agente (y en que idioma) derivar la conversacion, aprovechando su ejecucion en CPU y su bajo coste por inferencia.
- Moderacion de contenido en chats mixtos: al identificar que tramos estan en una lengua local y cuales en ingles o frances, se pueden aplicar filtros o lexicos especificos por idioma sobre las porciones relevantes.
- Preprocesamiento para traduccion o TTS: separar las palabras por idioma antes de enviar cada segmento al motor correspondiente, mejorando la calidad en frases que mezclan lenguas.
- Normalizacion y analitica de texto en apps de mensajeria: calcular estadisticas de uso de lenguas y de frecuencia de cambio de codigo por usuario o region sin salir del dispositivo.
- Correccion ortografica o autocompletado consciente del idioma: elegir diccionario y reglas gramaticales segun el idioma detectado en cada palabra.
- Investigacion sociolinguistica: analisis a gran escala de patrones de code-switching en corpus de chat, con etiquetado automatico por palabra y punto de cambio.
- Filtrado previo en pipelines de NLP: asignar cada palabra al modelo o recurso linguistico adecuado (por ejemplo, un analizador morfologico distinto por lengua) antes de etapas posteriores.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Conjunto | Metrica | Valor |
|---|---|---|
| Texto mixto sintetico (documentos retenidos) | Precision de palabra | 89,9% |
| Texto mixto sintetico (documentos retenidos) | F1 de punto de cambio | 0,881 |
| Mensajes etiquetados a mano, lenguas indicadas | Precision de palabra | 71,2% |
| Mensajes etiquetados a mano, lenguas indicadas | F1 de punto de cambio | 0,364 |
| Mensajes etiquetados a mano, lenguas indicadas | Mensaje completo correcto | 45,5% |
| Mensajes etiquetados a mano, sin pista | Precision de palabra | 55,8% |
| Mensajes etiquetados a mano, sin pista | F1 de punto de cambio | 0,588 |
| Mensajes etiquetados a mano, sin pista | Mensaje completo correcto | 45,5% |

Comparacion con el identificador LID-608 en conjuntos de validacion LinCE (precision de palabra):

| Par | Este modelo, restringido | LID-608, restringido | Este modelo, abierto | LID-608, abierto |
|---|---|---|---|---|
| Arabe estandar moderno - arabe egipcio | 77,2% | 76,6% | 54,8% | 50,6% |

El conjunto de mensajes etiquetados a mano es pequeno; la propia model card advierte que diferencias de pocos puntos deben tratarse como ruido.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con ONNX Runtime.
- Modelo de 15M parametros y repositorio de 0,3 GB, apto para dispositivos con memoria limitada (moviles, portatiles, navegador via ONNX).
- Cabe en cualquier GPU de consumo, aunque no esta pensado para ello; puede ejecutarse tambien en A100, H100 o RTX 4090 sin aprovechar su capacidad.
- Despliegue recomendado: libreria `yellowmist` (Python y npm) con ONNX Runtime; tambien es posible usar `model.int8.onnx` directamente con `onnxruntime`.
- Entrenamiento o ajuste fino: `pip install "yellowmist[train]"` con PyTorch y Dew.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica ejecucion en CPU y entradas de unos 250 caracteres por llamada como referencia practica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-AR | 15,0M | ~250 caracteres por llamada | Identificacion de idioma por palabra (escritura arabe) | Apache 2.0 | Hugging Face, ONNX, libreria yellowmist |
| LID-608 (referencia de la model card) | no disponible | no disponible | Identificacion de idioma por palabra | no disponible | Usado como baseline por el autor |
| YellowMIST-Encoder-15M-AR (modelo base) | 15M | no disponible | Codificador de caracteres | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion con mensajes etiquetados a mano es muy pequeno; la precision real en produccion puede variar y las diferencias de pocos puntos no son significativas.
- El rendimiento en modo abierto (sin indicar las lenguas del usuario) cae notablemente: 55,8% de precision de palabra frente al 71,2% con lenguas indicadas. Se recomienda siempre pasar `langs`.
- El F1 de punto de cambio en mensajes reales es bajo (0,364 con lenguas indicadas), lo que limita su uso para localizar con precision donde cambia el idioma en texto conversacional.
- Cubre unicamente lenguas de escritura arabe (23 mas `other`); no es aplicable a otros sistemas de escritura ni a pares como espanol-ingles.
- Entrenado con ruido de estilo chat (sin puntuacion, minusculas); su comportamiento en texto formal con puntuacion y mayusculas puede diferir.
- Riesgo de confusion entre lenguas cercanas del mismo grupo (por ejemplo, arabe estandar moderno frente a variedades dialectales), como muestran los resultados de LinCE.
- No se detallan sesgos especificos ni composicion demografica del corpus YellowMIST en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento original.
- No es un modelo generativo: no debe usarse para tareas de razonamiento, codigo o dialogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-AR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Documentacion: https://olaverse-labs.github.io/yellowmist
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paquete PyPI Dew: https://pypi.org/project/dew-lm/
