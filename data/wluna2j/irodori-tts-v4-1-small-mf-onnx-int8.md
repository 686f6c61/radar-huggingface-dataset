# wluna2j/irodori-tts-v4-1-small-mf-onnx-int8

## Resumen

Irodori-TTS v4.1 Small (MeanFlow) en formato ONNX int8 es una exportación cuantizada del modelo de síntesis de voz japonés Aratako/Irodori-TTS-v4.1-Small-MF, publicada por el usuario wluna2j. El paquete contiene únicamente los grafos ONNX necesarios para la inferencia de texto a voz (sin el codificador de audio de referencia) y está pensado para ejecutarse con ONNX Runtime sobre CPU usando NumPy y la librería `tokenizers`, sin dependencia de PyTorch.

El modelo genera audio mono de 24 kHz a partir de texto en japonés mediante un transformer de difusión con formulación MeanFlow, que reduce la generación a cuatro pasos de integración. La cuantización int8 afecta al codificador de texto y al paso del DiT, mientras que el decodificador de audio permanece en float32. El repositorio ocupa 1,2 GB e incluye cuatro estados de hablante precalculados (dos voces femeninas y dos masculinas).

Su relevancia radica en que permite desplegar TTS japonés en entornos sin GPU y sin stack de PyTorch, con un grafo de inferencia explícito y reproducible a una revisión fija del export original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con formulacion MeanFlow; codificador de texto/caption compartido, predictor de duracion, proyector de contexto KV y decodificador de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por pasada; textos mas largos se dividen por finales de frase |
| Tipos de cuantizacion | int8 en `text_encoder_int8.onnx` y `dit_step_int8.onnx`; float32 en `duration.onnx`, `context_kv.onnx` y `fast_decoder_24k.onnx` |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos); estados de hablante en NPZ; tokenizer en JSON |

## Arquitectura y entrenamiento

El pipeline se compone de cinco grafos ONNX encadenados. `text_encoder_int8.onnx` produce estados de texto y de caption de dimensión 512; `duration.onnx` predice el número de frames latentes a 25 frames por segundo; `context_kv.onnx` proyecta texto, hablante y caption a claves y valores por capa para 12 capas con 20 cabezas de dimensión 64; `dit_step_int8.onnx` ejecuta un paso MeanFlow del transformer de difusión sobre latentes de dimensión 32; y `fast_decoder_24k.onnx` convierte los frames latentes en forma de onda a 24 kHz con 960 muestras por frame.

