# SAC-Flow/Robopainter-weight

## Resumen

Robopainter-weight es un adaptador LoRA publicado por SAC-Flow sobre el modelo base SAC-Flow/Qwen3.8-27B. Se distribuye como un conjunto de pesos PEFT en formato safetensors (2,8 GB de repositorio) y está etiquetado como resultado de un proceso de supervised fine-tuning orientado a la tarea de "robopainter", presumiblemente generación o control relacionado con pintura robótica. El repositorio tiene acceso restringido: es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

El artefacto no es un modelo completo, sino un adaptador que debe cargarse junto al checkpoint base Qwen3.8-27B mediante la librería `peft`. Por tanto, sus capacidades heredadas (contexto, idiomas, tokenizador, arquitectura interna) dependen enteramente del modelo base, del cual la información disponible en esta ficha no aporta detalles verificables más allá de su nombre y su tamaño nominal de 27B parámetros.

La relevancia de este adaptador es acotada: con 7 descargas y 0 likes en el momento de la consulta, se trata de una publicación de nicho, probablemente un experimento interno o un artefacto de investigación. La licencia Apache 2.0 facilita su reutilización, pero la falta de model card detallada, de datos de entrenamiento y de benchmarks limita seriamente su evaluación previa a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3.8-27B; arquitectura interna del base no disponible |
| Parametros totales | No disponible para el adaptador; el base se denomina 27B (cifra no verificada) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del base, sin confirmar) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors, sin GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente pesos de adaptador en formato PEFT con rango LoRA no especificado, entrenados mediante supervised fine-tuning sobre el modelo base SAC-Flow/Qwen3.8-27B. No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni hiperparámetros del ajuste (learning rate, rango, alpha, módulos objetivo). Tampoco se indica si el adaptador cubre solo capas de atención, MLP o ambas.

No hay información sobre innovaciones técnicas (decodificación especulativa, atención lineal, mezcla de expertos) atribuibles al adaptador. Cualquier característica arquitectónica relevante provendría del base Qwen3.8-27B, cuya model card no se ha proporcionado en la información disponible. El tamaño del repositorio (2,8 GB) es coherente con un adaptador de rango medio sobre un modelo de decenas de miles de millones de parámetros, pero no permite inferir el rango exacto.

## Capacidades

- Ajuste específico para la tarea "robopainter": se desconoce la definición exacta de la tarea y el formato de entrada/salida esperado.
- Generación de texto y razonamiento: presumiblemente heredados del base Qwen3.8-27B, sin verificación disponible.
- Tool calling / function calling: no confirmado para el adaptador ni para el base en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación en pintura robótica: cargar el adaptador con `peft` sobre Qwen3.8-27B para evaluar si reproduce la tarea de "robopainter" en un entorno simulado antes de integrarlo en un pipeline de control.
- Investigación reproducible de fine-tuning: usar el adaptador como referencia para estudiar cómo un SFT de bajo rango modifica el comportamiento del base en una tarea vertical concreta.
- Prototipado interno de generación de instrucciones de pintura: aprovechar el ajuste específico para producir secuencias de pasos o parámetros de pincel, validando la salida manualmente dado que no hay benchmarks.
- Base para fine-tuning adicional: al ser un adaptador LoRA Apache 2.0, puede servir como punto de partida para merges o ajustes posteriores con otros datasets de robótica.
- Evaluación comparativa de adaptadores: medir la degradación o mejora respecto al base en tareas generales (perplejidad, instrucciones) para cuantificar el olvido catastrófico del SFT.
- Docencia y demos: ilustrar el flujo completo de descarga con acceso gated, carga PEFT y inferencia con un modelo de ~27B en infraestructura de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 2,8 GB en disco; la VRAM real la determina el base de ~27B. En FP16 se estiman del orden de 54 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 27-30 GB; en 4 bits, alrededor de 15-18 GB (estimaciones orientativas, no verificadas).
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización 8 bits; RTX 4090 24 GB solo con cuantización 4 bits y contexto reducido.
- Cabe en GPU consumer: posible en RTX 4090/3090 con cuantización 4 bits del base, asumiendo que el adaptador sea compatible con el pipeline de cuantización elegido.
- Opciones de despliegue: `peft` + `transformers` para carga del adaptador; vLLM o TGI si se fusiona el adaptador en el base y se sirve el modelo resultante; llama.cpp/Ollama solo tras convertir el modelo fusionado a GGUF, ya que el adaptador PEFT no se carga directamente en esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye adaptadores comparables ni datos de rendimiento del base que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; la descarga automatizada en CI/CD fallará sin un token con permisos sobre el repositorio.
- Ausencia de model card: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación, lo que impide auditar sesgos o calidad.
- Riesgo de alucinación: inherente al modelo base; el SFT específico puede incrementarlo fuera de la distribución de la tarea "robopainter".
- Idiomas y contexto: no confirmados; no asumir soporte multilingüe ni ventanas largas sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen3.8-27B, que puede imponer condiciones adicionales.
- Compatibilidad: al ser un adaptador PEFT, no es un modelo autónomo; requiere el base exacto y una versión de `peft`/`transformers` compatible.
- Madurez: 7 descargas y 0 likes sugieren un artefacto sin validación comunitaria; no recomendable en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SAC-Flow/Robopainter-weight
- Modelo base: https://huggingface.co/SAC-Flow/Qwen3.8-27B
- Librería PEFT: https://github.com/huggingface/peft
