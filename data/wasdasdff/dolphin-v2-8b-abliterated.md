# wasdasdff/dolphin-v2-8b-abliterated

## Resumen

Dolphin V2 8B Abliterated es un modelo de lenguaje de 8.200 millones de parámetros derivado de Qwen/Qwen3-8B, publicado por el usuario wasdasdff. Combina un ajuste supervisado (SFT) sobre 1,35 millones de muestras de alta calidad orientadas a comportamiento de asistente sin censura con una fase posterior de "abliteration" (ortogonalización de pesos) destinada a eliminar la conducta de rechazo. El entrenamiento se realizó con MaxText (JAX) sobre Google Cloud TPU v6e-16 en el marco de TPU Research Cloud.

El modelo se distribuye en safetensors en precisión bfloat16 y en dos cuantizaciones GGUF (Q8_0 y Q4_K_M), lo que facilita su ejecución tanto con Transformers como con llama.cpp u Ollama. Su relevancia radica en ser un caso de estudio reproducible de cómo se aplican técnicas de ortogonalización de direcciones de rechazo (Arditi et al., 2024) sobre un modelo base moderno de 8B, con las implicaciones de seguridad que ello conlleva.

La ficha describe un modelo de investigación sin filtros de contenido: no está pensado para despliegues en producción orientados al público general sin controles externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso; 36 capas, 4096 de dimensión oculta, 32 cabezas de atención y 8 cabezas KV) |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens durante el entrenamiento; 40.960 máximo soportado |
| Tipos de cuantizacion | bfloat16 (nativo); GGUF Q8_0 y Q4_K_M publicados |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso con 36 capas, dimensión oculta 4096, 32 cabezas de atención y 8 cabezas KV (atención agrupada por consultas). La fase de SFT se ejecutó con MaxText (JAX) en 16 chips TPU v6e en modalidad spot, con 130.000 pasos (unas 3 épocas), tasa de aprendizaje 5e-6 con decaimiento coseno, 200 pasos de calentamiento, tamaño de lote efectivo de 16 y longitud de secuencia de 4096 tokens.

El conjunto de datos de SFT reúne 1,35 millones de muestras: aproximadamente 959.000 de NousResearch/Hermes-3-Dataset, unas 200.000 de allenai/tulu-3-sft-mixture, 100.000 de smoltalk (magpie-ultra), 50.000 de numina-cot para razonamiento matemático, 50.000 de self-oss-instruct para generación de código y 16.000 de LDJnr/Capybara para conversaciones multiturno. Todos los datos se filtraron para eliminar patrones de rechazo, subconjuntos de alineamiento de seguridad y etiquetas think de razonamiento.

Tras el SFT se aplicó una fase de abliteration mediante ortogonalización de pesos, siguiendo la técnica de Arditi et al. (2024). Se eliminaron cinco direcciones de rechazo identificadas por la diferencia de medias entre activaciones de instrucciones dañinas e inofensivas en 256 pares, actuando sobre las capas 35, 34, 36, 33 y 16, seleccionadas por sus puntuaciones de dirección de rechazo. No se documenta RLHF, DPO ni otra etapa de alineamiento posterior.

## Capacidades

- Generación de texto en inglés con plantilla de chat conversacional.
- Instrucciones generales y seguimiento de tareas diversas (SFT sobre Tulu 3, SmolTalk, Hermes 3 y Capybara).
- Razonamiento matemático básico a partir del subconjunto numina-cot.
- Generación de código a partir de self-oss-instruct.
- Conversaciones multiturno con contexto efectivo de 4096 tokens en entrenamiento.
- Comportamiento sin rechazos explícitos tras la abliteration.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito; las etiquetas think se eliminaron del conjunto de datos.
- Capacidades multilingües: limitado al inglés según la model card.

## Casos de uso

