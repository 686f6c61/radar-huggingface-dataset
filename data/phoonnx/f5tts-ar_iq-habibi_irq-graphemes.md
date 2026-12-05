# Phoonnx/f5tts-ar_iq-habibi_irq-graphemes

## Resumen

f5tts-ar_iq-habibi_irq-graphemes es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura F5-TTS, desarrollado originalmente por SWivid como parte del proyecto Habibi-TTS y empaquetado en formato ONNX por Phoonnx para su uso con la librería phoonnx. El modelo está especializado en árabe iraquí (ar-IQ) y convierte texto en audio directamente a partir de grafemas, sin necesidad de un fonemizador intermedio específico del dialecto.

La relevancia de este modelo radica en su enfoque práctico: ofrece dos variantes de precisión (fp32 e int8) con requisitos de memoria y velocidad medidos y documentados, lo que facilita su despliegue en entornos con recursos limitados. La versión int8 ocupa 483,4 MB y alcanza un factor de tiempo real de 7,032 en CPU, lo que la hace viable para aplicaciones de síntesis de voz en tiempo real sin GPU dedicada.

El modelo forma parte del ecosistema phoonnx, una librería de TTS basada en ONNX que integra el modelo en OVOS (Open Voice OS) mediante un plugin específico. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, a diferencia de otros modelos del repositorio Habibi-TTS que están bajo licencias más restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (transformer no autorregresivo con flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 (cuantizacion dinamica de onnxruntime sobre nodos MatMul y Gemm) |
| Idiomas soportados | arabe iraqui (ar-IQ) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, F5_Preprocess.onnx, F5_Decode.onnx; variantes _int8) |

## Arquitectura y entrenamiento

El modelo se basa en F5-TTS, una arquitectura de síntesis de voz no autorregresiva que emplea flow matching para generar mel-espectrogramas a partir de texto. A diferencia de los modelos TTS autorregresivos, F5-TTS genera la secuencia completa de audio en un proceso de difusión condicionada, lo que permite una síntesis más rápida y estable. El modelo original fue desarrollado por SWivid y entrenado sobre el corpus Habibi-TTS, específicamente la rama Specialized/IRQ orientada al dialecto iraquí.

El empaquetado para phoonnx divide el grafo en tres componentes ONNX: preprocesamiento (F5_Preprocess), modelo principal (model) y decodificación (F5_Decode). La cuantización int8 se aplicó únicamente sobre los nodos MatMul y Gemm mediante cuantización dinámica de onnxruntime, preservando la calidad de la voz: según la model card, la distancia mel-cepstral entre la salida int8 y fp32 es 1,11 veces la distancia entre dos ejecuciones fp32 independientes, lo que indica una degradación mínima. El front-end de texto utiliza GraphemePhonemizer de la librería scriptconv, que normaliza el texto y lo convierte directamente en grafemas sin fonemización explícita.

## Capacidades

- Síntesis de voz en árabe iraquí (ar-IQ) a partir de texto de entrada en grafemas.
- Generación de audio en formato WAV mediante la API de phoonnx (synthesize_wav).
- Dos niveles de precisión (fp32 e int8) con compensación entre calidad y recursos.
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Normalización y conversión de texto mediante scriptconv (GraphemePhonemizer).
- Ejecución en CPU sin necesidad de GPU (medido en AMD Ryzen 5 7600 con 4 hilos).
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en árabe iraquí: el modelo permite generar respuestas habladas en dialecto iraquí dentro de asistentes domésticos basados en OVOS, con una latencia adecuada gracias al factor de tiempo real de 7,032 en int8 sobre CPU.
- Sistemas de atención al cliente automatizada: se puede integrar en flujos IVR o chatbots de voz para leer respuestas en árabe iraquí, con la ventaja de que la variante int8 requiere solo 1.128 MiB de memoria pico, lo que permite desplegarlo en servidores modestos.
- Lectura de contenido en pantalla (screen readers): el modelo puede convertir texto de interfaces o documentos en audio para usuarios con discapacidad visual que requieran árabe iraquí, ejecutándose localmente en CPU.
- Generación de audiolibros o contenido narrado: la síntesis por grafemas simplifica la preparación del texto de entrada y permite procesar lotes de frases con un rendimiento predecible.
- Prótesis de voz o comunicación aumentativa: al ejecutarse en CPU con bajo consumo de memoria, puede desplegarse en dispositivos de asistencia que necesiten síntesis en árabe iraquí sin conexión a la nube.
- Integración en pipelines de accesibilidad web: el modelo puede generar versiones en audio de artículos o páginas web en árabe iraquí, con la licencia Apache 2.0 facilitando su incorporación en productos comerciales.
- Prototipado rápido de aplicaciones TTS: la instalación vía pip install --pre phoonnx y la API de TTSModelManager permiten validar ideas de síntesis en árabe iraquí sin infraestructura GPU.

