# WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-27B-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) para el modelo Qwen3.8-27B, publicado por el usuario WaveCut en Hugging Face. No se trata de un modelo completo, sino de un overlay de 62,85 millones de parámetros en FP32 que se acopla en tiempo de arranque a un artefacto base de Qwen3.8-27B de la misma geometría mediante la herramienta NInfer-all. Su función es convertir un transformer convencional en un transformer recurrente en profundidad: las capas centrales 24-39 se ejecutan tres veces por token, reentrando cada pasada desde el estado que dejó la anterior y aplicando actualizaciones de bajo rango a sus proyecciones.

El adaptador implementa la técnica LoopCD-Hidden descrita en el paper arXiv:2610.02185, que extrapola la última pasada a partir de la anterior con un peso omega de 0,15 por defecto. Está pensado para escenarios de razonamiento intensivo, donde el cómputo adicional por token se traduce en mayor capacidad de inferencia lógica y matemática. El autor original del adaptador es Jason Titus (release v3.1.2, checkpoint 200), y WaveCut lo empaqueta como overlay para la rama `master` de NInfer-all.

El modelo base Qwen3.8-27B es un transformer denso de 27 mil millones de parámetros con arquitectura híbrida que combina capas de atención con Gated DeltaNet (una forma de atención lineal con estado recurrente). El adaptador preserva la torre de visión, el tokenizador, la cabeza MTP (multi-token prediction) y los drafters del modelo base, por lo que sin `--loop-adapter` el artefacto se comporta exactamente como el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas híbridas de atención y Gated DeltaNet, modificado con bucle recurrente en profundidad (capas 24-39 ejecutadas 3 veces por token) y LoopCD-Hidden |
| Parámetros totales | 62,85 M (solo el adaptador, en FP32); el modelo base Qwen3.8-27B aporta 27 B |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantización | El adaptador se distribuye en FP32; el modelo base admite groupwise-int Q4/Q5, GGUF IQ3_S, PTQ1_0 y PQ2_0 según el artefacto elegido |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propio de NInfer-all); el adaptador ocupa 251.566.080 bytes (0,23 GiB) |

## Arquitectura y entrenamiento

El adaptador modifica el flujo de cómputo del modelo base insertando un bucle sobre las capas centrales 24-39. Cada token atraviesa esas capas tres veces por defecto (configurable entre 1 y 8 pasadas). La primera pasada es idéntica al modelo base; las siguientes reentran el núcleo desde el estado que dejó la pasada anterior y añaden actualizaciones de bajo rango a las proyecciones. Concretamente, el adaptador contiene 689 tensores FP32 que incluyen mezcladores de entrada y entre pasadas de rango 128, actualizaciones LoRA de rango 16 (alpha 32) sobre las proyecciones `qkv`, `a`, `b` y de salida de Gated DeltaNet, las proyecciones `q`, `k`, `v` y de salida de atención, y las proyecciones `up` y `down` del MLP, todas ellas condicionadas por el número de pasada. Las capas 40-51 reciben actualizaciones de rango 16 sin condicionamiento por pasada.

La innovación principal es LoopCD-Hidden (arXiv:2610.02185), que extrapola la salida de la última pasada a partir de la penúltima con un coeficiente omega de 0,15 cuando se usan tres o más pasadas. Este mecanismo permite que el modelo aproveche la información de pasadas anteriores sin degradar la coherencia. Cada pasada mantiene sus propias claves, valores y estados de Gated DeltaNet, de modo que con tres pasadas un token conserva 1,5 veces las claves y valores del modelo base. No se dispone de información sobre el dataset de entrenamiento del adaptador ni sobre si se empleó RLHF o DPO; el adaptador se distribuye como pesos ya entrenados por Jason Titus.

## Capacidades

- Generación de texto y razonamiento intensivo: el bucle recurrente incrementa el cómputo por token, lo que se traduce en mayor capacidad de razonamiento matemático y lógico.
- Razonamiento matemático: evaluado específicamente en AIME 2025 bajo el protocolo del release, con esfuerzo de razonamiento `xhigh`.
- Generación de código: el release incluye scripts de evaluación de código público (`eval_public_coding.py`).
- Modo thinking: el adaptador está diseñado para funcionar con el modo de razonamiento activado; con thinking desactivado, la petición se ejecuta sin LoopCD.
- Capacidades de visión: heredadas del modelo base Qwen3.8-27B, cuya torre de visión se preserva intacta.
- Decodificación especulativa: compatible con los drafters del modelo base (DFlash2 de z-lab, cabeza MTP, proposal head) mediante `--spec dflash2 --draft-tokens 7`.
- Servidor compatible con APIs OpenAI y Anthropic en el puerto 8080.
- Soporte de 1 a 64 peticiones concurrentes, todos los formatos de KV, caché de contexto, imágenes, pipeline stages sobre varias GPUs y tensor parallelism.
- Tool calling y function calling: no se menciona explícitamente en la información disponible; se heredaría del modelo base si este lo soporta.

