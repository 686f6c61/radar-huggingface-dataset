# toolathlon-eval-02/Annoy-PyEdu-Rs

## Resumen

`toolathlon-eval-02/Annoy-PyEdu-Rs` es una página de recurso de un proyecto de investigación (denominado "Annoy" y "Annoy++") que, aunque alojada en el Hub de Hugging Face bajo el identificador de un modelo, corresponde en realidad a un **conjunto de datos** (`Annoy-PythonEdu-Rs`) y no a un modelo entrenado con pesos publicados. La model card actúa como índice de la colección "specx", enlazando el dataset, su versión en bruto y cuatro variantes de modelos derivados de tres bases distintas (Qwen 2.5 7B Coder, LLaMA 3.1 8B y DeepSeek v2 Lite Coder).

El proyecto aborda la síntesis de trayectorias de ejecución de código para tareas de razonamiento y evaluación. Según la propia model card, el equipo descarta generar trayectorias mediante ejecución determinista (por la dificultad de invertir la función de entrada) y opta por un enfoque totalmente basado en LLM, usando DeepSeek-V2.5 para sintetizar las respuestas por su relación coste/rendimiento. Por requisitos de cumplimiento de sus colaboradores, solo se libera el subconjunto PythonEdu-Rs del dataset completo.

La relevancia de esta entrada es, por tanto, documental: sirve para localizar los datasets y los checkpoints asociados al proyecto, pero no contiene información técnica de un modelo desplegable. No se dispone de arquitectura, tamaño, contexto ni licencia del supuesto modelo en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el modelo; el dataset asociado declara odc-by |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del supuesto modelo. La model card describe únicamente el proceso de construcción del dataset: se generan trayectorias de ejecución de código mediante un enfoque completamente basado en LLM, empleando DeepSeek-V2.5 como modelo sintetizador. El texto justifica esta decisión por dos motivos: la imposibilidad práctica de obtener una función inversa determinista para predecir entradas, y las limitaciones de expresividad y generalización de las trayectorias construidas automáticamente con plantillas predefinidas frente al razonamiento en lenguaje natural de forma libre.

La colección enlazada incluye checkpoints derivados de tres modelos base (Qwen 2.5 7B Coder, LLaMA 3.1 8B y DeepSeek v2 Lite Coder), cada uno con dos etapas ("Stage 1" y "Stage 2") y dos variantes ("Annoy" y "Annoy++"). No se detallan hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- No se describen capacidades específicas del modelo en la información disponible.
- La model card menciona síntesis de trayectorias de ejecución de código y razonamiento en lenguaje natural como parte del pipeline de generación de datos, pero no atribuye estas capacidades a un checkpoint concreto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- **Evaluación de modelos de código con trayectorias sintéticas**: el subconjunto PythonEdu-Rs puede emplearse como banco de pruebas para medir la capacidad de un modelo de generar trayectorias de ejecución plausibles en tareas educativas de Python, comparando la salida del modelo con las trayectorias sintetizadas por DeepSeek-V2.5.
- **Investigación en síntesis de datos de razonamiento**: el dataset permite estudiar hasta qué punto las trayectorias generadas por LLM son más expresivas y generalizables que las construidas con plantillas, tal y como plantea la model card.
- **Entrenamiento o ajuste fino supervisado de modelos de código**: los checkpoints de la colección (variantes "Stage 1" y "Stage 2" sobre Qwen 2.5 7B Coder, LLaMA 3.1 8B y DeepSeek v2 Lite Coder) pueden servir como punto de partida para experimentos de ajuste con datos de trayectorias, siempre que se verifiquen las licencias de cada modelo base.
- **Reproducción de experimentos del proyecto "specx"**: la página de proyecto y el repositorio enlazados permiten replicar el pipeline de generación y evaluación descrito, útil para grupos que quieran validar los resultados del paper asociado.
- **Análisis de coste/rendimiento en generación de datos sintéticos**: el uso declarado de DeepSeek-V2.5 como sintetizador permite estudiar el equilibrio entre calidad de trayectorias y coste de generación frente a alternativas de mayor precio.
- **Auditoría de subconjuntos liberados parcialmente**: dado que solo se publica PythonEdu-Rs por requisitos de cumplimiento, el dataset puede usarse para analizar qué sesgos o coberturas introduce la liberación parcial respecto al conjunto completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

