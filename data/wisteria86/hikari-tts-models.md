# Wisteria86/hikari-tts-models

## Resumen

Hikari TTS models es un repositorio de modelos de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario Wisteria86. El modelo principal sigue un diseño de tipo VITS2 entrenado desde cero, con refinamiento de timing, tono y acústica mediante flow matching, y posteriormente destilado a una sola pasada. Produce audio a 24 kHz y cuenta con 55,3 millones de parámetros.

El repositorio incluye un modelo base multi-hablante entrenado sobre LibriTTS-R (aproximadamente 192 horas de audio) y dos voces derivadas: una voz llamada Hikari (que imita a un personaje de videojuego) y la voz del hablante 84 de LibriTTS-R. Para funcionar requiere además el codificador ELECTRA-small para el contexto de palabras y espeak-ng para la generación de fonemas.

Su relevancia es limitada en el momento de la publicación: el repositorio tiene 0 descargas y 0 likes, y el propio autor indica explícitamente que debe mantenerse privado porque la voz Hikari no cuenta con derechos de redistribución. Es, por tanto, un proyecto experimental y de uso restringido más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS2-style con flow-matching para timing, pitch y refinamiento acústico; destilado a una sola pasada |
| Parametros totales | 55,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; depende del texto de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other (restrictiva; el autor indica mantener el repo privado) |
| Formato de pesos | PyTorch pickles (.pt) |
| Frecuencia de muestreo de salida | 24 kHz |
| Dependencias externas | ELECTRA-small (encoder de contexto), espeak-ng (fonemas) |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo VITS2, un modelo generativo end-to-end para síntesis de voz. Incorpora flow matching para modelar el timing, el tono y el refinamiento acústico, y posteriormente se destila en una versión de una sola pasada para reducir el coste de inferencia. El modelo base multi-hablante se entrenó durante 180 000 pasos sobre las particiones train-clean-100 y train-clean-360 de LibriTTS-R, que suman aproximadamente 192 horas de audio. Los checkpoints del base incluyen discriminadores y estado del optimizador, lo que permite fine-tuning posterior.

El repositorio ofrece dos variantes por voz: una de una sola pasada (single pass) y otra multi-step. Según la model card, ambas voces utilizan el speaker id 592. La actualización del 17 de diciembre de 2026 no modifica los pesos entrenados, sino la forma de usar la voz: añade un preludio silencioso de 48 frames (`lead`) que se recorta después para evitar eco al inicio, y una frase oculta (`carrier`) para mejorar la dicción de líneas cortas de una a tres palabras. Estas mejoras requieren el código de inferencia actualizado (`ttsnet/live.py` del proyecto CielTTS).

## Capacidades

- Síntesis de voz en inglés a 24 kHz a partir de texto.
- Modelo base multi-hablante con mapa de hablantes (`libritts_speakers.json`).
- Dos voces preentrenadas: Hikari (single pass y multi-step) y speaker 84 de LibriTTS-R (single pass y multi-step).
- Modo single pass (una pasada, menor coste) y modo multi-step (mayor calidad).
- Mejora de líneas cortas mediante frase portadora oculta (`carrier`).
- Eliminación de eco inicial mediante preludio silencioso (`lead`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de voz para prototipos de videojuegos o personajes: la voz Hikari imita a un personaje de videojuego, por lo que puede emplearse en demos internas o pruebas de concepto, siempre que no se redistribuya.
- Investigación en síntesis de voz: el modelo base incluye discriminadores y estado del optimizador, lo que permite experimentar con fine-tuning sobre LibriTTS-R u otros corpus propios.
- Evaluación de técnicas de destilación TTS: la comparación entre variantes single pass y multi-step permite medir el compromiso entre calidad (MOS, WER) y coste computacional.
- Síntesis multi-hablante controlada: el mapa de hablantes de LibriTTS-R permite seleccionar distintas voces del corpus para pruebas de conversión o clonación controlada.
- Benchmarking de métricas TTS: el repositorio documenta WER, similitud de hablante y MOS predicho por UTMOSv2, útil como referencia para comparar pipelines propios.
- Generación de audio para pruebas de accesibilidad o locuciones internas en inglés, dado el soporte de 24 kHz y la dependencia de espeak-ng para fonemas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 600 frases no vistas, 3 tomas por frase, salida en bruto. La similitud de voz (voice match) mide la semejanza con la voz real (mayor es mejor); el MOS está predicho por UTMOSv2, no por oyentes humanos.

| Modelo | WER | Voice match | MOS | Tomas defectuosas |
|---|---|---|---|---|
| Hikari, single pass | 1,60 % | 0,725 | 2,76 | 12 % |
| Hikari, multi-step | 1,51 % | 0,718 | 2,86 | 11 % |
| Speaker 84, single pass | 1,46 % | 0,745 | 3,34 | 10 % |
| Speaker 84, multi-step | 1,37 % | 0,747 | 3,30 | 10 % |

La tabla se midió antes de las mejoras del 17 de diciembre de 2026 y antes de suavizar en 6 dB los sonidos `v/z/dh/zh`. Con las mejoras aplicadas (600 frases, 1 toma): WER 1,56 % [1,19; 1,95], voice match 0,729, MOS 2,72 y 5,6 % de líneas de una palabra erróneas (frente a aproximadamente 24 % antes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55,3 M de parámetros el modelo es muy ligero y cabe holgadamente en GPU de consumo, aunque el repositorio completo ocupa 2,4 GB en disco.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM.
- Opciones de despliegue: el repositorio usa checkpoints PyTorch (.pt) y requiere código de inferencia específico (`ttsnet/live.py` del proyecto CielTTS); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El propio repositorio incluye una comparación interna entre sus variantes (single pass frente a multi-step y Hikari frente a speaker 84), recogida en la sección de benchmarks.

## Limitaciones y advertencias

- La licencia es "other" y el autor indica explícitamente mantener el repositorio privado: la voz Hikari imita a un personaje de videojuego y no se reclaman derechos de redistribución.
- El modelo base y speaker 84 se entrenaron sobre LibriTTS-R (CC BY 4.0), lo que exige atribución.
- Solo soporta inglés.
- Los checkpoints son pickles de PyTorch: deben cargarse únicamente desde fuentes de confianza por riesgo de ejecución de código arbitrario.
- El MOS está predicho por UTMOSv2 y no por oyentes humanos, por lo que puede no reflejar la calidad percibida real.
- Las mejoras del 17 de diciembre de 2026 requieren código de inferencia actualizado; versiones antiguas ignoran la frase portadora y pueden rechazar el parámetro `lead`.
- Dependencias externas obligatorias: ELECTRA-small y espeak-ng.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni mantenimiento comunitario.
- Riesgo de alucinación o errores de pronunciación en textos fuera del dominio de entrenamiento (LibriTTS-R); no hay datos sobre sesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wisteria86/hikari-tts-models
- Proyecto CielTTS (código de inferencia): https://huggingface.co/Wisteria86/CielTTS
- Dataset de entrenamiento: https://huggingface.co/datasets/Wisteria86/hikari-tts-datasets
