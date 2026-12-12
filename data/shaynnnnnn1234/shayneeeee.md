# shaynnnnnn1234/shayneeeee

## Resumen

Geode TTS: Persian es un paquete de síntesis de voz (text-to-speech) para persa (farsi) exportado a ONNX para su uso con sherpa-onnx 2.0.1 y con el motor propio de la aplicación Geode. No es un modelo entrenado desde cero: se trata de una conversión de formato del modelo Ava-82M (revisión 24160e4), un ajuste fino en persa de Kokoro-82M desarrollado por el usuario xmanii, empaquetado por shaynnnnnn1234 junto con los recursos léxicos necesarios para la inferencia en dispositivo.

El paquete resuelve un problema concreto de despliegue: permitir TTS persa totalmente offline en teléfonos móviles, sin G2P neuronal en el dispositivo. Para ello incluye un léxico de 120.003 palabras persas con lecturas Homo-GE2PE y marcas de ezafe, que la aplicación consume aplicando reglas documentadas antes de pasar los fonemas IPA al modelo. La relevancia es práctica: un modelo de 82M parámetros con pesos fp32 de 326 MB (o 114 MB en int8) que cabe en un móvil de gama media y funciona sin conexión.

La arquitectura subyacente es la de Kokoro-82M (basada en StyleTTS2), con una única voz (sid 0) y una tabla de estilos de dimensiones [510, 1, 256]. El paquete se distribuye con licencia Apache-2.0 y está pensado exclusivamente para persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (derivada de StyleTTS2), exportada a ONNX |
| Parametros totales | 82M (modelo base Ava-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | fp32 (model.onnx, 326 MB) e int8 dinamica en MatMul/Conv, excluyendo las convoluciones de iSTFT (model.int8.onnx, 114 MB) |
| Idiomas soportados | persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, model.int8.onnx), voices.bin, tokens.txt, lexicon.txt |

## Arquitectura y entrenamiento

El modelo es Ava-82M, un ajuste fino en persa de Kokoro-82M, que a su vez sigue la arquitectura StyleTTS2: un generador acústico con predictor de duración y decodificador basado en iSTFT, alimentado por fonemas IPA en lugar de texto crudo. El ajuste fino se realizó sobre el conjunto de datos Mana-TTS (CC0-1.0). En este paquete no se ha reentrenado nada: el cambio consiste en la exportación a ONNX con el mismo procedimiento que los scripts oficiales de k2-fsa para Kokoro v1.0, más los metadatos de sherpa-onnx y los ficheros auxiliares.

La innovación destacable no está en el modelo sino en el front-end de texto: la aplicación no ejecuta un G2P neuronal en el teléfono. En su lugar lee lexicon.txt (120.003 palabras persas con lecturas Homo-GE2PE-Persian y marcas de ezafe) y aplica reglas documentadas de normalización, afijos, letras y ezafe, para después pasar los fonemas IPA de Kokoro a través de GenerationConfig.tokens. La cobertura del léxico sobre las palabras de test de FLEURS es del 97,4 %, ampliada un 1,6 % por reglas de afijos y un 1,0 % por reglas de letras. La especificación y los vectores de prueba están en el repositorio de Geode (docs/tts-frontends/fa.md, fa_vectors.jsonl). No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el ajuste fino original.

## Capacidades

- Síntesis de voz en persa a partir de texto, con una única voz (sid 0) y control de estilo mediante la tabla voices.bin ([510, 1, 256]).
- Fonemización en dispositivo sin red neuronal: léxico de 120.003 palabras más reglas de normalización, afijos, letras y ezafe.
- Inferencia totalmente offline, pensada para ejecutarse en el propio teléfono.
- Ejecución con sherpa-onnx 2.0.1 como modelo Kokoro, y con el motor int8 propio de Geode 0.10.12 o superior.
- Aceleración por GPU opcional en Geode 0.10.12 o superior (opción "Runs on" en los ajustes de voz).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura en voz alta de respuestas de un asistente conversacional: Geode usa este paquete como una de sus voces para leer las respuestas del chat en persa, de forma offline, sin enviar texto a ningún servidor.
- Conversación manos libres en el móvil: combinado con un reconocedor de voz local, permite entrada por voz y salida hablada en persa dentro de la misma aplicación, manteniendo el paquete en memoria solo mientras se usa.
- Aplicaciones de accesibilidad para personas con discapacidad visual: un lector de pantalla en persa puede integrar el paquete vía sherpa-onnx y funcionar sin conexión, con un consumo de memoria contenido (391 MB en int8 en un Redmi Note 9 Pro).
- Lectura de noticias o documentos largos en dispositivos de gama media: el RTF de 1,23 en fp32 y 1,80 en int8 con 2 hilos en un Redmi Note 9 Pro indica que la síntesis es más lenta que tiempo real en ese hardware, por lo que encaja mejor en lectura por fragmentos o en dispositivos más potentes.
- Audiolibros o contenido educativo en persa generado por lotes: la exportación ONNX permite ejecutar la síntesis en servidor con sherpa-onnx u otros runtimes ONNX, sin depender del front-end móvil, usando el léxico y las reglas documentadas.
- Prototipado de interfaces de voz en persa: al ser un paquete pequeño y con licencia Apache-2.0, se puede integrar en demos y pruebas de concepto de asistentes de voz sin coste de licencia ni infraestructura GPU.
- Evaluación de calidad TTS en persa: los vectores de prueba y la métrica CER publicada facilitan comparar front-ends alternativos (léxico de Geode frente a Homo-GE2PE sobre frases completas) en el mismo modelo acústico.

