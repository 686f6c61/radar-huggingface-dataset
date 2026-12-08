# Vimoo-AI/Vimoo-1.0-Lite-Diffusers

## Resumen

Vimoo-1.0-Lite-Diffusers es un modelo de generación de vídeo (texto a vídeo e imagen a vídeo) publicado por Vimoo-AI bajo licencia Apache 2.0. Se distribuye como pesos autocontenidos en formato Modular Diffusers, pensados para cargarse directamente con la clase `ModularPipeline` de la librería diffusers. El modelo comparte un único transformer de aproximadamente 9.500 millones de parámetros para ambas tareas (T2V e I2V) mediante un esquema que el autor denomina "hidden-merge-split", lo que evita mantener dos redes separadas para texto a vídeo e imagen a vídeo.

La relevancia de esta ficha es doble: por un lado, es un modelo de difusión de vídeo de tamano medio (9,5B) con licencia permisiva, algo poco habitual en esta categoría, donde predominan licencias restrictivas o modelos de decenas de miles de millones de parámetros; por otro lado, su empaquetado como Modular Diffusers facilita la integración en pipelines existentes. El repo ocupa 38 GB y los pesos están en safetensors.

La información pública disponible es escasa: no hay resultados de benchmarks, no se detalla la composición del dataset de entrenamiento ni el número de tokens o horas de vídeo utilizadas, y la model card se limita a instrucciones de uso. Esta ficha refleja exclusivamente lo que el autor documenta, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (hidden-merge-split compartido entre T2V e I2V); empaquetado Modular Diffusers |
| Parametros totales | 9.526.443.328 (~9,5B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 según el ejemplo de la model card; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Modular Diffusers) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para generación de vídeo que unifica texto a vídeo (T2V) e imagen a vídeo (I2V) en un único conjunto de pesos. El autor describe el diseño como "hidden-merge-split", un mecanismo que combina las representaciones latentes de ambas modalidades dentro del mismo transformer en lugar de entrenar dos modelos independientes. El pipeline se distribuye como Modular Diffusers, lo que permite cargar componentes por separado (`pipe.load_components(dtype=torch.bfloat16)`) y sustituir codificadores de texto de forma opcional.

Un detalle técnico destacable es el uso opcional de un codificador ByT5 (`text_encoder_2` y `tokenizer_2`) para renderizar texto entrecomillado dentro del vídeo (rótulos, carteles, grafismos). Según la model card, ambos flujos funcionan sin ese componente; solo se necesita si se quiere generar texto legible en la escena. No se han publicado datos sobre el volumen de entrenamiento (número de clips, horas de vídeo, resolución nativa), la composición del dataset, ni si se aplicaron etapas de ajuste fino con preferencias humanas (RLHF/DPO). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con control por prompt en inglés.
- Generación de vídeo a partir de una imagen inicial (image-to-video), animando el primer fotograma con instrucciones textuales de movimiento de cámara y escena.
- Generación de vídeo condicionada por texto e imagen simultáneamente (pipeline `image-text-to-video`).
- Renderizado opcional de texto entrecomillado dentro del vídeo mediante un codificador ByT5 adjuntable.
- Control de reproducibilidad mediante semilla (`torch.Generator().manual_seed(...)`).
- Exportación directa a MP4 a 24 fps con `export_to_video`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo "thinking"; es un modelo generativo de vídeo, no un LLM conversacional.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Prototipado rápido de anuncios: generar clips de 24 fps a partir de un prompt en inglés para validar conceptos creativos antes de producir con herramientas comerciales, gracias a la licencia Apache 2.0 que permite uso comercial sin restricciones de atribución.
- Animación de storyboards: tomar un fotograma clave dibujado o renderizado y animarlo con image-to-video para presentar una secuencia a clientes o inversores sin equipo de animación.
- Previsualización de videojuegos: generar cinemáticas o fondos animados a partir de arte conceptual estático, usando el modo I2V para mantener la coherencia con el estilo visual del juego.
- Generación de material para redes sociales: producir clips cortos con movimiento de cámara controlado por prompt ("the camera slowly pushes in...") para cuentas que necesitan contenido audiovisual recurrente.
- Investigación en difusión de vídeo: servir como base de 9,5B parámetros con licencia permisiva para experimentar con fine-tuning, destilación o técnicas de muestreo acelerado sobre un pipeline Modular Diffusers.
- Integración en pipelines MLOps: al cargarse con `ModularPipeline.from_pretrained` y `load_components`, se puede encapsular en un servicio de inferencia (por ejemplo, con FastAPI y un worker GPU) para generación bajo demanda.
- Rotulación de escenas: usar el codificador ByT5 opcional para generar vídeos con texto legible en carteles o pantallas, útil en demos de producto o material formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FVD, CLIP score, VBench ni comparaciones con otros modelos), ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 suman aproximadamente 19 GB (9,5B parámetros × 2 bytes), a lo que hay que sumar activaciones y buffers del pipeline de difusión de vídeo; en la práctica se recomienda un mínimo de 24 GB de VRAM para resoluciones y duraciones modestas.
- GPU recomendadas: A100 (40/80 GB) o H100 para producción y clips más largos; RTX 4090 (24 GB) como opción de gama alta consumer; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU consumer de 24 GB (4090, 3090) en bfloat16, siempre que se ajusten resolución y número de fotogramas; en GPUs de 16 GB o menos no se garantiza sin cuantización, y el autor no publica variantes cuantizadas.
- Opciones de despliegue: diffusers con `ModularPipeline` (vía oficial documentada); el repo es de 38 GB, por lo que conviene usar almacenamiento local rápido o caché de Hugging Face.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Tareas | Contexto/duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vimoo-1.0-Lite-Diffusers | ~9,5B | T2V, I2V | no disponible | Apache 2.0 | Hugging Face (diffusers) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada; no se ofrece comparación numérica para no inventar cifras.

## Limitaciones y advertencias

- Solo admite prompts en inglés según la model card; el rendimiento con otros idiomas no está documentado.
- No se han publicado evaluaciones de sesgo; al ser un modelo generativo de vídeo, puede reproducir estereotipos presentes en sus datos de entrenamiento (no documentados).
- Riesgo de alucinación visual: puede generar movimiento, físicas o detalles inconsistentes con el prompt, especialmente en escenas complejas o con múltiples sujetos.
- Sin datos de benchmarks ni de calidad objetiva; no se puede garantizar un nivel de fidelidad comparable a modelos comerciales.
- El renderizado de texto en vídeo requiere adjuntar manualmente un codificador ByT5 compatible; sin él, el texto entrecomillado no se renderiza.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías ni soporte; verificar la procedencia de los datos de entrenamiento antes de usos sensibles.
- El repo pesa 38 GB y no se publican cuantizaciones oficiales, lo que limita el despliegue en hardware modesto.
- Modelo recién publicado (diciembre de 2026) con 0 descargas y 0 likes en el momento de la ficha: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Vimoo-AI/Vimoo-1.0-Lite-Diffusers
- Página principal / Tech Report: https://vimoo.ai
- Investigación: https://vimoo.ai/research
- Repositorio original: https://github.com/Vimoo-AI/Vimoo-1.0
- Pesos legacy (fork): https://huggingface.co/Vimoo-AI/Vimoo-1.0-Lite-Video
- Documentación de Modular Diffusers: https://huggingface.co/docs/diffusers/main/en/modular_diffusers/overview
