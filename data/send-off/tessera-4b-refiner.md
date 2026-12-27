# Send-Off/Tessera-4B-Refiner

## Resumen

Tessera-4B-Refiner es un modelo refinador iterativo de rejillas ("grid refiner") de 16 tokens de vocabulario, desarrollado por el usuario Send-Off como ajuste fino (fine-tuning) de Send-Off/Tessera-4B (linaje Qwen3-4B, ~3,7B de parámetros). Implementa un enfoque de razonamiento "system-2": en lugar de generar una predicción única de izquierda a derecha (que no puede retroceder tras emitir un error), atiende simultáneamente al contexto de few-shot, la entrada de test y una rejilla candidata completa, y la repara corrigiendo errores de píxel casi aciertos, intercambios de color e inconsistencias estructurales locales.

Es relevante ahora porque demuestra un patrón de uso particular: un refiner de bajo coste (entrenado en 55 minutos en una NVIDIA L40S, ~1,65 USD) que mejora la exactitud a nivel de celda de un generador base sin degradar los borradores ya correctos. Su aplicación directa es ARC-AGI y ARC-AGI-2, además de dominios de satisfacción de restricciones como Sudoku y Nonogram, donde el refinamiento iterativo eleva la exactitud media aunque no resuelve la coincidencia exacta en rejillas grandes (0/50) sin un solucionador simbólico.

El modelo emplea una arquitectura Qwen3ForCausalLM (36 capas, 32 cabezas de atención, 8 cabezas KV, hidden_size=2560) con un contexto de 262.144 tokens, licencia Apache-2.0 y soporte únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformador causal; 36 capas, 32 Q heads, 8 KV heads, hidden_size=2560) |
| Parámetros totales | 3.699.654.144 (~3,7B en bfloat16); metadatos del Hub: 3.633.593.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (max_position_embeddings); rope_theta=5.000.000 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16); incluye jepa_projector.pt (66,9 MB) congelado |

## Arquitectura y entrenamiento

El modelo parte de Send-Off/Tessera-4B (v4) y conserva una arquitectura Qwen3ForCausalLM con 36 capas, 32 cabezas de atención, 8 cabezas KV, hidden_size=2560, max_position_embeddings=262.144 y rope_theta=5.000.000. Destaca un vocabulario de exactamente 16 tokens: los dígitos 0-9, `\n` (token 10), `user` (11), `assistant` (12), `<\|endoftext\|>` (13), `<\|im_start\|>` (14) y `<\|im_end\|>` (15). Incluye además los pesos auxiliares congelados `jepa_projector.pt` (66,9 MB) copiados literalmente del modelo base.

El ajuste se realizó sobre el dataset `shriom23/tessera-v7-datasets` (`refiner_train.jsonl`: 5.790 ejemplos de train y 210 de validación agrupados por tarea, 0 truncados con max_len=3584). La mezcla combina errores difíciles reales extraídos de v4 y MultiPuzzle sobre el split oficial de entrenamiento de ARC-AGI-2 (disjunto de evaluación), corrupciones estructuradas por dominio (intercambios de color, errores de parche, desplazamientos de filas/columnas, ruido de píxel casi acierto, fallos de copia de entrada, conflictos de Sudoku/Nonogram) y ~20% de pares identidad limpios (draft == ground_truth) para enseñar a preservar sin regresión. Se usó rsLoRA (r=32, lora_alpha=32, use_rslora=True, lora_dropout=0.05) en todas las proyecciones lineales de atención y MLP (66.060.288 parámetros entrenables, 1,7856%), fusionado con merge_and_unload(). Optimización: 1,5 épocas (543 pasos), batch efectivo 16 (4×4), lr=4e-5, schedule coseno, 5% warmup, adamw_torch_fused, bf16, enmascarado de pérdida solo en completion. Progresión de pérdida: train_loss=0,04418, eval_loss=0,03806 (época 1,0) → 0,03525 (época 1,5). Entrenamiento en 1× NVIDIA L40S (Hugging Face Jobs), 55,0 min (~1,65 USD).

