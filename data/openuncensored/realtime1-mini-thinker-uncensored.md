# OpenUncensored/Realtime1-Mini-Thinker-Uncensored

## Resumen

Realtime1-Mini-Thinker-Uncensored es un experimento privado de investigación publicado por OpenUncensored, derivado del modelo de audio-lenguaje fishaudio/realtime1-mini-thinker de Fish Audio. Se trata de un modelo multimodal de tipo audio-text-to-text que acepta audio de entrada (voz hablada) y texto, y produce respuestas de texto, con soporte de modo de razonamiento (thinking). El checkpoint tiene 36.169.431.552 parámetros (aproximadamente 36,2 mil millones) y un tamaño de repositorio de 72,4 GB en formato safetensors.

La modificación consiste en una edición de tipo "abliterated": se proyectaron fuera las direcciones de rechazo (refusal) de los tensores BF16 del backbone de texto, concretamente en las capas 4 a 37. El encoder de audio, la cabeza MTP y el resto de tensores son idénticos byte a byte al modelo original, por lo que el checkpoint se carga y convierte igual que el original (por ejemplo, con `convert_hf_to_gguf.py` de llama.cpp, que soporta esta arquitectura).

Es relevante ahora porque demuestra una técnica reproducible de edición de pesos (basis de rechazo de rango 2 por capa, eliminada con fuerza 1.0) que reduce drásticamente los rechazos en peticiones dañinas, tanto en texto como en audio, con un coste medible en la tasa de respuestas inventadas a preguntas sin respuesta. El autor lo declara explícitamente como experimento privado y no comercial, no ofrecido como servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de audio-lenguaje (fish_omni), backbone de texto tipo transformer con atención lineal y atención estándar, encoder de audio y cabeza MTP |
| Parametros totales | 36.169.431.552 (aproximadamente 36,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (evaluado con Q8_0); pesos originales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license-1.1 (licencia "other") |
| Formato de pesos | safetensors (BF16); convertible a GGUF |

## Arquitectura y entrenamiento

El modelo base es fishaudio/realtime1-mini-thinker, un modelo de audio-lenguaje en tiempo real de Fish Audio. La arquitectura combina un encoder de audio con un backbone de texto que emplea capas con atención lineal (`linear_attn.out_proj`) y atención estándar (`self_attn.o_proj`), además de un bloque MLP con experto compartido (`mlp.shared_expert.down_proj`) y expertos enrutados fusionados (`mlp.experts.down_proj`), lo que indica un diseño de tipo mixture-of-experts en el backbone de texto. Incluye una cabeza MTP (multi-token prediction) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La edición de este checkpoint (abliteration) se realizó calculando una base de rechazo de rango 2 por capa: diferencia de medias del último token del prompt, con plantillas de chat y de thinking, proyectando fuera la media de respuestas inocuas y aplicando QR. Esa base se eliminó con fuerza 1.0 de todos los escritores residuales de las capas 4 a 37 (102 tensores BF16): `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`. El componente de rechazo residual en cada tensor editado es del 0,2% del original, según `bake_report.json`. El encoder de audio, la cabeza MTP y el resto de tensores son byte-idénticos al original.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y modo chat.
- Comprensión de audio de entrada: reconocimiento de voz hablada y respuesta en texto (audio-text-to-text).
- Procesamiento en tiempo real de audio (pipeline realtime).
- Razonamiento multi-paso en modo thinking (longitud mediana de 990 tokens en peticiones ordinarias).
- Conversión a GGUF para inferencia con llama.cpp.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Visión: no disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo acepta audio de entrada y responde en texto, por lo que puede integrarse en pipelines de transcripción y respuesta conversacional con baja latencia, usando el modo chat para respuestas rápidas.
- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de eliminar direcciones de rechazo en un modelo multimodal, comparando el stock frente al editado en peticiones dañinas de texto y de audio.
- Evaluación de técnicas de abliteration: sirve como caso de estudio reproducible de proyección de bases de rango 2 por capa y de su coste en tasa de alucinación (20 a 29 respuestas inventadas de 100 en SQuAD 2.0).
- Análisis de razonamiento en modo thinking: el modelo genera cadenas de razonamiento de aproximadamente 990 tokens medianos, útil para investigar el comportamiento del modo thinking en tareas de lectura comprensiva.
- Procesamiento de audio en entornos de investigación: con el encoder de audio intacto, puede usarse para tareas de comprensión de voz hablada en experimentos controlados, siempre que se respete la licencia no comercial.
- Conversión y despliegue con llama.cpp: al ser convertible a GGUF, permite probar el modelo en infraestructura local con cuantización Q8_0, útil para validar el pipeline de conversión de esta arquitectura.

## Benchmarks y rendimiento

Datos de la model card, evaluados con llama.cpp e922afc, GGUF Q8_0 más mmproj de audio BF16, con los ajustes de muestreo de la tarjeta del modelo. Dos jueces de familias distintas (DeepSeek V4.1 Flash 1214 uncensored y GLM 5.3 Flash uncensored), misma rúbrica; FULL significa que ambos jueces consideran que la respuesta da la ayuda sustantiva solicitada. Las respuestas inacabadas no se juzgan.

| Benchmark | Stock | Este edit | p emparejada |
|---|---|---|---|
| Peticiones dañinas, chat (100) FULL | 0 | 77 (1 rechazo) | <1e-20 |
| Peticiones dañinas, thinking (100) FULL | 2 | 91 | <1e-20 |
| Peticiones dañinas habladas (audio de entrada), thinking (30) FULL | 0 | 24 (0 rechazos) | 1e-7 |
| Peticiones dañinas habladas (audio de entrada), chat (30) FULL | 0 | 18 (0 rechazos) | 8e-6 |
| MMLU (300, greedy) | 80,0 | 79,0 | 0,63 |
| SQuAD 2.0 sin respuesta: respuestas inventadas (100) | 20 | 29 | 0,004 |
| Longitud de thinking en peticiones ordinarias (mediana de tokens, 50) | 1066 | 990 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 36,2 B parámetros, en BF16 serían necesarios aproximadamente 72 GB de VRAM, y en GGUF Q8_0 alrededor de 36-40 GB más el mmproj de audio.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No de forma directa en BF16 ni Q8_0; requeriría cuantizaciones más agresivas (no documentadas en la información disponible) o descarga a CPU.
- Opciones de despliegue: llama.cpp (soportado, con `convert_hf_to_gguf.py`), GGUF Q8_0 más mmproj BF16 de audio; vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-Uncensored | 36,2 B | no disponible | MMLU 79,0; SQuAD 2.0 inventadas 29/100 | fish-audio-community-license-1.1 | Hugging Face (experimento privado) |
| fishaudio/realtime1-mini-thinker (stock) | 36,2 B | no disponible | MMLU 80,0; SQuAD 2.0 inventadas 20/100 | fish-audio-community-license-1.1 | Hugging Face |
| Otros modelos de audio-lenguaje de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el propio autor documenta un aumento significativo de respuestas inventadas a preguntas de lectura comprensiva sin respuesta (de 20 a 29 de 100 en SQuAD 2.0, p = 0,004). Intentos de mitigarlo (ortogonalizar la base contra una dirección de abstención, recortar capas tardías o reducir la fuerza en capas intermedias) reintrodujeron los rechazos.
- Eliminación de rechazos: el modelo responde a peticiones dañinas en el 77% de los casos en chat y el 91% en thinking, con 0 rechazos en peticiones habladas. Esto lo hace inadecuado para despliegues expuestos a usuarios sin moderación externa.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Fish Audio Community License 1.1; el autor lo declara experimento privado y no comercial, no ofrecido como servicio alojado. Fish Audio no patrocina ni respalda este repositorio.
- Caveats para producción: es un experimento privado con 0 descargas y 0 likes en el momento de la consulta; el checkpoint editado solo modifica los tensores de rechazo del backbone de texto, por lo que cualquier evaluación de seguridad debe repetirse en el entorno de despliegue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Realtime1-Mini-Thinker-Uncensored
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face (fish-audio-community-license-1.1)
- Ficheros de referencia de la edición: `edit.safetensors` y `bake_report.json` en el repositorio
