# tetiai/euphon-vad-r-coreml

## Resumen

Euphon VAD-R para Core ML es la conversión a Core ML del modelo Euphon VAD-R (versión 1.1.1), desarrollado por TetiAI S.r.l. (Milán, Italia). Se trata de un detector de actividad de voz (VAD) especializado en gestión de turnos para agentes de voz: no solo detecta si el usuario habla, sino también si ha terminado su turno (end-of-turn), si una superposición de voz constituye una interrupción real (barge-in) y si encaja una reacción breve (backchannel). El modelo procesa audio en ventanas de 20 ms y devuelve cuatro probabilidades independientes más una salida auxiliar de paralingüística.

La relevancia de esta versión reside en su empaquetado para el ecosistema Apple: está pensada para iOS 17 y macOS 14 o posteriores, con pesos idénticos al modelo original y diferencias de salida mínimas (0,004 en int8 y por debajo de 0,000001 en float32 frente al ONNX fp32 de referencia). El paquete int8 ocupa 8,1 MB y tarda 6,1 ms por cada 20 ms de audio en Apple silicon, lo que permite ejecución en tiempo real en dispositivos móviles sin depender de la nube.

La ficha describe la variante Core ML; los resultados, limitaciones y datos de entrenamiento completos se remiten a la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con estado recurrente (ring buffer de 249 slots y memoria de 3x64); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 40 ms por paso (640 muestras a 16 kHz por canal); estado recurrente con ring buffer de 249 frames |
| Tipos de cuantizacion | int8 (8,1 MB) y float32 (26,5 MB) |
| Idiomas soportados | Multilingüe (el modelo es acústico, no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo base Euphon VAD-R es un detector de actividad de voz con estado que opera sobre dos canales de audio simultáneos: el micrófono del usuario (tras cancelación de eco) y lo que el agente está reproduciendo. En cada paso de 20 ms recibe 320 muestras de 16 kHz por canal y mantiene un estado explícito compuesto por un ring buffer de 40 × 4 × 249 × 64 (cache), un vector de edades de 249 posiciones (age) y una memoria de 1 × 3 × 64. Tras cada llamada, el runtime escribe el nuevo kv (40 × 4 × 1 × 64) en el slot correspondiente, incrementa las edades y actualiza la memoria. Esta gestión de estado la realiza el llamador, no el modelo, lo que permite integrarlo en pipelines de streaming sin recomputar el histórico.

La conversión a Core ML conserva los pesos y las salidas del original: la diferencia máxima en probabilidades es de 0,004 para int8 y por debajo de 0,000001 para float32, medidas sobre 12 s de audio de prueba en macOS 15 con Apple silicon. No se detallan en la información disponible el número de tokens de audio de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO; esos datos están en la model card del modelo base.

## Capacidades

- Detección de actividad de voz (VAD): probabilidad de que el usuario esté hablando en cada ventana de 20 ms.
- Detección de fin de turno (end-of-turn): probabilidad de que el usuario haya terminado; la regla recomendada es umbral 0,35 tras 600 ms de silencio.
- Detección de interrupción real (barge-in): cuando ambos hablan, probabilidad de que sea una interrupción legítima; umbral 0,70 durante 200 ms.
- Detección de backchannel: probabilidad de que encaje una reacción breve del agente; umbral 0,40.
- Salida paralingüística (`para`): risa, voz elevada, susurro y pausa llena.
- Procesamiento en streaming con estado recurrente gestionado por el llamador.
- Ejecución local en iOS 17+ y macOS 14+ mediante Core ML, sin conexión a red.
- Independencia del idioma: al ser un modelo acústico, funciona con audio multilingüe.

## Casos de uso

- Agentes de voz en iOS y macOS: el modelo permite que una app nativa detecte cuándo el usuario empieza y termina de hablar sin enviar audio a la nube, con 6,1 ms de latencia por ventana de 20 ms en Apple silicon.
- Gestión de turnos en asistentes conversacionales: combinando `vad` y `eot` con los umbrales recomendados (0,35 tras 600 ms de silencio) se evita que el agente responda antes de que el usuario acabe, reduciendo cortes prematuros.
- Detección de barge-in en llamadas con TTS: al comparar el audio del usuario con el del agente y aplicar el umbral 0,70 durante 200 ms, el sistema distingue una interrupción real de un ruido o una superposición accidental y decide si debe callar al agente.
- Backchannel en conversaciones naturales: con el umbral 0,40 el agente puede emitir breves confirmaciones ("ajá", "entiendo") en los momentos adecuados sin interrumpir el turno del usuario.
- Filtrado de silencio en pipelines de ASR: usar `vad` como puerta de entrada reduce el consumo de transcripción enviando solo segmentos con voz, útil en apps de dictado o grabación en dispositivos móviles.
- Análisis paralingüístico en atención al cliente: la salida `para` (risa, voz elevada, susurro) permite marcar segmentos de interés para revisión posterior o para adaptar el tono del agente.
- Integración en apps de accesibilidad: detección local de voz y fin de turno para interfaces controladas por voz en dispositivos Apple sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de la conversión Core ML:

| Metrica | int8 | float32 |
|---|---|---|
| Tamano del paquete | 8,1 MB | 26,5 MB |
| Tiempo por 20 ms de audio | 6,1 ms | 6,2 ms |
| Diferencia maxima frente al original (fp32 ONNX) | 0,004 | < 0,000001 |

Medido con Core ML en macOS 15 (máquina virtual Apple silicon) sobre 12 s de audio de prueba de dos canales. El script `verify.py` del repositorio reproduce la prueba en un Mac.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU dedicada; el modelo corre en el Neural Engine o en CPU/GPU de Apple silicon. El paquete int8 ocupa 8,1 MB y el float32 26,5 MB, por lo que el estado recurrente (ring buffer de 40 × 4 × 249 × 64 más memoria) es el principal consumidor de memoria en tiempo de ejecución.
- GPU recomendadas: cualquier chip Apple silicon (M1 o posterior) o iPhone/iPad compatibles con iOS 17; no se ha publicado medición en hardware Intel ni en GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en cualquier dispositivo Apple con iOS 17 o macOS 14; el modelo está pensado para ejecución en el dispositivo.
- Opciones de despliegue: Core ML en Xcode (Swift) y el paquete Python `euphon_vadr_coreml` para macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 6,1 ms por cada 20 ms de audio en int8 y 6,2 ms en float32, medido en Apple silicon; esto deja margen para tiempo real en un solo hilo.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos VAD en la información disponible. Como referencia de categoría, los VAD clásicos (Silero VAD, WebRTC VAD) ofrecen únicamente detección de voz, mientras que Euphon VAD-R añade end-of-turn, barge-in, backchannel y paralingüística; no obstante, no hay datos de rendimiento comparativo en la información proporcionada para cuantificar la diferencia.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para Core ML (iOS 17+, macOS 14+); no es directamente usable en Linux, Windows ni servidores con GPU NVIDIA sin reconvertir desde el modelo base.
- La gestión del estado recurrente (cache, age, memory) recae en el llamador; un error en la actualización del ring buffer o en el contador de edades degrada las salidas sin aviso.
- Los umbrales recomendados (0,35 para end-of-turn, 0,70 para barge-in, 0,40 para backchannel) son valores de la model card y pueden requerir ajuste según el dominio y el nivel de ruido.
- El modelo es acústico y multilingüe, pero no se han publicado evaluaciones por idioma; el rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible.
- Riesgo de falsos positivos en entornos con ruido de fondo, música o voces de terceros; no se detallan en la información disponible las métricas de error en esos escenarios.
- La salida `para` (risa, voz elevada, susurro, pausa llena) es auxiliar y no se especifica su fiabilidad ni sus umbrales recomendados.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; se recomienda citar el informe técnico (DOI 10.5281/zenodo.25344354).
- Los datos de entrenamiento, sesgos y limitaciones detalladas están en la model card del modelo base y no se reproducen aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetiai/euphon-vad-r-coreml
- Modelo base: https://huggingface.co/tetiai/euphon-vad-r
- Reglas de decisión (logic.py): https://huggingface.co/tetiai/euphon-vad-r/blob/main/runtime/euphon_vadr/logic.py
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.25344354
