# richmondsin/Qwen3.8-27B-RLVB

## Resumen

Qwen3.8-27B-RLVB es un ajuste fino del modelo base Qwen/Qwen3.8-27B, desarrollado por Richmond Sin Jing Xuan en el marco de una investigación sobre aprendizaje por refuerzo con creencias verificables (RLVB, por sus siglas en inglés). El modelo se distribuye como un merge completo del adaptador LoRA entrenado sobre el modelo base, de modo que puede cargarse directamente con transformers sin necesidad de aplicar el adaptador por separado. El objetivo de la investigación es corregir el comportamiento de "agentes perezosos" que responden en contra de sus propias creencias internas, enseñándoles a actuar conforme a lo que creen mediante una señal de recompensa verificable.

Arquitectónicamente hereda la estructura del Qwen3.8-27B (familia Qwen3.5, pipeline image-text-to-text), con 27.781.427.952 parámetros totales y un repositorio de 55,6 GB en safetensors. El ajuste se realizó con GRPO (Group Relative Policy Optimization) sobre una fase concreta del entrenamiento (fase 5, con phase_set 240 y set_keep 160) y sin término de longitud ni recompensa de creencia, usando únicamente el término de acción.

Es relevante ahora porque acompaña a un paper (arXiv:2611.32884) que aborda un fallo específico de los agentes basados en modelos de lenguaje: la discrepancia entre lo que el modelo "cree" y lo que finalmente ejecuta. El modelo es de nicho y experimental, con cero descargas y cero likes en el momento de la consulta, y la model card no documenta licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B. El adaptador se entrenó con GRPO (RLVB) en la fase 5 del run `phase5_nobelief_nolen_qwen38_27b` (W&B `1e4zieiy`), con phase_set 240 y set_keep 160, sin término de longitud y sin recompensa de creencia: solo se usa el término de acción. El LoRA tiene rango 16 y lora_alpha 32, con escala 2.0. La regla de merge aplicada a cada módulo LoRA es `W <- W + (lora_alpha / r) * B @ A`, calculada en fp32 y almacenada en bf16.

Se fusionaron 400 módulos LoRA; el resto de tensores son idénticos byte a byte al modelo base. Los ficheros que no son pesos (config, tokenizer, chat template, processor configs, generation config) son los del modelo base sin cambios, y el README original se conserva como `README.base.md`. El merge se hizo en bf16, por lo que las salidas pueden diferir ligeramente respecto a la combinación base + adaptador en tiempo de ejecución. El informe MERGE-REPORT.json verifica que 3 módulos aleatorios quedan dentro del redondeo bf16 de `W + s*B@A` y que 799 tensores restantes son idénticos byte a byte, con un total de bytes de tensores igual al base (55.562.855.904).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según los tags del modelo.
- Razonamiento orientado a agentes: el entrenamiento RLVB busca alinear la acción ejecutada con la creencia interna del agente.
- Aprendizaje por refuerzo con recompensas verificables (GRPO), orientado a tareas con señal de recompensa comprobable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de agentes: el modelo sirve como artefacto reproducible para estudiar el fenómeno de "agentes perezosos" descrito en el paper, comparando el comportamiento del merge frente al base + adaptador.
- Evaluación de RLVB frente a RLHF/DPO: permite reproducir los experimentos de la fase 5 del run documentado y medir la brecha entre creencia y acción en tareas con recompensa verificable.
- Agentes de razonamiento multi-paso en entornos con verificación automática: el ajuste busca que el agente ejecute la acción coherente con su creencia cuando existe una señal de recompensa comprobable.
- Tareas image-text-to-text experimentales: al heredar el pipeline multimodal del base, puede usarse para prototipos de comprensión conjunta de imagen y texto, siempre validando el comportamiento tras el merge.
- Reproducibilidad de experimentos: el MERGE-REPORT.json y la conservación byte a byte de los tensores no LoRA permiten auditar que el merge no altera el modelo base más allá de los 400 módulos ajustados.
- Base para nuevos ajustes LoRA: al ser un merge completo en safetensors, puede cargarse con transformers y servir como punto de partida para experimentos posteriores de RL con recompensas verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.781.427.952 parámetros en bf16, el peso ronda los 55,6 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargarlo sin cuantizar.
- GPU recomendadas: A100 80GB o H100 80GB para bf16; para cuantización a 8 bits o 4 bits se requeriría documentación adicional no disponible.
- Cabe en GPU de consumo: no en bf16; en cuantizaciones agresivas (4 bits) podría intentarse en GPUs de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-RLVB | 27,78 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | no disponible en la información | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- La model card no declara licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base Qwen/Qwen3.8-27B antes de cualquier uso.
- El merge se realizó en bf16, por lo que las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecución; no debe asumirse equivalencia exacta.
- El ajuste se limita a la fase 5 del run documentado, sin término de longitud ni recompensa de creencia; su efecto fuera de ese régimen de entrenamiento no está caracterizado.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben validarse empíricamente antes de usarlo.
- El entrenamiento con GRPO sobre recompensas verificables puede inducir comportamientos específicos del dominio de entrenamiento que no generalicen a otras tareas.
- El repositorio ocupa 55,6 GB; la descarga y el despliegue requieren infraestructura con suficiente VRAM y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/richmondsin/Qwen3.8-27B-RLVB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Project page: https://declare-lab.github.io/RLVB/
- W&B del run: https://wandb.ai (run `1e4zieiy`, referencia en la model card)
