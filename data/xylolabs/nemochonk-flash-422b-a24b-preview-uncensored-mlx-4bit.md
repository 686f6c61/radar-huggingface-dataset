# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX (Apple Silicon) del modelo hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored, que a su vez deriva de mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), un modelo de mezcla de expertos (MoE) con 422,1B parámetros totales y 24,1B activos. El autor de la cuantización es Xylolabs y el pipeline declarado es image-text-to-text, con entrada de texto e imagen y salida de texto.

La relevancia de esta versión concreta radica en el esquema de cuantización híbrido: los expertos enrutados se mantienen en MXFP4 nativo (OCP MXFP4, group_size=32), las proyecciones de texto no enrutadas usan 8 bits afines calibrados (group_size=64) y los pesos de visión permanecen en BF16. El resultado ocupa 236,53 GB con 4,48 bits por peso y una divergencia KL media de 0,01869 frente al modelo de referencia sin cuantizar, con un 95,09 % de coincidencia top-1 y una verificación de respuestas de 7/7.

El modelo base está orientado a cargas agénticas y de programación, con ventana de contexto de 1M tokens, múltiples niveles de esfuerzo de razonamiento (low, high, max) y soporte multimodal. La versión aquí descrita incorpora además un proceso de abliteración de rechazos (uncensored) y requiere un cargador Metal propio para Apple Silicon, ya que el soporte de `mistral_large5` en `mlx-lm` sigue pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `mistral_large5` |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (group_size=32), 8-bit affine calibrado en proyecciones de texto no enrutadas (group_size=64), BF16 en visión; 4,48 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors para MLX + `tekken.json` (tokenizador) |
| Tokenizador | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Tamano del repositorio | 236,6 GB |
| Hardware de referencia del modelo base | 8xH100, 4xH200, 2xB200 o 2xB300 |
| Libreria | mlx |
| Modelo base | hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored (derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de la familia `mistral_large5`, con 422,1B parámetros totales y 24,1B activos por token. El modelo base fue preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la información disponible no los documenta.

La innovación técnica destacable de esta ficha concreta es el esquema de cuantización: los expertos enrutados conservan precisión MXFP4 nativa (formato OCP MXFP4, group_size=32) sin recuantizar, las proyecciones de texto no enrutadas emplean 8 bits afines calibrados (group_size=64) y la torre de visión se mantiene en BF16. El modelo base incorpora además niveles de esfuerzo de razonamiento configurables por petición (low, high, max) y una ventana de contexto de 1M tokens. La versión Uncensored aplica abliteración de rechazos sobre el modelo original; la evaluación de calidad reportada incluye explícitamente el desplazamiento introducido por esa abliteración.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max) por petición.
- Programación y tareas de código, con especial énfasis del modelo base en cargas agénticas y de coding.
- Uso de herramientas y llamadas a funciones (tool calling) en flujos multi-paso.
- Razonamiento multi-paso y tareas de horizonte largo (long-horizon) para agentes.
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Modo de razonamiento con etiquetas think implícito en el esfuerzo de razonamiento configurable.
- Variante sin censura (abliterated) que elimina rechazos del modelo base.

## Casos de uso

- Copiloto de programación en producción: el modelo soporta tool calling y está optimizado para cargas de coding; puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y resolución de incidencias con el nivel de esfuerzo high por defecto.
- Agentes autónomos de múltiples pasos: con 24,1B parámetros activos y 1M tokens de contexto, puede mantener sesiones agénticas largas con uso encadenado de herramientas y descomposición explícita de tareas.
- Análisis de documentos extensos con entrada de imagen: la ventana de 1M tokens y la modalidad image-text-to-text permiten procesar informes, contratos o expedientes con páginas escaneadas y texto combinados en una sola petición.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens, ajustando el esfuerzo de razonamiento a low para llamadas sensibles a latencia.
- Automatización de tareas de terminal y operaciones: el modelo base reporta resultados en Terminal-Bench 4.1 (44,4) y Terminal-Bench-Science 0.1 (22,9), lo que lo hace apto para agentes que ejecutan comandos y diagnosticas entornos.
- Investigación y desarrollo sin restricciones de rechazo: la variante abliterated permite explorar casos de uso donde el modelo base rechazaría peticiones, con la advertencia de que la abliteración introduce un desplazamiento de calidad medido en la evaluación KL.
- Inferencia local en Apple Silicon: al estar cuantizado en MLX 4-bit con cargador Metal incluido, permite ejecutar el modelo en estaciones de trabajo Mac con memoria unificada amplia, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo de referencia sin modificar (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), medida sobre WikiText-2, Mistral v15 chat y texto reservado (160×512 tokens, incluyendo el desplazamiento por abliteración):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,53 GB | 4,48 | 0,01869 | 0,01922 | 0,01551 | 0,02132 | 95,09% | 7/7 |

Resultados del modelo base (Mistral 5 Flash Preview, esfuerzo Max) en Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,... (truncado en la fuente) | no disponible | no disponible |

Nota: la fila Terminal-Bench-Science 0.1 aparece truncada en la información proporcionada; no se dispone del valor completo para DeepSeek V4.1 Flash 1214 ni de los valores de GLM-5.3 y Amazon Ergo en esa fila.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 236,6 GB en pesos safetensors MLX 4-bit; se requiere memoria unificada o VRAM igual o superior a esa cifra más el margen de activaciones y caché KV para 1M tokens de contexto.
- GPU recomendadas para el modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300 (según la model card de Mistral 5 Flash Preview).
- Esta variante MLX está pensada para Apple Silicon con Metal; el repositorio incluye un cargador standalone (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` sigue pendiente.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) ni en configuraciones de memoria unificada habituales; requiere equipos de gama alta con memoria unificada muy amplia.
- Opciones de despliegue: MLX con el cargador incluido (`mlx_mistral_large5.py`), `mlx` + `mistral-common` + `huggingface-hub`; no se documentan otras opciones de despliegue para esta cuantización concreta.
- Latencia y throughput: no disponible.
- Muestreo recomendado por el modelo base: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (base de esta ficha) | 422,1B / 24,1B | 1M | 40,4 (Max) | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos en Hugging Face |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 (Max) | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |

La comparativa se limita a los datos de Artificial Analysis Intelligence Index v5.0.2 recogidos en la model card del modelo base; no se dispone de contexto, licencia ni disponibilidad de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La variante está abliterada (uncensored), lo que elimina rechazos del modelo base; esto conlleva un desplazamiento de calidad medido en la evaluación KL (Mean KL 0,01869) y puede aumentar la probabilidad de respuestas inapropiadas o no alineadas.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se documentan medidas específicas de mitigación en la información disponible.
- El modelo base declara explícitamente que no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`); es necesario revisar `LICENSE.md` para condiciones de uso comercial, ya que no se detallan en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe concreta.
- La cuantización MLX 4-bit está vinculada a Apple Silicon y a un cargador Metal propio; el soporte upstream en `mlx-lm` para `mistral_large5` sigue pendiente, lo que limita la portabilidad y el mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El tamaño del recuento de parámetros no está verificado según la metadata de Hugging Face; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- El pipeline declarado es image-text-to-text, pero no se documentan detalles sobre el rendimiento de la torre de visión ni sobre el procesamiento de imágenes.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base intermedio: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmarks de la cuantización: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Licencia: LICENSE.md (referenciado en la model card, dentro del repositorio)
