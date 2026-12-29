# Suarify/kuih-tts-yamini-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yamini v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, orientado a voces de Malasia y Singapur con soporte para Singlish, Manglish, malayo, mandarín y mezclas de idiomas dentro de una misma frase. El modelo se publica en formato ONNX y su peso principal ocupa 986.120 bytes (aproximadamente 1 MB), lo que lo convierte en una propuesta de despliegue extremadamente ligero orientada a entornos con recursos limitados.

La relevancia de este lanzamiento reside en su tamaño reducido y en la cobertura de variantes lingüísticas del sudeste asiático poco representadas en los modelos TTS convencionales. Según la model card, la versión de 1 MB conserva el codificador de texto y el predictor de duración de la familia de 2 MB, y añade un decodificador residual de 144 canales entrenado a partir de características de profesor alineadas. Se trata, según el autor, de un lanzamiento experimental compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ONNX; codificador de texto y predictor de duración heredados de la familia de 2 MB, con decodificador residual de 144 canales |
| Parametros totales | no disponible (el fichero ONNX pesa 986.120 bytes; el número de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ms, zh (con soporte de Singlish, Manglish y mezcla de idiomas) |
| Licencia | Apache-2.0 (con posibles excepciones de licencias upstream indicadas en el repositorio) |
| Formato de pesos | ONNX (fichero `kuih-tts-1mb-yamini-v0.1.onnx`) |

## Arquitectura y entrenamiento

La model card indica que el modelo mantiene el codificador de texto y el predictor de duración de la familia de 2 MB, mientras que el decodificador residual de 144 canales aprende a partir de características de profesor alineadas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El pipeline incorpora un frontend de pronunciación adicional, así como calibración de la salida, una corrección de sonoridad (*voicing*) sensible a la energía y limitación local de picos (*peak limiting*). La generación produce audio mono a 24 kHz. El autor señala que el runtime y las dependencias Python ocupan espacio adicional más allá del fichero ONNX de 1 MB.

## Capacidades

- Síntesis de voz a 24 kHz mono a partir de texto.
- Soporte de Singlish y Manglish, además de malayo y mandarín.
- Manejo de frases mixtas con cambio de idioma dentro de una misma oración (por ejemplo, combinaciones de inglés, malayo y chino).
- Control de parámetros de síntesis: velocidad (`--speed`), tono (`--pitch`, en semitonos) y rango de movimiento de tono (`--range`).
- Frontend de pronunciación para inglés (`spacy` con `en_core_web_sm` en las instrucciones de ejecución).
- No se declara soporte de tool calling, agentes ni otras capacidades multimodales.

## Casos de uso

- Locución de avisos y contenidos de audio en contexto malasio o singapurense: el modelo cubre malayo, mandarín y mezclas de inglés con jerga local (Manglish/Singlish), lo que permite generar locuciones con pronunciación adaptada sin grabar voces adicionales.
- Despliegue en dispositivos con recursos muy limitados: con un fichero ONNX de 986.120 bytes y runtime ONNX, puede integrarse en aplicaciones de borde o entornos embebidos donde otros modelos TTS no caben.
- Prototipado rápido de interfaces de voz: el script `synth.py` del repositorio permite generar WAV desde la línea de comandos con control de velocidad, tono y rango, útil para pruebas de UX antes de invertir en una voz comercial.
- Aplicaciones educativas o de accesibilidad multilingües: la mezcla de inglés, malayo y mandarín en una misma frase resulta adecuada para contenidos didácticos en comunidades con alternancia de lenguas.
- Contenido de audio para redes sociales y demos: la generación de audio mono a 24 kHz con ajuste de tono y velocidad resulta práctica para probar variantes de locución sin locutor humano.
- Evaluación e investigación en TTS compacto: el autor compara A/B la voz de 2 MB y la de 1 MB (`samples/Yamini_AB.wav`), lo que sirve como referencia para estudiar la degradación de calidad al reducir el tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en la model card.

La única validación reportada es de carácter técnico: los 60 inputs de validación produjeron salida finita, no silenciosa y por debajo del máximo de escala (*full scale*). El propio autor advierte que estas comprobaciones no establecen inteligibilidad ni naturalidad. Existe un fichero `validation.json` en el repositorio con los hashes SHA-256 correspondientes.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX ocupa 986.120 bytes; el autor no publica requisitos de memoria, aunque el modelo está diseñado para ejecución en CPU con ONNX.
- GPU recomendadas: no disponibles; no se declaran requisitos mínimos ni recomendaciones de GPU.
- Compatibilidad con GPU consumer: presumiblemente sí por el tamaño del fichero, pero no hay confirmación en la documentación.
- Opciones de despliegue: runtime ONNX (`onnx` como librería principal), script `synth.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles.
- Dependencias: instalación vía `requirements.txt` y `spacy` con el modelo `en_core_web_sm`.

## Comparativa con modelos similares

No disponible: la model card no menciona modelos comparables. La propia familia Kuih TTS (versión de 2 MB) es la única referencia interna, según la demo A/B incluida en el repositorio.

## Limitaciones y advertencias

- Lanzamiento experimental: el autor lo describe explícitamente como una versión compacta experimental y advierte sobre cambios en consonantes finales, tonos en mandarín y cambios de idioma; recomienda escuchar estos puntos antes de usar en producción.
- Validación limitada: las 60 pruebas de validación solo verifican salida finita, no silenciosa y por debajo de full scale; no evalúan inteligibilidad ni naturalidad.
- Sin garantía: el modelo se proporciona AS IS, sin garantías ni responsabilidad por parte de Suarify según la model card.
- Licencias upstream: aunque el modelo y el runtime se publican bajo Apache-2.0, la model card indica posibles excepciones por licencias de fuentes ascendentes (por ejemplo CC BY-SA 4.0 de Wiktionary o léxicos de hokkien, CC BY 4.0 de fuentes en cantonés); conviene revisar `LICENSE` y `NOTICE` del repositorio GitHub antes de un uso comercial.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos; en síntesis de voz el riesgo relevante es la mala pronunciación o la distorsión, no la alucinación textual.
- Idiomas disponibles limitados a en, ms, zh en las etiquetas, aunque el autor menciona Singlish y Manglish.
- Datos de rendimiento ausentes: no hay benchmarks públicos ni mediciones de latencia o throughput.

## Enlaces

- [Página del modelo en Hugging Face](https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1)
- [Repositorio GitHub suarify/kuih-tts](https://github.com/suarify/kuih-tts)
- [Repositorio GitHub: licencias y créditos (LICENSE/NOTICE)](https://github.com/suarify/kuih-tts)
- Preview de audio 1 MB: `samples/Yamini_1M.wav` (relativo al repositorio)
- Comparativa A/B 2 MB frente a 1 MB: `samples/Yamini_AB.wav` (relativo al repositorio)
- Validación y hashes SHA-256: `validation.json` (relativo al repositorio)