Nota: la página corresponde a un dataset, no a un checkpoint con pesos, por lo que no aplican requisitos de inferencia. Los modelos de la colección enlazada (bases de 7B y 8B, y DeepSeek v2 Lite Coder) requerirían consultar sus propias fichas para estimar VRAM y opciones de despliegue.

## Comparativa con modelos similares

No disponible. La información proporcionada no describe un modelo con arquitectura y métricas comparables, sino un recurso de dataset con checkpoints derivados de tres bases distintas. Como referencia de las bases mencionadas en la colección:

| Base | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen 2.5 7B Coder | Modelo de código, 7B | no disponible en esta ficha | no disponible en esta ficha | checkpoints "spec" en la colección |
| LLaMA 3.1 8B | Modelo generalista, 8B | no disponible en esta ficha | no disponible en esta ficha | checkpoints "spec" en la colección |
| DeepSeek v2 Lite Coder | Modelo de código (MoE) | no disponible en esta ficha | no disponible en esta ficha | checkpoints "spec" en la colección |

## Limitaciones y advertencias

- La entrada del Hub está etiquetada como modelo, pero su contenido es un dataset y un índice de recursos; no debe tratarse como un modelo listo para inferencia.
- La licencia del supuesto modelo no está declarada; la única licencia explícita es odc-by para el dataset, lo que no cubre necesariamente el uso de los checkpoints de la colección.
- El dataset liberado es solo un subconjunto (PythonEdu-Rs) del conjunto completo, por lo que los resultados obtenidos con él no son extrapolables al total.
- Las trayectorias se sintetizan con DeepSeek-V2.5, de modo que el dataset hereda los sesgos y errores de ese modelo generador.
- Riesgo de alucinación en las trayectorias generadas: al ser respuestas sintetizadas por LLM y no ejecuciones verificadas deterministamente, pueden contener pasos plausibles pero incorrectos.
- Idiomas soportados no declarados; no hay garantía de cobertura multilingüe.
- Los enlaces a paper, página de proyecto y repositorio aparecen con marcadores de posición (`xxxx.xxxxx`) y rutas de usuario genéricas, por lo que su validez no está confirmada.
- No se especifican restricciones de uso comercial más allá de la licencia odc-by del dataset.

## Enlaces

- Página en Hugging Face: https://huggingface.co/toolathlon-eval-02/Annoy-PyEdu-Rs
- Dataset Annoy-PyEdu-Rs: https://huggingface.co/datasets/toolathlon-eval-02/Annoy-PyEdu-Rs
- Dataset en bruto: https://huggingface.co/datasets/toolathlon-eval-02/Annoy-PyEdu-Rs-Raw
- Colección "specx": https://huggingface.co/collections/toolathlon-eval-02/specx-67a978e28fd926b56a4f55a2
- Página de proyecto: https://specx.github.io/
- Repositorio: https://github.com/tooalthon-user-11-sketch/Annoy
- Paper (marcador de posición): https://huggingface.co/papers/xxxx.xxxxx
- Checkpoints Qwen 2.5 7B Coder: https://huggingface.co/toolathlon-eval-02/qwen2.5-7b-coder_spec_stage1 y https://huggingface.co/toolathlon-eval-02/qwen2.5-7b-coder_spec
- Checkpoints LLaMA 3.1 8B: https://huggingface.co/toolathlon-eval-02/llama3.1-8b_spec_stage1 y https://huggingface.co/toolathlon-eval-02/llama3.1-8b_spec
- Checkpoints DeepSeek v2 Lite Coder: https://huggingface.co/toolathlon-eval-02/dsv2-lite-coder_spec_stage1 y https://huggingface.co/toolathlon-eval-02/dsv2-lite-coder_spec
