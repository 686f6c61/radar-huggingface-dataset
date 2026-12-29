# Suarify/kuih-tts-yogesh-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yogesh v0.1 es un modelo experimental de síntesis de voz (text-to-speech) desarrollado por Suarify, orientado a voces malasias capaces de pronunciar singlish, manglish, malayo, mandarín y frases mezcladas entre estos idiomas. El modelo se distribuye como un único fichero ONNX de 986.248 bytes que genera audio mono a 24 kHz, lo que lo convierte en una alternativa extremadamente ligera para despliegues en dispositivos con recursos muy limitados.

La propuesta resulta relevante ahora por su tamaño reducido (aproximadamente 1 MB de pesos) combinado con soporte multilingüe y de cambio de código (code-switching), un caso frecuente en el sudeste asiático. Según la model card, el modelo reutiliza el codificador de texto y el predictor de duración de la familia de 2 MB y añade un decodificador residual de 144 canales entrenado con características alineadas de un modelo profesor.

El autor lo describe explícitamente como una versión compacta experimental, validada únicamente en términos de salida finita y no silenciosa, sin garantías de inteligibilidad o naturalidad. No se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (el autor menciona codificador de texto, predictor de duración y decodificador residual de 144 canales); no se detalla la topología completa |
| Parametros totales | No disponible (pesos ONNX de 986.248 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS) |
| Tipos de cuantizacion | No disponible; se distribuye únicamente en formato ONNX de 1 MB |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); con soporte declarado para singlish y manglish (inglés malasio) |
| Licencia | Apache-2.0 (con posibles restricciones heredadas de fuentes externas, p. ej. Wiktionary CC BY-SA 4.0 o fuentes cantonés CC BY 4.0) |
| Formato de pesos | ONNX (fichero kuih-tts-1mb-yogesh-v0.1.onnx) |

## Arquitectura y entrenamiento

La model card indica que la versión de 1 MB conserva el codificador de texto y el predictor de duración de la familia de 2 MB, y que un decodificador residual de 144 canales aprende a partir de características alineadas de un modelo profesor. El pipeline incluye calibración de salida, una corrección de sonorización basada en energía y limitación local de picos. El runtime y el frontend de pronunciación son componentes separados que se distribuyen junto al repositorio, por lo que el tamaño total de despliegue es mayor que el del fichero ONNX.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineamiento. El autor menciona fuentes léxicas externas (Wiktionary para CC BY-SA 4.0, fuentes cantonés para CC BY 4.0 y léxicos de hokkien), lo que sugiere un frontend de pronunciación basado en diccionarios para la conversión texto-fonema.

## Capacidades

- Síntesis de voz en inglés, malayo y mandarín, con énfasis en variantes habladas en Malasia (singlish y manglish).
- Manejo de frases mezcladas entre idiomas dentro de una misma locución (code-switching), según los ejemplos de la model card.
- Generación de audio mono a 24 kHz.
- Control de velocidad (`--speed`), tono en semitonos (`--pitch`) y rango de movimiento tonal (`--range`).
- Frontend de pronunciación que utiliza spacy (`en_core_web_sm`) y dependencias Python para el procesamiento previo del texto.
- No se declaran capacidades de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Asistentes de voz para atención al cliente en Malasia: el modelo puede sintetizar respuestas en inglés coloquial malasio o malayo con mezclas de mandarín, adecuado para usuarios que alternan idiomas en una misma frase.
- Anuncios y avisos locales en comercios: la ligereza del ONNX (menos de 1 MB) permite ejecutar el modelo en dispositivos de bajo coste o en el navegador, generando avisos en malayo, inglés y mandarín sin infraestructura de servidor.
- Integración en aplicaciones móviles offline: el tamaño reducido de los pesos hace viable empaquetar la voz dentro de una app sin depender de la nube, útil en escenarios con conectividad limitada.
- Prototipado rápido de interfaces conversacionales: el ejemplo de la model card ("Already close meh? Can wait lah.") muestra su uso para generar diálogos de prueba con matices locales sin necesidad de grabar locuciones.
- Generación de audios para contenido educativo multilingüe: permite producir locuciones en malayo y mandarín con control de velocidad y tono mediante los parámetros `--speed`, `--pitch` y `--range`.
- Evaluación comparativa de modelos TTS compactos: el repo incluye muestras A/B (2 MB frente a 1 MB) que facilitan estudios de compromiso calidad-tamaño en investigación sobre TTS de baja huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que los 60 inputs de validación produjeron salida finita y no silenciosa por debajo del fondo de escala, y advierte que estas comprobaciones no establecen inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras; por el tamaño del ONNX (menos de 1 MB), la huella de pesos es mínima, pero el frontend Python (spacy y dependencias) y el runtime ONNX añaden consumo de memoria no cuantificado en la información disponible.
- GPU recomendadas: no disponible. El autor no especifica requisitos de GPU; el despliegue descrito se ejecuta en CPU mediante Python y ONNX.
- Ejecución en GPU de consumo: no se documenta; por el tamaño del modelo es esperable que funcione en CPU, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: runtime ONNX, con script `synth.py` y `requirements.txt` incluidos en el repositorio. No se mencionan vLLM, llama.cpp, TGI ni Ollama (no aplicables a un modelo TTS ONNX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado datos de comparación con otros modelos en la información disponible. La única comparación que ofrece el autor es interna: el modelo de 1 MB frente a la familia de 2 MB, con muestras A/B para escuchar las diferencias. No hay identificación de modelos rivales, parámetros ni licencias de terceros en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente como una versión compacta experimental: las comprobaciones de validación no garantizan inteligibilidad ni naturalidad.
- Riesgo de degradación en consonantes finales, tonos del mandarín y cambios de idioma dentro de una misma frase, según las advertencias de la model card.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: aunque no es un modelo de lenguaje general, un TTS puede producir pronunciaciones incorrectas o artefactos de audio; el autor recomienda escuchar las muestras antes de usarlo en producción.
- Licencia: los pesos y el código se publican bajo Apache-2.0, pero la propia model card advierte de que existen fuentes externas con licencias distintas (Wiktionary CC BY-SA 4.0, fuentes cantonés CC BY 4.0, léxicos de hokkien) cuyos términos y créditos completos están en el repositorio `suarify/kuih-tts` (ficheros `LICENSE` y `NOTICE`). Hay que revisarlos antes de un uso comercial.
- Sin garantía: el modelo se entrega "AS IS"; Suarify no ofrece garantía ni cobertura de responsabilidad por ningún uso.
- Cobertura lingüística limitada a inglés, malayo y mandarín (más variantes singlish y manglish); no se declara soporte de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio 1 MB: muestras incluidas en el repositorio (`samples/Yogesh_1M.wav`)
- Comparativa A/B 2 MB vs 1 MB: muestras incluidas en el repositorio (`samples/Yogesh_AB.wav`)
- Validación y SHA-256: fichero `validation.json` incluido en el repositorio
- Paper, blog o demo adicionales: no disponible
