# rohan21s/streamtact-earshot

## Resumen

StreamTact Earshot es un modelo de clasificación de audio desarrollado por rohan21s que evalúa la calidad perceptual del habla con una puntuación de 1 a 5 sin necesidad de una grabación de referencia (métrica no intrusiva). Es una destilación de DNSMOS P.835 de Microsoft, con nuevas capas frontales y reentrenamiento adicional sobre LibriSpeech, smart-turn-data-v3.2-train, ruido MUSAN y salas de OpenSLR 28.

El modelo es extremadamente ligero: 0,75 MB en formato ONNX, lo que le permite ejecutarse en navegadores móviles mediante ONNX Runtime Web con un solo hilo. Su relevancia reside en que ofrece una alternativa 10 veces más rápida que DNSMOS P.835 (54 ms frente a 628 ms en nativo para 9 segundos de audio) manteniendo una concordancia media de 0,11 puntos en la escala de calidad global.

La entrada es una ventana fija de 144.160 muestras (9,01 s) de audio mono a 16 kHz en rango [-1, 1], y la salida son tres valores crudos que se transforman mediante polinomios cuadráticos en las puntuaciones de habla, fondo y calidad global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal destilada de DNSMOS P.835 con capas frontales nuevas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventana fija de 144.160 muestras = 9,01 s a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo puntua calidad acustica, no reconoce idioma) |
| Licencia | CC-BY-4.0 (uso comercial permitido) |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado de DNSMOS P.835 (Microsoft, CC-BY-4.0), con nuevas capas frontales y entrenamiento adicional. No se detalla en la información disponible el tipo exacto de arquitectura (convolucional, transformer, etc.) ni el número de parámetros; solo se indica que el artefacto final ocupa 0,75 MB en ONNX.

Los datos de entrenamiento adicionales son LibriSpeech, smart-turn-data-v3.2-train, ruido MUSAN (todos CC-BY-4.0) y salas de OpenSLR 28 (Apache-2.0). La entrada se fija a 144.160 muestras (9,01 s) de audio mono a 16 kHz; para clips más cortos se repite el audio hasta completar la ventana. La salida son tres valores crudos que se convierten a la escala 1-5 mediante polinomios cuadráticos específicos para habla, ruido de fondo y calidad global.

Validación: sobre 13.730 grabaciones no vistas durante el entrenamiento, la puntuación global difiere de DNSMOS P.835 en 0,11 puntos de media. En la tarea binaria "¿es audio pobre?" (global < 2,5), coincide el 95,3 % de las veces, con 354 falsos negativos sobre 3.283 grabaciones pobres y 293 falsos positivos. Los peores casos son salas con eco (0,15 puntos de diferencia) y ruido no visto en entrenamiento (0,12).

## Capacidades

- Evaluación no intrusiva de calidad del habla en escala 1-5 (habla, fondo, global).
- Detección de audio pobre (umbral global < 2,5) con 95,3 % de concordancia frente a DNSMOS P.835.
- Inferencia en navegador mediante ONNX Runtime Web (un solo hilo).
- Ejecución nativa con onnxruntime en Python y otros lenguajes.
- No requiere grabación de referencia.
- No soporta tool calling, agentes, visión, audio generativo ni capacidades multilingües; es exclusivamente un clasificador de calidad acústica.

## Casos de uso

- Monitorización de calidad en llamadas VoIP o videoconferencias: el modelo puntúa cada ventana de 9 s en 298 ms en navegador, permitiendo alertar en tiempo real sobre degradación de audio sin necesidad de referencia.
- Filtrado previo de datasets de ASR: descartar grabaciones con calidad global inferior a 2,5 antes de entrenar o evaluar sistemas de reconocimiento de voz, reduciendo coste de anotación.
- Control de calidad en plataformas de grabación de podcasts o audiolibros: detectar automáticamente episodios con ruido de fondo o reverberación excesiva antes de publicación.
- Telefonía y centros de contacto: puntuar calidad de las grabaciones almacenadas para auditar proveedores de telefonía o diagnosticar problemas de red en clientes concretos.
- Aplicaciones web progresivas (PWA) de diagnóstico de micrófono: al ejecutarse en ONNX Runtime Web con 0,75 MB, puede integrarse en una página para que el usuario compruebe su micrófono antes de una llamada.
- Selección de fuentes en pipelines de curación de datos de habla: usar la puntuación de fondo como criterio de ordenación o filtrado de candidatos en corpus multilingües (el modelo es agnóstico al idioma a nivel acústico).
- Evaluación de modelos TTS o de mejora de voz: comparar la calidad perceptual de las salidas de distintos sistemas de síntesis o denoising sin disponer de referencia limpia.

