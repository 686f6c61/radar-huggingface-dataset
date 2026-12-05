# nitrai-research/ModeratoTTS-V1.1-Preview

## Resumen

ModeratoTTS V1.1 Preview es un modelo de síntesis de voz (text-to-speech) entrenado desde cero por nitrai-research, con aproximadamente 49,73 millones de parámetros y capacidad de clonación de voz zero-shot. Se distribuye como una preview "as-is" (tal cual), pensada para experimentación más que para producción, y está entrenado exclusivamente con habla conversacional real procedente de la muestra Open-Yap 1K (16 conversaciones, 8 hablantes, con marcas de tiempo a nivel de palabra).

El modelo se compone de cuatro bloques: un Director (9,07 M de parámetros), un núcleo acústico (38,34 M), un vocoder (1,58 M) y un sistema de voz (0,75 M). Usa capas lineales pesadas en FP8 (`float8_e4m3fn`) mediante scaled-mm con pesos maestros en FP32, y fue entrenado en una única GPU H100. Genera audio a 22,05 kHz a partir de 80 bins de log-mel.

Su relevancia radica en que es un modelo pequeño, entrenado íntegramente desde cero y publicado con pesos abiertos bajo CC-BY-4.0, lo que permite inspeccionar y reproducir el pipeline completo. No obstante, el propio autor advierte de una limitación de alucinación en los samples, por lo que debe evaluarse con cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS from-scratch con Director + nucleo acustico + vocoder + sistema de voz; lineales pesadas en FP8 |
| Parametros totales | 49,73 M (Director 9,07 M + nucleo acustico 38,34 M + vocoder 1,58 M + sistema de voz 0,75 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) en lineales pesadas con pesos maestros FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | `model.pt` (checkpoint PyTorch) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS modular entrenado desde cero, no un modelo basado en un LLM preentrenado. Se divide en un Director (9,07 M), un núcleo acústico (38,34 M), un vocoder (1,58 M) y un sistema de voz (0,75 M). Las capas lineales pesadas usan FP8 (`float8_e4m3fn`) mediante scaled-mm, manteniendo pesos maestros en FP32. La salida es audio a 22,05 kHz representado como log-mel de 80 bins.

El entrenamiento se realizó sobre 4.514 enunciados (8,07 horas) segmentados a partir de Open-Yap 1K usando huecos entre palabras, con alineamientos de marcas de tiempo a nivel de palabra. El proceso total fue de 110.000 pasos (20k en etapa mel, 8k en etapa GAN y 82k de reanudación mel), con batch de 16 y unas 8 iteraciones por segundo en una H100. Las métricas finales reportadas son `loss/mel 0.30`, `loss/duration 0.16`, `speaker/acc 1.00` y `vad/acc 0.82`. El vocoder se entrenó por separado sobre recortes de mel reales con pérdida STFT multirresolución (12k pasos).

## Capacidades

- Síntesis de voz a partir de texto en inglés a 22,05 kHz.
- Seis voces integradas: alice, bella, cora (femeninas) y david, eric, fred (masculinas).
- Clonación de voz zero-shot a partir de un clip de referencia (`--reference-wav`).
- Modelado de duración con alineamientos a nivel de palabra.
- Control de prosodia en dos niveles (two-tier prosodic), según el título de la model card.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multietapa.

## Casos de uso

- Prototipado de asistentes de voz en inglés: el modelo permite generar respuestas habladas con seis voces predefinidas para validar flujos de conversación antes de invertir en un TTS comercial.
- Investigación en clonación de voz: al ser from-scratch y con pesos abiertos, sirve para estudiar el comportamiento de la clonación zero-shot con clips de referencia en entornos controlados.
- Generación de narraciones para audiolibros o contenido corto en inglés: la ventana de audio a 22,05 kHz es adecuada para locuciones de prueba con voz consistente.
- Evaluación de pipelines TTS de bajo coste: con menos de 50 M de parámetros, puede ejecutarse en hardware modesto para comparar arquitecturas o técnicas de cuantización FP8.
- Docencia y reproducción de experimentos: el repositorio incluye scripts (`synthesize.py`, `tools/train_vocoder.py`) que facilitan replicar el entrenamiento y el vocoder.
- Pruebas de accesibilidad: generación de audio para lectores de pantalla o contenidos educativos en inglés, siempre con revisión humana por la limitación de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento: `loss/mel 0.30`, `loss/duration 0.16`, `speaker/acc 1.00` y `vad/acc 0.82`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 49,73 M de parámetros y pesos FP8/FP32, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte para FP8 y PyTorch 2.9.1+cu128; el entrenamiento se realizó en una H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y gamas similares; no se documentan requisitos mínimos exactos.
- Opciones de despliegue: scripts propios (`synthesize.py`) con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento reporta ~8 pasos/s con batch 16 en H100, dato no extrapolable a inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor advierte explícitamente de una limitación de alucinación; recomienda escuchar los samples antes de usarlo.
- Publicado "as-is" como preview, sin garantías de calidad ni soporte.
- Entrenado solo con 8,07 horas de audio de 8 hablantes, lo que limita la diversidad de voces y estilos.
- Solo soporta inglés (`en`); no se documentan otros idiomas.
- Riesgo de uso indebido de la clonación de voz: la model card prohíbe usar voces clonadas para suplantar a personas reales.
- Licencia CC-BY-4.0: permite uso comercial con atribución a los creadores del dataset Open-Yap y al modelo, pero conviene revisar las obligaciones de atribución en producción.
- No se documentan sesgos específicos, pero el dataset reducido y conversacional puede introducir sesgos de habla y registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitrai-research/ModeratoTTS-V1.1-Preview
- Dataset Open-Yap 1K: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
- DOI: https://doi.org/10.57967/hf/11459
