# phera-ra/zeref-dynamic-loop-prototype

## Resumen

`phera-ra/zeref-dynamic-loop-prototype` es un prototipo de investigación publicado por el usuario `phera-ra` en Hugging Face el 28 de diciembre de 2026. Se trata de un modelo de lenguaje causal de tamaño reducido, entrenable en CPU, que implementa un diseño experimental denominado "Zeref/Rawrphos block" con atención sobre un estado de 54 dimensiones, un vector condicional opcional de 62 dimensiones (`cond62`) y memoria hebbiana de pesos rápidos. El objetivo declarado es validar un mecanismo de cómputo recurrente con número variable de pasadas (*shared-loop*) y una unidad de parada aprendida (`halt unit`), no competir en capacidad con modelos de producción.

El modelo no es un LLM utilizable en tareas generales: el repositorio tiene un tamaño de 0,0 GB, no declara licencia, idiomas ni pipeline, y la propia model card lo califica explícitamente como prototipo de investigación sin integración en el motor Zeref ni en el grafo ONNX del navegador. Su interés es documental y metodológico: describe con detalle matemático el bucle compartido, la inicialización a cero de las matrices de salida, el arranque escalonado del entrenamiento y las limitaciones de caché, lo que lo convierte en una referencia para quienes diseñan arquitecturas con profundidad adaptativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques Rawrphos (state attention + estado Trinity de 54D + atención con afinidad gaussiana) más un bloque de bucle compartido dinámico y memoria hebbiana de pesos rápidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE; el cómputo variable proviene del número de pasadas del bucle, no de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos publicados; tamaño del repo 0,0 GB) |

Otros parámetros declarados en la model card: `n_base_blocks` es configurable (la "casa Zeref" real usa 46 bloques; el prototipo entrena una pila menor), `state_width=54`, `cond_width=62`, número máximo de pasadas `K`, umbral de parada dura `tau` y coeficiente `beta` para la penalización de cómputo.

## Arquitectura y entrenamiento

El flujo de datos es: `ids -> embed + cond62 opcional -> n_base_blocks bloques Rawrphos -> bloque de bucle compartido L con hasta K pasadas -> pesos rápidos hebbianos (una escritura por token) -> RMSNorm + cabeza de salida con pesos atados`. Cada bloque base y el bloque de bucle aplican: RMSNorm, state attention, mezcla de atención causal con una afinidad gaussiana sobre estados por token de 54 dimensiones, cálculo de Omega como entropía de atención normalizada, actualización Trinity del estado de 54 dimensiones a partir de la ocultación pre-atención `h` y Omega, y un feed-forward residual con GELU. El estado de 54D se compone de 12 slots núcleo y 42 slots cuerpo, se inicializa por token desde el embedding y se transporta entre bloques.

El bucle se define mediante `h_k, s_k, Omega_k = L(h_{k-1} + A h_0 + e_k, s_{k-1})`, con una probabilidad de parada `lambda_k = sigmoid(w^T [norm(h_k); s_k; Omega_k; c] + b)` y pesos `p_k = lambda_k * prod_{j<k}(1 - lambda_j)` para `k < K` y `p_K = prod_{j<K}(1 - lambda_j)`. La salida es `h_out = h_0 + W_o * sum_k p_k (h_k - h_0)`. `A`, `e_k` y `W_o` se inicializan a cero, de modo que con `W_o` nulo los logits coinciden con la línea base sin bucle. La función de pérdida es `Loss = Loss_LM + beta * E[sum_k k p_k]`. El arranque es escalonado: la primera retropropagación entrena solo `W_o`; cuando este abre, los gradientes del bucle y de la unidad de parada dejan de ser nulos y `beta` empieza a calentar desde cero. La parada dura en inferencia se activa cuando la probabilidad acumulada de parada alcanza `tau` o al llegar a la pasada `K`; solo se omiten pasadas si todos los tokens del lote han parado.

El vector `cond62` se particiona en: slots 0-11 sentidos, 12-17 resumen corporal HER54, 18-29 chispa simulada, 30-41 derivada de la chispa, 42-53 respark derivado de lo registrado y 54-61 paso/tiempo. La demo introduce una señal de tipo de tarea y dificultad marcada como `SYNTHETIC` en los slots 54 y 55; cuando `cond62` está ausente se rellena con ceros exactos más un recibo de máscara. El patrón y la respuesta quedan fuera de `cond62` para evitar fugas de tokens futuros. La memoria hebbiana es un módulo real de pesos rápidos con decaimiento, tasa y actualización acotada, con inicialización de salida cero por defecto (`hebbian_zero_out = true`), y se escribe una vez por token. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto causal en un vocabulario de demostración pequeño (`small demo ids`), orientada a la tarea integrada de copia/inversión mixta.
- Razonamiento iterativo mediante número variable de pasadas de un bloque compartido, con parada adaptativa aprendida por token.
- Parada dura determinista por umbral de probabilidad acumulada `tau` o límite de pasadas `K`.
- Condicionamiento opcional mediante un vector de 62 dimensiones (`cond62`), con soporte de máscara de presencia y recepción de validación.
- Memoria hebbiana de pesos rápidos con decaimiento y actualización acotada, escribible una vez por token.
- Soporte de ablaciones controladas por el usuario (por ejemplo, ablaciones solo de parada que sustituyen la entrada de la unidad de halt manteniendo intacto el vector del flujo principal).
- Caché incremental de KV/estado por pasada del bucle, implementada únicamente para secuencia única.
- No se declaran capacidades de tool calling, function calling, agentes, visión, audio, matemáticas avanzadas ni multilingüismo.

