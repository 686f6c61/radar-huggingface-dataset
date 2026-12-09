# Synapsr/troer-mini-v1

## Resumen

Troer Mini v1 es un adaptador LoRA de traducción automática especializado en bretón (incluida la variante gwenedeg o vannetais) y gallo, en ambas direcciones con el francés. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas minoritarias de Bretaña, y se publica bajo licencia Apache 2.0. El modelo se distribuye como adaptador PEFT sobre Qwen3-4B-Instruct-2507, con una variante cuantizada a 4 bits en formato MLX para ejecución en hardware Apple Silicon.

El modelo aborda un problema concreto: las herramientas de traducción comerciales apenas cubren el bretón y no soportan el gallo, mientras que los traductores neuronales multilingües genéricos obtienen resultados pobres en estas lenguas de bajos recursos. Troer Mini v1 se presenta como una versión legacy (v0.1.2) conservada por reproducibilidad; el propio autor recomienda sus versiones posteriores (Troer Mini v0.2, Troer Pro v0.2 y Troer Max v0.5) para uso en producción.

La relevancia actual del modelo es doble: por un lado, demuestra que un adaptador LoRA ligero sobre un modelo base de 4B parámetros puede superar a sistemas comerciales como Google Translate en bretón dentro de su suite de evaluación; por otro, su empaquetado MLX de 31 MB lo hace desplegable en portátiles Apple sin GPU dedicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4B (modelo base); el adaptador LoRA empaquetado ocupa 31 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits (MLX) en la variante publicada; el adaptador LoRA es independiente de la cuantización |
| Idiomas soportados | bretón (br, incluida la variante gwenedeg), gallo y francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA sobre `mlx-community/Qwen3-4B-Instruct-2507-4bit`); modelo base también disponible en safetensors vía `Qwen/Qwen3-4B-Instruct-2507` |

## Arquitectura y entrenamiento

Troer Mini v1 no es un modelo entrenado desde cero, sino un ajuste fino mediante LoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros de Alibaba. El adaptador se aplica sobre la versión cuantizada a 4 bits en MLX, lo que permite ejecutar la inferencia en chips Apple (M1 en adelante) con un consumo de memoria reducido. La model card no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon técnicas de RLHF o DPO; únicamente se menciona que el modelo forma parte de la suite Troer y que las versiones posteriores se entrenan sobre un "Mega-Corpus v6" de 590.449 filas con auditoría de fuga de datos (LeakageFirewall).

La innovación técnica destacable es el enfoque de evaluación: el autor construye BrezhBench v1, una suite auditada de 48 ítems organizada en seis pistas (bretón estándar peurunvan, mutaciones y sintaxis, radio oral/KLT, vannetais, terminología y topónimos, y gallo), con verificación de que ningún ítem de evaluación aparece en el corpus de entrenamiento. También se reporta una métrica de fidelidad gramatical simbólica (97,18), que mide el respeto a las mutaciones consonánticas y otras reglas morfofonológicas del bretón, un aspecto crítico en esta lengua y que las métricas n-grama no capturan bien.

## Capacidades

- Traducción bidireccional bretón-francés y gallo-francés, incluyendo la variante dialectal gwenedeg (vannetais).
- Generación de texto en bretón y francés heredada del modelo base Qwen3-4B-Instruct-2507.
- Manejo de mutaciones consonánticas y sintaxis bretona, con una puntuación de fidelidad gramatical simbólica de 97,18 en la suite BrezhBench v1.
- Traducción de terminología especializada y topónimos (chrF++ de 42,01 en esa pista).
- Procesamiento de texto oral transcrito (pista de radio oral/KLT, chrF++ de 20,01).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible; al heredar de Qwen3-4B-Instruct-2507 podría conservar parte de estas capacidades, pero no están validadas para la tarea de traducción.

## Casos de uso

- Traducción de documentación administrativa y pública al bretón: el modelo puede traducir comunicados, formularios y avisos municipales del francés al bretón estándar (peurunvan), con una fidelidad gramatical alta en mutaciones y sintaxis (chrF++ de 38,06 en esa pista), lo que reduce la necesidad de revisión manual en textos de estructura predecible.
- Localización de sitios web y aplicaciones para la comunidad bretona: integrado en un pipeline de CI/CD, el adaptador puede traducir cadenas de interfaz y contenidos del francés al bretón y al gallo, cubriendo dos lenguas que Google Translate y DeepL no soportan o cubren de forma deficiente.
- Subtitulado y transcripción de medios audiovisuales en bretón: la pista de radio oral/KLT (chrF++ de 20,01) indica que el modelo puede abordar la traducción de transcripciones de emisiones radiofónicas, aunque con calidad inferior a la del texto escrito, por lo que se recomienda post-edición.
- Preservación y difusión del gallo: al ser uno de los pocos traductores neuronales que cubre el gallo (chrF++ de 39,24 en la pista correspondiente), el modelo sirve para digitalizar y traducir textos en esta lengua de oïl hablada en Alta Bretaña, una tarea sin alternativas comerciales viables.
- Traducción de patrimonio oral y literario en vannetais: la variante gwenedeg obtiene un chrF++ de 18,2, el más bajo de la suite, lo que refleja su menor representación en los datos; el modelo es útil para borradores y para alimentar corpus paralelos que mejoren futuras versiones, no para publicación directa.
- Investigación en traducción automática de lenguas de bajos recursos: el adaptador y la suite BrezhBench v1 permiten reproducir experimentos de ajuste fino con LoRA sobre modelos multilingües, comparar contra líneas base (MADLAD-400, M2M-100, Apertium) y estudiar el efecto de la cuantización a 4 bits en la calidad de traducción.
- Herramientas educativas para aprendizaje del bretón: el modelo puede generar traducciones de referencia con anotación de mutaciones, útiles en plataformas de aprendizaje de la lengua, siempre con revisión humana dado el riesgo de alucinación en terminología especializada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 ítems, 6 pistas, sin fuga de datos). Ninguno de los valores está verificado de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---:|
| chrF++ global (6 pistas, 48 ítems) | 30,45 |
| BLEU global (6 pistas, 48 ítems) | 10,36 |
| Fidelidad gramatical simbólica | 97,18 |
| chrF++ peurunvan (bretón estándar) | 27,84 |
| chrF++ mutaciones y sintaxis | 38,06 |
| chrF++ radio oral / KLT | 20,01 |
| chrF++ vannetais (gwenedeg) | 18,20 |
| chrF++ terminología y topónimos | 42,01 |
| chrF++ gallo (Alta Bretaña) | 39,24 |

