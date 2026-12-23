# Suarify/kucing-tts-seri-0.2

## Resumen

Kucing TTS: Seri es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, una voz femenina descrita como suave, clara y brillante dentro de la serie Kucing TTS. El modelo resuelve la generación de audio hablado a partir de texto en malayo con un enfoque de extrema compacidad: un único archivo ONNX de 8,46 MB (8,07 MiB) que puede ejecutarse tanto en navegador (WebGPU o WASM) como en una sola hebra de CPU en Node.js y Python.

La arquitectura es un decodificador compacto de tipo source-filter (fuente-filtro) para habla malaya, con un front end de G2P (grapheme-to-phoneme) basado en reglas del propio proyecto. Los pesos cuantizados suman aproximadamente 7,9 millones de parámetros en int8, con constantes en fp16 y bases DFT generadas. Genera audio float32 a 24 kHz.

Su relevancia actual radica en el despliegue en el borde: con menos de 9 MB de huella y aproximadamente 24x tiempo real en una hebra de CPU (ONNX Runtime) y 4,4x en navegador con WASM, es adecuado para aplicaciones web, dispositivos con recursos limitados y escenarios sin GPU. La licencia Apache 2.0 facilita su integración comercial, aunque la calidad no está verificada mediante métricas objetivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter para habla malaya, con front end G2P basado en reglas |
| Parametros totales | ~7,9M (7.795.388 pesos int8, contados del archivo ONNX liberado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; el texto largo se trocea en fragmentos) |
| Tipos de cuantizacion | int8 en pesos, fp16 en constantes, bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo `onnx/model_quantized.onnx`, 8.461.859 bytes / 8,46 MB / 8,07 MiB) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del repositorio | ~8,7 MB (incluye G2P, configuración y código de inferencia) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador compacto de tipo source-filter específico para habla en malayo. El front end de texto es un G2P basado en reglas desarrollado por el propio proyecto, que convierte el texto malayo en representaciones fonéticas antes de la síntesis. El grafo ONNX está diseñado para ser seguro en WebGPU: no contiene operaciones en float64 y los límites de slice en int64 están acotados (cambio introducido en la versión 0.2, con pesos idénticos a la 0.1).

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras utilizadas, la composición del dataset ni la existencia de etapas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del diseño compacto y la compatibilidad con WebGPU/WASM. El tono (pitch) está fijado para esta voz concreta, y la pronunciación de "setengah" se realiza sin /h/ final.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto, con salida de audio float32 a 24 kHz.
- Ejecución en navegador mediante WebGPU o WASM, y en Node.js o Python sobre una sola hebra de CPU.
- Voz femenina con tono fijado (Seri), descrita como suave, clara y brillante.
- Front end G2P basado en reglas para el texto malayo.
- Troceado automático de texto largo en fragmentos (puede alterar el ritmo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de contenido web en malayo: integración en el navegador vía WebGPU o WASM para narrar artículos o avisos sin enviar texto a un servidor, gracias a los 8,46 MB del archivo ONNX.
- Asistentes de voz en dispositivos con recursos limitados: despliegue en una sola hebra de CPU con Node.js o Python para aplicaciones de kiosco, domótica o terminales embebidos donde no hay GPU.
- Accesibilidad en aplicaciones malayas: conversión de texto a voz para usuarios con discapacidad visual en apps móviles o de escritorio, con licencia Apache 2.0 que permite uso comercial.
- Avisos y anuncios automatizados: generación de mensajes de voz pregrabados para transporte, comercio o servicios públicos en malayo, aprovechando el rendimiento de ~24x tiempo real en CPU.
- Prototipado rápido de interfaces conversacionales: pruebas de concepto de asistentes por voz en malayo sin infraestructura de GPU, usando el paquete `kucing` en Python o `@suarify/kucing-tts` en JavaScript.
- Educación y aprendizaje de idiomas: reproducción de frases en malayo para ejercicios de pronunciación, con la advertencia de que nombres, acrónimos y préstamos del inglés pueden pronunciarse incorrectamente.
- Generación de audio para vídeos o pódcasts en malayo: narración de guiones con troceado automático de texto largo, aunque el ritmo puede variar entre fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha medido el CER (character error rate) para Seri, que no hay puntuación publicada y que la calidad debe considerarse no verificada. Tampoco se han medido UTMOS ni pruebas de escucha humana.

Los únicos datos de rendimiento disponibles son de velocidad, medidos sobre la voz Elena (no cronometrados por separado para Seri):

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hebra, ONNX Runtime) | ~24x tiempo real |
| Velocidad en navegador (WASM) | ~4,4x tiempo real |
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU o en navegador sin GPU dedicada. El archivo ONNX ocupa 8,46 MB.
- GPU recomendadas: no se requieren; opcionalmente WebGPU en navegador para acelerar la inferencia.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU: el modelo corre en una sola hebra de CPU (~24x tiempo real) y en navegador con WASM (~4,4x tiempo real).
- Opciones de despliegue: ONNX Runtime en Python y Node.js (paquete `kucing` / `@suarify/kucing-tts`), navegador con WebGPU o WASM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: ~24x tiempo real en una hebra de CPU con ONNX Runtime; ~4,4x tiempo real en navegador con WASM (medidos sobre la voz Elena).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado datos de benchmarks (CER, UTMOS) que permitan una comparación cuantitativa con otras alternativas de TTS en malayo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Seri | ~7,9M (int8) | No disponible | Sin CER publicado; ~24x RT en CPU | Apache 2.0 | Hugging Face, demo en navegador |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad no verificada: no se ha medido CER, UTMOS ni realizado prueba de escucha humana; la model card recomienda escuchar antes de desplegar.
- No es calidad de estudio: la propia documentación lo advierte.
- Pronunciación: nombres, acrónimos y préstamos del inglés pueden pronunciarse incorrectamente debido al G2P basado en reglas. No hay puntuación publicada de code-switching.
- Texto largo: se trocea en fragmentos, lo que puede alterar el ritmo de la locución.
- Idioma único: solo malayo (ms); no hay soporte multilingüe documentado.
- Tono fijado para esta voz; "setengah" se pronuncia sin /h/ final.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación errónea en entradas fuera del dominio cubierto por las reglas G2P.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la model card pide indicar que la voz es sintética cuando se utilice.
- Caveat de producción: el modelo es independiente de Suarify; consultar `NOTICE` para atribución y `LICENSE` para términos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Archivo de pesos: `onnx/model_quantized.onnx` dentro del repositorio
- Paquete Python: `kucing` (uso: `Kucing.from_pretrained("Suarify/kucing-tts-seri-0.2")`)
- Paquete JavaScript: `@suarify/kucing-tts` (uso: `speak('...', { voice: 'seri' })`)
- Otros enlaces (paper, blog, repositorio de código): no disponibles en la información proporcionada
