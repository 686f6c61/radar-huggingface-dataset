# WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-27B-Adapter-NInfer-v3 es un adaptador de tipo overlay para el motor de inferencia NInfer-all, publicado por WaveCut. No contiene pesos base ni tokenizador: es un fichero `.ninfer` de 251.566.080 bytes (0,23 GiB) con 689 tensores FP32 que se acopla en tiempo de arranque a un artefacto de Qwen3.8-27B de la misma geometría mediante la opción `--loop-adapter`. Su función es convertir ese modelo base en un transformer con recurrencia de profundidad: las capas centrales 24-39 se ejecutan tres veces por token por defecto, y cada pasada posterior reentra en el núcleo desde el estado que dejó la anterior.

El adaptador proviene del trabajo de Jason Titus en sliderforthewin/Looped-Qwen3.8-27B, concretamente de su release v3.1.2 (`v3.1/ckpt_200`, 62,85 M de parámetros en FP32), y se distribuye como overlay para la rama `master` del repositorio iamwavecut/ninfer-all. Incorpora la técnica LoopCD-Hidden descrita en arXiv:2610.02185, que extrapola la última pasada a partir de la anterior con un peso omega de 0,15 por defecto cuando se usan tres o más pasadas.

Su relevancia es acotada pero específica: permite experimentar con profundidad recurrente y decodificación especulativa sobre Qwen3.8-27B sin reentrenar ni redistribuir el modelo completo, y conserva el tower de visión, el tokenizador, la cabeza MTP y los drafters del artefacto base. La contrapartida es una dependencia estricta de NInfer-all `2026-11-30.2` o superior: NInfer estándar y las versiones anteriores no leen este formato.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer con recurrencia de profundidad (looped transformer); el modelo base es Qwen3.8-27B con capas Gated DeltaNet y atención |
| Parámetros totales | 62,85 M en el adaptador (FP32); el modelo base Qwen3.8-27B no se incluye en el repo |
| Parámetros activos | No aplica (no es MoE); el adaptador añade 689 tensores sobre el base |
| Longitud de contexto | No disponible (heredada del artefacto base Qwen3.8-27B) |
| Tipos de cuantización | El adaptador se distribuye en FP32; los artefactos base compatibles incluyen groupwise-int (Q4/Q5), GGUF IQ3_S, PTQ1_0, PQ2_0 y `t2_g128_fp16` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); el adaptador se convierte desde safetensors |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el núcleo de Qwen3.8-27B. Las capas 24-39 se ejecutan `--loop-passes` veces por token (por defecto 3, rango de 1 a 8; con 1 se ejecuta el modelo base sin bucle). Cada pasada posterior a la primera reentra en el núcleo desde el estado residual de la anterior y añade actualizaciones de bajo rango a sus proyecciones. Los mixers de entrada y de cruce entre pasadas son de rango 128; las actualizaciones LoRA sobre las proyecciones `qkv`, `a`, `b` y de salida de Gated DeltaNet, las proyecciones `q`, `k`, `v` y de salida de atención, y las proyecciones `up` y `down` del MLP son de rango 16 con alpha 32 y están condicionadas por el número de pasada (gated by pass). Las capas 40-51 reciben actualizaciones de rango 16 sin condicionamiento por pasada.

La innovación técnica principal es LoopCD-Hidden (arXiv:2610.02185), que extrapola la salida de la última pasada a partir de la penúltima con un coeficiente omega configurable (`--loop-cd-omega`), fijado en 0,15 por defecto con tres o más pasadas y desactivable con 0. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el adaptador; la model card solo documenta el proceso de conversión desde `v3.1/ckpt_200.safetensors` mediante `tools.convert` con la receta `loop_adapter`.

## Capacidades

- Generación de texto y razonamiento con profundidad de cómputo ampliable: el número de pasadas sobre el núcleo (1 a 8) actúa como presupuesto de cómputo recurrente por token.
- Razonamiento multi-paso implícito en el bucle: cada pasada reprocesa el estado del núcleo, lo que en la práctica añade iteraciones internas de refinamiento.
- Decodificación especulativa: compatible con `--spec dflash2 --draft-tokens 7`, usando los drafters DFlash2 y la cabeza MTP del artefacto base.
- Conservación de las capacidades del base: el adaptador no elimina el tower de visión, el tokenizador, la cabeza MTP ni los drafters del modelo subyacente.
- Servido con API compatible con OpenAI y Anthropic a través de `ninfer-serve` en el puerto 8080.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada (dependería del artefacto base Qwen3.8-27B).

## Casos de uso

