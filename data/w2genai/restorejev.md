# W2GenAI/RestoreJev

## Resumen

RestoreJev es un adaptador LoRA de rango 256, acompañado de una cabeza de puntuación (scoring head), que se monta sobre el modelo base Qwen/Qwen3.5-9B para convertir un modelo de lenguaje multimodal en un agente de restauración de imagen. Lo desarrollan investigadores de la Hong Kong University of Science and Technology (Guangzhou) y de la propia HKUST, y su propuesta es que el modelo decida, en cada paso, qué herramienta de restauración aplicar sobre la imagen: puntúa 23 herramientas más una acción STOP en un único forward pass y la herramienta seleccionada edita la imagen.

La relevancia del enfoque es doble: por un lado, plantea la restauración de imagen como un problema de decisión agéntica secuencial en lugar de una única pasada de una red especializada; por otro, el mismo checkpoint soporta tres objetivos de restauración distintos (fidelidad, equilibrado y perceptual) cambiando únicamente la política de decisión. El repo ocupa 3,3 GB y contiene los pesos LoRA (3,28 GB), la configuración PEFT y los parámetros de la cabeza de puntuación.

No hay información pública en la model card sobre licencia, idiomas, pipeline ni resultados de benchmarks más allá de dos cifras agregadas en MiO100, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B; incluye scoring head para selección de herramientas |
| Parametros totales | No disponible (el adaptador LoRA pesa 3,28 GB en safetensors; el backbone Qwen3.5-9B se descarga aparte) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), adapter_config.json, scoring_head.json, SHA256SUMS |

## Arquitectura y entrenamiento

RestoreJev no es un modelo de restauración de imagen entrenado desde cero, sino un adaptador LoRA de rango 256 añadido a Qwen3.5-9B junto con una cabeza de puntuación que mapea la salida del modelo a un espacio de decisión de 24 opciones: 23 herramientas de restauración y STOP. En cada paso del bucle agéntico, el modelo evalúa el estado actual de la imagen y emite una puntuación por herramienta en un solo forward pass; la herramienta elegida se ejecuta y modifica la imagen, y el proceso se repite hasta que el modelo selecciona STOP.

Las herramientas disponibles provienen de repositorios upstream externos (la model card enlaza a `docs/toolbox.md` del repositorio de GitHub) e incluyen modelos como Real-HAT-GAN, X-Restormer, HAT-L y PiSA-SR, entre otras. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO o algún otro esquema de alineamiento. Tampoco se especifica el método de entrenamiento del adaptador más allá de su naturaleza LoRA.

La innovación técnica declarada es el concepto de "System One Decisions": decisiones de un solo paso, sin cadena de pensamiento explícita, que seleccionan la siguiente herramienta a partir del estado visual actual. El mismo checkpoint sirve para los tres objetivos de restauración, lo que sugiere que la política de decisión se condiciona en tiempo de inferencia mediante la configuración de la cabeza de puntuación o del prompt.

## Capacidades

- Selección agéntica de herramientas: puntúa 23 herramientas de restauración de imagen más STOP en un único forward pass.
- Restauración de imagen multi-objetivo: soporta los modos `fidelity` (preservar la estructura original), `balanced` (equilibrio entre fidelidad y calidad perceptual) y `perceptual` (recuperar textura visualmente distinta) con el mismo checkpoint.
- Razonamiento visual: hereda las capacidades de visión de Qwen3.5-9B como backbone.
- Ejecución iterativa: el bucle de decisión-acción se repite hasta que el modelo emite STOP.
- Control de calidad perceptual: en el modo `perceptual` puede generar detalle que no estaba en la escena original, según advierte la propia model card.
- Capacidades de tool calling genéricas: no documentadas explícitamente para este adaptador; las capacidades de function calling del backbone no se detallan en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Restauración de fotografías antiguas o dañadas: el agente encadena varias herramientas (por ejemplo, Real-HAT-GAN → X-Restormer → HAT-L en modo `fidelity`) para recuperar estructura sin inventar contenido, lo que resulta adecuado para archivo y documentación histórica.
- Mejora de imágenes de baja calidad en pipelines de visión por computador: usar el modo `balanced` como paso de preprocesado antes de un detector o un clasificador, aprovechando que el agente decide qué herramienta aplicar según el tipo de degradación.
- Restauración con prioridad perceptual para contenido creativo: en modo `perceptual` (PiSA-SR → X-Restormer), útil para material de marketing o ilustración donde prima la nitidez aparente sobre la fidelidad literal.
- Automatización de flujos de superresolución en producción: el bucle de decisión permite sustituir cadenas fijas de modelos por una política aprendida, con un coste medido de 2,06 s por imagen en una H200 con los modelos precargados (48 imágenes, modo balanced).
- Evaluación comparativa de herramientas de restauración: al puntuar 23 herramientas, el adaptador puede usarse como selector para estudiar qué operador conviene en cada tipo de degradación.
- Procesado por lotes de datasets de imagen: el modo `fidelity` reporta 21,42 dB de PSNR RGB sobre 1.440 imágenes de MiO100, lo que permite usarlo como baseline reproducible en experimentos de restauración.
- Integración en asistentes de edición de imagen: el modelo puede recibir una imagen y un objetivo en lenguaje natural y decidir la secuencia de operadores, siempre que se disponga del backbone y del toolbox completo.

