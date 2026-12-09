# olaverse/YellowMIST-Switch-1.0-ESA

## Resumen

YellowMIST-Switch-1.0-ESA es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de una misma frase. Lo desarrolla Olaverse Labs y esta afinado sobre el encoder de caracteres YellowMIST-Encoder-15M-ESA, con 15.033.213 parametros totales. Cubre 44 lenguas de Africa Central, Oriental y Meridional en script latino, mas una etiqueta `other` para numeros, puntuacion y simbolos.

El modelo resuelve un problema concreto que los tokenizadores subword no manejan bien: la identificacion fiable de idioma por palabra en texto informal, con erratas, sin marcas de tono y con prestamos del ingles o el frances. Al operar a nivel de caracter, es robusto ante variaciones ortograficas que romperian un vocabulario BPE. Esta pensado para ejecucion en dispositivo (on-device) mediante ONNX Runtime en CPU, lo que lo hace adecuado para aplicaciones moviles y de escritorio con requisitos de privacidad y latencia estrictos.

La relevancia actual del modelo radica en su tamano reducido (repo de 0,3 GB, pesos int8 disponibles) combinado con una cobertura linguistica amplia y una licencia Apache 2.0 permisiva. No es un modelo generativo: es un clasificador de tokens orientado a preprocesamiento, enrutamiento y analitica multilingue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder a nivel de caracter (base: YellowMIST-Encoder-15M-ESA) |
| Parametros totales | 15.033.213 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun ejemplo de la model card) |
| Tipos de cuantizacion | int8 (ONNX, `model.int8.onnx`); pesos safetensors en el repo |
| Idiomas soportados | 44 lenguas africanas en script latino: afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul, mas etiqueta `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 15M parametros que procesa texto a nivel de caracter y emite una etiqueta de idioma por caracter; la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. Esta decision de diseno elimina la dependencia de un tokenizador subword y permite manejar slang, erratas y ausencia de marcas diacriticas sin degradacion del vocabulario. El modelo base es YellowMIST-Encoder-15M-ESA, sobre el que se aplico un fine-tuning supervisado de clasificacion de tokens.

El entrenamiento consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La composicion de los ejemplos mezcla texto de un solo idioma (30%) con texto mixto: la mitad de los ejemplos mixtos son texto en un idioma principal con islas de una o dos palabras de otro idioma (mayoritariamente ingles, el patron real mas comun), y el resto alternan secuencias de palabras entre dos lenguas. Los idiomas se muestrean proporcionalmente al tamano de su corpus elevado a la potencia 0,3, lo que evita que las lenguas grandes dominen las predicciones sobre las pequenas. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles mediante comparacion de frecuencias relativas por palabra, no por el idioma del parrafo. Se introdujo ruido de estilo chat (minusculas, sin puntuacion, sin marcas de tono). Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usaron solo como test.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo intra-oracional.
- Etiquetado de 44 lenguas africanas en script latino mas la clase `other`.
- Robustez ante variaciones ortograficas: mayusculas/minusculas, ausencia de marcas de tono, erratas y slang.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Funcionamiento con o sin lista de idiomas candidatos (`langs`); con lista restringida la precision aumenta notablemente.
- Parametro de sensibilidad (0-1) para ajustar el numero de cambios detectados.
- Inferencia on-device en CPU mediante ONNX Runtime (modelo int8).
- API de alto nivel en Python, JavaScript y CLI a traves de la libreria `yellowmist`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Normalizacion y enrutamiento multilingue en aplicaciones de mensajeria: el modelo etiqueta cada palabra de un mensaje mixto para decidir a que pipeline de traduccion, moderacion o respuesta enviar el contenido, aprovechando su ejecucion en CPU sin coste de servidor.
- Analitica de uso linguistico en plataformas de chat: permite medir la proporcion real de cambio de codigo y las lenguas implicadas en conversaciones informales, algo que los detectores a nivel de frase no capturan.
- Preprocesamiento para traduccion automatica: al marcar que palabras de una frase estan en ingles o frances dentro de un texto en swahili o zulu, se puede aplicar traduccion selectiva o preservar prestamos sin traducir.
- Correccion ortografica y de tono contextual: la identificacion por palabra sirve para decidir que reglas ortograficas aplicar a cada segmento en editores de texto o teclados predictivos multilingues.
- Moderacion de contenido y clasificacion de riesgo: identificar las lenguas presentes en un mensaje permite aplicar lexicos y filtros especificos por idioma en sistemas de seguridad, con privacidad garantizada al ejecutarse en el dispositivo.
- Enriquecimiento de corpus y anotacion linguistica: generacion de etiquetas a nivel de palabra para construir datasets de code-switching, ya que no existen conjuntos publicos que cubran pares internos de este grupo de lenguas.
- Aplicaciones offline en entornos con conectividad limitada: al pesar 0,3 GB en version int8, puede desplegarse en dispositivos moviles o de bajo consumo para tareas de identificacion linguistica sin conexion.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Precision por palabra | F1 de puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 90,1% | 0,839 | no disponible |
| Mensajes etiquetados a mano, idiomas indicados | 84,9% | 0,560 | 45,5% |
| Mensajes etiquetados a mano, sin pista de idioma | 81,1% | 0,560 | 36,4% |

El conjunto de mensajes etiquetados a mano es pequeno (11 mensajes), por lo que el autor advierte que variaciones de pocos puntos deben tratarse como ruido. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos de identificacion de idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8; el modelo cabe holgadamente en memoria de cualquier GPU consumer, aunque esta disenado para CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU mediante ONNX Runtime. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo pero no aporta ventaja significativa por el tamano del modelo.
- Cabe en GPU consumer: si, en cualquier GPU con mas de 1 GB de memoria; tambien en moviles y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado, CPU), libreria `yellowmist` (Python, JavaScript, CLI), pesos PyTorch/safetensors para fine-tuning.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el procesamiento es por llamadas de hasta aproximadamente 250 caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-ESA | 15M | ~250 caracteres | 44 lenguas africanas | Apache 2.0 | Identificacion por caracter/palabra, on-device |
| fastText lid.176 | no disponible | no disponible | 176 | MIT | Identificacion a nivel de frase |
| GlotLID | no disponible | no disponible | mas de 1.600 | Apache 2.0 | Identificacion a nivel de frase |
| LinCE (referencia) | no disponible | no disponible | pares especificos | no disponible | Benchmarks de code-switching |

No se dispone de resultados comparativos publicados entre YellowMIST-Switch y estos modelos en la informacion proporcionada. La diferencia conceptual principal es que fastText y GlotLID clasifican frases completas, mientras que YellowMIST-Switch opera a nivel de palabra, lo que lo hace adecuado para texto mixto intra-oracional.

## Limitaciones y advertencias

- El conjunto de evaluacion con mensajes reales es muy pequeno (11 mensajes), por lo que las metricas tienen alta incertidumbre.
- No existe un conjunto de test publico de code-switching para pares internos de este grupo de lenguas, lo que limita la validacion externa.
- La ventana de procesamiento es de aproximadamente 250 caracteres por llamada; textos mas largos requieren segmentacion manual.
- La precision mejora sustancialmente cuando se especifican los idiomas candidatos (`langs`); sin pista, la exactitud cae del 84,9% al 81,1% en el conjunto manual.
- El modelo esta limitado a 44 lenguas africanas en script latino; no cubre otros scripts ni lenguas fuera de ese grupo.
- Al ser un clasificador, puede confundir lenguas cercanas o prestamos lexicos compartidos; el riesgo de alucinacion no aplica en el sentido generativo, pero si el de etiquetado erroneo.
- El repositorio ha sido movido a `olaverse/YellowMIST-Switch-1.0` (carpeta `ESA/`); este repo se mantiene solo para versiones antiguas de la libreria, lo que puede afectar a la reproducibilidad de despliegues.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del corpus YellowMIST subyacente para usos derivados.
- No se han publicado datos sobre sesgos por lengua o variedad dialectal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-ESA
- Repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Repositorio GitHub de la libreria: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
