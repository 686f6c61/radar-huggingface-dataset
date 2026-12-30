# ttsfree/mirror-tlousky-latinlingo-classical-latin-tts

## Resumen

`ttsfree/mirror-tlousky-latinlingo-classical-latin-tts` es un espejo sin modificaciones de los ficheros de inferencia del repositorio original `tlousky/latinlingo-classical-latin-tts`, mantenido por TTSFree4U para que las voces sigan funcionando si el repositorio origen se mueve o desaparece. El repositorio original contiene pesos de síntesis de voz neuronal (TTS) ajustados para latín clásico restaurado (`la_classica`).

El paquete incluye tres artefactos: un modelo acústico estudiante en ONNX cuantizado a INT8 (`paradee_latin_int8.onnx`, 8.491.342 bytes) derivado de `Paradee-8M`, pesos compactos en FP16 para `Kokoro-82M` con un style pack de latín clásico de forma `[510, 1, 256]`, y un `config.json` con el vocabulario de fonemas IPA y el mapeo de voces. El modelo estudiante está pensado para inferencia en CPU (unas 24 veces tiempo real sobre 2 hilos de CPU, según el autor).

Su relevancia es acotada pero específica: cubre un nicho poco atendido (TTS en latín clásico con pronunciación restaurada) y ofrece un runtime ONNX ligero y portable. Conviene señalar que el espejo no añade licencia nueva —los derechos quedan en los autores originales— y que la model card del mirror menciona componentes de terceros con licencia CC BY-NC 4.0, en contradicción aparente con la etiqueta `mit` del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico TTS neuronal: estudiante ONNX tipo Paradee-8M y pesos Kokoro-82M; detalles internos (transformer, difusión, etc.) no disponibles |
| Parametros totales | No disponible con precisión; el fichero ONNX INT8 ocupa 8.491.342 bytes y el autor lo describe como "Paradee-8M"; Kokoro-82M se usa como modelo profesor |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (fichero ONNX) y FP16 (pesos Kokoro) |
| Idiomas soportados | Latín clásico restaurado (`la_classica`); código de idioma `la` |
| Licencia | MIT en el repositorio; la model card del espejo cita además componentes CC BY-NC 4.0 (no comercial) |
| Formato de pesos | ONNX (`paradee_latin_int8.onnx`); el repositorio origen también distribuye `kokoro_latin_ft_v3.pt` (PyTorch FP16) y `config.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que el sistema se compone de un modelo estudiante ONNX (`Paradee-8M`, cuantizado a INT8) y de pesos ajustados (`kokoro_latin_ft_v3.pt`) para `Kokoro-82M`, un modelo TTS de 82 millones de parámetros que actúa como profesor. El adjustment se realizó específicamente para latín clásico restaurado (`la_classica`), con un style pack de dimensiones `[510, 1, 256]` y un vocabulario de fonemas en IPA definido en `config.json`.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens ni la composición del dataset. Tampoco se especifica si hubo etapas de destilación, RLHF, DPO u otras técnicas de alineación. La model card del espejo menciona que el modelo original se apoya en `Kokoro-82M` (Apache-2.0) como profesor y que el mirror incluye notas sobre conversiones ONNX de terceros (`willwade/mms-tts-multilingual-models-onnx`) con licencia CC BY-NC 4.0. El autor destaca como característica técnica la conversión ONNX INT8 con un rendimiento aproximado de 24x tiempo real en 2 hilos de CPU.

## Capacidades

- Generación de voz sintética (text-to-speech) en latín clásico restaurado.
- Fonemización a partir de un vocabulario IPA definido en `config.json`.
- Mapeo de voces mediante un style pack (`la_classica`, forma `[510, 1, 256]`).
- Inferencia en CPU con ONNX Runtime (el autor reporta ~24x tiempo real sobre 2 hilos).
- Despliegue ligero: el fichero ONNX cuantizado ocupa 8,10 MiB.
- Demo interactiva en navegador (Hugging Face Spaces) y aplicación Gradio local.

No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada, agentes ni traducción automática.

## Casos de uso

- Síntesis de audio para textos en latín clásico: el modelo transforma texto con notación fonética IPA en voz de calidad neuronal, aprovechando el style pack `la_classica` para una pronunciación restaurada.
- Aplicaciones educativas de latín: un curso o web interactiva puede generar locuciones de ejercicios en el navegador con la demo de Hugging Face Spaces o con la app Gradio local, sin depender de GPUs.
- Audiolibros y lectura de textos clásicos: el formato ONNX INT8 y el rendimiento en CPU permiten generar capítulos largos en un servidor modesto con 2 o más hilos.
- Integración en servicios de TTS en producción: el runtime ONNX es portable a distintos entornos (Python, Node, navegador) y su huella de memoria reducida facilita desplegarlo en contenedores pequeños.
- Investigación en fonética histórica: el vocabulario IPA y la voz restaurada sirven para estudiar y comparar realizaciones fonéticas del latín clásico.
- Prototipado en aplicaciones web sin GPU: la demo del autor en Spaces y la librería ONNX permiten incluir voces de latín en prototipos educativos con coste de inferencia bajo o nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es una estimación de ~24x tiempo real sobre 2 hilos de CPU para el modelo estudiante ONNX INT8.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero ONNX INT8 ocupa 8,10 MiB, por lo que la memoria necesaria en CPU es muy reducida.
- GPU recomendadas: no aplica; el modelo está pensado para inferencia en CPU.
- Cabe en cualquier máquina: desde portátiles con 2 hilos de CPU; no necesita GPU consumer.
- Opciones de despliegue: ONNX Runtime (el repositorio incluye un script de configuración con `uv` y una app local con Gradio); el repositorio origen también distribuye pesos PyTorch FP16 (`kokoro_latin_ft_v3.pt`) utilizables con Kokoro-82M.
- Latencia y throughput estimados: ~24x tiempo real en 2 hilos de CPU según el autor; no se publican latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/mirror-tlousky-latinlingo-classical-latin-tts | ~8M en ONNX INT8 (Paradee-8M) / Kokoro-82M como profesor | No disponible | No se han publicado benchmarks; ~24x RT en 2 hilos CPU | MIT en el repo; avisos de componentes CC BY-NC 4.0 | Hugging Face (espejo), demo en Spaces, repo GitHub del autor |
| Kokoro-82M | 82M | No disponible | No se han publicado benchmarks en la información aportada | Apache-2.0 | Hugging Face |
| corresponde a un modelo TTS de latín alternativo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos TTS específicos de latín clásico comparables, por lo que la comparativa cuantitativa no disponible.

## Limitaciones y advertencias

- Contradicción de licencia: el repositorio se etiqueta como `mit`, pero la model card del espejo menciona componentes CC BY-NC 4.0 (no comercial) provenientes de Facebook MMS-TTS y de la conversión ONNX de `willwade/mms-tts-multilingual-models-onnx`; conviene aclarar con el autor antes de un uso comercial.
- Es un espejo: el mantenimiento depende del repositorio original; si este cambia, las revisiones fijadas (`502e398ccc14a229bd68497e925c1c04d7059e2d`) pueden quedar desactualizadas.
- Alcance idiomático muy limitado: solo latín clásico restaurado (`la_classica`); no hay evidencia de soporte para otras variantes de latín ni para otros idiomas.
- Riesgo de errores de fonemización: el modelo depende de un vocabulario IPA específico y de una entrada correctamente fonemizada; sin pipeline de fonemización adecuado, la calidad de la voz puede degradarse.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad objetivas (MOS, WER) en la información disponible.
- Documentación escasa: la model card del espejo no describe la arquitectura interna ni el proceso de entrenamiento, lo que dificulta evaluar robustez y reproducibilidad.
- Para aplicaciones de producción con requisitos de calidad alta, conviene validar la inteligibilidad y la naturalidad en el caso concreto.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-tlousky-latinlingo-classical-latin-tts
- Repositorio original: https://huggingface.co/tlousky/latinlingo-classical-latin-tts
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/tlousky/latinlingo-tts-demo
- Código de inferencia y app local (GitHub): https://github.com/Tlousky/classical-latin-tts
- Kokoro-82M (modelo profesor): https://huggingface.co/hexgrad/Kokoro-82M
- Conversión ONNX de referencia: https://huggingface.co/willwade/mms-tts-multilingual-models-onnx
- Plataforma TTSFree4U: https://ttsfree4u.vercel.app