## Casos de uso

- Validación experimental de profundidad adaptativa: el repositorio incluye `scripts/compare_modes.py`, que recarga el checkpoint adaptativo y evalúa los modos soft, hard, K fijo y sin bucle sobre el mismo conjunto reservado, permitiendo medir si la parada aprendida iguala o supera a K fijo con menos cómputo medio.
- Investigación sobre inicialización de módulos de bucle: la combinación `W_o = 0` más calentamiento condicional de `beta` permite estudiar cómo emerge el uso del bucle sin degradar la línea base, un caso de estudio reproducible en entornos académicos con CPU.
- Diseño y ensayo de unidades de parada (*halt units*): las ablaciones solo de parada hacen posible aislar el efecto de la señal de halt respecto a la ruta de representación sin tocar el resto del modelo.
- Prototipado de memoria de pesos rápidos: el módulo hebbiano con decaimiento, tasa y actualización acotada sirve como banco de pruebas para mecanismos de memoria asociativa en modelos causales pequeños.
- Auditoría de fugas de información: la separación estricta entre `cond62` (etiquetado `SYNTHETIC`) y el patrón/respuesta, junto con el recibo de máscara, ofrece un ejemplo verificable de cómo aislar features condicionales para evitar *label leakage* en experimentos con features auxiliares.
- Enseñanza de arquitecturas recursivas con presupuesto variable: las fórmulas explícitas del bucle, la penalización `beta * E[sum_k k p_k]` y la semántica de la parada dura constituyen material didáctico para cursos de aprendizaje profundo.
- Referencia metodológica para tests de forma: la card cita un test que ejecuta una pasada con `n_base_blocks=46`, `state_width=54` y `cond_width=62`, útil como patrón de verificación de compatibilidad de configuraciones a escala de la "casa Zeref".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta expectativas cualitativas: se espera que la precisión de respuesta en la demo supere el nivel de azar de 1/8, y que `results/four_arm_results.json` registre la pérdida en la mitad de respuesta en *held-out* para los cuatro brazos (sin bucle, K=2 fijo, K=4 fijo y adaptativo). Se indica que las cifras medidas viven en `results/` y `REPORT.md`, pero no están incluidas en la información proporcionada.

## Requisitos de hardware

- Entrenamiento e inferencia en CPU: el prototipo está diseñado para entrenar en CPU; no hay datos de VRAM porque no se publican pesos ni se especifica el tamaño del modelo.
- Configuración de hilos recomendada: la demo y los tests fijan `torch.set_num_threads(1)`; en el equipo de 4 núcleos del autor, los 4 hilos por defecto hacían significativamente más lentas las pasadas pequeñas.
- GPU: no disponible (no se indica VRAM, ni modelos de GPU compatibles, ni si cabe en tarjetas de consumo).
- Opciones de despliegue software: no disponible; solo se documentan scripts locales de entrenamiento, evaluación y comparación de modos (`scripts/demo_train.py`, `scripts/evaluate.py`, `scripts/compare_modes.py`, `scripts/run_prototype.py`) y los tests con `pytest`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restricción de caché relevante para hardware: la caché incremental es solo de secuencia única; cada pasada del bucle tiene su propia caché de KV/estado y los tokens detenidos arrastran sus últimas claves, valores y estado. La decodificación por lotes con parada dura y caché compartida no está implementada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye tamaños de parámetros ni resultados que permitan comparar con alternativas de la misma categoría. A título cualitativo, la card solo afirma que el prototipo no reivindica superioridad sobre otros modelos ni integración con el motor Zeref, el pin de Zeref o el grafo ONNX del navegador.

## Limitaciones y advertencias

- Es un prototipo de investigación; no está integrado en el pin de Zeref, en el motor ni en el grafo ONNX del navegador.
- No declara licencia, idiomas, pipeline ni tipos de cuantización; no hay pesos publicados en el repositorio (0,0 GB), por lo que no es desplegable tal cual.
- Vocabulario de demostración pequeño y tarea incorporada de copia/inversión mixta; el archivo de texto opcional no se usa en la demo de cuatro brazos.
- La caché incremental sólo funciona con una secuencia; la decodificación con parada dura y caché compartida en modo batched no está implementada.
- En modo batched con valores de `K_used` mixtos se ejecutan todas las pasadas para todos los tokens, por lo que el ahorro de cómputo de la parada adaptativa solo se materializa cuando todo el lote ha parado.
- La señal `cond62` de la demo es sintética y cubre únicamente los slots 54 y 55; no se describe ningún dataset real ni composición de entrenamiento, lo que impide evaluar sesgos.
- La propia card rechaza explícitamente cualquier afirmación de consciencia, memoria biológica, entrada cuántica en vivo o superioridad frente a otros modelos.
- Riesgo de alucinación: no evaluable con la información disponible, pero estructuralmente alto dado el tamaño reducido y el vocabulario de demostración.
- Restricciones de licencia para uso comercial: desconocidas; ante la ausencia de licencia declarada debe asumirse que no hay permisos explícitos de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phera-ra/zeref-dynamic-loop-prototype
- Papers: no disponible
- Blogs o informes: no disponible (la card referencia `REPORT.md` y `results/` dentro del repositorio, sin URL directa proporcionada)
- Repositorios o demos: no disponible fuera del propio repositorio de Hugging Face