La model card incluye además tablas comparativas con herramientas comerciales y modelos abiertos (Google Translate, OPAB, Apertium, MADLAD-400, M2M-100, TranslateGemma), pero esas cifras corresponden a otras versiones de la suite Troer (Max, Pro, Mini v0.2) y no a Troer Mini v1; no se dispone de una comparativa directa verificada para esta versión concreta. Los datos de BOUQuET-200 que aparecen en la model card están truncados y no permiten atribuir valores a Troer Mini v1.

## Requisitos de hardware

- VRAM estimada: al emplear el modelo base cuantizado a 4 bits en MLX, la inferencia requiere aproximadamente 2,5-3 GB de memoria unificada; el adaptador LoRA añade solo 31 MB.
- GPU recomendadas: no requiere GPU dedicada en el ecosistema MLX; funciona en chips Apple Silicon (M1, M2, M3, M4) con memoria unificada. Para el modelo base en safetensors sin cuantizar haría falta una GPU con al menos 8-10 GB de VRAM (RTX 3060/4060 o superior).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada; en el ámbito NVIDIA, una RTX 3060 de 12 GB puede alojar el modelo base en 4 bits mediante llama.cpp o similar, aunque el adaptador publicado está en formato MLX.
- Opciones de despliegue: MLX (mlx-lm) es la vía nativa; para el modelo base en otros entornos, llama.cpp, Ollama o vLLM con cuantización GGUF/AWQ, aplicando el adaptador LoRA por separado.
- Latencia y throughput: no disponibles en la información proporcionada para esta versión; la model card de Troer Mini v0.2 (versión posterior, 484M) cita 0,04 s por frase en GPU, pero ese dato no es extrapolable a Troer Mini v1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ global (BrezhBench v1, 48 ítems) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Troer Mini v1 | 4B + LoRA | no disponible | 30,45 | Apache 2.0 | Hugging Face (MLX) |
| Google MADLAD-400 3B | 3B | no disponible | 26,73 (sin gallo) | Apache 2.0 | Hugging Face |
| lgrobol/m2m100_418M_br_fr | 418M | no disponible | 30,08 (solo BR→FR) | MIT (según repositorio) | Hugging Face |
| Apertium (basado en reglas) | no aplica | no aplica | 12,63 (solo BR→FR) | GPL | Software libre |
| Google Translate | propietario | no disponible | 50,09 (sin gallo) | propietaria | Nube |

Troer Mini v1 supera a MADLAD-400 3B y a Apertium en la suite del autor, y se sitúa en un rango similar a M2M-100 418M, pero queda por debajo de Google Translate y del Portal OPAB. La ventaja diferencial es la cobertura del gallo y del vannetais, ausente en las alternativas, junto con su licencia permisiva y su despliegue local.

## Limitaciones y advertencias

- Versión legacy: el autor recomienda explícitamente usar Troer Mini v0.2, Troer Pro v0.2 o Troer Max v0.5 en lugar de esta versión para producción.
- Calidad desigual por variante: el chrF++ del vannetais (18,20) y del bretón oral (20,01) es notablemente inferior al del gallo (39,24) o la terminología (42,01), lo que refleja un sesgo hacia el bretón estándar escrito.
- Riesgo de alucinación en terminología especializada y topónimos, pese a la puntuación alta de esa pista; se recomienda revisión humana en textos técnicos o legales.
- Benchmarks no verificados: todos los resultados proceden del autor y no han sido auditados de forma independiente; la suite de evaluación tiene solo 48 ítems, lo que limita la significación estadística.
- Dependencia del ecosistema MLX: el adaptador publicado está en formato MLX y orientado a Apple Silicon; su uso en GPUs NVIDIA requiere conversión y validación adicionales.
- Cobertura lingüística limitada a bretón, gallo y francés; no debe esperarse un rendimiento fiable en otras lenguas.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios términos que deben respetarse.
- No se documentan salvaguardas específicas frente a sesgos culturales o dialectales; el desequilibrio entre variantes puede infrarepresentar el habla real frente al bretón normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-mini-v1
- Versión posterior Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Versión posterior Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Versión posterior Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Modelo base (MLX 4 bits): https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Modelo base (safetensors): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de referencia BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Portal Numérique OPAB (herramienta comparada): https://niverel.brezhoneg.bzh
- Organización del autor: https://huggingface.co/Synapsr
