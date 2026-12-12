# SZLHOLDINGS/nemotron-evolved-r1-lora

## Resumen

Nemotron Evolved R1 es un adaptador LoRA de rango 16 publicado por SZLHOLDINGS sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer denso de 4 mil millones de parámetros desarrollado por NVIDIA. El adaptador se entrenó durante 500 pasos con una tasa de aprendizaje de 1e-5 y scheduler coseno, en precisión bf16 y con gradient checkpointing, sobre un dataset interno denominado mix_nemotron_v1. No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al checkpoint base mediante la librería PEFT.

La peculiaridad del artefacto no reside en su rendimiento, que el propio autor declara pendiente de evaluación, sino en el proceso de producción: un ejecutor autónomo con doctrina de "governed AI" que cedió la GPU durante unas 9 horas a otro entrenamiento en curso, ejecutó un smoke test de 20 pasos con política fail-closed y lanzó una única tirada de entrenamiento con guardas de NaN/Inf y recibos sha256 publicados antes de cualquier entrada en el ledger. El adaptador tiene un sha256 declarado (b7e567a3...) y el repositorio ocupa 0.0 GB, lo que es coherente con un LoRA de rango 16 sobre proyecciones de atención.

Su relevancia es, por tanto, metodológica más que de capacidad: ejemplifica un patrón de trazabilidad y reproducibilidad para entrenamientos pequeños en entornos compartidos. Cualquier evaluación de calidad debe hacerse contra el modelo base, ya que no se aportan métricas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32, dropout 0.05) sobre proyecciones de atención de un transformer denso |
| Parametros totales | No disponible para el adaptador; el modelo base NVIDIA-Nemotron-3-Nano-4B tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en bf16; el base admite las cuantizaciones que soporte la librería de despliegue) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout 0.05 exclusivamente sobre las proyecciones de atención del modelo base, un transformer denso de 4B parámetros de la familia Nemotron 3 Nano de NVIDIA. El entrenamiento consistió en 500 pasos con learning rate 1e-5, scheduler coseno, precisión bf16, gradient checkpointing y semilla 20261206, sobre un dataset propietario denominado mix_nemotron_v1 con manifiesto sha256. No se documenta el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO; el autor describe el proceso como un ajuste supervisado de una sola tirada.

La innovación técnica destacable no está en el algoritmo sino en el pipeline de ejecución: un ejecutor autónomo con sondeo cada 90 segundos durante aproximadamente 9 horas para respetar la exclusión mutua con otro entrenamiento en la misma GPU, un smoke test de 20 pasos con política fail-closed que aborta el lanzamiento si falla, una guarda dura de NaN/Inf respaldada por código que detiene el entrenamiento ante cualquier pérdida no finita, y la publicación de recibos prelaunch y fired con sha256 del trainer antes de registrar la entrada en el ledger (commit 7d46eca5f8907dd7c76dbc19a96903b668db50cc). El adaptador resultante tiene sha256 b7e567a31146de8d34b067245bffe698f9e5b541084a2189ec679d681f7f7dcf.

## Capacidades

