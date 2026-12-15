# pruna-test/test-save-tiny-random-llama4-smashed

## Resumen

`pruna-test/test-save-tiny-random-llama4-smashed` es un modelo de generación de texto publicado por la organización pruna-test y creado con la librería Pruna, un framework de optimización de modelos orientado a desarrolladores. El modelo se construye sobre la arquitectura `llama4_text` de la familia Llama 4, pero con pesos de inicialización aleatoria y dimensiones reducidas (6.519.792 parámetros totales según los metadatos del Hub), por lo que se trata de un checkpoint de test o de ejemplo, no de un modelo entrenado para tareas reales.

Su relevancia es de tipo práctico y de ingeniería: sirve como caso de referencia para validar el flujo de compresión y "smashing" de Pruna, así como para probar la carga de modelos con la librería `transformers` y con `PrunaModel.from_pretrained()`. La configuración de compresión almacenada en `smash_config.json` muestra que todas las técnicas de optimización están desactivadas (`awq`, `gptq`, `hqq`, `torch_compile`, etc. a `false`), con `batch_size: 1` y `device: cpu`, lo que indica que el artefacto es un volcado de prueba sin optimizaciones aplicadas.

No dispone de model card con datos de entrenamiento, idiomas, licencia ni benchmarks. Cualquier uso en producción queda descartado por su naturaleza aleatoria y de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama4_text (familia Llama 4, configuración tiny) |
| Parametros totales | 6.519.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (configuración de compresión con todas las técnicas a `false`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `llama4_text`, la implementación de texto de la familia Llama 4 disponible en `transformers`. El identificador del repositorio (`tiny-random-llama4`) y el recuento de parámetros (aproximadamente 6,5 millones) confirman que se trata de una configuración reducida con pesos inicializados de forma aleatoria, típica de los checkpoints de prueba internos de Hugging Face (`hf-internal-testing/tiny-random-llama4`), sobre la que se ha aplicado el pipeline de guardado de Pruna.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de alineación (RLHF, DPO). El archivo `smash_config.json` documenta que no se aplicó ninguna técnica de compresión: todas las banderas de optimización (`awq`, `gptq`, `hqq`, `llm_int8`, `torch_compile`, `torchao`, `kvpress`, `sage_attn`, entre otras) están a `false`, y los únicos campos activos son `batch_size: 1`, `device: "cpu"` y `load_fns: ["transformers"]`.

## Capacidades

- Generación de texto mediante la interfaz estándar de `transformers` (pipeline `text-generation`).
- Carga a través de `PrunaModel.from_pretrained()` para reproducir el flujo de optimización de Pruna.
- Compatibilidad con `endpoints_compatible` según los tags del Hub.
- No dispone de capacidades reales de razonamiento, código, matemáticas, visión, tool calling ni agentes, al tratarse de pesos aleatorios sin entrenamiento.
- No hay soporte multilingüe verificado ni modo de razonamiento (etiquetas think) documentado.

## Casos de uso

- Pruebas unitarias de integración con Pruna: el modelo permite validar que `PrunaModel.from_pretrained()` carga correctamente un checkpoint guardado con el pipeline de smashing sin necesidad de descargar pesos grandes.
- Validación de pipelines de CI/CD: sirve como fixture ligero (6,5 M de parámetros, repo de 0,0 GB) para comprobar que un flujo de serialización y carga con `transformers` funciona de extremo a extremo.
- Desarrollo de herramientas de compresión: al incluir un `smash_config.json` con todas las técnicas desactivadas, es útil como línea base para comparar configuraciones de optimización antes de aplicarlas a modelos reales.
- Test de compatibilidad de la arquitectura `llama4_text`: permite verificar que una versión concreta de `transformers` reconoce y ejecuta el modelo sin errores de importación o de shapes.
- Benchmarking de infraestructura de inferencia: su tamaño reducido lo hace adecuado para medir latencia base de servidores (vLLM, TGI) sin el coste de un modelo grande.
- Reproducción de ejemplos de la documentación de Pruna: encaja como modelo de demostración para tutoriales de la librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (6,5 M de parámetros equivalen a unos 26 MB de pesos); en la práctica cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` (vía `AutoModelForCausalLM` o pipeline `text-generation`), `PrunaModel` de la librería Pruna; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de test sin entrenamiento, las métricas carecen de sentido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| pruna-test/test-save-tiny-random-llama4-smashed | 6,5 M | no disponible | Checkpoint de test para Pruna | no disponible |
| hf-internal-testing/tiny-random-llama4 | tiny (orden de millones) | no disponible | Checkpoint de test de Llama 4 en transformers | no disponible |
| Llama 4 (modelos oficiales de Meta) | no disponible en esta ficha | no disponible | Modelos de producción | Llama 4 Community License |

La comparación relevante es con el checkpoint base `hf-internal-testing/tiny-random-llama4`, del que este modelo deriva y del que solo se diferencia por el guardado mediante Pruna. Frente a los modelos oficiales de Llama 4, la diferencia de escala y propósito (test frente a producción) es total.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado, por lo que sus salidas son texto incoherente y no deben interpretarse como respuestas.
- Sin licencia declarada: no se especifican términos de uso comercial; debe tratarse como artefacto de test sin garantías.
- Sin idiomas documentados ni contexto declarado.
- Sin benchmarks ni métricas de calidad publicadas.
- El `smash_config.json` indica que no se aplicó ninguna optimización, por lo que el sufijo "smashed" del nombre no implica compresión efectiva en este artefacto.
- No apto para producción, atención al cliente, generación de código ni ningún caso de uso real.
- Repositorio de tamaño 0,0 GB y 0 likes: señales coherentes con un artefacto de prueba interno.

## Enlaces

- Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama4-smashed
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentación de Pruna: https://docs.pruna.ai/en/stable/
- Modelo base de referencia: https://huggingface.co/hf-internal-testing/tiny-random-llama4
- Comunidad Pruna en X/Twitter: https://twitter.com/PrunaAI
- Comunidad Pruna en GitHub: https://github.com/PrunaAI
- Comunidad Pruna en LinkedIn: https://www.linkedin.com/company/93832878/
- Comunidad Pruna en Discord: https://discord.gg/JFQmtFKCjd
- Comunidad Pruna en Reddit: https://www.reddit.com/r/PrunaAI/