La generación utiliza cuatro pasos de integración con schedule lineal `t = 1, 0.75, 0.5, 0.25, 0` partiendo de ruido gaussiano, aplicando `x <- x + v_pred * (t_next - t)`. Antes de decodificar se recorta la cola cuando el latente se aplana (ventana de 20 frames con desviación estándar inferior a 0,05 y magnitud media inferior a 0,1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

Los cuatro estados de hablante incluidos (`female_1`, `female_2`, `male_1`, `male_2`) se obtuvieron ejecutando el codificador de hablante del modelo sobre latentes generados por el propio modelo a partir de texto y una descripción breve de voz; no se usó ninguna grabación de persona real.

## Capacidades

- Síntesis de voz en japonés a 24 kHz mono a partir de texto.
- Control de voz mediante cuatro estados de hablante precalculados; sin hablante, la voz varía con la semilla aleatoria y el texto.
- Condicionamiento opcional por descripción de voz mediante la sintaxis `Voice: <descripcion>`, que activa la entrada de caption.
- Control de duración mediante el predictor de frames (`expm1(log_frames)`), con un mínimo de 25 frames.
- Inferencia en CPU con ONNX Runtime, sin PyTorch, usando NumPy y `tokenizers`.
- Procesado de textos largos mediante división por frases al superar los 256 tokens.
- No incluye codificador de audio de referencia ni clonación de voz a partir de grabaciones.
- No soporta otros idiomas distintos del japonés.
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en el servidor sin GPU: el paquete ONNX int8 se ejecuta con ONNX Runtime sobre CPU, lo que permite integrar TTS japonés en contenedores ligeros sin instalar PyTorch.
- Lectura de textos largos en japonés: la división por finales de frase al superar 256 tokens permite narrar artículos o documentación por fragmentos concatenando el audio resultante.
- Generación de audiolibros y contenido narrado: los cuatro estados de hablante permiten alternar voces femeninas y masculinas de forma determinista entre capítulos.
- Sistemas de aviso y megafonía en japonés: la latencia reducida de cuatro pasos de difusión y la salida a 24 kHz encajan en la generación de mensajes cortos predefinidos.
- Prototipado de asistentes conversacionales en japonés: el condicionamiento por caption (`Voice: <descripcion>`) permite ajustar el timbre sin grabar locuciones.
- Evaluación reproducible de TTS: al fijar los grafos a una revisión concreta del export original y documentar las interfaces de cada grafo, el paquete sirve como referencia para comparar cuantizaciones o motores de ejecución.
- Integración en aplicaciones de escritorio o edge: el formato ONNX y la ausencia de dependencias de PyTorch facilitan el despliegue en equipos sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,2 GB en disco y la inferencia está diseñada para ejecutarse en CPU con ONNX Runtime, por lo que no requiere GPU.
- GPU recomendadas: no aplica para el flujo previsto; cualquier GPU compatible con ONNX Runtime podría ejecutar los grafos, pero no se documenta.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con más de 1,2 GB de memoria libre, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (CPU) con NumPy y `tokenizers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la generación requiere una pasada del codificador de texto, una de `duration.onnx`, una de `context_kv.onnx`, cuatro de `dit_step_int8.onnx` y una del decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wluna2j/irodori-tts-v4-1-small-mf-onnx-int8 | no disponible | 256 tokens | ONNX int8/float32 | MIT | Hugging Face |
| Aratako/Irodori-TTS-v4.1-Small-MF | no disponible | no disponible | no disponible | MIT (segun model card del export) | Hugging Face |
| Ryoppi/Irodori-TTS-v4.1-Small-MF-ONNX-int8 | no disponible | 256 tokens | ONNX int8 | MIT (segun model card del export) | Hugging Face |

El paquete de wluna2j contiene copias sin modificar de los grafos del export de Ryoppi a una revisión fija (`c4c1c3731c59b46bf76ea4d33f2e05fcc37c3c52`), con la diferencia de que incluye únicamente los grafos necesarios para TTS, omite el codificador de audio de referencia y añade los textos de licencia y el archivo NOTICE.

## Limitaciones y advertencias

- Solo admite japonés; cualquier texto en otro idioma no está soportado.
- El límite de 256 tokens por pasada obliga a segmentar textos largos, lo que puede introducir discontinuidades prosódicas en las uniones.
- El audio generado no lleva marca de agua, por lo que no es trazable.
- La model card del modelo original solicita no usar el modelo para suplantar a personas sin consentimiento ni para generar voz sintética engañosa, y advierte de que las voces generadas pueden parecerse accidentalmente a una persona real.
- Sin estado de hablante, la voz cambia con la semilla y el texto, lo que complica la consistencia entre invocaciones.
- No se incluye el codificador de audio de referencia, por lo que no es posible clonar voces a partir de grabaciones con este paquete.
- La cuantización int8 en el codificador de texto y en el paso del DiT puede degradar la calidad respecto al modelo en precisión completa; no se han publicado mediciones al respecto.
- Licencia MIT: permite uso comercial con atribución, pero deben conservarse `LICENSE`, `licenses/` y `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/wluna2j/irodori-tts-v4-1-small-mf-onnx-int8
- Export ONNX original: https://huggingface.co/Ryoppi/Irodori-TTS-v4.1-Small-MF-ONNX-int8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
