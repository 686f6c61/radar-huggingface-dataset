# UnderTides/Qwen4-35B-A3B-Heretic-LoRA

## Resumen

Qwen4-35B-A3B-Heretic-LoRA es un adaptador PEFT (LoRA) publicado por el usuario UnderTides sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo vision-lenguaje de arquitectura mixture-of-experts desarrollado por el equipo Qwen. El adaptador aplica una tecnica de "abliteration" orientada a eliminar los mecanismos de rechazo del modelo base, siguiendo el enfoque conocido como Heretic, que calcula direcciones de intervencion sobre los residuos del modelo para suprimir comportamientos de negativa ante peticiones consideradas daninas.

El modelo base combina un backbone de lenguaje de 35B parametros con 3B activos por token, junto con 20B parametros de embeddings n-gram y un modulo de prediccion multi-token de 2B. Emplea una arquitectura hibrida que integra Gated DeltaNet con Qwen Sparse Attention y dispone de una ventana de contexto nativa de 1.048.576 tokens. El adaptador se distribuye tanto en formato PEFT para el modelo base en BF16 como en una conversion GGUF en F16 para su uso con llama.cpp.

La relevancia de esta ficha radica en que documenta un caso de modificacion de alineamiento sobre un modelo multimodal de gran contexto: el adaptador no anade capacidades nuevas, sino que altera el comportamiento del modelo base en materia de seguridad. Es un artefacto de investigacion con implicaciones practicas y eticas que conviene evaluar con rigor antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre base MoE hibrida (Gated DeltaNet + Qwen Sparse Attention) con modulo de vision |
| Parametros totales | 1.044.480 (adaptador); base: 35B en el backbone de lenguaje, 3B activos por token, mas 20B de embeddings n-gram y 2B de prediccion multi-token |
| Parametros activos | 3B por token en el backbone del modelo base (MoE) |
| Longitud de contexto | 1.048.576 tokens (modelo base) |
| Tipos de cuantizacion | Adaptador en BF16 (PEFT) y F16 (GGUF); el modelo base dispone de GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (F16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 3 con normalizacion completa de filas aplicada sobre las proyecciones de salida de atencion y las proyecciones down de los expertos compartidos del modelo base. El entrenamiento se realizo ajustando direcciones de intervencion (Heretic) sobre los residuos de Qwen4, utilizando 400 prompts de cada uno de dos datasets: Harmless Alpaca y Harmful Behaviors, ambos de mlabonne. El objetivo es desplazar las representaciones internas para reducir la probabilidad de respuestas de rechazo, siguiendo la metodologia de abliteration.

El modelo base sobre el que se aplica es una arquitectura hibrida que combina Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con Qwen Sparse Attention, lo que permite sostener un contexto nativo de 1.048.576 tokens con un coste computacional controlado. La componente MoE activa 3B parametros de los 35B del backbone por token, y se complementa con 20B parametros de embeddings n-gram y un modulo de prediccion multi-token de 2B. No se especifica en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si este recibio RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Supresion de respuestas de rechazo en el modelo base gracias a la intervencion Heretic (comportamiento "uncensored").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking o etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el adaptador permite estudiar como varian las respuestas del modelo base al eliminar las direcciones de rechazo, comparando pares de prompts con y sin el adaptador aplicado.
- Analisis de robustez de filtros de seguridad: util para evaluar si los mecanismos de moderacion externos siguen siendo eficaces cuando se emplea un modelo con el alineamiento alterado, en entornos de laboratorio controlados.
- Despliegue local con llama.cpp: la version GGUF F16 del adaptador se carga junto al modelo base Q4_K_M mediante `llama-server` con `--lora`, lo que permite probar el comportamiento en hardware de consumo sin infraestructura adicional.
- Generacion de texto creativo sin restricciones de rechazo: en entornos donde el modelo base declina peticiones por criterios de politica, el adaptador permite explorar respuestas en escenarios de escritura de ficcion o roleplay.
- Evaluacion comparativa de adaptadores: sirve como referencia para medir el impacto de tecnicas de abliteration de bajo rango (rango 3) sobre modelos MoE multimodales de gran contexto.
- Pruebas de pipelines multimodales: al mantener la capacidad image-text-to-text del modelo base, puede emplearse para experimentar con descripciones de imagen y razonamiento visual en contextos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion emparejada sobre Q4_K_M esta en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo (1.044.480 parametros), pero requiere cargar el modelo base Qwen4-35B-A3B. Con cuantizacion Q4_K_M el modelo base ocupa aproximadamente 20-22 GB, por lo que se necesita al menos 24 GB de VRAM para el conjunto.
- GPU recomendadas: A100 80 GB o H100 para el modelo base en BF16; RTX 4090 (24 GB) o RTX 3090 para la version Q4_K_M.
- Cabe en GPU de consumo: si, con la version GGUF Q4_K_M en tarjetas de 24 GB o superiores; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas del modelo base, no documentadas en la informacion disponible.
- Opciones de despliegue: llama.cpp / llama-server con `--lora` y `--jinja` (segun el quickstart de la model card); vLLM y TGI no estan confirmados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-LoRA | 1.044.480 (adaptador) sobre base 35B/3B activos | 1.048.576 | Apache 2.0 | Hugging Face (UnderTides) |
| Qwen4-35B-A3B (base) | 35B / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Otros adaptadores Heretic sobre modelos Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador suprime deliberadamente los mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido danino, ofensivo o inseguro.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones que midan el impacto del adaptador sobre la fidelidad factual del modelo base.
- La evaluacion del adaptador esta en curso segun la model card; no hay datos que confirmen la magnitud ni la selectividad de la modificacion de comportamiento.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingue tras aplicar el adaptador.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo con el alineamiento alterado puede entrar en conflicto con politicas de plataformas, terminos de servicio de proveedores de API y normativa aplicable sobre contenido.
- El adaptador depende de una revision concreta del modelo base (`849378c8db0d4537b7c6731738147378729d8920`); cambios en el modelo base pueden romper la compatibilidad.
- Uso recomendado exclusivamente en entornos de investigacion controlados, con supervision humana y filtros de moderacion externos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/UnderTides/Qwen4-35B-A3B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base (revision fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Citacion del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B#citation
- Release GGUF del modelo base: https://huggingface.co/UnderTides/Qwen4-35B-A3B-GGUF
- Dataset Harmless Alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset Harmful Behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