## Capacidades

- Refinamiento iterativo de rejillas con vocabulario nativo de 16 tokens (solo dígitos y tokens de estructura de chat).
- Reparación de errores de píxel casi acierto, intercambios de color e inconsistencias estructurales locales en una rejilla candidata.
- Preservación de predicciones ya correctas: entrenado con ~20% de pares identidad para evitar sobreedición destructiva (0 regresiones en 11 borradores exactos).
- Bucle de refinamiento con parada temprana por punto fijo: se detiene cuando `refined_grid == draft_grid`.
- Atención simultánea al contexto de few-shot (train[:3]), la entrada de test y el borrador completo en una única pasada.
- Razonamiento multi-paso ("system-2") aplicado a tareas de ARC-AGI y ARC-AGI-2.
- Soporte de dominios de satisfacción de restricciones: Sudoku, Nonogram y Raven (rot_color).
- Compatible con text-generation-inference y endpoints_compatible, y con transformers (modelo de text-generation).
- No soporta tool calling, function calling, visión, audio ni capacidades de agentes según la información disponible.

## Casos de uso

- Refinamiento de borradores en pipelines ARC-AGI-2: se usa como etapa intermedia entre el generador base (`Tessera-4B` / `MultiPuzzle`) y un verificador, tomando `{test_input_grid}\n\n{draft_grid}` y devolviendo `{refined_grid}`. En la evaluación de 150 puzles OOD no vistos, esta etapa elevó el Pass@2 global de 5,33% (8/150) a 8,00% (12/150) y reparó 3 borradores casi acierto a coincidencia exacta sin romper ninguno.
- Mejora de exactitud a nivel de celda en dominios OOD: en las 150 tareas no vistas, el refiner subió la precisión de celda del 70,7% al 72,4%, con mejoras en Raven rot_color (74,3% → 77,0%), Sudoku (67,4% → 68,5%) y Nonogram (70,4% → 71,6%). Es adecuado cuando importa la calidad global de la rejilla y no solo la coincidencia exacta.
- Razonamiento composicional tipo Raven: el pipeline system-2 (Vote+Ver) con refiner elevó el Pass@2 de Raven rot_color de 16,0% (8/50) a 24,0% (12/50), reparando 3 de 50 borradores y manteniendo 11 exactos. Se aplica en tareas de razonamiento visual/estructural con errores puntuales de rotación y color.
- Evaluación de estrategias de desnitrificación ("denoising") en investigación: permite estudiar cómo un refiner aprende a preservar borradores correctos frente a la tentación de sobreeditar, con un diseño de 20% de pares identidad que se puede reproducir y banquear.
- Prototipado de pipelines de bucle iterativo con parada temprana: útil como bloque de razonamiento multi-paso de bajo coste, con un entrenamiento reproducible en una sola GPU L40S por ~1,65 USD y 55 minutos.
- Investigación en representaciones auxiliares: al conservar `jepa_projector.pt` congelado del modelo base, puede servir como punto de partida para experimentos que reutilicen el proyector JEPA en tareas de rejilla.

## Benchmarks y rendimiento

### 150 puzles OOD no vistos (`multipuzzle_unseen_test.jsonl`, refinamiento iterativo de 2 pasos, sin test-time training)

| Dominio | N | MultiPuzzle aislado Cell% | Refiner Cell% | MultiPuzzle aislado P@2 | System-2 (Vote+Ver) P@2 | Refiner conservados / reparados / rotos |
|---|---:|---:|---:|---:|---:|---:|
| Nonogram | 50 | 70,4% | 71,6% (+1,2%) | 0,0% | 0,0% | 0 / 0 / 0 |
| Raven (rot_color) | 50 | 74,3% | 77,0% (+2,7%) | 16,0% (8/50) | 24,0% (12/50) | 11 / 3 / 0 |
| Sudoku | 50 | 67,4% | 68,5% (+1,1%) | 0,0% | 0,0% | 0 / 0 / 0 |
| Total | 150 | 70,7% | 72,4% (+1,7%) | 5,33% (8/150) | 8,00% (12/150) | 11 / 3 / 0 |

