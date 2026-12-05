# Phoonnx/vits-de_de-glados-medium

## Resumen

vits-de_de-glados-medium es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con su librería homónima. El modelo original procede de systemofapwne, que lo publicó como parte del proyecto piper-de-glados en la ruta de/de_DE/glados/medium, y Phoonnx lo redistribuye adaptado a su ecosistema de inferencia. Está especializado en alemán (de-DE) y toma como entrada fonemas generados por espeak-ng en alfabeto IPA.

El modelo resuelve el problema de la síntesis de voz en alemán dentro de entornos ligeros y desplegables en local: al estar en ONNX y tener un tamaño de repositorio de 0,1 GB, resulta adecuado para integraciones en asistentes de voz, sistemas embebidos y aplicaciones de escritorio sin depender de servicios en la nube. Su integración con el plugin ovos-tts-plugin-phoonnx lo hace directamente utilizable en el stack de asistentes OVOS.

Es relevante ahora por su licencia MIT, que permite uso comercial sin restricciones, y por su empaquetado moderno orientado a ONNX Runtime, lo que simplifica el despliegue multiplataforma frente a los pesos PyTorch originales de VITS. No obstante, se trata de un modelo de nicho con 112 descargas y sin métricas de calidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales, junto con un alineamiento monotónico latente. El modelo genera directamente formas de onda a partir de fonemas, sin necesidad de un vocoder separado. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que se pasan al modelo a través de la librería scriptconv.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el hablante de referencia ni si se aplicaron técnicas de RLHF o ajuste fino. El nombre "glados" sugiere que la voz está modelada a partir del personaje GLaDOS del videojuego Portal, pero este dato no se confirma en la información proporcionada. El modelo se distribuye como pesos ONNX empaquetados por Phoonnx, y el autor original es systemofapwne.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto, generando audio en formato WAV.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite un control preciso de la pronunciación.
- Integración con la librería phoonnx para Python y con el plugin ovos-tts-plugin-phoonnx para el stack OVOS.
- Ejecución en navegador mediante phoonnx.js, con demo disponible en tigregotico.pt/demo.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No dispone de capacidades multimodales más allá de texto a voz.
- No se documentan modos especiales como thinking mode, visión o audio de entrada.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y permite dotar de voz en alemán a asistentes domésticos sin conexión a internet, gracias a su formato ONNX y su reducido tamaño.
- Sistemas de navegación y anuncios por voz en alemán: al ejecutarse en local con ONNX Runtime, puede generar avisos hablados en tiempo real en dispositivos embebidos con recursos limitados.
- Lectura de textos y accesibilidad: conversión de documentos o notificaciones a audio para usuarios con discapacidad visual, usando la entrada fonémica para asegurar una pronunciación correcta de términos técnicos.
- Aplicaciones de escritorio y juegos: generación de diálogos de voz para personajes en proyectos independientes, aprovechando la licencia MIT y la posibilidad de ejecución en navegador con phoonnx.js.
- Prototipado de interfaces conversacionales: pruebas rápidas de flujos de voz en alemán dentro de pipelines de desarrollo, sin coste de API ni dependencia de servicios externos.
- Kioscos y terminales de información: síntesis de mensajes pregrabados dinámicamente en alemán para puntos de atención al público, con despliegue en hardware de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo ligero que probablemente cabe en memoria de CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-de_de-glados-medium | VITS | de-DE | no aplica | MIT | ONNX | Hugging Face (Phoonnx) |
| Piper voces alemanas (rhasspy/piper-voices) | VITS | de-DE | no aplica | MIT | ONNX | Hugging Face |
| MMS-TTS deu (facebook) | VITS | de-DE | no aplica | CC-BY-NC | PyTorch | Hugging Face |

La comparativa se limita a modelos VITS para alemán; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada. La principal diferencia de este modelo frente a las voces estándar de Piper es su empaquetado específico para phoonnx y su integración con OVOS, mientras que MMS-TTS de Facebook emplea una licencia no comercial que restringe su uso en producción.

## Limitaciones y advertencias

- No se han publicado métricas objetivas de calidad (MOS, WER) ni benchmarks, por lo que se desconoce su fidelidad y naturalidad en comparación con otras voces.
- El uso de espeak-ng es obligatorio para la fonemización; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- El modelo está limitado al alemán (de-DE) y no soporta otros idiomas.
- No se documentan sesgos específicos, pero al ser una voz entrenada sobre un personaje concreto (GLaDOS), puede presentar un timbre y estilo poco neutros para aplicaciones genéricas.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir artefactos acústicos o pronunciaciones incorrectas ante entradas fuera de dominio.
- La licencia MIT permite uso comercial, pero el autor del modelo original (systemofapwne) establece sus propios términos en la publicación upstream, que conviene revisar.
- El modelo tiene muy poca tracción (112 descargas, 0 likes) y no se ha actualizado desde noviembre de 2026, lo que puede implicar falta de soporte o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-glados-medium
- Modelo upstream: https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados/medium
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
