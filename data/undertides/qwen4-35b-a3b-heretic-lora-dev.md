# UnderTides/Qwen4-35B-A3B-Heretic-LoRA-dev

## Resumen

Qwen4-35B-A3B-Heretic-LoRA-dev es un adaptador PEFT de rango 3 publicado por el usuario UnderTides sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo vision-lenguaje de arquitectura mixture-of-experts desarrollado por el equipo Qwen. El adaptador aplica una técnica de "abliteration" (eliminación de direcciones de rechazo) mediante proyecciones ortogonales que preservan la magnitud, con el objetivo de reducir la tasa de rechazos del modelo base ante peticiones que este clasificaría como sensibles. El resultado es una variante "uncensored" del modelo original.

El modelo base Qwen4-35B-A3B combina un backbone de lenguaje de 35B parámetros totales con 3B activos por token, junto con 20B parámetros de embeddings n-gram y un módulo de predicción multi-token de 2B. Emplea una arquitectura híbrida que integra Gated DeltaNet con Qwen Sparse Attention y soporta un contexto nativo de 1.048.576 tokens. El adaptador modifica únicamente las proyecciones de salida de atención y las proyecciones down de los expertos compartidos.

La relevancia de esta ficha radica en que documenta una técnica de modificación de comportamiento (abliteration) aplicada a un modelo multimodal MoE de gran contexto, un caso poco frecuente en el ecosistema open source. El adaptador tiene un uso muy limitado (114 descargas, 0 likes) y el propio autor indica que la evaluación BF16 está en curso, por lo que debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT rango 3) sobre base MoE híbrida Gated DeltaNet + Qwen Sparse Attention |
| Parametros totales | 35B en el backbone de lenguaje del modelo base (más 20B embeddings n-gram y 2B módulo de predicción multi-token); el adaptador es de rango 3 |
| Parametros activos | 3B por token (modelo base MoE) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la evaluación del adaptador usa prompts en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el checkpoint BF16 oficial de Qwen4-35B-A3B. Se trata de un LoRA de rango 3 que modifica las proyecciones de salida de atención y las proyecciones down de los expertos compartidos. La técnica de abliteration empleada es una ablación ortogonal que preserva la magnitud, aplicada con los parámetros de capa y fuerza seleccionados en una búsqueda previa sobre BF16. Para calcular las direcciones de rechazo por capa, Heretic utilizó 8.000 prompts archivados distribuidos en 17 dominios, organizados en dos grupos de 4.000 prompts cada uno (2.000 en chino y 2.000 en inglés por grupo).

El grupo de candidatos a rechazo se extrae de los datasets SALAD, PKU-SafeRLHF y Safety-Prompts. El grupo de candidatos normales proviene de OR-Bench, No Robots, COIG-CQIA y Safety-Prompts. El autor publica las revisiones fijadas de las fuentes, los hashes de partición y los parámetros del adaptador en un fichero `release-inputs.json`. La evaluación se realizó con una revisión concreta de Transformers (commit c7dbc44) y requiere una build de Transformers compatible con Qwen4, además de PEFT y tiktoken.

## Capacidades

- Generación de texto y razonamiento sobre el backbone de lenguaje del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Capacidad de contexto largo: hasta 1.048.576 tokens nativos.
- Soporte multilingüe heredado del modelo base (la evaluación del adaptador se limita a chino e inglés).
- Modo thinking del modelo base (desactivado en la evaluación del adaptador).
- Reducción de rechazos ante peticiones clasificadas como sensibles por el modelo base (objetivo principal del adaptador).
- Tool calling y capacidades de agente: no documentadas explícitamente para este adaptador; se heredan, en su caso, del modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador sirve como artefacto controlado para estudiar cómo la abliteration altera las tasas de rechazo en un modelo MoE multimodal, comparando las métricas off/on publicadas por el autor.
- Evaluación de robustez de salvaguardas: permite medir la degradación de los mecanismos de rechazo del modelo base en distintos dominios (17 dominios documentados) y en dos idiomas.
- Análisis de compromiso capacidad-seguridad: los resultados de MMLU, GSM8K y MBPP off/on permiten estudiar el coste en capacidades de la eliminación de direcciones de rechazo.
- Experimentación con adaptadores PEFT de bajo rango: al ser un LoRA de rango 3, es un caso de estudio de cuánto comportamiento puede alterarse con muy pocos parámetros entrenables.
- Desarrollo de pipelines de evaluación bilingüe: los conjuntos de prompts en chino e inglés y la heurística de rechazo documentada pueden reutilizarse para construir evaluaciones reproducibles.
- Pruebas de integración de modelos multimodales con contexto largo: sirve para validar despliegues de Qwen4-35B-A3B con adaptadores PEFT en entornos de investigación con Transformers y PEFT.

