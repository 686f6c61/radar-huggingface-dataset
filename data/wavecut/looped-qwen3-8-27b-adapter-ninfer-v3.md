# WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-27B-Adapter-NInfer-v3 es un adaptador LoRA de bajo rango (251.566.080 bytes, 0.23 GiB) publicado por WaveCut que convierte un artefacto base Qwen/Qwen3.8-27B en un transformer con profundidad recurrente: las capas 24 a 39 se ejecutan tres veces por token, realimentando la salida de una pasada en la siguiente y aplicando actualizaciones de bajo rango a las proyecciones del núcleo. El adaptador procede del release v3.1.2 de Jason Titus (sliderforthewin/Looped-Qwen3.8-27B, checkpoint `v3.1/ckpt_200`, 62,85 M de parámetros FP32) y se distribuye como overlay específico para NInfer-all, el fork de iamwavecut del motor de inferencia NInfer.

Su relevancia es doble: por un lado demuestra cómo extender el cómputo efectivo de un modelo de 27B sin aumentar el número de parámetros almacenados, aumentando la profundidad lógica mediante reciclado de capas; por otro, la técnica LoopCD-Hidden (arXiv:2610.02185) extrapola la última pasada a partir de la anterior con un factor omega de 0,15, reduciendo el coste por token frente a ejecutar pasadas adicionales. El adaptador no contiene pesos base ni tokenizador y solo es legible por NInfer-all 2026-11-30.2 o posterior.

Es un artefacto altamente especializado: su interés práctico se limita a entornos que ya dispongan de un artefacto Qwen3.8-27B en formato NInfer-all con la misma geometría (por ejemplo, las variantes int4/int5 oficiales, GSQ-RCO IQ3_S o las versiones ternarias Bonsai 2.5 publicadas por el mismo autor), y no es utilizable con vLLM, llama.cpp, Ollama ni TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA con profundidad recurrente sobre Qwen3.8-27B (transformer híbrido con Gated DeltaNet y atención); las capas 24-39 se ejecutan 3 veces por token |
| Parametros totales | Adaptador: 62,85 M FP32 (689 tensores); el modelo completo hereda los parámetros del Qwen3.8-27B base (no disponible en la información) |
| Parametros activos | No es un MoE en sentido estricto; no disponible para el modelo completo |
| Longitud de contexto | No disponible (hereda la del Qwen3.8-27B base, no especificada) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32 sin cuantizar; el artefacto base debe proporcionarse en formatos NInfer-all (groupwise-int Q4/Q5, GGUF IQ3_S, PTQ1_0, PQ2_0/t2_g128_fp16, no disponible para el adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (251.566.080 bytes, SHA-256 `8a0b891759ada19ae0b186b1e7fceac72c62e9cca91fc01c33cd7ba8c150b81a`); conversión desde safetensors vía `tools.convert` |

## Arquitectura y entrenamiento

El adaptador instrumenta el núcleo del modelo base en las capas 24 a 39: reentra el estado residual de la pasada anterior y suma a cada proyección actualizaciones LoRA de rango 16 (alpha 32) con compuerta según el número de pasada. Las proyecciones afectadas son `qkv`, `a`, `b` y salida del bloque Gated DeltaNet, `q`, `k`, `v` y salida de la atención, y `up` y `down` del MLP. Además, incorpora mezcladores de entrada y de mezcla entre pasadas de rango 128 y actualizaciones de rango 16 sin compuerta en las capas 40 a 51 (las posteriores al núcleo). Por defecto se ejecutan tres pasadas y se aplica LoopCD-Hidden con omega 0,15 frente a la pasada anterior, una técnica de extrapolación que produce la salida final sin necesidad de completar la última pasada explícitamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el procedimiento (SFT, RLHF o DPO) ni el tiempo de cómputo empleado en el adaptador. La model card remite al artículo arXiv:2610.02185 para el detalle matemático de LoopCD-Hidden y al documento `docs/looped-qwen.md` del repositorio NInfer-all para las opciones y mediciones. El peso publicado conserva los valores originales del checkpoint `v3.1/ckpt_200` sin remezclas ni conversiones numéricas.

## Capacidades

- Generación de texto y razonamiento con mayor profundidad de cómputo por token mediante el reciclado de las capas 24-39.
- Preserva las capacidades del Qwen3.8-27B subyacente: generación de texto, razonamiento y código; no se detallan habilidades específicas en la model card.
- Mantiene la torre de visión, el tokenizador, la cabeza MTP (predicción de múltiples tokens) y los drafter (DFlash2, cabeza de propuesta) del artefacto base.
- Compatible con decodificación especulativa cuando el artefacto base incluye las cabezas MTP y los drafter correspondientes.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en profundidad recurrente: reproducción y estudio de arquitecturas looped transformer sobre un modelo de 27B, aplicando el adaptador sobre un artefacto Qwen3.8-27B en NInfer-all y variando el número de pasadas y el factor omega de LoopCD-Hidden para caracterizar la relación entre pasadas y pérdida/calidad.
- Razonamiento intensivo por token en cargas de inferencia autoconsultadas: modelos con fase de razonamiento donde cada token requiere cómputo extra; las tres pasadas por token pueden mejorar el rendimiento en tareas de razonamiento a cambio de mayor latencia, aunque no hay benchmarks publicados que lo confirmen.
- Evaluación de韬 técnicas de extrapolación de pasadas: LoopCD-Hidden con omega 0,15 permite comparar salidas con 2 pasadas + extrapolación frente a 3 pasadas explícitas, útil para analizar el compromiso latencia/calidad.
- Experimentos con cuantización extrema: el ecosistema de artefactos base del mismo autor incluye variantes ternarias (PTQ1_0, PQ2_0) e IQ3_S; el adaptador puede superponerse a estas para estudiar si la profundidad recurrente compensa la pérdida por cuantización.
- Investigación sobre reutilización de parámetros: análisis de cuánto trabajo efectivo aporta una capa repetida frente a una capa adicional, con resultados comparables entre modelos base.
- Despliegue experimental en contenedor CUDA: empleando la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal/Volta) y la opción `--loop-adapter`, para reproducir exactamente la configuración validada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: 0,23 GiB en disco (251.566.080 bytes), insignificante frente a los pesos base; los requisitos reales de VRAM los determina el artefacto Qwen3.8-27B base, cuyo tamaño en memoria no está disponible en la información proporcionada.
- GPU recomendadas: no disponibles. El único requisito documentado es CUDA, con imagen CUDA 13.4 para GPUs modernas y CUDA 12.9 para Pascal y Volta; no hay indicación de GPU concretas (A100, H100, RTX 4090, etc.).
- Inferencia en GPU de consumo: no disponible; depende del tamaño del artefacto base, no del adaptador.
- Opciones de despliegue: exclusivamente NInfer-all 2026-11-30.2 o posterior (rama `master` de iamwavecut/ninfer-all), cargando el adaptador con `--loop-adapter` sobre un artefacto base de la misma geometría. NInfer estándar y versiones anteriores no leen el archivo.
- Latencia y throughput: no disponibles; el diseño implica tres pasadas de las capas 24-39 por token, lo que incrementa el coste por token respecto al modelo base, pero no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-Adapter-NInfer-v3 (este) | Adaptador: 62,85 M FP32; base Qwen3.8-27B | No disponible | No disponible | MIT | Hugging Face, solo NInfer-all >= 2026-11-30.2 |
| Looped-Qwen3.8-27B (sliderforthewin) | Checkpoint completo v3.1.2; 62,85 M en el adaptador `ckpt_200` | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3.8-27B (neroued, groupwise-int Q4/Q5, NInfer) | 27B nominales (no disponible el detalle) | No disponible | No disponible | No disponible | Hugging Face, NInfer |
| Qwen3.8-27B GSQ-RCO IQ3_S (WaveCut, NInfer-all) | 27B nominales (no disponible el detalle) | No disponible | No disponible | No disponible | Hugging Face, NInfer-all |
| Ternary Bonsai 2.5 27B PTQ1_0 / PQ2_0 (WaveCut, NInfer-all) | 27B nominales en formato ternario | No disponible | No disponible | No disponible | Hugging Face, NInfer-all |

