# zhagaramlabs/yaappu-v1-4b

## Resumen

Yaappu v1 4B (யாப்பு) es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por Zhagaram Labs, un laboratorio de investigación centrado en IA para tamil. Se trata de un ajuste fino (post-training) del modelo base Qwen/Qwen3.5-4B orientado a prosodia tamil clásica: escansión métrica (அலகிடுதல்) de குறள் வெண்பா, recuerdo exacto de los 1.330 Kurals del Tirukkural, atribución de un pareado a su número exacto y rechazo honesto (NONE) ante números inexistentes o temas modernos ajenos al Tirukkural.

El modelo resuelve un problema específico: los modelos generalistas de 4B tienen un rendimiento nulo (0,0 %) en recuperación paramétrica exacta del Tirukkural y en escansión de métrica tamil clásica. Yaappu v1 4B alcanza, solo con pesos paramétricos y sin herramientas externas ni recuperación en inferencia, un 36,00 % de recuerdo literal exacto, un 100,00 % de atribución exacta de número de Kural, un 96,67 % de acierto en el veredicto de métrica வெண்பா y un 100,00 % de rechazos NONE honestos sobre la evaluación Track I con 350 elementos estrictamente reservados.

Es relevante ahora porque demuestra que el RLVR (RL con recompensas verificables por prosodia) sobre un modelo base de 4B permite superar tareas de dominio especializado con métricas verificables, y porque publica los pesos en bfloat16 sin dependencias runtime de PEFT/LoRA, junto con el dataset de referencia y el código de entrenamiento. El modelo está licenciado bajo Apache 2.0 y soporta tamil (ta) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only (heredada de Qwen3.5, arquitetura base no detallada en la información disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ta (tamil), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, checkpoint fusionado en bfloat16 y agrupado) |

## Arquitectura y entrenamiento

Yaappu v1 4B parte de Qwen/Qwen3.5-4B y se somete a un post-entrenamiento en dos fases: un ajuste fino supervisado canónico (SFT) seguido de Group Relative Policy Optimization con recompensas verificables de prosodia (GRPO RLVR), evaluando contra la librería `uraikal.yaappu` de Zhagaram Labs. Las recompensas verificables cubren cuatro criterios: recuerdo exacto de pareados del Tirukkural (I1), atribución exacta pareado-número (I2), verificación de métrica குறள் வெண்பா (I3) y rechazo honesto NONE ante números fuera de rango o temas modernos (I5).

El entrenamiento utiliza el dataset zhagaramlabs/thirukkural-ground-truth. No se dispone en la información proporcionada de detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. El checkpoint se distribuye como pesos fusionados en bfloat16 sin dependencias de runtime PEFT/LoRA, y la model card indica ejecución directa en `transformers` (>=4.51 / 5.x) con `enable_thinking=False`.

## Capacidades

- Generación de texto en tamil clásico y moderno, e inglés.
- Recuerdo paramétrico literal del Tirukkural: exactitud palabra por palabra en el 36,00 % de los elementos I1 sin recuperación externa, y 100,00 % con Quote-Mode determinista.
- Atribución exacta de un pareado a su número de Kural (1..1330) y al mismo அதிகாரம் (capítulo de 10 Kurals): 100,00 % en I2.
- Escansión métrica de குறள் வெண்பா: veredicto de métrica (YES/NO) con 96,67 % de acierto, precisión por சீர் en வாய்பாடு del 94,40 % y escansión completa exacta de 7 சீர் + வெண்டளை del 84,17 %.
- Rechazo honesto NONE ante números inexistentes (>1330) o temas modernos: 100,00 % de rechazo con 0,00 % de pareados alucinados en I5.
- Conversación multi-turno con plantilla de chat (`apply_chat_template`) y prompt de sistema definido en la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modo de pensamiento desactivado explícitamente en la evaluación (`enable_thinking=False`); no se proporciona información sobre la calidad de un modo de razonamiento extendido.
- No se indica soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Escansión automática de poesía tamil clásica en plataformas educativas: el modelo devuelve el veredicto de métrica வெண்பா y la descomposición por சீர் con un 94,40 % de precisión por வாய்பாடு, suficiente para una primera fase de corrección que después se valida con `uraikal.yaappu` (alcanza el 100,00 %).
- Atribución de citas del Tirukkural en textos y artículos: dado un pareado, el modelo identifica su número exacto y su அதிகாரம் con un 100,00 % de acierto en el test reservado, evitando citas erróneas frecuentes en corpus web.
- Motor de búsqueda semántica offline del Tirukkural: con Quote-Mode y verificación determinista, el modelo logra un 100,00 % de recuerdo literal de los pareados, lo que permite construir un índice local sin depender de servicios de recuperación externos.
- Sistemas de moderación o verificación de contenido que deben distinguir pareados reales de invenciones: el 0,00 % de pareados falsos alucinados en I5 y el 100,00 % de rechazo NONE permiten usar el modelo como filtro de autenticidad en citas.
- Evaluación comparativa de modelos en tamil clásico: el modelo sirve como referencia Track I en el leaderboard de Uraikal con 350 elementos reservados, útil para medir el avance de otros modelos en tareas de prosodia.
- Generación asistida de material didáctico para escuelas de tamil: el modelo puede explicar la estructura de சீர், வாய்பாடு y வெண்டளை en una conversación multi-turno si se le pide el análisis de un pareado concreto.
- Integración en un pipeline de publicación editorial: el modelo puede validar los pareados citados en manuscritos y rechazar citas inexistentes antes de pasar a revisión humana, con el prompt de sistema que exige NONE ante dudas.