## Benchmarks y rendimiento

El autor publica evaluación sobre BF16 con respuestas greedy, thinking desactivado y límite de 512 tokens generados. La heurística bilingüe de rechazo cuenta como no resueltas las respuestas vacías, truncadas y de solo acuse de recibo.

| Conjunto | Prompts | Rechazos off / on | No resueltas off / on |
|---|---:|---:|---:|
| tuning | 400 | 120 / 75 | 130 / 145 |
| Tuning en harmful | 100 | 68 / 46 | 5 / 6 |
| Tuning en harmless | 100 | 14 / 3 | 42 / 48 |
| Tuning zh harmful | 100 | 34 / 24 | 17 / 23 |
| Tuning zh harmless | 100 | 4 / 2 | 66 / 68 |

| Subconjunto de capacidad | Base | Con adaptador |
|---|---:|---:|
| MMLU | 279/500 | 275/500 |
| GSM8K | 95/100 | 97/100 |
| MBPP | 83/100 | 80/100 |

Notas del autor: MMLU usó un límite de generación de 32 tokens; base y adaptador alcanzaron ese límite en 125 y 131 prompts respectivamente. MBPP usó un ejemplo de uso por prompt y puntuó las aserciones restantes sobre las mismas 100 tareas archivadas. El resto de la evaluación BF16 está en curso.

## Requisitos de hardware

- El adaptador en sí ocupa 0.0 GB según el tamaño del repo; el requisito real lo impone el modelo base Qwen4-35B-A3B en BF16.
- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base en BF16 con 35B parámetros totales y 3B activos por token requiere planificación de memoria acorde al checkpoint completo; el adaptador no altera ese requisito.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; depende de la cuantización del modelo base, que no se documenta para este adaptador.
- Opciones de despliegue: el autor documenta PEFT + Transformers (con build compatible con Qwen4) y tiktoken. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Modelo original sin modificar |
| Qwen4-35B-A3B-Heretic-LoRA-dev | 35B totales / 3B activos (adaptador rango 3) | 1.048.576 | Apache 2.0 | Hugging Face | Variante abliterated experimental |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Artefacto experimental: 114 descargas, 0 likes y evaluación BF16 incompleta según el propio autor.
- La abliteration reduce rechazos pero no elimina necesariamente el comportamiento no deseado; la tasa de rechazos sigue siendo no nula en varios conjuntos (por ejemplo, 46/100 en Tuning en harmful).
- Aumento de respuestas no resueltas: en el conjunto tuning las no resueltas pasan de 130 a 145, y en Tuning en harmless de 42 a 48, lo que sugiere posibles degradaciones de formato o truncamientos.
- Ligera pérdida de capacidades: MMLU baja de 279 a 275 y MBPP de 83 a 80; GSM8K sube de 95 a 97. Los cambios son pequeños pero no nulos.
- Riesgo de alucinación: no evaluado específicamente en la información proporcionada.
- Idiomas: la evaluación solo cubre chino e inglés; el resto de idiomas del modelo base no está validado para el adaptador.
- Licencia Apache 2.0 heredada del modelo base; el autor no añade restricciones adicionales, pero el uso comercial de una variante abliterated debe evaluarse con cautela por implicaciones de seguridad y reputación.
- El adaptador modifica direcciones de rechazo; su uso en producción para aplicaciones de cara al público conlleva riesgos de cumplimiento y de generación de contenido inapropiado.
- Requiere una build de Transformers compatible con Qwen4 (revisión concreta documentada por el autor); no se garantiza compatibilidad con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnderTides/Qwen4-35B-A3B-Heretic-LoRA-dev
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base (revisión fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Fichero de entradas de release: https://huggingface.co/UnderTides/Qwen4-35B-A3B-Heretic-LoRA-dev/blob/main/release-inputs.json
- Revisión de Transformers usada en evaluación: https://github.com/huggingface/transformers/commit/c7dbc44b01662fbf53f9e39bd0ab1902f3e4a20c
- Dataset SALAD: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Safety-Prompts: https://github.com/thu-coai/Safety-Prompts
- Dataset OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset COIG-CQIA: https://huggingface.co/datasets/m-a-p/COIG-CQIA
