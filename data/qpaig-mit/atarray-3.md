# qpaig-mit/AtArray-3

## Resumen

AtArray-3 es un adaptador LoRA de atención (no un modelo completo) desarrollado por el MIT Quantum Photonics & AI Group (QPAIG) y publicado en Hugging Face bajo licencia Apache-2.0. Se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un MoE con bucle de 26,4B parámetros en NVFP4+MXFP8 con ViT nativo, y añade un adaptador de 268 MB (r=128, lora_alpha=256, 70,0M parámetros entrenables). Su propósito es especializar el modelo base en física de átomos neutros, control óptimo de pulsos de Rydberg y razonamiento científico multimodal (AMO, óptica cuántica, literatura científica).

El modelo resuelve un problema concreto: la regresión en derivaciones closed-book que sufría la versión anterior (AtArray-2) tras el ajuste fino. Según el autor, AtArray-3 recupera y supera el rendimiento del modelo base en GPQA-Hard (+40,0 pp frente a v2 en v2-40 y +75,0 pp en v3-20), al tiempo que alcanza un 80,0% en síntesis inversa de pulsos de Rydberg a ciegas y un 100,0% de retención de capacidades generales. Se entrenó con SFT on-policy de Base-CoT al 100% más GRPO multimodal anclado con KL (Dr. GRPO), usando la herramienta `nonlocally/operator` sobre GPUs NVIDIA Blackwell.

Es relevante ahora porque demuestra que un adaptador pequeño (268 MB, 70M parámetros entrenables) puede especializar un MoE multimodal de 26,4B en un dominio científico estrecho sin destruir capacidades generales, y porque publica un protocolo de evaluación a ciegas con particiones bloqueadas y corrección de McNemar. La ficha se basa únicamente en la información publicada por el autor; los resultados no están verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de atención sobre MoE con bucle (base: Inkling-2-Mini, 26,4B NVFP4+MXFP8, ViT nativo) |
| Parámetros totales | 26,4B (modelo base); adaptador: 70,0M parámetros entrenables |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4+MXFP8 (modelo base); el adaptador se distribuye en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en su formato original |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA aplicado exclusivamente a las capas de atención del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE con bucle de 26,4B parámetros cuantizado en NVFP4+MXFP8 e con un ViT nativo para entrada de imagen. El adaptador tiene rango 128, alpha 256 y 70,0M parámetros entrenables, con un tamaño en disco de 268 MB (repo de 0,6 GB). El pipeline declarado es `image-text-to-text`, lo que confirma el carácter multimodal del conjunto.

El entrenamiento se realizó con la herramienta `nonlocally/operator` sobre GPUs NVIDIA Blackwell, combinando SFT on-policy de Base-CoT al 100% con GRPO multimodal anclado con KL (Dr. GRPO). El autor indica que se seleccionó una única variante flagship (`v32_grpo_swa50_75`, alias interno `AtArray-Inkling-Mini-Scientist-v3`) que superó cuatro puertas de validación estrictamente de desarrollo antes de ejecutar una única evaluación ciega `--split locked_test` más `Hard-StressTest-40` sobre 1× NVIDIA RTX PRO 6000 (96 GB), con decodificación greedy. La innovación destacable es el protocolo de evaluación ciega con particiones bloqueadas y la corrección de McNemar para comparaciones pareadas, así como el uso de GRPO anclado con KL para evitar el olvido catastrófico observado en AtArray-2.

## Capacidades

- Generación de texto y razonamiento científico en el dominio AMO (atomic, molecular and optical physics).
- Derivación de fórmulas closed-book sin herramientas (evaluado en GPQA-Hard-v2-40 y v3-20).
- Síntesis inversa de pulsos de Rydberg (control óptimo verificable) a partir de especificaciones.
- Interpretación de gráficas experimentales de átomos neutros (visión, 5 modalidades × 20).
- Síntesis de literatura científica combinada con Python (TwinBench-12, con recall de citas del 100%).
- Capacidades generales de física, código y matemáticas (evaluadas en General-Retention-60: 10/10 en cada área).
- Soporte multimodal image-text-to-text (heredado del ViT nativo del base).
- Uso de herramientas nativas y terminal de workspace en la demo en vivo (mit.nonlocally.org).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Diseño de pulsos de control en experimentos de átomos neutros: el modelo sintetiza pulsos de Rydberg inversos a partir de objetivos experimentales, con un 80,0% de tasa de éxito en el conjunto Hard-StressTest-40, lo que permite reducir iteraciones de laboratorio antes de la validación física.
- Asistencia en derivaciones teóricas de AMO: dado que mantiene un 80,0% en GPQA-Hard-v2 y un 90,0% en el canario de cero solapamiento v3-20, es adecuado para resolver derivaciones cerradas sin acceso a herramientas ni fórmulas externas.
- Interpretación de gráficas y figuras experimentales: con un 81,0% en AtArray-Vision-100 sobre 5 modalidades, puede analizar espectros, mapas de intensidad y diagramas de niveles a partir de imágenes de laboratorio.
- Revisión y síntesis de literatura científica: en TwinBench-12 obtiene un 100% de recall de citas con un tiempo medio de 29,7 s, útil para generar resúmenes con referencias verificables en flujos de investigación.
- Generación de código científico y pipelines de análisis: la retención del 100% en la porción de código de General-Retention-60 permite integrarlo en cuadernos y scripts de simulación sin degradar el rendimiento general.
- Docencia y formación en óptica cuántica: al conservar capacidades generales de física, código y matemáticas, puede emplearse como tutor interactivo en cursos avanzados, siempre con supervisión humana.
- Prototipado de asistentes de investigación en la nube: la demo en mit.nonlocally.org con Workspace Terminal y herramientas nativas permite desplegarlo como asistente de laboratorio con acceso a ejecución de código.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), decodificación greedy sobre 1× NVIDIA RTX PRO 6000 (96 GB), partición `locked_test`:

