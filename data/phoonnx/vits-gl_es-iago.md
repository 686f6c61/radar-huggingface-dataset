# Phoonnx/vits-gl_es-iago

## Resumen

vits-gl_es-iago es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del País Vasco) y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo está especializado en la lengua gallega (código `gl`), con una variante dialectal identificada como `gl-ES`, y toma como entrada texto codificado en el alfabeto y fonemas Cotovia.

El modelo resuelve el problema de la conversión de texto a voz de calidad para el gallego, un idioma con recursos limitados en comparación con lenguas mayoritarias. Al estar empaquetado en ONNX, permite inferencia eficiente en CPU y GPU sin depender de frameworks de deep learning pesados, lo que facilita su integración en asistentes de voz y aplicaciones de accesibilidad.

Su relevancia actual radica en que forma parte del ecosistema OVOS/phoonnx, un conjunto de herramientas orientadas a asistentes de voz de código abierto. El modelo ocupa apenas 0,1 GB en el repositorio, lo que lo hace ligero y desplegable en dispositivos con recursos limitados. La licencia Apache 2.0 facilita su adopción tanto en proyectos personales como comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference for Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gallego (`gl`, variante `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un codificador de voz basado en flujos normalizadores, un decoder y un discriminador adversarial entrenado con pérdidas de reconstrucción y de coincidencia temporal. Esta arquitectura permite generar audio de forma no autorregresiva, lo que se traduce en una inferencia rápida y estable. El modelo original fue entrenado por el HiTZ Center y publicado como HiTZ/TTS-gl_iago.

El modelo empaquetado por Phoonnx conserva los pesos del modelo original pero los convierte a formato ONNX para su ejecución con la librería phoonnx. El front-end de texto utiliza la librería scriptconv, que normaliza el texto y lo convierte a fonemas mediante el fonemizador Cotovia (`CotoviaPhonemizer` del paquete `scriptconv_copyleft.phonemizers.gl`). No se dispone de información detallada sobre el número de horas de audio, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o ajuste fino adicional en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto en gallego (`gl-ES`), con salida en formato WAV.
- Conversión de texto a fonemas mediante el fonemizador Cotovia, incluido en el extra `scriptconv[gl]`.
- Integración con la librería phoonnx para carga y síntesis de voz en Python.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable a través de `mycroft.conf`.
- Ejecución en formato ONNX, lo que permite inferencia optimizada en CPU y GPU.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada), al tratarse de un modelo TTS especializado.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en el ecosistema OVOS como motor TTS para responder a comandos de voz y consultas en gallego, aprovechando el plugin `ovos-tts-plugin-phoonnx` y la configuración de voz `hitz/gl_iago-vits`.
- Accesibilidad para lectores de pantalla: permite convertir texto digital (artículos, correos, documentos) en audio en gallego, facilitando el acceso a personas con discapacidad visual o dificultades de lectura.
- Locución automatizada de contenidos: generación de audio para audiolibros, pódcast o vídeos en gallego, con la ventaja de un modelo ligero (0,1 GB) que puede ejecutarse en servidores modestos.
- Sistemas de megafonía y anuncios públicos: síntesis de anuncios dinámicos en gallego para estaciones, aeropuertos o comercios, con inferencia rápida gracias a la arquitectura no autorregresiva de VITS.
- Aplicaciones educativas de aprendizaje de idiomas: generación de pronunciaciones de referencia en gallego para herramientas de aprendizaje, usando el fonemizador Cotovia para garantizar una correspondencia fonética adecuada.
- Integración en pipelines de CI/CD para pruebas de voz: validación automatizada de la calidad de síntesis en gallego dentro de flujos de desarrollo de asistentes conversacionales, al poder ejecutarse en formato ONNX sin dependencias pesadas.
- Prototipado rápido de interfaces de voz: desarrolladores que necesiten un motor TTS en gallego para demos o pruebas de concepto pueden cargar el modelo con phoonnx en pocas líneas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de 0,1 GB en formato ONNX, es probable que quepa en memoria de CPU sin necesidad de GPU dedicada, aunque no se especifica.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no se confirma.
- Compatibilidad con GPU consumer: probable, dado el reducido tamaño del repositorio (0,1 GB), aunque no se detalla.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución mediante ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-gl_es-iago (este modelo) | VITS | gallego (gl-ES) | no aplica | Apache 2.0 | ONNX | Hugging Face (Phoonnx) |
| HiTZ/TTS-gl_iago | VITS | gallego (gl-ES) | no aplica | Apache 2.0 | no disponible | Hugging Face (HiTZ) |
| Otros modelos VITS de Phoonnx | VITS | varios (según colección) | no aplica | Apache 2.0 (según modelo) | ONNX | Hugging Face (colección VITS) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La comparativa se limita a aspectos de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en gallego (`gl-ES`); no soporta otros idiomas ni variantes dialectales distintas a la entrenada.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con métricas de LLM como MMLU o HumanEval.
- No se dispone de información sobre sesgos acústicos, de género o dialectales presentes en los datos de entrenamiento.
- Riesgo de alucinación en el sentido de pronunciaciones incorrectas o unnaturales para palabras fuera del vocabulario o nombres propios; el fonemizador Cotovia puede fallar en términos no cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-gl_iago y de las dependencias (scriptconv, phoonnx) antes de su despliegue en producción.
- El modelo requiere la instalación del extra `scriptconv[gl]` y del paquete `phoonnx` en versión preliminar (`--pre`), lo que puede implicar inestabilidad en entornos de producción.
- No se documentan límites de longitud de texto de entrada; textos muy largos podrían requerir segmentación manual.
- El repositorio tiene pocas descargas (111) y ningún "like", lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- [Hugging Face: Phoonnx/vits-gl_es-iago](https://huggingface.co/Phoonnx/vits-gl_es-iago)
- [Modelo upstream: HiTZ/TTS-gl_iago](https://huggingface.co/HiTZ/TTS-gl_iago)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
