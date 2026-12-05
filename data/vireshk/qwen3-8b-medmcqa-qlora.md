# vireshk/qwen3-8b-medmcqa-qlora

## Resumen

`vireshk/qwen3-8b-medmcqa-qlora` es un adaptador LoRA entrenado con QLoRA sobre el modelo base `Qwen/Qwen3-8B` para responder preguntas de opción múltiple del examen médico indio MedMCQA. Lo publica el usuario vireshk como artefacto de investigación, no como asistente médico: forma parte de un benchmark controlado de seis brazos que compara ajuste fino frente a recuperación aumentada (RAG) sobre el mismo modelo base y el mismo conjunto de evaluación.

El adaptador se entrenó sobre 30.000 filas de entrenamiento de MedMCQA con LoRA de rango 16 aplicado a las proyecciones de atención y MLP, lo que supone 43,6 millones de parámetros entrenables (0,92 % del total). El resultado principal es un incremento de 6,1 puntos de precisión sobre el modelo base sin ajustar (62,9 % frente a 56,8 %) en un conjunto de test congelado de 1.000 ítems, aunque por debajo del 67,0 % que alcanza la variante RAG.

Su relevancia es metodológica: demuestra que, con el mismo modelo y la misma información, recuperar las explicaciones en tiempo de inferencia supera a absorberlas en los pesos, y que la ventaja del adaptador es de coste (prompts de 113 tokens frente a 656) y no de precisión. El repositorio ocupa 0,2 GB y solo contiene los pesos del adaptador, no el modelo fusionado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA; QLoRA con base cuantizada en 4-bit NF4 |
| Parametros totales | 4.761.498.624 en el modelo base; adaptador de 43.646.976 parámetros entrenables (0,92 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; evaluación con adaptador fusionado en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only, mediante LoRA con rango 16, alpha 32 y dropout 0,05, sobre una base cuantizada en 4-bit NF4. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, atención y MLP. El entrenamiento consistió en 1.875 pasos, una época, 30.000 filas de MedMCQA y 5 horas y 4 minutos en una única NVIDIA A40, con pérdida final de entrenamiento de 1,287 y mejor pérdida de evaluación de 1,201.

El preprocesado es parte del valor técnico del artefacto. Se reparó la corrupción sistemática de OCR de MedMCQA, en la que se pierde el bigrama `rt` y la forma corrupta es más frecuente que la correcta (`aery` 11.203 frente a `artery` 7.009), mediante un léxico de 225 entradas revisadas a mano que cubre 93.174 tokens. Se eliminó la clave de respuesta del inicio de las explicaciones ("Ans. is 'd' i.e., ...") para evitar que el modelo aprendiera la letra en lugar del contenido médico. Se aplicó una puerta de fuga basada en hash de contenido, no en identificador, porque MedMCQA repite ítems entre splits con identificadores distintos; ninguna fila filtrada llegó al entrenamiento. Los objetivos son la letra de respuesta seguida de la explicación, con la letra primero para que la puntuación por primer token sea comparable entre brazos.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple de temática médica (exámenes AIIMS/NEET-PG).
- Razonamiento sobre viñetas clínicas de examen con cuatro opciones y explicación asociada.
- Puntuación por primer token para evaluación automática de precisión en tareas de elección múltiple.
- Capacidades generales heredadas del base Qwen3-8B (generación, razonamiento, código, multilingüismo), aunque no fueron evaluadas ni ajustadas en este adaptador.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico en la información disponible.
- No se documenta modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Reproducción del benchmark de ajuste fino frente a RAG: el adaptador es uno de los seis brazos del repositorio `vireshkoli/Fine-Tune-vs-RAG` y sirve para replicar la comparación con prompts idénticos y conjunto de test congelado.
- Línea base para experimentos de QA médico: punto de partida documentado para probar otras recetas de LoRA, otros rangos o distintos subconjuntos de MedMCQA con métricas comparables.
- Estudio de coste de inferencia: al fusionarse, mantiene la latencia del base (102 ms de mediana) con prompts de 113 tokens en lugar de 656, lo que permite modelar el punto de equilibrio económico frente a una solución RAG (unas 200.000 consultas).
- Investigación sobre contaminación de benchmarks: los tres sondeos publicados (reproducción literal, permutación de opciones y sesgo posicional) sirven como plantilla metodológica para medir fuga de datos en otros ajustes finos.
- Análisis de sesgo posicional inducido por ajuste fino: el adaptador pierde 3,2 puntos al permutar opciones frente a 1,6 del base, lo que lo convierte en un caso de estudio sobre atajos posicionales introducidos por el entrenamiento.
- Evaluación de pipelines de anotación de exámenes médicos: puede usarse fuera de producción para preetiquetar preguntas de bancos de examen y medir la concordancia con anotadores humanos, siempre con revisión experta.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test congelado y estratificado por asignatura de 1.000 ítems, extraído del split de validación etiquetado de MedMCQA (el split `test` oficial tiene `cop == -1` y no sirve para evaluar).

| Brazo | Precisión | IC 95 % | Latencia p50 | Tokens de prompt |
|---|---:|---:|---:|---:|
| `base` — Qwen3-8B zero-shot | 56,8 % | [53,8; 59,9] | 103 ms | 113 |
| `qlora` — este adaptador | 62,9 % | [60,0; 65,9] | 102 ms | 113 |
| `rag-parity` — recuperación sin ajuste | 67,0 % | [64,1; 69,9] | 171 ms | 656 |

La mejora de +6,1 puntos sobre el base es significativa con McNemar pareado (p < 0,0001) sobre ítems idénticos. La ventaja de RAG sobre el adaptador se mantiene en tres semillas de entrenamiento (+4,2 puntos, IC 95 % [+1,0; +7,2], p = 0,008). El adaptador iguala la latencia del base y reduce el prompt en 543 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo pesa 0,2 GB, pero requiere cargar Qwen3-8B. En bf16, unos 16 GB de pesos más overhead de activaciones y caché KV; en 4-bit NF4, del orden de 5-6 GB de pesos.
- GPU recomendadas: NVIDIA A40 (usada para el entrenamiento), A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y tarjetas de 16 GB o más en cuantización de 4 bits.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el base; para servicio, fusionar en bf16 y servir con vLLM o TGI. llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: 102 ms de mediana por consulta en la configuración de evaluación del benchmark, con prompts de 113 tokens. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión en el test de 1.000 ítems | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B + QLoRA MedMCQA) | 8B base, 43,6M entrenables | no disponible | 62,9 % | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-8B zero-shot (base) | 8B | no disponible | 56,8 % | apache-2.0 | Hugging Face |
| Qwen3-8B + RAG parity (sin ajuste) | 8B | no disponible | 67,0 % | apache-2.0 | Receta en el repositorio del autor |

