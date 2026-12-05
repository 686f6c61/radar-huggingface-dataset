# valentinenzeakor/fly-1-preview

## Resumen

fly-1-preview es un modelo de generación de vídeo a partir de texto (text-to-video) publicado en Hugging Face por el usuario valentinenzeakor bajo licencia Apache 2.0. El repositorio utiliza la librería diffusers y se implementa a través de la clase `MochiPipeline`, lo que indica que se trata de una variante o reempaquetado del modelo Mochi 1 de Genmo, un modelo de difusión para vídeo de código abierto. El tag `genmo` en el repositorio refuerza esta vinculación con la familia Mochi.

El modelo cuenta con aproximadamente 10.027 millones de parámetros (unos 10.000 millones), lo que lo sitúa en la gama de modelos de difusión de vídeo de gran tamano, comparable a otros sistemas abiertos como CogVideoX o HunyuanVideo. El repositorio ocupa 133,5 GB, un tamano coherente con pesos en precisión alta (probablemente bfloat16 o float32) para un modelo de esta magnitud. Está etiquetado únicamente para inglés y el acceso es restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia radica en que amplía el ecosistema de generación de vídeo abierta con licencia permisiva (Apache 2.0), un área donde la mayoría de alternativas tienen licencias más restrictivas o no están disponibles comercialmente. No obstante, el repositorio no incluye model card descriptiva, benchmarks ni documentación técnica adicional más allá de los metadatos, y registra cero descargas y cero likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de escasa difusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (text-to-video), pipeline `MochiPipeline` de diffusers; arquitectura base Mochi 1 (transformer de difusión asimétrico, según la familia Genmo) |
| Parámetros totales | 10.027.677.744 (~10.000 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; no hay contexto de texto especificado) |
| Tipos de cuantización | No disponible en la información proporcionada; el repo contiene safetensors en precisión nativa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo se distribuye como un pipeline de diffusers (`MochiPipeline`), lo que implica que sigue la arquitectura de Mochi 1 de Genmo: un transformer de difusión diseñado específicamente para generación de vídeo, con atención espacial y temporal para modelar la coherencia entre fotogramas. Mochi 1 se caracteriza por un diseno asimétrico en el que el codificador de texto es considerablemente más pequeno que el resto de la red, concentrando la capacidad en el denoiser de vídeo. El modelo genera vídeo a partir de prompts textuales mediante un proceso de difusión iterativo sobre representaciones latentes de vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay datos sobre innovaciones específicas de este reempaquetado respecto al Mochi 1 original. Dado que el autor del repositorio es un usuario individual y no Genmo, es probable que se trate de una conversión, fine-tuning o re-subida del modelo base, pero esta circunstancia no está documentada en la información disponible.

## Capacidades

