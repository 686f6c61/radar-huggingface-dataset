# Suarify/kecil-tts-yati-v0.5.0

## Resumen

Kecil-TTS Yati v0.5.0 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz femenina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único archivo ONNX de 8,47 MB con pesos cuantizados a int8, pensado para ejecutarse íntegramente en el dispositivo, ya sea en una pestaña del navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python con onnxruntime.

La versión 0.5.0 es una actualización de Yati v0.4.1 en la que solo se ha modificado el decodificador; el lado de texto, la receta de exportación, la arquitectura del decodificador y el tamaño del archivo permanecen sin cambios. El modelo deriva de `sahilmahendrakar/Paradee-8M-v1.3` y genera audio mono a 24 kHz. Su relevancia radica en ofrecer TTS offline en malayo con un coste de recursos mínimo y sin dependencia de servidores ni API, lo que lo hace adecuado para entornos con poca conectividad o requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Paradee-8M-v1.3; decodificador actualizado en v0.5) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en ONNX) |
| Idiomas soportados | ms (bahasa melayu, Malasia), con palabras comunes en inglés usadas en el habla malasia |
| Licencia | CC BY 4.0 (los léxicos `lexicon_e.json` derivan de Wiktionary y son CC BY-SA 4.0) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,47 MB) |

Datos adicionales: salida de audio a 24 kHz mono; entradas `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`); pipeline `text-to-speech`; librería `transformers.js`.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que es un modelo TTS derivado de `sahilmahendrakar/Paradee-8M-v1.3` con 7,9 millones de parámetros y un decodificador actualizado en la versión 0.5.0. El modelo se distribuye como un único archivo ONNX con pesos cuantizados a int8, sin operaciones float64 y con parche para WebGPU, lo que permite su ejecución tanto en navegador como en CPU.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card indica que el lado de texto y la receta de exportación no han cambiado respecto a v0.4.1.

## Capacidades

- Síntesis de voz (text-to-speech) en bahasa melayu con voz femenina.
- Salida de audio mono a 24 kHz.
- Control de velocidad mediante la entrada `speed`.
- Manejo de palabras comunes en inglés integradas en el habla malasia (code-switching).
- Ejecución offline en el dispositivo: navegador (transformers.js con WebGPU o WASM) o Python con onnxruntime en un solo hilo de CPU.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades (visión, audio de entrada).

## Casos de uso

- Asistentes de voz offline en navegador: el modelo puede integrarse en una aplicación web mediante transformers.js y WebGPU o WASM para leer respuestas en malayo sin enviar texto a ningún servidor, gracias a su tamaño de 8,47 MB.
- Atención al cliente en kioscos o terminales sin conectividad: con 7,9 M de parámetros y ejecución en un hilo de CPU, puede desplegarse en dispositivos de bajo coste para locuciones de bienvenida, avisos y respuestas guiadas en malayo.
- Lectura de contenido en aplicaciones móviles o de escritorio: permite convertir texto en voz para accesibilidad (lectura de pantalla) en malayo sin depender de servicios en la nube.
- Sistemas de megafonía o avisos automatizados: generación de locuciones pregrabadas o dinámicas para transporte, comercio o eventos, con control de velocidad para ajustar la duración del mensaje.
- Prototipado rápido de interfaces conversacionales: al instalarse como paquete Python (`kecil_tts`) y no requerir GPU, sirve para validar flujos de voz en malayo en fases tempranas de desarrollo.
- Aplicaciones con requisitos de privacidad: al no salir el texto del dispositivo, es adecuado para leer información sensible (datos personales, avisos médicos o financieros) en entornos donde no se permite el envío a APIs externas.
- Generación de voces para contenido educativo o divulgativo en malayo: producción de narraciones sintéticas para vídeos, cursos o audiolibros, indicando que la voz es sintética según pide el autor.

## Benchmarks y rendimiento

Resultados de UTMOS22-strong a 16 kHz sobre un conjunto fijo de 80 frases (40 generales, 20 con code-switching, 20 con números), media y percentil 10:

| Modelo | UTMOS media | UTMOS p10 |
|---|---|---|
| Yati v0.5 (este modelo) | 2,275 | 1,793 |
| Yati v0.4.1 | 2,158 | 1,738 |
| Michael v0.3.1 | 1,813 | 1,445 |

La mejora sobre v0.4.1 es de +0,12 UTMOS. El autor señala que en pruebas ciegas con sonoridad igualada la diferencia no fue claramente perceptible, y que el problema de sonoridad de F0 (aproximadamente un 18 % de caídas de voz sonora) se mantiene sin cambios porque esta versión no modificó el lado de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU o en el navegador, no requiere GPU dedicada.
- GPU recomendadas: no se especifican; el soporte WebGPU permite ejecución en navegador con GPU compatible, pero no hay modelos concretos recomendados.
- Cabe en GPU consumer: sí, en cualquier GPU compatible con WebGPU; también funciona sin GPU en CPU.
- Opciones de despliegue: transformers.js (WebGPU o WASM) en navegador; Python con onnxruntime, numpy, huggingface_hub y soundfile mediante el paquete `kecil_tts`; ejecución en un solo hilo de CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: un único archivo ONNX de 8,47 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UTMOS media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yati v0.5 (este modelo) | 7,9 M | no disponible | 2,275 | CC BY 4.0 | ONNX, transformers.js, paquete Python |
| Yati v0.4.1 | 7,9 M | no disponible | 2,158 | CC BY 4.0 | versión anterior del mismo autor |
| Michael v0.3.1 | no disponible | no disponible | 1,813 | no disponible | otro modelo del mismo ecosistema |

No se dispone de información sobre otros modelos TTS en malayo comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es voz sintética: el autor pide indicarlo explícitamente cuando se use.
- La mejora respecto a v0.4.1 es pequeña (+0,12 UTMOS) y no claramente perceptible en pruebas ciegas.
- Persiste un problema de sonoridad de F0 con aproximadamente un 18 % de caídas de voz sonora.
- Se recomienda revisar de oído nombres, números y cambios de idioma, ya que el modelo puede fallar en esos casos.
- Cobertura lingüística limitada a bahasa melayu (Malasia) con palabras comunes en inglés; no se documentan otros idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribución; los léxicos `lexicon_e.json` derivan de Wiktionary y están bajo CC BY-SA 4.0, por lo que hay que respetar ambas licencias y la atribución indicada en `NOTICE`.
- No se han publicado datos sobre sesgos, riesgo de alucinación (no aplica directamente a un TTS, pero sí a la fidelidad de la pronunciación) ni límites de longitud de entrada.
- El tamaño del repositorio figura como 0.0 GB en la información de Hugging Face, aunque el archivo ONNX pesa 8,47 MB.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Paquete Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/dist/kecil_tts-0.5.0-py3-none-any.whl
