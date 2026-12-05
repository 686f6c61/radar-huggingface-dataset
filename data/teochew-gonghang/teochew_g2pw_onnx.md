# teochew-gonghang/teochew_g2pW_onnx

## Resumen

Teochew G2P es un modelo de conversión de grafema a fonema (G2P) especializado en la variante de Chaozhou (Teochew) del chino min nan. Lo desarrolla el usuario teochew-gonghang y se distribuye en formato ONNX. Su función es recibir una frase en chino escrito y devolver la pronunciación de cada carácter en teochew, resolviendo el problema de la desambiguación de caracteres polifónicos (多音字) mediante contexto, algo que los sistemas basados en reglas y diccionarios no pueden hacer.

El modelo sigue la arquitectura g2pW, un esquema de desambiguación polifónica basado en BERT, pero sustituye el backbone bert-base-chinese (unos 400 MB) por TinyBERT_4L_zh (4 capas, dimensión oculta 312) para reducir el tamaño a unos 60 MB en ONNX. La cabeza de clasificación opera sobre 2430 clases del tipo "carácter + lectura", cubriendo 1054 caracteres polifónicos; los 7613 caracteres monofónicos se resuelven directamente por diccionario sin pasar por la red.

Es relevante porque el teochew cuenta con pocos recursos computacionales y una ortografía fonética propia (Peng'im) con tonos numéricos, y este modelo ofrece una salida alineada carácter a carácter con el texto de entrada, lista para integrarse en pipelines de síntesis de voz (TTS) o de anotación lingüística. El modelo se entrenó sobre más de 920 000 muestras de caracteres polifónicos y reporta una precisión del 95,3 % en su conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (g2pW) con backbone TinyBERT_4L_zh y cabeza de clasificación de 2430 clases |
| Parametros totales | no disponible (modelo ONNX de 60 MB; backbone de 4 capas y hidden 312) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del tokenizador BERT; entradas por frase) |
| Tipos de cuantizacion | no disponible (se distribuye un único g2pw.onnx) |
| Idiomas soportados | chino (zh), con salida fonética en teochew (Peng'im, tono numérico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (g2pw.onnx), más vocab.txt, POLYPHONIC_CHARS.txt y MONOPHONIC_CHARS.txt |

## Arquitectura y entrenamiento

El modelo replica el diseño de g2pW: un encoder BERT que produce representaciones contextuales por carácter y una cabeza de clasificación que, para cada carácter polifónico, elige entre sus lecturas posibles. La particularidad es que la clasificación se plantea como un problema de 2430 clases que combinan "carácter + lectura", de modo que el modelo aprende la distribución de lecturas condicionada al contexto de la frase. Los caracteres monofónicos (7613) se resuelven por consulta directa al diccionario MONOPHONIC_CHARS.txt, sin inferencia.

El entrenamiento se realizó sobre más de 920 000 muestras de caracteres polifónicos. Los datos provienen principalmente del corpus de frases teochew-wild, normalizado a la pronunciación de la ciudad de Chaozhou (府城音), y se ampliaron con datos específicos de apellidos, nombres de persona, topónimos y vocabulario con caracteres polifónicos frecuentes. No se documenta en la información disponible el uso de RLHF, DPO ni de un número concreto de tokens de entrenamiento. La model card describe un sesgo deliberado hacia el dominio de nombres propios, que mejora el rendimiento en ese ámbito pero puede perjudicar combinaciones "carácter-lectura" poco representadas.

## Capacidades

- Conversión de texto a fonemas teochew a nivel de frase completa, con salida alineada carácter a carácter con la entrada.
- Desambiguación polifónica contextual de 1054 caracteres, incluyendo casos dependientes de nombres propios, apellidos, topónimos y términos de "nombre de cortesía" (表字).
- Lectura correcta de dígitos en contextos diferenciados: números de teléfono leídos dígito a dígito frente a años leídos con la convención propia (por ejemplo, 1928 como ig4-gao2-ri6-boih4).
- Tratamiento de vocabulario especializado: términos solares del calendario chino (霜降 como sang1 gang3), apellidos con lectura específica (乐 como ghaoh8, 许 como kou2).
- Tres formatos de salida configurables: lista por carácter (con None para signos de puntuación), secuencia de pinyin separada por espacios y formato de anotación "carácter@lectura".
- Procesamiento por lotes de múltiples frases en una sola llamada, con batching automático.
- Interfaz de línea de comandos y API de Python sobre onnxruntime, sin dependencia de GPU.
- No dispone de tool calling, capacidades de agente, visión ni audio; es un componente especializado de un pipeline mayor.

## Casos de uso

- Síntesis de voz en teochew: el modelo actúa como front-end fonético de un sistema TTS, convirtiendo el texto de entrada en la secuencia de lecturas con tono que el sintetizador necesita, con la ventaja de resolver polifonías que un diccionario estático no cubriría.
- Anotación lingüística y corpus: permite etiquetar automáticamente corpus escritos con su pronunciación, útil para investigación dialectológica o para construir datasets fonéticos a gran escala sin trabajo manual.
- Normalización de nombres propios: al estar entrenado específicamente con apellidos, nombres de persona y topónimos, resulta adecuado para sistemas que leen en voz alta directorios, guías o registros donde los nombres propios son frecuentes.
- Lectura de cifras y fechas en contextos administrativos: la distinción entre lectura dígito a dígito (números de identificación, teléfonos) y lectura de años permite integrarlo en aplicaciones de lectura de documentos o avisos.
- Integración en asistentes de voz de bajo consumo: al ser un ONNX de 60 MB ejecutable con onnxruntime sobre CPU, puede desplegarse en dispositivos con recursos limitados o en el navegador, sin GPU.
- Herramienta educativa de aprendizaje del teochew: la salida en formato "carácter@lectura" facilita materiales de estudio con la pronunciación anotada sobre el texto original.
- Preprocesado en pipelines de traducción o transcripción: la salida fonética puede alimentar modelos de reconocimiento o traducción que operen sobre representación fonética en lugar de grafemas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de precisión del propio autor sobre su conjunto de test (95,3 % global), desglosados por volumen de muestras de entrenamiento por carácter:

| Volumen de muestras de entrenamiento por carácter | Muestras de test | Precisión |
|---|---|---|
| 501+ | 3633 | 95,8 % |
| 101-500 | 676 | 95,7 % |
| 21-100 | 169 | 89,3 % |
| 1-20 (cola larga de polifónicos) | 40 | 70,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones cuantitativas con otros sistemas G2P de teochew.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX de 60 MB puede ejecutarse en CPU con onnxruntime en pocos cientos de MB de RAM.
- GPU recomendadas: no aplica; cualquier GPU es innecesaria para este tamaño, aunque onnxruntime puede usar aceleración por hardware si está disponible.
- Compatibilidad con GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU de gama baja o dispositivos embebidos.
- Opciones de despliegue: onnxruntime (Python), con el script infer.py incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica; el autor destaca que el uso de TinyBERT en lugar de bert-base-chinese reduce el tamaño y aumenta la velocidad, y el script admite procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Arquitectura / backbone | Tamaño | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teochew G2P (este modelo) | g2pW + TinyBERT_4L_zh | 60 MB (ONNX) | G2P de teochew, 2430 clases | Apache 2.0 | Hugging Face |
| g2pW original | g2pW + bert-base-chinese | ~400 MB | Desambiguación polifónica en mandarín | No disponible en la información | GitHub / Hugging Face |
| Sistemas basados en reglas y diccionario para teochew | Reglas + tablas de lectura | Variable | G2P de teochew sin contexto | Variable | Variable |

La comparación cuantitativa de precisión con alternativas no está disponible en la información proporcionada. La ventaja declarada del modelo frente a sistemas de reglas es la desambiguación contextual, y frente a g2pW original, un tamaño mucho menor a costa de un backbone más pequeño.

## Limitaciones y advertencias

- La variante de pronunciación cubierta es la de la ciudad de Chaozhou (府城音); otras variantes requieren mapeo por reglas externas.
- Los fenómenos de lectura literaria frente a coloquial (文白异读) y las lecturas alternativas (又读) no se resuelven de forma fiable: un mismo término puede tener varias lecturas aceptadas y el modelo elige una, por lo que la precisión del 95,3 % es orientativa.
- El entrenamiento está sobredimensionado en apellidos, nombres de persona y términos de cortesía, lo que puede producir efectos negativos en caracteres con combinaciones "carácter-lectura" poco frecuentes.
- La cola larga de caracteres polifónicos con pocas muestras alcanza solo un 70 % de precisión, por lo que conviene revisar manualmente esos casos en producción.
- El corpus de entrenamiento contiene muchas muestras a nivel de palabra y relativamente pocas a nivel de frase, lo que puede limitar el uso del contexto completo en oraciones largas.
- Riesgo de alucinación fonética: para caracteres o combinaciones no vistas, el modelo puede asignar una lectura plausible pero incorrecta sin señal de incertidumbre en la salida.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de calidad ni un proceso de validación externo; el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- No se documentan sesgos sociales ni de contenido, pero al ser un modelo fonético no genera texto libre, por lo que el riesgo de contenido dañino es bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teochew-gonghang/teochew_g2pW_onnx
- Arquitectura g2pW (repositorio original): https://github.com/GitYCC/g2pW
- Modelo base TinyBERT_4L_zh: https://huggingface.co/huawei-noah/TinyBERT_4L_zh