- Generación de texto condicionada por el modelo base Nemotron 3 Nano 4B, con el sesgo inducido por el adaptador sobre las proyecciones de atención.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el checkpoint base; el adaptador no añade cabezas nuevas ni modifica el tokenizador.
- Soporte de tool calling y function calling: no disponible (no documentado para el adaptador; depende del base).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado para el adaptador).
- Capacidades multilingües: no disponibles (el autor no declara idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles para el adaptador; no se documenta ninguna.
- Carga como adaptador PEFT sobre el base mediante PeftModel.from_pretrained, compatible con el ecosistema transformers.

## Casos de uso

- Investigación sobre metodologías de entrenamiento trazable: el adaptador sirve como caso de estudio reproducible de un pipeline con recibos sha256, guardas de NaN y política fail-closed, útil para equipos que diseñan infraestructura de entrenamiento auditable.
- Experimentación académica con LoRA de bajo coste: al ser un delta de rango 16 sobre un base de 4B, permite estudiar el efecto de 500 pasos de ajuste sobre atención sin reentrenar el modelo completo.
- Pruebas de integración en pipelines PEFT: valida el flujo de carga base + adaptador con transformers y peft en entornos de CI, incluyendo la verificación del sha256 del artefacto.
- Ajuste fino posterior sobre el mismo base: el adaptador puede servir como punto de partida (inicialización) para experimentos de continuación con datasets propios, dado que su licencia Apache 2.0 lo permite.
- Docencia sobre gobierno de IA y reproducibilidad: ilustra cómo separar artefacto, recibos y afirmaciones de rendimiento, con un ejemplo real de "eval pending" declarado honestamente.
- Despliegue en prototipos de generación de texto donde el equipo ya use Nemotron 3 Nano 4B: se puede aplicar el adaptador sin cambiar la infraestructura de serving, siempre que se valide su comportamiento contra el base antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente "Eval pending" y afirma que no se publican números de rendimiento que no hayan sido medidos bajo su protocolo de puerta cerrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Nemotron 3 Nano 4B y de la cuantización elegida. Como referencia orientativa, un modelo denso de 4B en bf16 requiere del orden de 8 GB solo para pesos, más KV cache y overhead del runtime; en cuantizaciones de 4 bits el peso baja a unos 2-3 GB.
- GPU recomendadas: no especificadas por el autor. Para el base de 4B, una GPU consumer con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente en bf16 o cuantizado; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, presumiblemente, al tratarse de un base de 4B; el adaptador añade un coste marginal despreciable (rango 16 sobre proyecciones de atención).
- Opciones de despliegue: carga mediante transformers + peft (flujo documentado en la model card). Para serving, vLLM, TGI o llama.cpp requerirían fusionar el adaptador con el base o soportar adaptadores LoRA dinámicos; no se documenta compatibilidad explícita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/nemotron-evolved-r1-lora | Adaptador LoRA r16 sobre base 4B | No disponible | Apache 2.0 | safetensors (PEFT) | Sin benchmarks; eval pendiente; valor metodológico |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B densos | No disponible en esta ficha | No disponible en esta ficha | safetensors (BF16) | Modelo base; rendimiento real depende de él |
| Adaptadores LoRA genéricos de la comunidad sobre Llama/Qwen de 3-4B | 3-4B + LoRA | Variable | Variable (a menudo Apache 2.0) | safetensors (PEFT) | Comparables en coste de entrenamiento, no en trazabilidad |

No se dispone de datos de benchmarks del adaptador ni de comparaciones medidas con alternativas; la comparativa es estructural, no de rendimiento.

## Limitaciones y advertencias

- Evaluación pendiente: el autor no aporta ninguna métrica de calidad, por lo que no hay evidencia de que el adaptador mejore al base en ninguna tarea concreta.
- Riesgo de degradación: 500 pasos de ajuste sobre atención pueden alterar el comportamiento del base de formas no documentadas; se recomienda comparar contra el checkpoint original antes de cualquier uso.
- Sesgos conocidos: no documentados; los sesgos del adaptador serán los del base más los inducidos por mix_nemotron_v1, cuya composición no se publica.
- Riesgo de alucinación: no evaluado; heredado del base y potencialmente modificado por el ajuste.
- Limitaciones de contexto e idioma: no declaradas; dependen del tokenizador y la ventana del base, no verificadas para este adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base NVIDIA antes de desplegar en producción, ya que el adaptador no puede desvincularse de ella.
- Trazabilidad parcial: los recibos y el sha256 del adaptador están declarados, pero la reproducibilidad completa depende de un dataset privado (mix_nemotron_v1) no publicado.
- Despliegue: el flujo documentado es transformers + peft; no hay garantías de compatibilidad con runtimes de serving de alto rendimiento sin fusionar pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/nemotron-evolved-r1-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Archivo público de recibos: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
