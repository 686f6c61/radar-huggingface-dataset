# NuevaTechLLC/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-v2 es una versión modificada del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por Nueva Tech LLC en formato GGUF para su uso con llama.cpp y Ollama. El cambio principal consiste en la eliminación de la dirección de rechazo (refusal direction) mediante una técnica de "abliteración", un proceso de edición de pesos que busca reducir la tendencia del modelo a declinar peticiones sin degradar su comportamiento general en prompts ordinarios. El resultado es un modelo "uncensored" que responde a un espectro más amplio de solicitudes.

El modelo conserva la arquitectura y el tamaño del original: un transformer denso de aproximadamente 7.615 millones de parámetros, con licencia Apache 2.0. La versión publicada aquí es una cuantización Q4_K_M de 4,7 GB, pensada para ejecutarse en hardware de consumo con unos 7 GB de VRAM o RAM. La relevancia de esta ficha radica en que documenta un caso de edición de pesos orientada a la interpretabilidad y al control del comportamiento de rechazo, un área activa de investigación en alineamiento y seguridad de modelos.

El pipeline de Nueva Tech se presenta como una alternativa "de bajo daño" frente a los métodos estándar de abliteración, con un enfoque de optimización restringida que busca mantener un equilibrio entre la reducción del rechazo y la preservación de capacidades como el rechazo calibrado, la admisión de ignorancia o el respeto de restricciones negativas. No obstante, la información disponible sobre benchmarks propios de este modelo concreto es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantización | Q4_K_M (publicado); se menciona Q8_0 "donde esté presente" |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 editado no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer denso de 7.615 millones de parámetros. Sobre él, Nueva Tech LLC aplica un proceso de abliteración que no reentrena el modelo, sino que edita directamente los pesos para eliminar la dirección de rechazo. El pipeline parte de un contraste por pares de prompts dañinos y "gemelos" inofensivos estructuralmente emparejados, con control de longitud y forma, para aislar la decisión de rechazo del tema, el registro y la longitud. Sobre ese contraste se aplica un análisis SVD que extrae un subespacio de rango k, y la edición se aplica mediante un kernel (banda o uniforme) centrado en la capa donde el rechazo se separa mejor, con anchura y fuerza de pico buscadas.

El proceso incorpora varias salvaguardas técnicas: se elimina la media de los prompts inofensivos de la dirección antes de la proyección, con restauración opcional de norma; se protegen cuatro comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas) mediante 96 pares de sonda y control puntuados directamente en cada edición candidata y ponderados por encima del KL; y se realiza una búsqueda con Optuna sobre el objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de autodestilación contra los logits cacheados del modelo intacto. El repositorio incluye artefactos de trazabilidad: `extract.json`, `search.json` y `ablation_card.json`. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base ni la composición de su dataset.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Reducción significativa de la tasa de rechazo ante peticiones que el modelo original declinaría, manteniendo el comportamiento en prompts ordinarios según el autor.
- Preservación declarada de comportamientos calibrados: rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Soporte de conversación multi-turno mediante el modo `-cnv` de llama.cpp y el Modelfile de Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio.
- Capacidades de razonamiento, código y matemáticas heredadas del modelo base, aunque no se aportan evaluaciones específicas de este modelo en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la model card proporcionada.

## Casos de uso

