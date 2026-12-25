# XformAI-india/Qwen3-TTS-12Hz-0.6B-CustomVoice-xrt

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-xrt es un paquete de pesos cuantizados en formato `.xrt` del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, publicado por el usuario XformAI-india para el runtime XformAI. El modelo base es un sistema text-to-speech de Qwen con 0,6B de parámetros que genera audio a 24 kHz y soporta nueve voces predefinidas (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan) en doce idiomas.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas (16, 8, 6, 5 y 4 bits) del checkpoint original, lo que reduce el tamaño desde 2060 MB en 16 bits hasta 805 MB en 4 bits, permitiendo la inferencia en dispositivos con recursos limitados como teléfonos móviles. El autor documenta pruebas de reconocimiento de voz sobre el audio generado y mediciones de latencia en un teléfono Dimensity 1200.

El repositorio tiene un tamaño total de 2,7 GB, licencia Apache 2.0 y fue creado el 25 de diciembre de 2026. No cuenta con descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base text-to-speech de Qwen; detalles de arquitectura no especificados en la model card) |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5 y 4 bits (formato `.xrt`); no existe pack de 3 bits |
| Idiomas soportados | 12 idiomas (lista no especificada en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (packs para el runtime XformAI); el codec se almacena como enteros de 16 bits en el pack de 16 bits y como bytes en los demás |

Tamaños de los packs publicados:

| Fichero | Bits | Tamano |
|---|---|---|
| `qwen3-tts-0.6b-customvoice-q16.xrt` | 16 | 2060 MB |
| `qwen3-tts-0.6b-customvoice-q8.xrt` | 8 | 1121 MB |
| `qwen3-tts-0.6b-customvoice-q6.xrt` | 6 | 1014 MB |
| `qwen3-tts-0.6b-customvoice-q5.xrt` | 5 | 909 MB |
| `qwen3-tts-0.6b-customvoice-q4.xrt` | 4 | 805 MB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO). Se trata de un finetune del checkpoint Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, y los pesos incluidos en los packs `.xrt` son los del modelo base bajo su licencia.

La única información técnica específica de esta publicación es el proceso de cuantización: cada anchura de bits se generó a partir del checkpoint original entre el 24 y el 25 de diciembre de 2026. El autor reporta métricas de fidelidad frente a la implementación de referencia para dos formatos: en el pack de 16 bits, 224 de 224 números coinciden con la referencia, con una diferencia de sonido inferior a 0,0022 y los mismos 25 frames; en 8 bits coinciden 196 de 224; en 4 bits coinciden 84 de 224. Para 6 y 5 bits no se reportan estas métricas. El pack de 3 bits se descartó porque solo 1 de 6 voces y semillas pronunciaba correctamente la frase de prueba.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con nueve voces predefinidas: serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan.
- Soporte de doce idiomas (la lista concreta no está detallada en la model card).
- Generación de audio inteligible verificada mediante reconocedor de voz: transcripción palabra por palabra en los packs de 16, 8, 6, 5 y 4 bits, probada en portátil y en teléfono (el pack de 16 bits solo se verificó en portátil por falta de espacio en el teléfono).
- En el pack de 4 bits se verificaron las 6 de 6 voces y semillas probadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en dispositivos móviles: los packs de 4 a 8 bits (805-1121 MB) permiten generar voz en un teléfono sin GPU dedicada; en un Dimensity 1200 con 4 hilos, 4,6-5,6 s de habla tardan 7,2-8,0 s (aproximadamente 0,7 de la velocidad de reproducción).
- Generación de locuciones con voces personalizadas: las nueve voces predefinidas permiten asignar timbres distintos a personajes o canales sin entrenar un modelo nuevo.
- Lectura de textos en aplicaciones de accesibilidad: el modelo convierte texto a audio a 24 kHz, adecuado para lectores de pantalla en entornos con memoria limitada.
- Contenido multilingüe: con doce idiomas soportados, se puede usar para doblaje o locución en aplicaciones con audiencia internacional (verificar la lista exacta de idiomas antes de producción).
- Integración en el runtime XformAI: los packs `.xrt` están empaquetados específicamente para este runtime, por lo que el caso de uso natural es el despliegue dentro de aplicaciones que ya utilizan XformAI.
- Prototipado en portátil: el pack de 16 bits (2060 MB) ofrece la máxima fidelidad frente a la implementación de referencia (224/224 números coincidentes) para validar voces y calidad antes de pasar a cuantizaciones menores.
- Evaluación de compromiso calidad-tamaño: la tabla de fidelidad del autor (224/224 en 16 bits, 196/224 en 8 bits, 84/224 en 4 bits) permite elegir el pack según las restricciones de memoria del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo text-to-speech. Los únicos datos de rendimiento son los reportados por el autor:

| Metrica | q16 | q8 | q6 | q5 | q4 |
|---|---|---|---|---|---|
| Numeros coincidentes con la referencia | 224 de 224 | 196 de 224 | no disponible | no disponible | 84 de 224 |
| Diferencia de sonido | inferior a 0,0022 | no disponible | no disponible | no disponible | no disponible |
| Frames generados | los mismos 25 | no disponible | no disponible | no disponible | no disponible |
| Transcripcion por reconocedor | palabra por palabra (portatil) | palabra por palabra (portatil y telefono) | palabra por palabra (portatil y telefono) | palabra por palabra (portatil y telefono) | palabra por palabra (portatil y telefono); 6 de 6 voces y semillas |

Latencia medida en un teléfono Dimensity 1200 con 4 hilos: 4,6-5,6 s de habla se generan en 7,2-8,0 s, es decir, aproximadamente 0,7 de la velocidad de reproducción. No se probó la GPU del portátil ni la aplicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de cada pack es de 2060 MB (16 bits), 1121 MB (8 bits), 1014 MB (6 bits), 909 MB (5 bits) y 805 MB (4 bits), lo que da una cota inferior de memoria para cargar los pesos.
- GPU recomendadas: no disponible; el autor no documenta pruebas en GPU de escritorio ni en aceleradores como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no hay datos específicos; los packs de 4-8 bits (805-1121 MB) son compatibles en principio con cualquier GPU con más de 1-2 GB de VRAM, pero no está verificado en la model card.
- Despliegue: exclusivamente mediante el runtime XformAI (formato `.xrt`); no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en teléfono Dimensity 1200 (4 hilos), 4,6-5,6 s de habla tardan 7,2-8,0 s (aproximadamente 0,7 de la velocidad de reproducción). En el teléfono no se ejecuta nada en la GPU para este tipo de modelo.
- Nota del autor: el pack de 16 bits no se probó en el teléfono por falta de espacio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice sería la referencia natural (mismo modelo sin cuantizar en formato `.xrt`), pero no se han incluido sus especificaciones en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgo de alucinación ni limitaciones idiomáticas concretas; la lista de los doce idiomas no se detalla.
- El formato `.xrt` es específico del runtime XformAI, lo que limita la portabilidad a otros frameworks de inferencia.
- El pack de 3 bits no existe: a 3 bits solo 1 de 6 voces y semillas pronunciaba correctamente la frase de prueba, por lo que no se publicó.
- La verificación de inteligibilidad se hizo con un reconocedor de voz en frases de prueba; no se documentan evaluaciones formales de calidad (MOS, WER sobre corpus amplios).
- El pack de 16 bits no se probó en teléfono por falta de espacio, y no se probó la GPU del portátil ni la aplicación.
- En el teléfono probado, la generación es más lenta que la reproducción (aproximadamente 0,7 de la velocidad de reproducción), lo que puede requerir buffering en aplicaciones en tiempo real.
- Licencia Apache 2.0: permite uso comercial, pero los pesos son los del modelo base bajo su licencia, por lo que conviene revisar también las condiciones de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Qwen3-TTS-12Hz-0.6B-CustomVoice-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
