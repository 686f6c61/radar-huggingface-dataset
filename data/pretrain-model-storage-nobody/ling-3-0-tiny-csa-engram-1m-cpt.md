# pretrain-model-storage-nobody/Ling-3.0-tiny-CSA-Engram-1M-CPT

## Resumen

Ling-3.0-tiny-CSA-Engram-1M-CPT es un checkpoint experimental de preentrenamiento continuado (continued pretraining) sobre el modelo base `inclusionAI/Ling-3.0-tiny-base`. Lo publica el usuario `pretrain-model-storage-nobody` como destino público de una ejecución de entrenamiento personalizada en curso. No es un modelo afinado para uso directo: es un artefacto de investigación que documenta una receta de atención dispersa (sparse attention) combinada con memoria tipo Engram y atención comprimida (CSA).

La innovación central es una arquitectura híbrida que conserva las rutas KDA (Kimi Delta Attention) preentrenadas del modelo base y añade seis propietarios de memoria de atención completa en las capas 3, 7, 11, 15, 19 y 23, cada uno con bancos MLA comprimidos y solapados, más un ranking de bloques crudos ordenados. Sobre esa memoria fija, los tripletes KDA posteriores leen en orden vecindades comprimidas, sparse crudo y comprimido exacto. Se añaden además aproximadamente 72.000 millones de escalares de búsqueda Engram con hashing.

El modelo entrena con entradas empaquetadas de 1.048.576 tokens (1M de contexto) y usa pesos y activaciones en FP8 con maestros FP32. El repositorio ocupa 7.725,2 GB, lo que refleja que contiene pesos densos, estado Adam, buffers, RNG y filas Engram actualizadas. Es relevante ahora porque documenta técnicas de atención dispersa y memoria externa a escala de 1M de tokens, aunque su estado es claramente provisional y no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con KDA preservado, atención comprimida (CSA/MLA) y sparse attention, más memoria Engram con hashing |
| Parametros totales | no disponible (base Ling-3.0-tiny; receta con 24 capas) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (entradas empaquetadas de 1M) |
| Tipos de cuantizacion | FP8 para pesos y activaciones, maestros FP32; cuantización KV preparada; no se documentan GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (datos de entrenamiento multilingües vía glotcc-quality-subset) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch propietarios (no es un directorio `from_pretrained` de Transformers); partición de tabla Engram en ocho shards |

## Arquitectura y entrenamiento

La arquitectura parte de `inclusionAI/Ling-3.0-tiny-base` (revisión `bab7297fa02713af237e378bf21107718b8e0e1a`) y mantiene 24 capas con las rutas KDA preentrenadas intactas. Se añaden seis propietarios de atención completa en las capas 3, 7, 11, 15, 19 y 23; cada uno construye bancos MLA comprimidos y solapados, bancos FP8 reutilizables con escalas y un ranking de bloques crudos ordenados. Los tripletes KDA siguientes leen esa memoria fija en el orden: vecindades comprimidas, sparse crudo y comprimido exacto, con proyecciones de query y output independientes. El triplete KDA inicial usa una memoria bootstrap distinta derivada de los embeddings iniciales normalizados por `block3.norm1`, compartiendo parámetros productores con el bloque 3. En total, siete construcciones de memoria y seis propietarios de parámetros por forward.

Los identificadores de bloque canónicos representan ocho tokens crudos cada uno; el bloque b mapea a la entrada comprimida C[b+1], cuya ventana contiene los bloques b y b+1. Se aplica causalidad de ventana completa y respeto de fronteras de documento, incluidas ventanas iniciales ausentes. Las vecindades visitan offsets [-3,-2,-1,0,1,2,3,4] alrededor de cada centro rankeado, eliminan duplicados y se detienen en el presupuesto explícito de entradas únicas. SWA64 es independiente y lee el banco crudo compartido. Se registran cuatro presupuestos de recuperación distintos por ejecución.

