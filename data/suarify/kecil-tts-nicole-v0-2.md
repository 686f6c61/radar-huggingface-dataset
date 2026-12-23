# Suarify/kecil-tts-nicole-v0.2

## Resumen

Kecil-TTS Nicole v0.2 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz femenina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros en un único archivo ONNX cuantizado en int8 de 8,47 MB, derivado del modelo base `sahilmahendrakar/Paradee-8M-v1.3`. Su propuesta principal es la inferencia totalmente local y offline, tanto en una pestaña de navegador mediante transformers.js (WebGPU o WASM) como en Python sobre un único hilo de CPU, sin coste de servidor ni envío de datos a la nube.

La versión v0.2 es la voz femenina vigente de esta familia de 8,5 MB y sustituye a Nicole v0.1. El cambio principal respecto a la versión anterior es la normalización de volumen: incorpora una ganancia de +25% integrada en la salida para corregir la suavidad excesiva de v0.1. El modelo genera audio mono a 24 kHz y acepta como entradas `input_ids` (int64, forma `[1,T]`) y un parámetro `speed` (float32, forma `[1]`).

Es relevante ahora porque demuestra que un TTS utilizable en un idioma de recursos limitados como el malayo puede caber en menos de 9 MB y ejecutarse íntegramente en el dispositivo, lo que abre casos de uso en aplicaciones web, dispositivos embebidos y entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Paradee-8M-v1.3) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por `input_ids` de longitud variable T) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,47 MB) |
| Idiomas soportados | ms (bahasa melayu, Malasia) |
| Licencia | CC BY 4.0 (el lexicón `lexicon_e.json` derivado de Wiktionary es CC BY-SA 4.0) |
| Formato de pesos | ONNX (un único archivo); librería transformers.js |
| Frecuencia de salida | 24 kHz, mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Ganancia de salida | +25% integrada |
| Modelo base | sahilmahendrakar/Paradee-8M-v1.3 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo ni los datos de entrenamiento. Se sabe que es un modelo de 7,9 millones de parámetros derivado de `sahilmahendrakar/Paradee-8M-v1.3`, exportado a ONNX y cuantizado a int8 en un único archivo de 8,47 MB. La model card indica que el archivo no contiene operaciones float64 y que está parcheado para WebGPU, lo que permite ejecutarlo en navegador con transformers.js tanto por WebGPU como por WASM.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste como RLHF o DPO. La model card menciona un conjunto de evaluación fijo de 80 frases para medir UTMOS22-strong a 16 kHz, y un lexicón de pronunciación (`lexicon_e.json`) derivado de datos de Wiktionary, lo que sugiere un pipeline de conversión grafema-fonema (G2P) para el malayo. La innovación destacable de esta versión es la ganancia de volumen integrada en la salida (+25%) y la mejora en la tasa de caída de F0 en segmentos sonoros, que pasa al 28% (frente al 33% de la ejecución hermana con voz masculina).

## Capacidades

- Síntesis de voz en bahasa melayu (Malasia) con voz femenina.
- Generación de audio mono a 24 kHz a partir de texto tokenizado.
- Control de velocidad mediante el parámetro `speed`.
- Ejecución en navegador con transformers.js (WebGPU o WASM) y en Python con onnxruntime.
- Inferencia totalmente offline: no requiere servidor ni API externa.
- Huella mínima: un único archivo ONNX de 8,47 MB.
- Compatibilidad con la API antigua `from suaradee import Suaradee` mediante un shim de compatibilidad.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Aplicaciones web de accesibilidad: leer en voz alta contenido en malayo directamente en el navegador con transformers.js y WebGPU, sin enviar texto a un servidor, útil para lectores de pantalla o interfaces para personas con discapacidad visual.
- Asistentes de voz locales en dispositivos embebidos: al ocupar 8,47 MB en int8 y funcionar en un solo hilo de CPU, puede integrarse en Raspberry Pi o dispositivos IoT para avisos hablados en malayo sin conectividad.
- Atención al cliente automatizada en kioscos: generar respuestas habladas en malayo en terminales de autoservicio con inferencia local, evitando costes de API y problemas de privacidad al no salir los datos del dispositivo.
- Aplicaciones educativas de aprendizaje de idiomas: producir pronunciaciones de referencia en bahasa melayu con control de velocidad (`speed`) para ajustar la cadencia al nivel del estudiante.
- Prototipado rápido de interfaces conversacionales: el paquete Python `kecil_tts` permite generar archivos WAV en pocas líneas para validar flujos de voz antes de invertir en infraestructura mayor.
- Sistemas de megafonía o avisos en comercios y transporte en Malasia: generar mensajes pregrabados en malayo de forma offline en equipos de bajo coste, con la ganancia de volumen integrada facilitando la audibilidad.
- Generación de audiolibros o contenido narrado en malayo a pequeña escala: síntesis por lotes en CPU con onnxruntime para producir narraciones de bajo coste, verificando manualmente nombres y números.