## Benchmarks y rendimiento

| Metrica | Earshot | DNSMOS P.835 |
|---|---|---|
| Tiempo para 9 s de audio, nativo, portatil de 2015 | 54 ms | 628 ms |
| Tiempo en ONNX Runtime Web, un hilo | 298 ms | 3.420 ms |
| Tamano de fichero | 0,75 MB | 1,16 MB |
| Diferencia media con DNSMOS P.835 (global, 13.730 grabaciones) | 0,11 puntos | referencia |
| Concordancia en umbral "audio pobre" (< 2,5) | 95,3 % | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo es un clasificador de calidad de audio, no un modelo de lenguaje. Tampoco se ha comparado con valoraciones de oyentes humanos.

## Requisitos de hardware

- Inferencia nativa: CPU de portátil de 2015 ejecuta 9 s de audio en 54 ms; no requiere GPU.
- Inferencia en navegador: 298 ms por ventana de 9 s en ONNX Runtime Web con un solo hilo; viable en móviles actuales.
- VRAM: no aplica; el modelo corre en CPU y ocupa 0,75 MB en disco.
- GPU recomendadas: ninguna en particular; cualquier GPU acelera onnxruntime si está disponible, pero no es necesaria.
- Cabe en cualquier dispositivo consumer: móvil, Raspberry Pi, navegador.
- Opciones de despliegue: onnxruntime (Python, C++, etc.) y onnxruntime-web (navegador); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque son stacks de modelos de lenguaje.
- Latencia y throughput: 54 ms nativo / 298 ms en navegador para 9,01 s de audio (medido en portátil de 2015); no se documentan más valores.

## Comparativa con modelos similares

| Modelo | Tamano | Tiempo (9 s, nativo) | Tiempo (navegador, 1 hilo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreamTact Earshot | 0,75 MB | 54 ms | 298 ms | CC-BY-4.0 | ONNX, ONNX Runtime Web |
| DNSMOS P.835 | 1,16 MB | 628 ms | 3.420 ms | CC-BY-4.0 | Microsoft, referencia |

No se dispone de datos en la informacion proporcionada sobre otras alternativas (NISQA, TorchAudio SQUIM, UTMOS); no disponible.

## Limitaciones y advertencias

- La puntuación es una aproximación a DNSMOS P.835, no a oyentes humanos; no se ha validado contra juicios humanos.
- Peor rendimiento en salas con reverberación (0,15 puntos de diferencia) y con ruido no visto en entrenamiento (0,12).
- En detección binaria de audio pobre comete 354 falsos negativos sobre 3.283 grabaciones pobres y 293 falsos positivos; no es fiable para umbrales estrictos sin calibración.
- Ventana fija de 9,01 s: clips más largos deben trocearse en ventanas; clips más cortos se repiten, lo que puede sesgar la puntuación en audios muy cortos.
- Frecuencia de muestreo obligatoria 16 kHz mono en rango [-1, 1]; cualquier otra configuración requiere remuestreo y normalización previos.
- El modelo es agnóstico al idioma a nivel acústico pero mide calidad en grabaciones de habla; no está pensado para música u otras señales.
- Licencia CC-BY-4.0: uso comercial permitido, pero requiere atribución a rohan21s y a los componentes originales (DNSMOS P.835 de Microsoft, LibriSpeech, smart-turn-data-v3.2-train, MUSAN, OpenSLR 28).
- Repo con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/rohan21s/streamtact-earshot
- Repositorio GitHub: https://github.com/ron2111/streamtact
- Demo web: https://streamtact.vercel.app
- Informe de destilacion: https://github.com/ron2111/streamtact/blob/main/reports/distilled_students.md
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