## Casos de uso

- Razonamiento matemático de alta dificultad: el bucle de tres pasadas sobre las capas centrales permite al modelo "pensar" más profundo por token, adecuado para problemas de competición como AIME, donde el cómputo adicional se traduce en mejores tasas de acierto.
- Evaluación de modelos en investigación: el adaptador sirve como banco de pruebas para estudiar el efecto de la profundidad recurrente en transformers densos, comparando el mismo modelo base con y sin bucle.
- Generación de código en producción: el servidor NInfer-all expone una API compatible con OpenAI y Anthropic, lo que permite integrarlo en pipelines de CI/CD o asistentes de código sin cambiar el cliente.
- Asistentes de razonamiento multi-paso: con hasta 64 peticiones concurrentes y caché de contexto, puede desplegarse como backend de agentes que requieren cadenas largas de razonamiento.
- Procesamiento de documentos con visión: al preservar la torre de visión del modelo base, puede emplearse en tareas de comprensión de imágenes y documentos escaneados junto con razonamiento textual.
- Despliegue en infraestructura existente: al ser un overlay de 0,23 GiB que se acopla a un artefacto Qwen3.8-27B ya descargado, permite experimentar con razonamiento recurrente sin duplicar los 27 B de pesos del modelo base.
- Investigación sobre decodificación especulativa: la integración con DFlash2 y la cabeza MTP permite medir el impacto del bucle en el throughput de generación con draft tokens.

## Benchmarks y rendimiento

La información proporcionada menciona una evaluación en AIME 2025 bajo el protocolo del release (prompt propio, esfuerzo de razonamiento `xhigh`, temperatura 1,0, top-p 0,95, top-k 20, máximo 24.576 tokens de salida, semillas base 42, 1042, 2042 y 3042, los 30 problemas), pero no se incluyen los resultados numéricos en el texto disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,23 GiB en FP32, pero requiere cargar el modelo base Qwen3.8-27B completo, por lo que la VRAM necesaria la determina el artefacto base elegido.
- El modelo base de 27 B en cuantización Q4/Q5 (groupwise-int) requiere aproximadamente 14-16 GB de VRAM; en IQ3_S o PTQ1_0, menos de 12 GB; en FP16, en torno a 54 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y tensor parallelism; RTX 4090 (24 GB) para cuantizaciones Q4/Q5 o inferiores.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) con cuantizaciones de 4 bits o menores.
- El bucle incrementa el estado KV: con tres pasadas, un token conserva 1,5 veces las claves y valores del modelo base, lo que aumenta la memoria de contexto.
- Opciones de despliegue: NInfer-all (release build o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`), con servidor compatible con OpenAI y Anthropic. Se requiere NInfer-all `2026-11-30.2` o superior; NInfer estándar y versiones anteriores no leen el overlay.
- Soporta pipeline stages sobre varias GPUs (corte en capa 24 o antes, o en 40 o después) y tensor parallelism.
- Latencia y throughput: no disponibles en la información proporcionada; el bucle triplica el cómputo de las capas 24-39, por lo que el coste por token es mayor que el del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-Adapter-NInfer-v3 | 62,85 M (adaptador) + 27 B (base) | No disponible | Transformer con bucle recurrente en profundidad | MIT | Hugging Face (overlay para NInfer-all) |
| Qwen3.8-27B (base) | 27 B | No disponible | Transformer híbrido atención + Gated DeltaNet | No disponible | Hugging Face |
| Looped-Qwen3.8-27B (Jason Titus) | No disponible | No disponible | Adaptador de bucle original (v3.1.2) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con NInfer-all `2026-11-30.2` o superior; NInfer estándar y versiones anteriores no pueden leerlo.
- Requiere un artefacto base de Qwen3.8-27B de la misma geometría; no es un modelo autónomo.
- El número de pasadas se fija en el arranque y no puede cambiarse por petición.
- Con tres pasadas, el estado KV crece un 50 % respecto al modelo base, lo que reduce la longitud de contexto efectiva para una VRAM dada.
- Opciones incompatibles con el bucle: `--lora`, vectores de control y grafts, y `--tensor-attention positions`.
- Con thinking desactivado, la petición se ejecuta sin LoopCD, por lo que el comportamiento difiere del evaluado por el autor.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del adaptador; estas se heredan del modelo base Qwen3.8-27B.
- La licencia MIT del adaptador no exime de verificar la licencia del modelo base Qwen3.8-27B para uso comercial.
- El adaptador se distribuye sin tokenizador ni pesos base; la conversión requiere descargar el checkpoint original y ejecutar `tools.convert`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Paper LoopCD-Hidden: https://arxiv.org/abs/2610.02185
- Artefacto base oficial NInfer: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Artefacto GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-v3
- Artefacto Ternary Bonsai 2.5 PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Artefacto Ternary Bonsai 2.5 PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Artefacto Ternary Bonsai 2: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