## Benchmarks y rendimiento

| Setting | Resultado |
|---|---|
| Fidelity · 1.440 imágenes (MiO100) | 21,42 dB RGB PSNR |
| Balanced · 48 imágenes, una H200, modelos precargados | 2,06 s por imagen |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparativas numéricas frente a otros métodos de restauración más allá de las dos cifras anteriores.

## Requisitos de hardware

- El adaptador LoRA ocupa 3,28 GB en safetensors; el backbone Qwen3.5-9B debe descargarse por separado, por lo que la VRAM total depende del backbone y de las 23 herramientas de restauración que se carguen.
- La model card reporta 2,06 s por imagen en una NVIDIA H200 con los modelos precargados (48 imágenes, modo balanced).
- No se especifica VRAM mínima ni máxima en la información disponible.
- No se indica si el conjunto completo cabe en GPU de consumo (RTX 4090, etc.); el backbone de 9B y el toolbox de restauración hacen improbable un despliegue en GPU de gama media sin cuantización, pero este dato no está confirmado.
- Opciones de despliegue: el flujo oficial es el repositorio de GitHub (`python3 -m tools.download_weights --adapter-only` y los scripts de quick start), con la variable de entorno `RJ_ADAPTER` para apuntar a una copia local de los tres ficheros de inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo el dato de 2,06 s por imagen en H200 con modelos precargados; no hay cifras para otras GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros adaptadores LoRA de restauración de imagen ni con modelos de restauración especializados (Real-ESRGAN, HAT, X-Restormer, etc.) más allá de que estos últimos aparecen como herramientas del toolbox. Tampoco se detallan alternativas de agentes visuales comparables.

## Limitaciones y advertencias

- La model card advierte explícitamente de que los detalles generados pueden desviarse de la escena original; recomienda preservar la imagen de entrada para comparación.
- El modo `perceptual` prioriza textura visualmente distinta sobre fidelidad, por lo que no es adecuado cuando se requiere reconstrucción fiel.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del backbone Qwen3.5-9B y de las herramientas upstream antes de desplegar.
- Idiomas soportados no disponibles; no se documenta el comportamiento multilingüe del adaptador.
- Longitud de contexto no disponible; se desconoce cuántas iteraciones o cuánta información visual puede mantener el agente en el bucle de decisión.
- Dependencia fuerte de repositorios externos: el backbone y las 23 herramientas de restauración se descargan de sus repositorios upstream, lo que añade superficie de fallo y requisitos de versiones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción ni de validación independiente.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un adaptador sobre un modelo de lenguaje multimodal, hereda los sesgos del backbone, que no se detallan.
- Los ficheros de inferencia (adapter_model.safetensors, adapter_config.json, scoring_head.json) deben mantenerse juntos; la model card incluye SHA256SUMS para verificación de integridad.

## Enlaces

- Hugging Face: https://huggingface.co/W2GenAI/RestoreJev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Website del proyecto: https://w2genai-lab.github.io/RestoreJev/
- Paper: https://w2genai-lab.github.io/RestoreJev/assets/RestoreJev.pdf
- Código: https://github.com/W2GenAI-Lab/RestoreJev
- Quick start: https://github.com/W2GenAI-Lab/RestoreJev#quick-start
- Documentación del toolbox: https://github.com/W2GenAI-Lab/RestoreJev/blob/main/docs/toolbox.md
- Vídeo: https://w2genai-lab.github.io/RestoreJev/#video
- Resultados del benchmark: https://w2genai-lab.github.io/RestoreJev/#results
- Comparador de métodos: https://w2genai-lab.github.io/RestoreJev/#compare
- Perfil de Song Fei: https://feisong123.github.io/
- Perfil de Tian Ye: https://owen718.github.io/
- Perfil de Lei Zhu: https://sites.google.com/site/indexlzhu/home