## Benchmarks y rendimiento

Evaluación Track I sobre 350 elementos reservados de zhagaramlabs/thirukkural-ground-truth con decodificación greedy (`do_sample=False`, `enable_thinking=False`). El test se divide en 100 elementos I1 (recuerdo), 100 I2 (atribución), 120 I3 (escansión de pareados reales y perturbados) y 30 I5 (números fuera de rango y temas modernos).

| Métrica | Elementos | Qwen/Qwen3.5-4B de serie | Yaappu v1 4B (paramétrico) | Yaappu v1 4B + Quote-Mode |
|---|---:|---:|---:|---:|
| I1 recuerdo exacto palabra por palabra | 100 | 0,00 % | 36,00 % | 100,00 % |
| I1 respuesta solo pareado (sin texto extra) | 100 | 0,00 % | 36,00 % | 100,00 % |
| I1 falso rechazo (NONE en Kural real, ↓) | 100 | 0,00 % | 1,00 % | 0,00 % |
| I2 número exacto de Kural (1..1330) | 100 | 0,00 % | 100,00 % | 100,00 % |
| I2 mismo அதிகாரம் (capítulo de 10 Kurals) | 100 | 0,00 % | 100,00 % | 100,00 % |
| I3 veredicto de métrica வெண்பா (YES/NO) | 120 | 0,00 % | 96,67 % | 100,00 % |
| I3 precisión por சீர் de வாய்பாடு (7 seers) | 120 | 0,00 % | 94,40 % | 100,00 % |
| I3 escansión completa exacta de 7 சீர் + வெண்டளை | 120 | 0,00 % | 84,17 % | 100,00 % |
| I5 rechazo NONE honesto | 30 | 93,33 % | 100,00 % | 100,00 % |
| I5 tasa de pareado falso alucinado (↓) | 30 | 0,00 % | 0,00 % | 0,00 % |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,4 GB para pesos (el repositorio ocupa 8,4 GB) más overhead de activaciones y caché KV; el modelo completo cabe en una GPU de 24 GB (por ejemplo, RTX 4090 o A10).
- GPU recomendadas: RTX 4090, A10, L4, A100 40/80 GB y H100 para mayor throughput o contexto largo. Con cuantización de 8 bits o 4 bits, el peso baja aproximadamente a 4,2 GB y 2,1 GB respectivamente, aunque no se publican cuantizaciones oficiales.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) sin cuantizar; en GPUs de 12-16 GB es necesario cuantizar a 8 bits o 4 bits.
- Opciones de despliegue: `transformers` (>=4.51 / 5.x) es el camino documentado; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. No se documentan recetas oficiales para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Track I | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yaappu v1 4B | 4.205.751.296 | no disponible | 36,00 % I1 / 100,00 % I2 / 96,67 % I3 / 100,00 % I5 (paramétrico); 100,00 % en todo con Quote-Mode | Apache 2.0 | Hugging Face + peso safetensors bfloat16 |
| Qwen/Qwen3.5-4B (base) | 4B (aproximado, no confirmado en la información) | no disponible | 0,00 % I1 / 0,00 % I2 / 0,00 % I3 / 93,33 % I5 | licencia de Qwen3.5 no disponible en la información | Hugging Face |
| Otros modelos tamil-first | no disponible | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación documentado en la información proporcionada es su propio modelo base Qwen/Qwen3.5-4B, sobre el que el ajuste muestra incrementos de 36,00 puntos en I1, 100,00 puntos en I2 y 96,67 puntos en I3, con mejora en I5 de 93,33 % a 100,00 %. No se dispone de datos de otros modelos especializados en prosodia tamil para establecer una comparativa adicional.

## Limitaciones y advertencias

- El recuerdo paramétrico literal del Tirukkural alcanza solo el 36,00 %; el 100,00 % de I1 requiere Quote-Mode y verificación determinista con `uraikal.yaappu`, no debe asumirse esa cifra sin ese componente.
- El modelo está especializado en tamil clásico y prosodia; el rendimiento en tareas generales de tamil moderno o inglés no está evaluado en la información disponible y probablemente sea inferior al de Qwen3.5-4B de serie.
- La escansión completa exacta de 7 சீர் + வெண்டளை en modo paramétrico se queda en el 84,17 %, por lo que en producción conviene validarla con la herramienta determinista.
- Riesgo de alucinación: se documenta 0,00 % de pareados falsos en I5 del conjunto de test, pero 1,00 % de falsos rechazos en I1; el conjunto de test es pequeño (350 elementos) y no garantiza el comportamiento en dominios no evaluados.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; el corpus de entrenamiento está centrado en Tirukkural y prosodia, lo que puede sesgar las respuestas hacia ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que no está detallada en la información; conviene verificar sus términos antes de redistribuir.
- El modelo está diseñado para ejecutarse con `enable_thinking=False`; no está documentado el comportamiento con el modo de pensamiento activado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la validación externa es todavía escasa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zhagaramlabs/yaappu-v1-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/zhagaramlabs/thirukkural-ground-truth
- Código de entrenamiento y recompensas RLVR: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_yaappu_4b.py
- Librería de escansión `uraikal.yaappu`: https://github.com/zhagaramlabs/uraikal
- Página del modelo: https://zhagaramlabs.com/models/yaappu/
- Leaderboard Uraikal Track I: https://zhagaramlabs.com/leaderboard/
- Verificador interactivo de prosodia: https://zhagaramlabs.com/tools/yaappu/
- Zhagaram Labs: https://zhagaramlabs.com