## Benchmarks y rendimiento

| Precision | Tamano (MB) | Memoria pico (MiB) | Factor de tiempo real |
|---|---|---|---|
| fp32 | 1.453,5 | 2.745 | 15,281 |
| int8 | 483,4 | 1.128 | 7,032 |

Mediciones realizadas en CPU AMD Ryzen 5 7600 con 4 hilos. El factor de tiempo real es la mediana de 3 ejecuciones (tiempo de síntesis dividido por la duración del audio; menor es mejor). No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecución en CPU mediante onnxruntime.
- Memoria RAM: 2.745 MiB en fp32 y 1.128 MiB en int8 (memoria residente pico de un proceso que carga la voz y sintetiza una frase).
- GPU recomendadas: no se documentan; el modelo se ha validado en CPU (AMD Ryzen 5 7600 con 4 hilos).
- Cabe en hardware de consumo: sí, la variante int8 requiere aproximadamente 1,1 GB de RAM, por lo que es viable en equipos de escritorio y dispositivos embebidos con recursos moderados.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, onnxruntime.
- Latencia y throughput: factor de tiempo real de 15,281 en fp32 y 7,032 en int8 sobre la CPU de referencia; valores menores indican mayor velocidad de síntesis respecto a la duración del audio.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Memoria pico (int8) |
|---|---|---|---|---|---|
| f5tts-ar_iq-habibi_irq-graphemes | F5-TTS | ar-IQ | Apache 2.0 | ONNX | 1.128 MiB |
| Otros modelos Habibi-TTS (Unified, SAU, UAE) | F5-TTS | Árabe (varios) | CC-BY-NC-SA-4.0 | no disponible | no disponible |
| F5-TTS base (SWivid) | F5-TTS | Multilingüe | CC-BY-NC-4.0 (según repositorio original) | safetensors | no disponible |

No se dispone de datos de benchmarks comparativos de calidad (MOS, WER) entre estos modelos en la información proporcionada. La comparativa se limita a aspectos de licencia, formato y requisitos de memoria documentados.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en árabe iraquí (ar-IQ); no se documenta soporte para otros dialectos árabes ni otros idiomas.
- El front-end basado en grafemas puede producir pronunciaciones incorrectas en palabras con ortografía ambigua o préstamos lingüísticos, al no emplear fonemización específica.
- La cuantización int8 introduce una degradación medible (distancia mel-cepstral 1,11 veces la variabilidad entre ejecuciones fp32), aceptable pero no nula.
- No se han publicado evaluaciones de sesgos, alucinaciones o calidad perceptual (MOS) en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar que el modelo upstream (SWivid/Habibi-TTS Specialized/IRQ) mantiene esa licencia, ya que el repositorio completo incluye modelos bajo CC-BY-NC-SA-4.0.
- El rendimiento medido corresponde a una CPU concreta (AMD Ryzen 5 7600, 4 hilos); en otros procesadores los factores de tiempo real pueden variar significativamente.
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio sintetizado.

## Enlaces

- [Hugging Face: Phoonnx/f5tts-ar_iq-habibi_irq-graphemes](https://huggingface.co/Phoonnx/f5tts-ar_iq-habibi_irq-graphemes)
- [Repositorio upstream SWivid/Habibi-TTS (Specialized/IRQ)](https://huggingface.co/SWivid/Habibi-TTS/tree/main/Specialized/IRQ)
- [Colección F5-TTS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/f5-tts-6af8ea7f407234f6f1f08b30)
- [Repositorio phoonnx en GitHub](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv en GitHub](https://github.com/TigreGotico/scriptconv)
