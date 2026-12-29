# stdlogits/drowse-web-qwen3-4b

## Resumen
`stdlogits/drowse-web-qwen3-4b` es una distribución de Qwen3-4B preparada específicamente para drowse.ai, una aplicación que ejecuta el modelo en el navegador mediante WebGPU y lee y dirige sus activaciones durante la generación. El repositorio no es un checkpoint convencional de Transformers, sino un conjunto de artefactos de navegador: pesos cuantizados, tokenizador y un paquete de geometría (estadísticas neutrales y variedades de conceptos por defecto para cada contexto).

El modelo base es Qwen/Qwen3-4B, cuantizado a 4 bits (`q4f32_1`: pesos de 4 bits con cómputo en float32) y ejecutado por melatonin, el motor WebGPU de drowse. El repositorio ocupa 8,4 GB e incluye dos ventanas de contexto, de 2048 y 4096 tokens. Su interés actual reside en la combinación de inferencia 100 % local en navegador con técnicas de interpretabilidad (lentes R y S, unidades y neuronas de atención) aplicadas sobre las activaciones del modelo.

La licencia es mixta y se aplica por componente (`mixed-artifact-licenses`), por lo que hay que consultar LICENSES.md antes de reutilizar los pesos o los paquetes de interpretabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B (arquitectura exacta de Qwen3-4B no detallada en la información disponible) |
| Parametros totales | 4B (según el modelo base Qwen/Qwen3-4B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes configuradas) |
| Tipos de cuantizacion | `q4f32_1`: pesos 4 bits, cómputo float32 (cuantización de MLC LLM) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | `other` / `mixed-artifact-licenses` (por componente; ver LICENSES.md) |
| Formato de pesos | Artefactos MLC LLM para WebGPU (librería `mlc-llm`, safetensors en el repo); no es un checkpoint de Transformers |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B y se redistribuye como artefacto cuantizado por MLC LLM en formato `q4f32_1`, con pesos de 4 bits y aritmética en float32, pensado para ejecutarse con melatonin, el motor WebGPU de drowse. La información disponible no detalla el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que debe consultarse la model card original de Qwen3-4B para esos datos.

La capa diferencial de esta distribución son los paquetes de interpretabilidad bajo `packs/`. Incluye dos lentes propios (R y S) ajustados sobre activaciones del modelo con FineWeb-Edu (`sample-10BT`, revisión `87f09149`): la lente R indica a qué disposición del modelo apunta un vector y la lente S qué tokens de entrada parece haber leído. Además, hay unidades (lecturas y contrastes por capa para neuronas y cabezas de atención) y neuronas de atención en `packs/attention`, obtenidas mediante análisis de componentes independientes sobre claves, consultas y salidas de cada cabeza, con datos de 1.200 pasajes de 256 tokens. Los manifiestos registran el corpus exacto y su hash, y los paquetes contienen matrices y estadísticas ajustadas, no texto del corpus.

## Capacidades
- Generación de texto conversacional en el navegador mediante WebGPU, con ventanas de 2048 o 4096 tokens.
- Lectura de activaciones en tiempo de generación mediante las lentes R y S, unidades y neuronas de atención, lo que permite inspeccionar y dirigir el comportamiento del modelo.
- Inspección por capa de neuronas y cabezas de atención, con contrastes ligados a las estadísticas neutrales del paquete de geometría.
- Análisis de atención a nivel de componente independiente (direcciones de claves, consultas y salidas de cada cabeza).
- Ejecución 100 % local en cliente sin backend de servidor, al ser artefactos WebGPU.
- Capacidades heredadas de Qwen3-4B (razonamiento, código, multilingüismo, tool calling) no están verificadas ni documentadas en la información disponible para esta distribución.

## Casos de uso
- Experimentos de interpretabilidad en el navegador: cargar el modelo junto con `packs/` y observar las lentes R y S mientras se genera texto para estudiar qué tokens de entrada condicionan cada respuesta, sin necesidad de infraestructura de servidor.
- Educación y divulgación sobre mecánica interna de LLM: usar las unidades y neuronas de atención para mostrar capa a capa cómo se activan neuronas y cabezas ante prompts concretos en una interfaz web.
- Prototipado de steerings o edición de activaciones: aprovechar las direcciones ajustadas (lentes y neuronas de atención) para modular la generación en tiempo real y validar hipótesis de control conductual.
- Chat local en el cliente con privacidad por diseño: el modelo corre íntegramente en WebGPU, de modo que los prompts no salen del dispositivo, adecuado para demos o aplicaciones con requisitos de privacidad.
- Análisis de atribución de atención: con `packs/attention` y los 1.200 pasajes de 256 tokens de referencia, estudiar qué cabezas contribuyen a qué predicciones en tareas de evaluación reproducibles.
- Integración en drowse.ai: la propia aplicación instala estos artefactos desde su catálogo, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero, lo que sirve como caso de despliegue reproducible en cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en cliente vía WebGPU: requiere un navegador con soporte WebGPU y una GPU compatible; el repositorio pesa 8,4 GB, por lo que hay que prever espacio en disco y ancho de banda de descarga.
- VRAM estimada: no disponible de forma explícita; con pesos de 4 bits y un modelo de 4B, el peso de los parámetros ronda los 2 GB, más overhead de contexto y del motor WebGPU (cifra concreta no publicada).
- GPU recomendadas: no disponible en la información proporcionada; el diseño apunta a GPU de consumo con WebGPU, pero no se listan modelos concretos.
- Opciones de despliegue: el motor previsto es melatonin (WebGPU) a través de drowse.ai; no es un checkpoint de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no son vías soportadas según la documentación disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen3-4b | 4B | 2048 / 4096 | MLC LLM cuantizado 4 bits, WebGPU (melatonin) | mixed-artifact-licenses | Incluye paquetes de interpretabilidad (lentes R/S, unidades, neuronas de atención) |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | Transformers / safetensors | licencia de Qwen3-4B (consultar model card) | Modelo base sin cuantizar ni artefactos WebGPU |
| Otras distribuciones WebGPU de Qwen3-4B | 4B | variable | MLC LLM / WebGPU | variable | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias
- No es un checkpoint de Transformers: está pensado para instalarse a través de drowse.ai, que fija revisiones inmutables y verifica SHA-256; usarlo fuera de ese flujo puede requerir trabajo adicional.
- La licencia es mixta y se aplica por componente; hay que revisar LICENSES.md y la licencia de Qwen3-4B antes de cualquier uso comercial.
- Los paquetes de interpretabilidad (lentes, unidades, neuronas de atención) son ajustes estadísticos sobre activaciones y no garantizan explicaciones causales fiables; sus conclusiones deben tratarse como hipótesis.
- Los datos de idiomas soportados no están disponibles en esta ficha; deben consultarse en la model card de Qwen3-4B.
- El contexto está limitado a 2048 o 4096 tokens según la variante, muy por debajo de modelos actuales de contexto largo.
- Rendimiento y latencia dependen de la GPU del cliente y del navegador; no hay cifras publicadas.
- Riesgo de alucinación y sesgos heredados de Qwen3-4B: no se documentan evaluaciones específicas en esta distribución.

## Enlaces
- Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-4b
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen3-4b/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Motor melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
