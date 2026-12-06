# Phoonnx/vits-de_de-glados-low

## Resumen

vits-de_de-glados-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su librería de TTS homónima. El modelo original procede del proyecto systemofapwne/piper-de-glados, una adaptación de la voz del personaje GLaDOS (de la saga Portal) al alemán estándar (de-DE), en su variante de calidad "low". Phoonnx se limita a reempaquetar y distribuir el modelo para que pueda ejecutarse de forma sencilla desde Python y desde el ecosistema OVOS.

El modelo resuelve un problema muy concreto: disponer de una voz en alemán ligera, de código abierto y ejecutable en local, sin depender de servicios en la nube. Al estar en formato ONNX y tener un tamaño de repositorio de solo 0,1 GB, está pensado para entornos con recursos limitados, como asistentes de voz embebidos, dispositivos de bajo consumo o integraciones dentro de OVOS (Open Voice OS).

Es relevante ahora porque la licencia MIT y el formato ONNX facilitan su integración comercial y su despliegue en el navegador (mediante phoonnx.js) o en Python. No obstante, se trata de un modelo de nicho: una única voz, un único idioma y una calidad "low", orientado más a la experimentación y a asistentes ligeros que a producción de audio de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" del modelo original) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial en entrenamiento, con un decodificador de audio (típicamente HiFi-GAN) integrado. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia. Esta ficha no dispone de datos sobre el número de tokens, la composición del dataset ni el proceso de entrenamiento del modelo original (systemofapwne/piper-de-glados).

El modelo original pertenece a la familia Piper, que entrena voces VITS sobre corpus de voz y las exporta a ONNX para inferencia ligera. La variante "low" indica una configuración de menor calidad y tamaño que las variantes "medium" o "high" de la misma familia. La entrada de texto se procesa mediante espeak-ng (fonemización a IPA); el modelo no acepta texto crudo directamente sin esa conversión previa. No se dispone de información sobre si hubo ajuste fino con RLHF/DPO (no aplicable en TTS) ni sobre innovaciones técnicas adicionales más allá de las propias de VITS.

## Capacidades

- Síntesis de voz a partir de texto en alemán (de-DE), generando audio WAV.
- Entrada basada en fonemas espeak (IPA), lo que requiere fonemización previa mediante espeak-ng o el port espyak incluido en phoonnx.
- Voz única (GLaDOS en alemán), sin selección de hablante ni control de estilo.
- Ejecución local en Python mediante phoonnx y en OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode), según la documentación del proyecto.
- No soporta tool calling, agentes, razonamiento multi-step, visión ni audio de entrada; es exclusivamente TTS.
- No dispone de modo "thinking" ni capacidades multimodales.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se integra como plugin de TTS y permite que un asistente doméstico responda en alemán sin conexión a internet, gracias a su tamaño reducido (0,1 GB) y a su formato ONNX.
- Síntesis de voz en el navegador: mediante phoonnx.js, se puede generar audio en alemán del lado del cliente para aplicaciones web accesibles o juegos, sin enviar texto a un servidor.
- Prototipado rápido de interfaces de voz: al instalarse con `pip install --pre phoonnx`, un desarrollador puede generar audio de prueba en alemán en pocas líneas de código para validar un flujo de conversación.
- Contenido y modding relacionado con Portal: la voz GLaDOS en alemán resulta adecuada para doblajes no oficiales, mods o contenido fan que necesite una voz sintética reconocible.
- Sistemas de bajo consumo: en dispositivos tipo Raspberry Pi o similares, la variante "low" en ONNX permite síntesis en local con requisitos de memoria muy bajos.
- Pruebas de accesibilidad y lectura en voz alta: se puede emplear para leer textos en alemán en aplicaciones de accesibilidad, siempre que se acepte la calidad limitada de la variante "low".
- Investigación en TTS: sirve como referencia para comparar el rendimiento de VITS "low" frente a otras variantes y arquitecturas en alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la variante "low", es esperable que quepa en menos de 1 GB de memoria, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU y en entornos ligeros, por lo que no requiere GPU dedicada.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del modelo, aunque no se aportan cifras oficiales.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS) y phoonnx.js (navegador). Requiere espeak-ng instalado o el extra `phoonnx[espeak]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-de_de-glados-low (este) | VITS | de-DE | 0,1 GB | MIT | ONNX | Voz GLaDOS, calidad "low", empaquetado por Phoonnx |
| Otras voces Piper de-DE (variantes medium/high) | VITS | de-DE | mayor que "low" | MIT (segun familia Piper) | ONNX | Misma familia, mayor calidad y tamano; no se dispone de datos concretos en la informacion proporcionada |
| Voces VITS de la coleccion Phoonnx | VITS | varios | variable | variable | ONNX | Misma libreria de ejecucion; comparacion cualitativa, sin datos de rendimiento disponibles |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación es únicamente cualitativa.

## Limitaciones y advertencias

- Calidad "low": la variante de menor calidad de la familia Piper puede presentar artefactos, menor naturalidad y peor prosodia que las variantes medium o high.
- Una sola voz y un solo idioma: no hay selección de hablante ni soporte multilingüe; solo alemán (de-DE).
- Dependencia de espeak-ng: la fonemización con espyak (el port incluido en phoonnx) puede diferir de espeak-ng y provocar pronunciaciones incorrectas de algunas palabras, según advierte la propia model card.
- Sin datos de entrenamiento publicados en esta ficha: se desconoce la composición del corpus original, lo que dificulta evaluar sesgos de voz o cobertura léxica.
- Riesgo de pronunciación incorrecta en palabras extranjeras, nombres propios o términos técnicos, al depender de reglas de espeak.
- La licencia MIT permite uso comercial, pero la model card indica que "the upstream release states its terms"; conviene revisar las condiciones del modelo original de systemofapwne antes de un despliegue comercial.
- No apta para aplicaciones que requieran voces naturales de alta fidelidad, clonación de voz o control emocional.
- El número de descargas (103) y de likes (0) sugiere una adopción muy limitada; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-glados-low
- Modelo original (upstream): https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados/low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