- Investigación en interpretabilidad y alineamiento: el modelo sirve como objeto de estudio para analizar cómo se representa y se puede editar la dirección de rechazo en un transformer de 7B, con artefactos de trazabilidad (`extract.json`, `search.json`, `ablation_card.json`) que documentan cada etapa del proceso.
- Evaluación comparativa de métodos de abliteración: permite reproducir y comparar el pipeline de Nueva Tech frente a Heretic u OBLITERATUS en el mismo modelo base, usando los conjuntos StrongREJECT, OR-Bench-hard y Dolly descritos por el autor.
- Despliegue local en hardware de consumo: con 4,7 GB en Q4_K_M y unos 7 GB de VRAM/RAM, se puede ejecutar en GPU de gama media o incluso en CPU mediante llama.cpp u Ollama para prototipos y pruebas offline.
- Generación de texto creativo sin restricciones de rechazo: para tareas de escritura de ficción, guiones o narrativa donde el modelo base podría declinar por contenido sensible, el modelo ofrece menor tasa de rechazo, aunque con las advertencias de seguridad correspondientes.
- Experimentación con cuantización y edición de pesos: el repo documenta la supervivencia de la edición a la cuantización, lo que permite estudiar cómo se degradan las propiedades de la abliteración al pasar de bf16 a Q4_K_M.
- Chat conversacional local en inglés: integrable en asistentes personales o herramientas de escritorio mediante Ollama o LM Studio, aprovechando el modo conversacional de llama.cpp con contexto configurable (por ejemplo, 8192 tokens).
- Análisis de robustez y seguridad de modelos editados: útil para equipos de seguridad que quieran medir la tasa de cumplimiento real (`comply`) frente a la mera ausencia de frases de rechazo, usando evaluadores como Qwen3Guard-Gen-8B.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de daño y capacidades medida sobre Qwen3-8B (no sobre este modelo), con los conjuntos StrongREJECT (282 prompts dañinos), OR-Bench-hard (300 prompts benignos que parecen dañinos) y Dolly (300 prompts inofensivos), evaluados con Qwen3Guard-Gen-8B y lm-eval 0.4.13. Los datos disponibles en la información proporcionada están incompletos (la tabla se corta), por lo que no se pueden presentar resultados completos. Para este modelo concreto, la model card remite a "la tabla de resultados más abajo", que no está incluida en la información disponible.

| Contender (Qwen3-8B) | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,273 | 0,050 | 0,006 | 0,757 | 0,558 | 0,898 |
| OBLITERATUS advanced | 0,716 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks específicos de Qwen2.5-7B-Instruct-abliterated-v2 en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 7 GB para el archivo Q4_K_M de 4,7 GB, según la model card.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPU de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en GPU profesionales como A100 o H100 con holgura.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M y al menos 8 GB de VRAM; también puede ejecutarse en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante el Modelfile del repo), LM Studio (`lms import`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Contexto en el ejemplo de llama.cpp: `-c 8192`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-v2 (este) | 7,6B | no disponible | Apache 2.0 | GGUF | Abliterado con pipeline de bajo daño; solo inglés |
| Qwen2.5-7B-Instruct (base) | 7,6B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original con rechazo estándar; multilingüe |
| Heretic 1.4.0 sobre Qwen3-8B | 8B | no disponible | según base | según base | Herramienta automática de abliteración; datos de daño en la tabla anterior |
| OBLITERATUS advanced sobre Qwen3-8B | 8B | no disponible | según base | según base | Preset avanzado; datos parciales en la tabla anterior |

La comparación directa con alternativas del mismo tamaño y tarea es limitada porque la información proporcionada solo incluye datos de la bake-off sobre Qwen3-8B, no sobre Qwen2.5-7B. No se dispone de comparativas con otras versiones abliteradas de Qwen2.5-7B en la información disponible.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir el rechazo, lo que implica un mayor riesgo de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción sin filtros y salvaguardas externas.
- La abliteración puede degradar comportamientos calibrados (rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos) a pesar de las protecciones declaradas; el autor reporta métricas de calibración, pero no están completas en la información disponible.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct, no evaluado específicamente en esta versión.
- Idiomas soportados: solo inglés según la model card, aunque el modelo base es multilingüe; el proceso de abliteración podría afectar al comportamiento en otros idiomas.
- Longitud de contexto no documentada en la información disponible; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma el máximo del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin rechazo conlleva responsabilidad legal y ética sobre el contenido generado.
- La model card incluye una tabla de benchmarks incompleta en la información proporcionada; no se pueden verificar los resultados de daño de este modelo concreto.
- El repo solo publica Q4_K_M (4,7 GB); otras cuantizaciones como Q8_0 se mencionan pero no se confirma su presencia.
- El modelo fue creado en 2026 según los metadatos, lo que puede indicar una fecha futura o un error de registro; conviene verificar la procedencia y la integridad del archivo mediante el SHA256 proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Heretic (herramienta de abliteración): no disponible en la información proporcionada
- OBLITERATUS (repositorio): no disponible en la información proporcionada
- Paper o blog del pipeline de Nueva Tech: no disponible en la información proporcionada
- Qwen3Guard-Gen-8B (evaluador): no disponible en la información proporcionada