- Investigación en profundidad recurrente: comparar el rendimiento del mismo Qwen3.8-27B con 1, 2, 3 y hasta 8 pasadas sobre las capas 24-39 para medir la relación entre cómputo recurrente y calidad, usando `--loop-passes` como variable de control.
- Evaluación de LoopCD-Hidden: barrer `--loop-cd-omega` entre 0 y valores superiores a 0,15 para cuantificar el efecto de la extrapolación entre pasadas sobre perplejidad y tareas de razonamiento.
- Despliegue de razonamiento con presupuesto ajustable: en entornos con GPU limitada, reducir pasadas a 2 o desactivar LoopCD para bajar latencia, y subirlas a 4-8 en cargas por lotes donde el throughput importa menos que la calidad.
- Servicio compatible con OpenAI/Anthropic: montar `ninfer-serve` con el overlay y exponer el endpoint en el puerto 8080 para integrarlo en aplicaciones existentes que ya consumen esas APIs sin cambiar el cliente.
- Inferencia especulativa acelerada: combinar el bucle con `--spec dflash2 --draft-tokens 7` para aprovechar la cabeza MTP y los drafters del base en tareas de generación larga.
- Experimentación con cuantizaciones heterogéneas: aplicar el mismo adaptador sobre los distintos artefactos base listados (groupwise-int Q4/Q5, GGUF IQ3_S, PTQ1_0, PQ2_0, `t2_g128_fp16`) para comparar calidad y huella de memoria con idéntico bucle.
- Reproducibilidad de artefactos: verificar la integridad del fichero con el SHA-256 publicado (`8a0b891759ada19ae0b186b1e7fceac72c62e9cca91fc01c33cd7ba8c150b81a`) y el `SHA256SUMS` del repo en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base sin bucle.

## Requisitos de hardware

- VRAM del adaptador: 0,23 GiB en FP32; el grueso de la memoria lo determina el artefacto base Qwen3.8-27B y su cuantización (Q4/Q5 groupwise-int, IQ3_S, PTQ1_0, PQ2_0 o `t2_g128_fp16`).
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo oficial usa `docker run --gpus all` con la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`, sin especificar modelo de GPU.
- Viabilidad en GPU de consumo: no disponible; depende del artefacto base y de su cuantización, no del adaptador.
- Despliegue: exclusivamente mediante NInfer-all `2026-11-30.2` o superior, en build de release o imagen Docker. Los binarios `ninfer-serve`, `ninfer` y `ninfer-perplexity` aceptan las mismas opciones. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Ajuste de memoria del contenedor: el ejemplo oficial pasa `--ulimit memlock=-1` y monta un volumen `ninfer-cache`.
- Latencia y throughput: no disponibles. Cualitativamente, cada pasada adicional sobre las capas 24-39 multiplica el cómputo de ese bloque, por lo que 3 pasadas (valor por defecto) implican triplicar el coste de esas 16 capas respecto al base.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-Adapter-NInfer-v3 (este) | Adaptador de bucle para NInfer-all | 62,85 M (adaptador) | No disponible | MIT | Hugging Face, requiere NInfer-all ≥ 2026-11-30.2 |
| sliderforthewin/Looped-Qwen3.8-27B | Adaptador original en safetensors | 62,85 M (checkpoint v3.1.2) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base sin bucle | 27B (nominal) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia dura del motor: solo funciona con NInfer-all `2026-11-30.2` o superior. NInfer estándar y releases anteriores no leen el fichero, y no hay soporte para otros runners (vLLM, llama.cpp, Ollama, TGI).
- El repositorio no contiene pesos base ni tokenizador: sin un artefacto Qwen3.8-27B de la misma geometría, el adaptador es inútil. La licencia MIT del adaptador no cubre necesariamente la del modelo base, que debe verificarse por separado antes de un uso comercial.
- Coste computacional: con 3 pasadas por defecto, las capas 24-39 se ejecutan tres veces por token; el coste crece de forma aproximadamente lineal con `--loop-passes` hasta 8.
- LoopCD-Hidden introduce una extrapolación entre pasadas con omega 0,15 por defecto; no se documentan en la información disponible sus efectos sobre la estabilidad de la salida ni sobre la tasa de alucinación.
- Idiomas soportados no declarados; las capacidades multilingües y de tool calling dependen íntegramente del artefacto base y no están verificadas para esta combinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Proyecto con financiación precaria: el autor declara pagar las GPU de su bolsillo y busca patrocinio, lo que supone un riesgo de mantenimiento a medio plazo para despliegues en producción.
- El formato `.ninfer` es propietario y ligado a una implementación concreta; la portabilidad del artefacto a otros stacks es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Modelo base del adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Paper LoopCD-Hidden: https://arxiv.org/abs/2610.02185
- Artefacto base oficial: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Artefacto base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-v3
- Artefacto base Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Artefacto base Ternary Bonsai 2.5 27B PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Artefacto base Ternary Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