## Benchmarks y rendimiento

Evaluación de round trip sobre 30 frases fa_ir de FLEURS, usando ASR Omnilingual 1B CTC, con CER (menor es mejor):

| Entrada | CER |
|---|---|
| Grabaciones reales | 5,5 |
| Este paquete, front-end de léxico Geode, fp32 | 5,0 |
| Este paquete, front-end de léxico Geode, int8 | 5,5 |
| Este paquete, Homo-GE2PE sobre frases completas (front-end propio de Ava) | 12,0 |

Rendimiento en dispositivo (Redmi Note 9 Pro, 2 hilos):

| Variante | RTF | Memoria |
|---|---|---|
| fp32 | 1,23 | 559 MB |
| int8 | 1,80 | 391 MB |

Cobertura del léxico sobre palabras de test de FLEURS: 97,4 % directa, +1,6 % por reglas de afijos, +1,0 % por reglas de letras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM/memoria estimada: 559 MB en fp32 y 391 MB en int8 en el dispositivo de referencia (Redmi Note 9 Pro), contando el paquete en memoria mientras se usa.
- Tamaño en disco: 326 MB (model.onnx fp32) o 114 MB (model.int8.onnx), más voices.bin, tokens.txt y lexicon.txt.
- GPU recomendadas: no disponible; el paquete está orientado a CPU en móvil. Geode 0.10.12 o superior ofrece ejecución en GPU en los ajustes de voz, sin datos publicados de rendimiento en GPU.
- Cabe en cualquier móvil Android moderno de gama media; no requiere GPU de escritorio ni aceleradores dedicados.
- Opciones de despliegue: sherpa-onnx 2.0.1 (modelo Kokoro), motor int8 propio de Geode 0.10.12 o superior, y cualquier runtime compatible con ONNX para despliegue en servidor.
- Latencia y throughput: RTF 1,23 (fp32) y 1,80 (int8) con 2 hilos en un Redmi Note 9 Pro; es decir, en ese hardware la síntesis es más lenta que tiempo real. No hay datos de latencia en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Geode TTS: Persian (este paquete) | 82M | Persa | ONNX + léxico | Apache-2.0 | Una voz, front-end léxico sin G2P neuronal, optimizado para móvil |
| Kokoro-82M (hexgrad) | 82M | Multilingüe (incluye varias voces) | PyTorch, ONNX | Apache-2.0 | Modelo original; el persa no es su foco principal |
| Ava-82M (xmanii) | 82M | Persa | PyTorch | Apache-2.0 | Modelo base del paquete; incluye su propio front-end Homo-GE2PE, con CER de 12,0 en la evaluación citada |
| Homo-GE2PE-Persian (MahtaFetrat) | no disponible | Persa | no disponible | MIT | Grafema a fonema para persa; se usa aquí solo para generar el léxico |

No se dispone de datos de benchmarks comparativos adicionales entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz (sid 0): no permite selección de hablante ni clonación.
- Solo persa: no soporta otros idiomas; el léxico y las reglas están diseñados exclusivamente para farsi.
- Dependencia del front-end: la calidad depende del léxico y de las reglas de la aplicación; fuera de Geode o de una implementación equivalente del front-end documentado, el CER puede degradarse (12,0 con Homo-GE2PE sobre frases completas frente a 5,0 con el léxico de Geode).
- Cobertura léxica incompleta: un 2,6 % de las palabras de test de FLEURS no quedan cubiertas por el léxico ni por las reglas de afijos y letras, lo que puede producir pronunciaciones incorrectas en palabras fuera de vocabulario.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar prosodia o pronunciaciones erróneas en texto ambiguo, sin puntuación o con números y siglas no normalizados; el front-end debe encargarse de la normalización.
- Restricciones de uso: la nota de uso responsable de Ava prohíbe suplantación de identidad, robo de identidad, fraude y engaño, y exige declarar que la voz es sintética cuando pueda confundirse con una grabación real; los mantenedores de Mana-TTS prohíben esos mismos usos.
- Licencia Apache-2.0 para el modelo, pero el léxico tiene su propia licencia (LICENSE-lexicon.txt) derivada de Homo-GE2PE-Persian (MIT), FLEURS (CC BY 4.0) y frecuencias de Wikipedia (MIT); conviene revisar las obligaciones de atribución antes de un uso comercial.
- Rendimiento en móvil de gama media por debajo de tiempo real (RTF superior a 1 en el dispositivo de referencia), lo que limita su uso en conversación en directo en ese hardware.
- Sin datos publicados sobre sesgos demográficos o acústicos de la voz, ni sobre comportamiento en dominios especializados (médico, legal, técnico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shaynnnnnn1234/shayneeeee
- Modelo base Ava-82M: https://huggingface.co/xmanii/Ava-82M
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Aplicación Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Homo-GE2PE-Persian: https://huggingface.co/MahtaFetrat/Homo-GE2PE-Persian