La comparación cuantitativa de rendimiento no es posible con la información disponible; los artefactos de la tabla son, respectivamente, el entrenamiento y los distintos artefactos base con los que el adaptador puede combinarse.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el adaptador solo funciona con NInfer-all `master` (versión 2026-11-30.2 o posterior). No es compatible con vLLM, llama.cpp, Ollama, TGI ni con NInfer estándar.
- No es un modelo autónomo: no contiene pesos base ni tokenizador; sin un artefacto Qwen3.8-27B de la misma geometría no se puede cargar. Los artefactos soportados se enumeran en la model card (Qwen38-27B-NInfer oficial, GSQ-RCO IQ3_S, Ternary Bonsai 2.5 PTQ1_0 y PQ2_0, Ternary Bonsai 2 27B).
- Riesgo de alucinación: no cuantificado en la información; heredado del base Qwen3.8-27B.
- Sesgos conocidos: no disponibles.
- Idiomas: no disponibles; no se garantiza el rendimiento en español.
- Coste computacional superior: tres pasadas por token sobre las capas 24-39 más la extrapolación LoopCD-Hidden, con impacto en latencia no medido.
- Licencia MIT del adaptador, pero los derechos de uso comercial de los pesos base dependen de sus respectivas licencias, no incluidas en la información.
- Reproducibilidad: el hash SHA-256 del `.ninfer` está publicado, pero no se documenta la licencia del entrenamiento de origen al margen del MIT.
- Mantenimiento: la model card solicita patrocinio para costear las GPU; es un proyecto de autor único sin respaldo empresarial, lo que supone riesgo de continuidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de origen del adaptador: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de la técnica: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Artículo LoopCD-Hidden: https://arxiv.org/abs/2610.02185
- Artefacto base oficial: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Base Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Base Ternary Bonsai 2.5 27B PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Base Ternary Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Contacto del autor: https://selit.ski/#contact