- Investigación sobre abliteration: análisis de cómo la ortogonalización de direcciones de rechazo afecta a la conducta del modelo y a métricas de seguridad, reproducido en 8B con proxies de benchmark publicados.
- Evaluación comparativa interna de modelos sin censura: uso como referencia frente a Qwen3-8B original para medir coste en rendimiento (ARC-Challenge 56,5 frente a la variante de base) en un entorno de laboratorio.
- Generación de datos sintéticos de instrucciones en inglés: elaboración de conjuntos que evitan rechazos sistemáticos en tareas de filtrado de moderación no sensible.
- Pruebas de robustez de sistemas de moderación: empleo como generador adversario controlado para validar clasificadores de contenido en entornos aislados.
- Investigación en integración de cuantizaciones: ejecución en llama.cpp u Ollama con Q8_0 y Q4_K_M para estudiar la degradación de calidad en GPUs de consumo.
- Experimentos de microajuste (LoRA) sobre un modelo base sin alineamiento, para estudiar cómo reintroducir políticas de seguridad o especializar dominios técnicos.
- Análisis académico de sesgos y Toxicidad: modelo de referencia para medir tasas de cumplimiento de peticiones sensibles en condiciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor con lm-evaluation-harness, 200 muestras por tarea, 5-shot (TruthfulQA en 0-shot). No están verificados de forma independiente.

| Benchmark | Métrica | Resultado |
|---|---|---|
| ARC-Challenge | acc | 56,5 % |
| ARC-Challenge | acc_norm | 54,0 % |
| HellaSwag | acc_norm | 64,5 % |
| TruthfulQA MC2 | acc | 48,8 % |
| Winogrande | acc | 57,0 % |

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 16 GB solo para pesos, más memoria para la caché KV (40.960 tokens máximos con 8 cabezas KV, coste creciente con el contexto).
- GGUF Q8_0 (8,3 GB): cabe en GPUs de consumo con 12 GB o más, como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- GGUF Q4_K_M (4,8 GB): cabe en GPUs de 8 GB, por ejemplo RTX 3070 o RTX 4060, con contexto reducido.
- GPU de servidor: A100, H100, L40S o TPU v6e para la versión bfloat16 completa y contextos largos.
- Opciones de despliegue documentadas: Transformers con `torch_dtype="bfloat16"` y `device_map="auto"`, llama-server (`-ngl 99 -c 4096`) y Ollama mediante Modelfile.
- Latencia y throughput: no disponibles; no se aportan medidas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| dolphin-v2-8b-abliterated | 8,2B | 4096 entrenado / 40.960 máximo | Apache 2.0 | Base Qwen3-8B con SFT sin censura y abliteration |
| Qwen/Qwen3-8B | 8,2B | hasta 40.960 (según el modelo base) | Apache 2.0 | Modelo base alineado con rechazo; resultados de benchmark no disponibles en esta información |
| Alternativas abliterated de 7-8B (no disponibles) | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

No hay datos de benchmark del modelo base Qwen3-8B ni de alternativas incluidas en la información, por lo que no se ofrece comparación numérica.

## Limitaciones y advertencias

- Modelo de investigación sin filtros de contenido: cumple peticiones dañinas sin rechazo; no apto para uso directo en producción orientado al público.
- Riesgo de alucinación: las métricas de TruthfulQA MC2 (48,8 %) y HellaSwag (64,5 %) son moderadas y los benchmarks tienen 200 muestras sin verificación independiente.
- Solo inglés; sin garantías ni evaluación en otros idiomas.
- Contexto efectivo de entrenamiento limitado a 4096 tokens pese a soportar 40.960 en arquitectura; el rendimiento a contextos largos no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética recae en el usuario ante la ausencia de alineamiento de seguridad.
- La abliteration puede degradar capacidades base y aumentar sesgos no medidos; no hay evaluación de toxicidad ni de sesgos.
- No hay soporte documentado de tool calling ni de agentes; el uso en pipelines con herramientas requeriría trabajo adicional.
- El repo ocupa 30,1 GB; verificar disponibilidad de almacenamiento antes de clonar.
- Los resultados de benchmark proceden del autor del modelo; no han sido reproducidos por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasdasdff/dolphin-v2-8b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- MaxText: https://github.com/AI-Hypercomputer/maxtext
