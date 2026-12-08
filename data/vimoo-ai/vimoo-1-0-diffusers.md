# Vimoo-AI/Vimoo-1.0-Diffusers

## Resumen

Vimoo-1.0-Diffusers es un modelo de generacion de video (texto-a-video e imagen-a-video) publicado por Vimoo-AI bajo licencia Apache 2.0. Se distribuye como pesos autocontenidos en formato Modular Diffusers, la nueva abstraccion de la libreria diffusers que empaqueta todos los componentes de un pipeline (denoiser, VAE, text encoders) en un unico repositorio y permite seleccionar el flujo de trabajo mediante el parametro `workflow` (`t2v` o `i2v`). El modelo esta pensado para generar clips de video a partir de una descripcion textual o de una imagen inicial, tarea conocida como image-text-to-video.

El denoiser del modelo ronda los 11.700 millones de parametros (11.696.932.656 segun los safetensors), lo que lo situa en la gama alta de los modelos de difusion para video, comparable en escala a otros difusores de video de gran tamano. El repositorio ocupa 65,5 GB, coherente con pesos en bfloat16 mas los componentes auxiliares. La model card indica que tanto el flujo T2V como el I2V comparten aproximadamente ese tamano de denoiser por tarea.

La relevancia de esta ficha es doble: por un lado, es un modelo de generacion de video de gran escala con licencia permisiva (Apache 2.0), algo poco habitual en esta categoria; por otro, su empaquetado como Modular Diffusers simplifica el despliegue al evitar la gestion manual de multiples submodelos. No obstante, el modelo se publico en diciembre de 2026 con cero descargas y cero likes, y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser transformer) para generacion de video; empaquetado Modular Diffusers |
| Parametros totales | 11.696.932.656 (~11,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud de prompt y del numero de frames; no especificado) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan variantes GGUF/INT8 oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Modular Diffusers) |

## Arquitectura y entrenamiento

El modelo se presenta como un pipeline de difusion para video con dos flujos de trabajo intercambiables: `t2v` (texto-a-video) e `i2v` (imagen-a-video). El componente principal es un denoiser de aproximadamente 11,7B de parametros que opera sobre latentes de video; el pipeline incluye ademas un VAE y al menos un text encoder. La model card menciona la posibilidad de incorporar opcionalmente un encoder y tokenizer ByT5 (`text_encoder_2`, `tokenizer_2`) para renderizar texto entre comillas en el video, lo que sugiere que el modelo base no incluye ese componente por defecto y que la representacion de glifos es una capacidad opcional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino por preferencias. Tampoco se detallan innovaciones tecnicas como atencion lineal, decodificacion especulativa o estrategias de compresion temporal. La model card remite a una pagina de investigacion (vimoo.ai/research) y a un repositorio en GitHub para obtener el informe tecnico, pero esos contenidos no estan incluidos en la informacion proporcionada. La arquitectura concreta del denoiser (por ejemplo, si es un transformer de difusion tipo DiT o un UNet) no se especifica.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante el flujo `t2v`.
- Generacion de video a partir de una imagen inicial mas un prompt (image-to-video) mediante el flujo `i2v`.
- Control de la generacion mediante semilla (`generator`) para reproducibilidad.
- Exportacion de resultados a MP4 a 24 fps mediante `export_to_video`.
- Renderizado opcional de texto entre comillas en el video si se adjunta un encoder ByT5 compatible (`text_encoder_2` y `tokenizer_2`).
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, sino un generador de video).
- No se documentan capacidades de audio, vision comprensiva ni modo de razonamiento explicito.

## Casos de uso

- Generacion de clips publicitarios: a partir de un prompt descriptivo se pueden producir videos cortos para redes sociales o campanas, usando el flujo `t2v` con semillas fijas para mantener coherencia entre variantes.
- Animacion de imagenes de producto: el flujo `i2v` permite animar una fotografia estatica de un producto (por ejemplo, un primer plano de un objeto) con un prompt que describa el movimiento de camara o la iluminacion, util para catalogos y e-commerce.
- Previsualizacion de storyboards: guionistas y directores pueden convertir descripciones textuales de escenas en clips preliminares para validar encuadres y ritmo antes de rodar.
- Creacion de contenido para videojuegos: generacion de cinemáticas o fondos animados a partir de arte conceptual, aprovechando la capacidad de partir de una imagen inicial.
- Prototipado de efectos visuales: el modelo puede generar variaciones de una escena a partir de una imagen base y distintos prompts para explorar movimientos de camara o cambios de iluminacion.
- Educacion y divulgacion: generacion de animaciones explicativas breves a partir de texto, especialmente si se necesita renderizar texto entre comillas en el video mediante el encoder ByT5 opcional.
- Investigacion en generacion de video: el empaquetado Modular Diffusers facilita la experimentacion con distintos componentes (VAE, text encoders) sin reescribir el pipeline, lo que resulta util para estudiar el efecto de cada modulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 y ~11,7B de parametros en el denoiser, se necesitan al menos ~24 GB solo para el denoiser, mas el VAE y los text encoders; en la practica se recomienda un minimo de 40-48 GB de VRAM para el pipeline completo en bfloat16.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o GPU de gama profesional con 48 GB o mas (por ejemplo, RTX A6000, L40S). Para consumer GPU de 24 GB (RTX 4090) probablemente sea necesario cuantizar o descargar componentes a CPU, aunque no se documentan variantes cuantizadas oficiales.
- Cabe en consumer GPU: no de forma holgada en bfloat16; en GPUs de 24 GB requeriria cuantizacion o gestion de memoria fuera de lo documentado.
- Opciones de despliegue: la via oficial es `diffusers` con `ModularPipeline.from_pretrained(..., workflow="t2v"|"i2v")` y `load_components(dtype=torch.bfloat16)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video en este formato).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A nivel cualitativo, se puede senalar que Vimoo-1.0 se posiciona en la categoria de difusores de video de gran escala (~11,7B de parametros) con licencia Apache 2.0, lo que lo diferencia de alternativas con licencias mas restrictivas; sin embargo, no se aportan datos de rendimiento que permitan una comparacion rigurosa con otros modelos de texto-a-video o imagen-a-video.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vimoo-1.0-Diffusers | ~11,7B | No disponible | Apache 2.0 | Hugging Face (diffusers) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo publicado con cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en produccion ni validacion independiente.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- Solo soporta ingles; los prompts en otros idiomas pueden degradar la calidad.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir artefactos, incoherencias temporales o contenido no solicitado.
- La representacion de texto en el video requiere un encoder ByT5 opcional que no viene incluido por defecto; sin el, el texto entre comillas puede no renderizarse correctamente.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos no especificados, es probable que herede sesgos de esos datos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el informe tecnico antes de desplegarlo en produccion.
- El repositorio ocupa 65,5 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga.
- No se documentan limitaciones de longitud de contexto ni de numero maximo de frames; se desconoce la duracion maxima de video soportada.

## Enlaces

- Hugging Face: https://huggingface.co/Vimoo-AI/Vimoo-1.0-Diffusers
- Pagina principal / informe tecnico: https://vimoo.ai
- Investigacion: https://vimoo.ai/research
- Repositorio original en GitHub: https://github.com/Vimoo-AI/Vimoo-1.0
- Pesos legacy (fork): https://huggingface.co/Vimoo-AI/Vimoo-1.0-Video
- Documentacion de Modular Diffusers: https://huggingface.co/docs/diffusers/main/en/modular_diffusers/overview