## Benchmarks y rendimiento

La model card publica resultados de UTMOS22-strong medidos a 16 kHz sobre un conjunto fijo de 80 frases (media / percentil 10):

| Modelo | UTMOS mean / p10 |
|---|---|
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 (anterior) | 2,180 / 1,765 |
| Nicole v0.2 (este modelo) | 1,939 / 1,514 |
| Firdaus v0.1 | 1,843 / 1,465 |

La propia model card advierte de que el UTMOS objetivo de v0.2 es inferior al de v0.1. Lo que corrige esta versión es el volumen: v0.1 medía solo ~0,02–0,035 RMS (muy suave), mientras que v0.2 produce ~0,052–0,072 RMS gracias a la ganancia integrada, más cercano al nivel de Yati. La tasa de caída de F0 en segmentos sonoros mejora al 28% (desde el 33% de la ejecución hermana con voz masculina). El autor indica que si suena mejor en conjunto es una valoración de escucha subjetiva.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo pesa 8,47 MB en int8 y puede ejecutarse en CPU o en GPU integrada.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ejecución en navegador; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en CPU: la model card indica que funciona en un único hilo de CPU en Python.
- Opciones de despliegue: transformers.js (WebGPU o WASM) en navegador; onnxruntime en Python con el paquete `kecil_tts`; el archivo ONNX también puede cargarse directamente con onnxruntime.
- Latencia y throughput: no se han publicado cifras concretas de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kecil-TTS Nicole v0.2 | 7,9 M | ms | CC BY 4.0 | ONNX int8 (8,47 MB) | Voz femenina, UTMOS 1,939 / 1,514 |
| Kecil-TTS Nicole v0.1 | no disponible | ms | CC BY 4.0 | ONNX | Voz femenina anterior, UTMOS 2,180 / 1,765, volumen muy bajo |
| Yati v0.5 | no disponible | ms | no disponible | no disponible | Mejor UTMOS de la familia (2,275 / 1,793) |
| Firdaus v0.1 | no disponible | ms | no disponible | no disponible | UTMOS 1,843 / 1,465 |

Los tres modelos comparables pertenecen a la misma familia de TTS en malayo de Suarify; no se dispone de datos de parámetros, contexto ni licencia de Yati v0.5 ni de Firdaus v0.1 en la información proporcionada.

## Limitaciones y advertencias

- El UTMOS objetivo de v0.2 (1,939) es inferior al de v0.1 (2,180); la mejora se centra en el volumen y en la tasa de caída de F0, no en la calidad objetiva medida.
- Es voz sintética: la model card recomienda indicarlo cuando se utilice.
- Se recomienda verificar de oído nombres propios, números y cambios de idioma, ya que el modelo solo cubre bahasa melayu.
- Solo soporta un idioma (ms) y una única voz femenina; no hay voces masculinas ni multilingüismo en este archivo.
- La licencia CC BY 4.0 exige atribución; además, el lexicón `lexicon_e.json` derivado de Wiktionary está bajo CC BY-SA 4.0, con obligaciones de compartir igual para ese componente. Véase el archivo `NOTICE` para la atribución completa.
- No se han publicado datos sobre sesgos, latencia, throughput ni comportamiento en textos largos o fuera de dominio.
- La información sobre arquitectura interna y datos de entrenamiento no está disponible, lo que limita la evaluación técnica en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Paquete Python `kecil_tts` (wheel): https://huggingface.co/Suarify/kecil-tts-nicole-v0.2/resolve/main/dist/kecil_tts-0.2.0-py3-none-any.whl
- Archivo ONNX cuantizado: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2/resolve/main/onnx/model_quantized.onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