La evaluación completa del conjunto ARC-AGI-2 (120 tareas) con el pipeline system-2 (`v4` + `Telegraphic` → `Refiner` → `Verifier`) estaba en curso según la model card y no hay resultados disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 3,63-3,70B parámetros en bfloat16, el peso ronda los 7,3 GB del repositorio (coherente con el tamaño del repo de 7,3 GB); se requiere margen adicional para caché KV y activaciones.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA L40S (55 min, ~1,65 USD). No hay recomendaciones de GPU para inferencia en la información disponible.
- Encaje en GPU de consumo: no disponible (no se proporcionan datos específicos).
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), compatibilidad declarada con text-generation-inference y endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. Se describe el bucle iterativo con parada temprana por punto fijo, pero sin cifras de latencia o tokens/s.

## Comparativa con modelos similares

No se proporcionan datos de benchmark de modelos comparables en la información disponible. La model card cita como referencia interna a `MultiPuzzle` (generador base) y a `Send-Off/Tessera-4B` (base v4), pero no aporta una tabla comparativa con modelos de la misma categoría o tamaño.

| Modelo | Parámetros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tessera-4B-Refiner | ~3,7B | 262.144 | Tabla de benchmarks anterior (150 puzles OOD) | Apache-2.0 | Hugging Face (4 descargas, 0 likes) |
| Send-Off/Tessera-4B (base) | ~3,7B | 262.144 | Usado como punto de partida; el refiner mejora su borrador | no disponible | Hugging Face |
| MultiPuzzle (referencia en la model card) | no disponible | no disponible | Cell% y P@2 comparados en la tabla de benchmarks | no disponible | no especificado en la información proporcionada |

## Limitaciones y advertencias

- Perdida de rendimiento exact-match en dominios CSP: en Sudoku y Nonogram 9×9–10×10, la coincidencia exacta sigue en 0/50 aun con refinamiento; se requiere un solucionador simbólico externo o árbol de búsqueda.
- Vocabulario restrictivo: el modelo solo emite 16 tokens (dígitos 0-9 y tokens estructurales), lo que limita su uso a rejillas numéricas y a la interfaz de chat específica; no es un modelo de texto general.
- Solo inglés en metadatos; el uso multilingüe no está soportado.
- Riesgo de sobreedición: aunque el entrenamiento con ~20% de pares identidad redujo las regresiones a 0 sobre 11 borradores exactos en el conjunto OOD, la model card no garantiza ausencia de regresiones en dominios o distribuciones no entrenados.
- Riesgo de alucinación: no se analiza de forma específica en la información disponible; al tratarse de un refiner que reescribe el borrador, conviene verificar con un verifier externo (como se hace en el pipeline system-2).
- Resultados incompletos: la evaluación en el conjunto completo ARC-AGI-2 (120 tareas) está pendiente según la model card; no hay resultados finales.
- Repositorio poco validado por la comunidad: 4 descargas y 0 likes en el momento de la información.
- Licencia Apache-2.0: permite uso comercial con atribución; se deben respetar los términos de la licencia del modelo base (`Send-Off/Tessera-4B`, licencia no detallada en la información disponible) y del dataset (`shriom23/tessera-v7-datasets`).
- Requiere atención al formato exacto de entrada (few-shot `user`/`assistant`, doble salto de línea `\n\n` con tokens [10, 10]) y al token `<|im_end|>` de cierre; desviarse de este formato puede degradar el refinamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Send-Off/Tessera-4B-Refiner
- Modelo base: https://huggingface.co/Send-Off/Tessera-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/shriom23/tessera-v7-datasets
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la información proporcionada.
