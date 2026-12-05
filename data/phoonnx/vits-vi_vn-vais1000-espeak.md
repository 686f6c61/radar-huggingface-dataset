# Phoonnx/vits-vi_vn-vais1000-espeak

## Resumen

vits-vi_vn-vais1000-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por phcatan9921 a partir de su repositorio piper_tts y empaquetado por Phoonnx para su librería de inferencia ONNX denominada phoonnx. El modelo genera audio en vietnamita (vi-VN) a partir de fonemas espeak en alfabeto IPA, y está pensado para integrarse en pipelines de TTS ligeros y en el ecosistema de asistentes de voz OVOS.

El modelo es relevante por su tamaño reducido (repositorio de 0,1 GB) y su formato ONNX, lo que facilita el despliegue en entornos con recursos limitados, incluyendo CPU y dispositivos embebidos. Su licencia MIT permite uso comercial sin restricciones significativas. No obstante, el propio autor indica que este repositorio ha sido reemplazado por una versión retrenada sobre los modelos base de Piper 1.5, disponible como Phoonnx/vits-vi_vn-vais1000-espeak-v2.

Se trata de un modelo especializado exclusivamente en vietnamita, con entrada de texto normalizada mediante la librería scriptconv y fonemización vía espeak-ng. No es un modelo de lenguaje general, sino un sintetizador acústico VITS de extremo a extremo que convierte fonemas en forma de onda de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | vietnamita (vi-VN) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un enfoque de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un generador adversarial (GAN) para producir audio directamente desde fonemas. Esta arquitectura es conocida por generar voz de calidad razonable con un coste computacional bajo en comparación con sistemas en cascada.

El modelo fue entrenado originalmente por phcatan9921 sobre el conjunto de datos VAIS-1000 (según indica el nombre del modelo), un corpus de voz en vietnamita. Posteriormente, el autor upstream lo reentrenó sobre los modelos base de Piper 1.5, dando lugar a una versión v2 que reemplaza a este repositorio. La entrada al modelo no es texto crudo, sino fonemas en alfabeto IPA generados por espeak-ng, lo que implica que la calidad de la síntesis depende directamente de la precisión del fonemizador. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en TTS).

## Capacidades

- Síntesis de voz en vietnamita (vi-VN) a partir de texto normalizado y convertido a fonemas espeak.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con el ecosistema OVOS a través del plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Normalización de texto y conversión de script mediante la librería scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al vietnamita.

## Casos de uso

- Asistentes de voz en vietnamita: el modelo puede integrarse en OVOS para proporcionar respuestas habladas en vietnamita en asistentes domésticos, gracias a su formato ONNX ligero y su integración directa mediante el plugin ovos-tts-plugin-phoonnx.
- Lectura de contenido en aplicaciones móviles: con un repositorio de solo 0,1 GB, el modelo puede embeberse en aplicaciones Android o iOS para leer artículos, notificaciones o mensajes en vietnamita sin depender de servicios en la nube.
- Sistemas de anuncios públicos: adecuado para generar avisos pregrabados o dinámicos en vietnamita en estaciones, aeropuertos o comercios, donde se requiere bajo coste computacional y latencia reducida.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en vietnamita para lectores de pantalla y aplicaciones de accesibilidad, ejecutándose localmente en CPU.
- Prototipado rápido de interfaces de voz: investigadores y desarrolladores pueden validar flujos de TTS en vietnamita usando phoonnx y scriptconv antes de migrar a modelos de mayor calidad, dado el bajo coste de despliegue.
- Generación de audiolibros o pódcasts automatizados: síntesis por lotes de textos largos en vietnamita, dividiendo el texto en frases y concatenando los WAV resultantes, aprovechando la naturaleza offline del modelo.
- Pruebas de integración en navegador: mediante phoonnx.js, el modelo puede ejecutarse en el cliente para demos interactivas de TTS en vietnamita sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria de CPU sin GPU dedicada, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no se especifica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque el dato no está confirmado.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS VITS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-vi_vn-vais1000-espeak (este) | VITS | vi-VN | 0,1 GB | MIT | ONNX | Hugging Face |
| Phoonnx/vits-vi_vn-vais1000-espeak-v2 | VITS (Piper 1.5) | vi-VN | no disponible | no disponible | ONNX | Hugging Face |
| phcatan9921/piper_tts | VITS (Piper) | vi-VN | no disponible | MIT (según upstream) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La versión v2 es la sucesora directa de este repositorio y, según la model card, lo reemplaza.

## Limitaciones y advertencias

- El repositorio está marcado como reemplazado por Phoonnx/vits-vi_vn-vais1000-espeak-v2; se recomienda usar la versión v2 para nuevos despliegues.
- La calidad de la síntesis depende de espeak-ng; si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- El modelo solo soporta vietnamita (vi-VN); no es multilingüe.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero puede producir pronunciaciones incorrectas ante fonemas mal formados o texto no normalizado.
- No se dispone de información sobre sesgos del dataset de entrenamiento (VAIS-1000) ni sobre su composición demográfica.
- La licencia MIT permite uso comercial, pero el autor del empaquetado no garantiza la licencia del upstream más allá de lo declarado en la model card de phcatan9921/piper_tts.
- No se especifican limitaciones de longitud de texto; el usuario debe dividir manualmente entradas largas en frases.
- No hay datos publicados de latencia, throughput ni calidad subjetiva (MOS) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-vi_vn-vais1000-espeak
- Versión sucesora (v2): https://huggingface.co/Phoonnx/vits-vi_vn-vais1000-espeak-v2
- Repositorio upstream: https://huggingface.co/phcatan9921/piper_tts
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