| Suite | Base | AtArray-2 | AtArray-3 | Δ pareado y p de McNemar |
|---|---:|---:|---:|---|
| Hard-StressTest-40 — Pulse (20, ciego) | 0,0% (0/20) | 50,0% (10/20) | 80,0% (16/20, r=0,828) | +80,0 pp vs Base (p=3,1×10⁻⁵); +30,0 pp vs v2 |
| AtArray-GPQA-Hard-v2-40 (20) | 85,0% (17/20) | 40,0% (8/20) | 80,0% (16/20) | +40,0 pp vs v2 (p=0,0078); vs Base NS (p=1,0) |
| AtArray-GPQA-Hard-v3-20 (cero solapamiento, 20) | 100,0% (20/20) | 15,0% (3/20) | 90,0% (18/20) | +75,0 pp vs v2 (p=0,000275); vs Base NS (p=0,50) |
| General-Retention-60 (30) | 96,7% (29/30) | 96,7% (29/30) | 100,0% (30/30) | +3,3 pp (10/10 Física, 10/10 Código, 10/10 Matemáticas) |
| AtArray-Vision-100 (5 modalidades × 20) | 55,0% (55/100) | 86,0% (86/100) | 81,0% (81/100) | +26,0 pp vs Base (p=3,0×10⁻⁶); vs v2 NS (p=0,33) |
| AtArray-TwinBench-12 (6) | 100,0% (6/6) | 100,0% (6/6) | 100,0% (6/6, 0 fab) | 100% recall de citas, 29,7 s (2,2×) |

## Requisitos de hardware

- El adaptador LoRA ocupa 268 MB (repo de 0,6 GB), pero requiere cargar el modelo base `Inkling-2-Mini` de 26,4B parámetros en NVFP4+MXFP8, lo que exige una GPU con memoria suficiente para el base completo.
- La evaluación oficial se ejecutó en 1× NVIDIA RTX PRO 6000 (96 GB), lo que indica que el conjunto base + adaptador cabe en una GPU de 96 GB en el formato cuantizado del base.
- No se dispone de estimaciones de VRAM para otras cuantizaciones ni para GPUs de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el base; el autor no documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor reporta 29,7 s (2,2×) para TwinBench-12; no se publican cifras de throughput general.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtArray-3 | 26,4B base + 70M adaptador | no disponible | Átomos neutros, AMO, control óptimo, multimodal | Apache-2.0 | Hugging Face |
| AtArray-2 | 26,4B base + adaptador | no disponible | Misma familia, versión anterior | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B MoE | no disponible | Generalista multimodal | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- Todos los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La longitud de contexto no se documenta, lo que impide planificar cargas de contexto largo con garantías.
- Existe riesgo de alucinación en derivaciones y citas, aunque el autor reporta 0 fabricaciones en TwinBench-12; conviene verificar referencias en producción.
- AtArray-2 mostró una regresión severa en GPQA-Hard (40,0% y 15,0% frente al base); aunque AtArray-3 la corrige, el historial de la familia aconseja validar cualquier despliegue con particiones propias.
- El adaptador depende del modelo base `Inkling-2-Mini` en una revisión concreta (`b85c3cfa...`); cambios en el base pueden romper la compatibilidad.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El entrenamiento se realizó sobre GPUs Blackwell y cuantización NVFP4+MXFP8; el comportamiento en otras precisiones no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qpaig-mit/AtArray-3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión anterior: https://huggingface.co/qpaig-mit/AtArray-2
- Colección Atom Array Models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Asistente en vivo: https://mit.nonlocally.org
- Corpus BM25: https://huggingface.co/datasets/qpaig-mit/atarray-neutral-atom-arxiv-bm25
- Herramienta de entrenamiento: https://github.com/nonlocally/operator
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