- Generación de vídeo a partir de descripciones textuales (text-to-video) en inglés.
- Producción de clips de vídeo con coherencia temporal entre fotogramas, gracias al componente de atención temporal del transformer de difusión.
- Integración con la librería diffusers, lo que permite su uso mediante la API `MochiPipeline` y su combinación con schedulers y técnicas de optimización de memoria de diffusers.
- Soporte de prompts en inglés exclusivamente (idioma declarado: en).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión de vídeo).
- No se ha documentado capacidad de imagen-a-vídeo, audio, ni control por pose o estructura en la información disponible.
- No se ha documentado modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Generación de clips para prototipado creativo: un equipo de diseno puede introducir un prompt descriptivo en inglés y obtener un vídeo preliminar para evaluar la dirección visual de una campaña antes de producir con herramientas comerciales. El modelo es adecuado por su licencia Apache 2.0, que permite uso comercial sin restricciones de atribución adicionales.
- Creación de material de stock sintético: estudios pequenos pueden generar secuencias de vídeo genéricas (paisajes, escenas de interior, movimientos de cámara) para rellenar catálogos, evitando costes de licencia de stock tradicional. La ventana de generación dependerá de la configuración del pipeline, no documentada aquí.
- Previsualización en pipelines de postproducción: integración en flujos de trabajo que usan diffusers para generar storyboards animados o animáticas a partir de guiones, aprovechando la compatibilidad con el ecosistema Python/PyTorch.
- Investigación en generación de vídeo: el modelo sirve como base para experimentos de fine-tuning, ablaciones sobre schedulers o comparativas de calidad de difusión, dado su tamano (~10.000 M) y su disponibilidad en safetensors.
- Generación de contenido para redes sociales: producción de clips cortos de temática genérica (abstractos, naturales, urbanos) que se pueden recortar y editar posteriormente. La licencia Apache 2.0 facilita su uso en productos comerciales sin obligación de abrir el código derivado.
- Educación y demostraciones técnicas: uso en talleres o cursos sobre modelos generativos de vídeo, ya que el pipeline de diffusers es estándar y reproducible, y el acceso restringido permite controlar la distribución.
- Pruebas de concepto de publicidad programática: generación automatizada de variaciones de vídeo a partir de plantillas de prompt para testear mensajes creativos antes de invertir en producción real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~10.000 M de parámetros, los pesos en bfloat16 ocupan aproximadamente 20 GB, pero la generación de vídeo requiere además memoria para los latentes temporales y el estado de atención, que en modelos de esta familia suele elevar el consumo muy por encima del tamano de los pesos. Se recomienda al menos 40-80 GB de VRAM para inferencia sin optimizaciones agresivas, aunque esta cifra es una estimación basada en el tamano del modelo y no un dato publicado.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para inferencia completa; en consumer, RTX 4090 (24 GB) podría funcionar solo con cuantización u offloading parcial, no confirmado.
- ¿Cabe en consumer GPU? No de forma directa con los pesos completos; requeriría técnicas de offloading de diffusers (`enable_model_cpu_offload`, `enable_sequential_cpu_offload`) o cuantización, no documentadas para este repositorio.
- Opciones de despliegue: diffusers (principal, dado el tag `diffusers:MochiPipeline`), PyTorch. No se ha documentado soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Contexto / duración de vídeo | Disponibilidad |
|---|---|---|---|---|---|
| fly-1-preview | ~10.000 M | Difusión text-to-video | Apache 2.0 | No disponible | Hugging Face (gated) |
| Mochi 1 (Genmo) | ~10.000 M | Difusión text-to-video | Apache 2.0 | Hasta 5,4 s por clip (según Genmo) | Hugging Face / GitHub |
| CogVideoX-5B | ~5.000 M | Difusión text-to-video | Apache 2.0 (variantes) | Clips de ~6 s | Hugging Face |
| HunyuanVideo | ~13.000 M | Difusión text-to-video | Licencia comunitaria con restricciones | Clips de ~5 s | Hugging Face (gated) |

La comparativa se basa en datos públicos de la familia Mochi y modelos contemporáneos; los datos específicos de fly-1-preview más allá de parámetros y licencia no están documentados. Al compartir pipeline con Mochi 1, es probable que su comportamiento sea muy similar al del modelo original de Genmo, pero no se puede confirmar sin documentación del autor.

## Limitaciones y advertencias

- Ausencia de model card: el repositorio no incluye documentación sobre datos de entrenamiento, sesgos, evaluación ni limitaciones, lo que dificulta una evaluación rigurosa antes de usarlo en producción.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden identificar sesgos demográficos, culturales o de representación; en modelos de vídeo es habitual encontrar sesgos en la representación de personas, escenarios y estilos.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales, deformaciones anatómicas y movimientos físicamente implausibles.
- Limitación de idioma: solo se declara inglés; los prompts en castellano u otros idiomas pueden degradar la calidad o no ser interpretados correctamente.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas en CI/CD.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad sobre el contenido generado recae en el usuario.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad; se recomienda precaución y verificación independiente antes de confiar en el modelo.
- Origen incierto: al ser una publicación de un usuario individual sobre el pipeline de Mochi, no está claro si se trata de una conversión fiel, un fine-tuning o una modificación; conviene contrastar con el repositorio oficial de Genmo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valentinenzeakor/fly-1-preview
- Repositorio oficial de Mochi 1 (Genmo) en Hugging Face: https://huggingface.co/genmo/mochi-1-preview
- Repositorio GitHub de Genmo Mochi: https://github.com/genmoai/models
- Documentación de diffusers sobre MochiPipeline: https://huggingface.co/docs/diffusers/main/en/api/pipelines/mochi
- Paper de Mochi 1 (Genmo): https://github.com/genmoai/models/blob/main/assets/Mochi_1_Technical_Report.pdf
