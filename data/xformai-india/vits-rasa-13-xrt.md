# XformAI-india/vits-rasa-13-xrt

## Resumen

`vits-rasa-13-xrt` es un paquete de pesos cuantizados del modelo de síntesis de voz `ai4bharat/vits_rasa_13`, empaquetado en el formato propietario `.xrt` del runtime de XformAI-india. El modelo subyacente es un VITS (Variational Inference for Text-to-Speech) entrenado por AI4Bharat que cubre trece idiomas indios mediante una única red con selección de voz por número de hablante. XformAI-india publica aquí seis variantes de precisión (16, 8, 6, 5, 4 y 3 bits) destinadas a inferencia en dispositivos móviles.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de una redistribución cuantizada del modelo base bajo su licencia original (CC-BY-4.0), con mediciones empíricas de calidad y velocidad realizadas en un teléfono Dimensity 1200. El repositorio ocupa 0,3 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, modelo base `ai4bharat/vits_rasa_13`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (solo las 88 matrices grandes se almacenan a menor precisión) |
| Idiomas soportados | 13 idiomas indios: assamés, bengalí, bodo, dogri, kannada, maithili, malayalam, maratí, nepalí, panyabí, sánscrito, tamil y telugu |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.xrt` (runtime de XformAI), seis ficheros: `vits-rasa-13-f16.xrt`, `-q8`, `-q6`, `-q5`, `-q4`, `-q3` |

## Arquitectura y entrenamiento

El modelo base es VITS, una arquitectura generativa end-to-end que combina un codificador de texto, un prior variacional condicionado y un decodificador neuronal de audio con discriminadores adversarios, lo que permite síntesis de voz sin etapas separadas de alineamiento. `ai4bharat/vits_rasa_13` integra trece voces en una sola red, seleccionadas por identificador de hablante: assamés 0, bengalí 2, bodo 4, dogri 6, kannada 8, maithili 10, malayalam 11, maratí 12, nepalí 14, panyabí 16, sánscrito 17, tamil 18 y telugu 19.

El trabajo de XformAI-india no modifica los pesos: los packs de 6, 5, 4 y 3 bits se generaron el 2026-12-05 a partir de los valores del pack de 16 bits (no del de 8 bits), cuantizando únicamente las 88 matrices grandes. No se documenta el corpus de entrenamiento, el número de tokens ni si hubo ajuste fino o RLHF. Tampoco se describe ninguna innovación técnica propia más allá de la cuantización selectiva y el empaquetado en `.xrt`.

## Capacidades

- Síntesis de voz (text-to-speech) en trece idiomas indios con una única red y selección de voz por número de hablante.
- Generación de audio de duración arbitraria a partir de texto; en el ejemplo publicado se generan 3,18 s de audio.
- Inferencia en CPU y en GPU móvil (gráficos integrados) dentro de la aplicación de XformAI.
- No se documentan capacidades de clonación de voz, control de prosodia, emoción, tool calling, razonamiento ni procesamiento de audio de entrada.
- No se documenta soporte multilingüe fuera de los trece idiomas indios listados.

## Casos de uso

- Síntesis de voz en aplicaciones móviles sin conexión: los packs de 40-63 MB permiten empaquetar una voz en una app Android y sintetizar en CPU a 1,9-2,0 veces la velocidad de reproducción en un Dimensity 1200, sin depender de servicios en la nube.
- Lectura de contenido para personas con discapacidad visual: el modelo convierte texto en audio en trece idiomas indios con un único fichero, lo que simplifica el soporte regional en lectores de pantalla.
- Asistentes de voz en dispositivos de bajo consumo: el pack de 8 bits (48,2 MB) es el elegido por la app del autor y sintetiza 3,18 s de audio en 1,4 s usando la GPU del teléfono.
- Accesibilidad en administraciones y servicios públicos indios: cobertura de idiomas minoritarios (bodo, dogri, maithili, sánscrito) que rara vez tienen voces comerciales disponibles.
- Generación de avisos y locuciones en kioscos o señalización: el tamaño reducido y la inferencia local permiten desplegar en hardware embebido sin GPU dedicada.
- Evaluación de cuantización para TTS en producción: los seis niveles publicados permiten comparar fidelidad espectral (3-4 % en 8/6 bits, 6-7 % en 5 bits, 10-12 % en 4 bits, 39-44 % en 3 bits) frente a tamaño de fichero antes de fijar un nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la informacion disponible. El autor publica mediciones propias de inteligibilidad y fidelidad espectral:

| Fichero | Bits | Tamano | Palabras reconocidas distintas (4 frases en bengali) | Diferencia espectral frente a 16 bits | Velocidad en Dimensity 1200 (veces la velocidad de reproduccion) |
|---|---|---|---|---|---|
| `vits-rasa-13-f16.xrt` | 16 | 62,6 MB | 0 de 28 | - | 1,3 |
| `vits-rasa-13-q8.xrt` | 8 | 48,2 MB | 1 de 28 | 3-4 % | 2,0 |
| `vits-rasa-13-q6.xrt` | 6 | 46,4 MB | 0 de 28 | 3-4 % | 2,0 |
| `vits-rasa-13-q5.xrt` | 5 | 44,5 MB | 0 de 28 | 6-7 % | 1,9 |
| `vits-rasa-13-q4.xrt` | 4 | 42,7 MB | 0 de 28 | 10-12 % | 1,9 |
| `vits-rasa-13-q3.xrt` | 3 | 40,9 MB | 0 de 28 | 39-44 % | 2,0 |

Pruebas adicionales citadas: en el teléfono, la voz bengalí generó 3,18 s de audio en 1,85 s en CPU y 1,4 s con GPU. Bodo, dogri, maithili y sánscrito se probaron en portátil el 2026-12-08 con reconocedores propios: sánscrito y bodo palabra por palabra, maithili 3 palabras de 10 distintas y dogri 2 de 10. Esos cuatro idiomas no se han ejecutado en teléfono.

## Requisitos de hardware

- Tamaño en disco: entre 40,9 MB (3 bits) y 62,6 MB (16 bits) por pack; repositorio completo de 0,3 GB.
- VRAM/RAM: no se publica cifra de memoria; por el tamaño de los ficheros, la inferencia cabe en cualquier dispositivo con decenas de MB libres.
- GPU recomendadas: no aplica GPU de servidor; el autor valida en un SoC MediaTek Dimensity 1200 usando CPU y gráficos integrados.
- Cabe en GPU de consumo: sí, y también en móviles de gama media; no se documentan pruebas en A100, H100 ni RTX.
- Despliegue: requiere el runtime `.xrt` de XformAI; no se mencionan exportaciones a vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: 1,3-2,0 veces la velocidad de reproducción en Dimensity 1200 según el pack; 3,18 s de audio en 1,85 s (CPU) y 1,4 s (GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `XformAI-india/vits-rasa-13-xrt` | no disponible | no aplica (TTS) | 1,9-2,0x tiempo real en Dimensity 1200; 0-1 palabras de 28 alteradas en 8 bits | CC-BY-4.0 | Hugging Face, formato `.xrt` |
| `ai4bharat/vits_rasa_13` | no disponible | no aplica (TTS) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, pesos originales |
| Alternativas TTS multilingües indias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS en la informacion proporcionada.

## Limitaciones y advertencias

- El pack de 3 bits se aleja entre un 39 % y un 44 % del espectro del de 16 bits; el propio autor recomienda escucharlo antes de usarlo.
- Las pruebas de bodo, dogri, maithili y sánscrito son limitadas (10 palabras por idioma en portátil) y no se han ejecutado en teléfono; maithili y dogri presentan errores de reconocimiento.
- La evaluación de inteligibilidad se basa en un reconocedor automático, que solo verifica que las palabras se entienden, no la calidad natural de la voz.
- El formato `.xrt` es propietario del runtime de XformAI; no hay constancia de conversión a formatos estándar como GGUF u ONNX.
- Los pesos son los del modelo base bajo su licencia CC-BY-4.0, que exige atribución; no se documentan restricciones adicionales del autor.
- No se documentan sesgos, cobertura de hablantes por género o edad, ni comportamiento ante texto fuera de dominio o caracteres no soportados.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero no hay datos sobre pronunciación de palabras desconocidas, números o extranjerismos.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/vits-rasa-13-xrt
- Modelo base: https://huggingface.co/ai4bharat/vits_rasa_13