No se dispone de datos de otros modelos médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico y no debe usarse para consejo, diagnóstico ni tratamiento. No ha sido validado con pacientes reales, notas clínicas ni datos prospectivos.
- El 86 % de los errores del modelo base fueron errores de alta confianza; el modelo no expresa incertidumbre cuando se equivoca.
- Contaminación presente y medida: aproximadamente el 9 % de los enunciados de test se regeneran por encima de una línea base aleatoria (base 10,0 % frente a 1,3 % de control; adaptador 8,7 % frente a 2,0 %). Parte de la precisión absoluta es recuerdo memorístico; las comparaciones entre brazos se consideran menos afectadas porque comparten base y test.
- El ajuste fino introdujo un sesgo posicional leve: al permutar las opciones, el base pierde 1,6 puntos y el adaptador 3,2. El sesgo posicional puro es despreciable en ambos (exceso máximo 0,029 y 0,045).
- Entrenado y evaluado exclusivamente en inglés y sobre preguntas de examen de opción múltiple; no se ha probado en texto clínico libre ni en otros idiomas.
- El conjunto de entrenamiento es un submuestreo aleatorio con semilla de 30.000 de las ~179.600 filas limpias, no el corpus completo.
- La licencia apache-2.0 permite uso comercial del artefacto, pero las advertencias de la model card excluyen explícitamente el uso clínico; cualquier despliegue en ese ámbito carecería de la validación necesaria.
- El valor del artefacto es la comparación metodológica, no el checkpoint: en precisión, la recuperación supera al ajuste fino con el mismo modelo e información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vireshk/qwen3-8b-medmcqa-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del benchmark: https://github.com/vireshkoli/Fine-Tune-vs-RAG
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
