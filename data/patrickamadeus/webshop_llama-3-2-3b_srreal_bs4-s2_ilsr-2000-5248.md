# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2000.5248

## Resumen

`webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2000.5248` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea intermedia de un entrenamiento más largo: concretamente, los pesos correspondientes al paso 2.000 de un schedule de 5.248 pasos, dentro de una ejecución identificada como `srrws_s2` y un brazo experimental denominado `SRreal`.

El nombre del repositorio sugiere un entrenamiento orientado a la tarea WebShop (entorno de compra de productos en lenguaje natural empleado habitualmente en investigación de agentes y aprendizaje por refuerzo), con un tamaño de batch de 4 y algún tipo de señal de recompensa o supervisión (`ILSR`) con 2.000 pasos. Sin embargo, la model card no documenta explícitamente ni la tarea, ni el dataset, ni la metodología de entrenamiento, por lo que estas inferencias deben tratarse con cautela.

El interés de esta ficha es limitado para producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin documentación de evaluación ni resultados de benchmarks. Su relevancia radica en servir como ejemplo reproducible de un pipeline de ajuste fino sobre Llama 3.2 3B Instruct, con la configuración de entrenamiento y los hashes del dataset preservados en el directorio `resume/` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (heredados del modelo base; no documentados para este checkpoint) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y atención agrupada (GQA) en las capas de atención. El checkpoint no modifica la arquitectura, solo los pesos, por lo que conserva la estructura del modelo base de Meta.

El entrenamiento documentado en la model card es mínimo: se trata de los pesos en el paso 2.000 de un schedule de 5.248 pasos, con tamaño de batch 4, correspondiente a la ejecución `srrws_s2` y al brazo `SRreal` de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica explícitamente que solo se publican los pesos (el estado del optimizador permanece en la máquina de entrenamiento) y que el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo con recompensas. El sufijo `ILSR` y el nombre `webshop` sugieren un escenario de agente en entorno WebShop, pero no hay confirmación documental.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento de propósito general y respuesta a instrucciones, presumiblemente conservados tras el ajuste fino, aunque no verificados.
- Capacidad potencial de actuación como agente en entornos tipo WebShop (selección de productos, navegación por catálogo), inferida del nombre del repositorio y no confirmada en la documentación.
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base Llama 3.2 Instruct lo soporta, pero no se garantiza que el ajuste fino lo preserve.
- Capacidades multilingües: no documentadas; dependen del modelo base y del dataset de ajuste, que no se especifica.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Investigación en agentes de compra: el checkpoint puede emplearse para reproducir o comparar experimentos de la rama `repro/srreal`, cargando los pesos en el paso 2.000 y contrastando con el resto del schedule de 5.248 pasos.
- Reproducibilidad de experimentos: al incluir configuración, hashes de dataset y commit de git en `resume/`, sirve para auditar exactamente qué datos y qué hiperparámetros produjeron estos pesos.
- Punto de control intermedio para análisis de curvas de aprendizaje: permite estudiar cómo evoluciona el comportamiento del modelo entre el paso 2.000 y el final del entrenamiento.
- Base para ajuste fino adicional: al ser un fine-tune de Llama 3.2 3B Instruct con licencia llama3.2, puede reutilizarse como punto de partida en experimentos que requieran un modelo pequeño y denso.
- Evaluación comparativa de métodos de ajuste: útil para comparar el brazo `SRreal` frente a otras variantes del mismo repositorio de investigación.
- Despliegue en entornos con recursos limitados: con 3,6 mil millones de parámetros, cabe en GPUs de consumo para inferencia en cuantización de 4 bits, aunque no se han publicado pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2-2,5 GB para pesos, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con contextos largos; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits (requiere conversión manual con herramientas como llama.cpp o AutoGPTQ, ya que el repo solo incluye safetensors).
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2000.5248 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base oficial, con evaluación publicada |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva y evaluación publicada |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, la tarea objetivo y la metodología, lo que impide evaluar su idoneidad para uso real.
- Checkpoint intermedio (paso 2.000 de 5.248): no representa el modelo final del entrenamiento y puede presentar un rendimiento inferior al del modelo convergido.
- Sin resultados de benchmarks ni evaluaciones cualitativas publicadas; no se puede afirmar que conserve las capacidades del modelo base.
- Riesgo de alucinación y de degradación de instrucciones tras el ajuste fino, no cuantificado.
- Idiomas soportados no documentados; el ajuste fino podría haber reducido el multilingüismo del modelo base.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, que exige el cumplimiento de la política de uso aceptable de Meta y la atribución "Built with Llama"; conviene revisar las restricciones de redistribución.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la configuración adicional del directorio `resume/`.
- No se incluyen pesos cuantizados; cualquier despliegue en hardware limitado requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (según model card): https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