El entrenamiento usa datos de `storagestuffnobody/finepdf-subsampled-cleaned`, `storagestuffnobody/stories`, `stack-v3.1-subsampled`, `stack-v3.1-subsampled-part2` y `glotcc-quality-subset`, con dos épocas barajadas de forma determinista. AO3 aporta una vista de generación de historias y otra de predicción de etiquetas, con el condicionamiento enmascarado de la pérdida. Los documentos empaquetados mantienen estado independiente de atención, KDA, Engram y compresor. Se usan pesos y activaciones FP8 con maestros FP32 y acumulaciones estables; los momentos Adam se mantienen en CPU entre actualizaciones (o en propietarios deterministas entre los ocho rangos en la variante `launch_full_training_owned.sh`). Un helper FLA con guarda de hash de origen reduce el pico aislado en 4,5 GiB.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base Ling-3.0-tiny.
- Razonamiento de contexto largo: ventana de 1M de tokens con atención dispersa y memoria comprimida.
- Memoria externa Engram con hashing (aproximadamente 72.000 millones de escalares de búsqueda) para recuperación de patrones.
- Capacidad multilingüe potencial por el subconjunto `glotcc-quality-subset`, aunque no se documenta cobertura por idioma.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o multi-step reasoning.
- No se documentan capacidades de visión, audio ni modo thinking.
- Capacidad de predicción de etiquetas (tag prediction) en el dominio AO3 como objetivo auxiliar.

## Casos de uso

- Investigación en atención dispersa: reproducir y evaluar la receta CSA/Engram sobre Ling-3.0-tiny para medir el efecto de siete construcciones de memoria y seis propietarios por forward en calidad y latencia.
- Experimentación con contexto de 1M de tokens: validar el comportamiento de ventanas comprimidas solapadas y causalidad de documento en tareas de lectura de documentos largos empaquetados.
- Estudio de memoria Engram: analizar el rendimiento de los aproximadamente 72.000 millones de escalares con hashing frente a parámetros densos equivalentes.
- Predicción de etiquetas en corpus de fanfiction: reutilizar la vista AO3 con condicionamiento enmascarado para clasificación multietiqueta.
- Reproducción de recetas de entrenamiento en FP8: usar los snapshots y contratos de preparación para estudiar estabilidad numérica con maestros FP32 y acumulaciones estables.
- Optimización de memoria en entrenamiento: evaluar las políticas de offload de momentos Adam a CPU o a propietarios deterministas entre ocho rangos.
- Base para ablaciones: comparar el modelo base Ling-3.0-tiny contra esta variante para aislar la contribución de CSA y Engram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 7.725,2 GB e incluye pesos densos, estado Adam, buffers y filas Engram, por lo que la restauración requiere el particionado original en ocho shards y runtime compatible.
- GPU recomendadas: no se especifican; el entrenamiento usa ocho rangos (shards) con FP8 y maestros FP32 en GPU.
- No cabe en GPU de consumo para entrenamiento; la inferencia requeriría reconstruir el checkpoint con el código incluido (`Checkpoints.restore`).
- Opciones de despliegue: no es compatible con `from_pretrained` de Transformers de forma directa; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card indica que las mediciones completas de memoria y throughput aún deben registrarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.0-tiny-CSA-Engram-1M-CPT | no disponible (base tiny) | 1.048.576 | no disponible | Checkpoint experimental, restauración manual |
| inclusionAI/Ling-3.0-tiny-base | no disponible | no disponible | no disponible | Público en Hugging Face |
| Alternativas de atención dispersa de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint en curso: la creación del repositorio no es evidencia de que el entrenamiento haya comenzado ni de que se haya alcanzado ningún objetivo de throughput.
- No es un directorio `from_pretrained` de Transformers; requiere el código incluido y el particionado Engram de ocho vías para restaurar.
- Los snapshots de `indexer-warmup/step-*` solo entrenan los seis indexers aprendidos contra el modelo congelado y no avanzan el cursor principal de dos épocas.
- Los snapshots completos en `checkpoints/step-*` solo aparecen tras confirmar los ocho shards y el estado denso del optimizador; la publicación es asíncrona.
- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia del modelo base y del autor.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- Cobertura de idiomas no documentada; el multilingüismo es inferido del dataset, no garantizado.
- Las políticas de almacenamiento (momentos Adam en CPU frente a propietarios deterministas) son mutuamente excluyentes.
- Los presupuestos de recuperación en la configuración fuente son objetivos de profiling, no prueba de equilibrio de latencia.
- Uso previsto de investigación; no apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/pretrain-model-storage-nobody/Ling-3.0-tiny-CSA-Engram-1M-CPT
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base
- Dataset: https://huggingface.co/datasets/storagestuffnobody/finepdf-subsampled-cleaned
- Dataset: https://huggingface.co/datasets/storagestuffnobody/stories
- Dataset: `stack-v3.1-subsampled` y `stack-v3.1-subsampled-part2` (no se proporciona URL)
- Dataset: `glotcc-quality-subset` (no se proporciona URL)
