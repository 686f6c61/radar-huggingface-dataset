# Phoonnx/vits-mimic3_de_DE_thorsten-emotion_low

## Resumen

El modelo `vits-mimic3_de_DE_thorsten-emotion_low` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI como parte de su proyecto Mimic3 y empaquetado por Phoonnx para su uso con la librería ONNX `phoonnx`. Concretamente, se trata de la voz alemana `thorsten-emotion_low`, derivada del corpus de voz Thorsten, que ofrece una variante con carga emocional y un perfil de recursos reducido (sufijo `low`). El modelo convierte texto en alemán (variante `de-DE`) en audio mediante fonemas IPA generados por el fonemizador gruut.

La relevancia de este modelo radica en su formato ONNX, que facilita el despliegue en entornos de producción sin depender de frameworks de deep learning pesados, y en su integración con el ecosistema OVOS (Open Voice OS), lo que lo hace adecuado para asistentes de voz locales y sistemas embebidos. Al estar empaquetado para `phoonnx`, puede ejecutarse en Python de forma sencilla y también como plugin de TTS dentro de OVOS.

El repositorio tiene un tamaño de 0,1 GB, lo que confirma que se trata de una variante ligera optimizada para inferencia eficiente. La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-al-igual, si bien impone condiciones sobre obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (formato empaquetado; no se detallan variantes de cuantizacion) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con aprendizaje adversarial. Permite generar audio de forma directa desde fonemas sin necesidad de un modelo acústico y un vocoder separados, lo que simplifica el pipeline y reduce la latencia. En este caso, la entrada de texto se procesa mediante el fonemizador gruut, que normaliza el texto alemán y lo convierte a fonemas IPA antes de alimentar el modelo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original proviene del repositorio `MycroftAI/mimic3-voices`, en la ruta `voices/de_DE/thorsten-emotion_low`, y se distribuye empaquetado en ONNX por Phoonnx. La variante `low` sugiere un perfil de recursos reducido, probablemente con menor número de parámetros o menor resolución espectral, aunque no se especifican los detalles técnicos concretos.

## Capacidades

- Síntesis de voz a partir de texto en alemán (de-DE) con salida en formato WAV.
- Generación de audio con carga emocional (variante `emotion`), lo que permite un habla más expresiva que una voz neutra.
- Procesamiento de texto mediante fonemas IPA a través de gruut, lo que mejora la pronunciación de palabras alemanas.
- Integración con la librería `phoonnx` para inferencia en Python y con el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Ejecución en formato ONNX, lo que permite despliegue en entornos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, multilingüismo (solo alemán) ni modos de razonamiento, al tratarse de un modelo de TTS.

## Casos de uso

- Asistentes de voz locales en alemán: el modelo puede integrarse en OVOS como plugin de TTS para responder a comandos de voz en tiempo real, gracias a su formato ONNX y su perfil ligero.
- Sistemas de navegación por voz en vehículos: la variante emocional y el tamaño reducido permiten generar instrucciones habladas con entonación natural en dispositivos embebidos con recursos limitados.
- Lectura de textos y notificaciones en aplicaciones de accesibilidad: el modelo convierte texto en audio para usuarios con discapacidad visual, con una pronunciación alemana correcta gracias a la fonemización con gruut.
- Generación de audiolibros o contenido narrado: la variante `emotion` aporta expresividad, adecuada para narraciones no monótonas, aunque el perfil `low` prioriza eficiencia sobre máxima calidad.
- Integración en pipelines de CI/CD para pruebas de voz: al ser un modelo ONNX ligero, puede ejecutarse en contenedores para validar la síntesis en pruebas automatizadas de aplicaciones de voz.
- Sistemas de atención al cliente con respuestas pregrabadas dinámicas: permite generar mensajes de voz personalizados en alemán sin depender de servicios en la nube, manteniendo la privacidad de los datos.
- Prototipado rápido de interfaces de voz: la instalación mediante `pip install --pre phoonnx "scriptconv[gruut]"` y el uso de `TTSModelManager` facilitan la experimentación en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (0,1 GB) sugiere que el modelo puede ejecutarse en CPU sin necesidad de GPU dedicada.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, es probable que funcione en GPU de gama baja o incluso en CPU.
- Compatibilidad con GPU de consumo: probablemente sí, dado el reducido tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución mediante ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-mimic3_de_DE_thorsten-emotion_low | VITS | de-DE | CC-BY-SA-4.0 | ONNX | 0,1 GB |
| Otras voces VITS de Mimic3 (p. ej., thorsten normal) | VITS | de-DE | CC-BY-SA-4.0 | ONNX | no disponible |
| Modelos TTS multilingües (p. ej., Coqui TTS) | VITS / otros | varios | varía | varios | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta alemán (de-DE); no es multilingüe.
- La variante `low` prioriza eficiencia sobre calidad, por lo que la naturalidad del audio puede ser inferior a la de modelos más grandes.
- No se documentan sesgos específicos, pero al entrenarse con un corpus concreto (Thorsten) puede reflejar las características del hablante y del dataset original.
- Riesgo de alucinación en TTS: puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o en nombres propios, aunque la fonemización con gruut mitiga parcialmente este problema.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se especifican limitaciones de contexto ni de longitud de texto; el modelo procesa frases, pero no se detalla el límite máximo.
- Para producción, es recomendable validar la calidad del audio en el dominio específico y considerar la variante no `low` si se requiere mayor fidelidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-mimic3_de_DE_thorsten-emotion_low)
- [Repositorio upstream en GitHub](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/thorsten-emotion_low)
- [Librería phoonnx](https://github.com/TigreGotico/phoonnx)
- [Librería scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
