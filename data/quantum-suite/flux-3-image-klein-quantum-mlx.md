# quantum-suite/FLUX-3-Image-Klein-Quantum-MLX

## Resumen

FLUX-3-Image-Klein-Quantum-MLX es una reproducción cuantizada del modelo de difusión texto-a-imagen FLUX.3 Image Klein de Black Forest Labs, empaquetada en formato MLX para su ejecución en Apple Silicon. La publica el colectivo quantum-suite y está pensada para integrarse exclusivamente en Quantum Image Studio, la aplicación de escritorio de la suite Quantum; no es una release oficial de Black Forest Labs. El modelo convierte un prompt de texto (y opcionalmente imágenes de referencia) en imágenes de 1024×1024 píxeles.

El repositorio contiene tres variantes cuantizadas del transformador de imagen y del codificador de texto Qwen3-VL-4B-Instruct: 8 bits (q8), 6 bits (q6) y 4 bits (q4). Los pesos del transformador van de 3,12 GB (q4) a 5,90 GB (q8), y el codificador de texto de 2,60 GB a 4,21 GB. Con el VAE compartido (0,34 GB en fp32) y el tokenizer, la descarga total por variante oscila entre 6,06 GB y 10,45 GB, con una recomendación de 16 GB de memoria unificada en todos los casos. El repositorio completo ocupa 24,08 GB.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras cuantizaciones MLX de FLUX.3 conocidas; por otro, advierte de que la licencia FLUX Kommunity v1.0 restringe el uso comercial a organizaciones con ingresos anuales brutos inferiores a 5 millones de dólares. El modelo base es de tipo difusión (no un transformer autoregresivo), por lo que sus capacidades se limitan a la generación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (transformador de imagen) con codificador de texto Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (el repositorio solo publica tamanos de pesos por variante) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (q8), 6 bits (q6), 4 bits (q4); VAE en fp32 sin cuantizar |
| Idiomas soportados | No disponible (el prompt se procesa mediante Qwen3-VL-4B-Instruct, multilingüe, pero no se documenta la cobertura) |
| Licencia | FLUX Kommunity License v1.0 (codificador de texto bajo Apache 2.0) |
| Formato de pesos | safetensors (MLX), con manifiesto `quantum-model.json` por variante |
| Resolución de salida | 1024×1024 (ejemplo documentado) |
| Tamano del repositorio | 24,08 GB |
| Libreria | mlx |
| Modelo base | black-forest-labs/flux-3-image-klein (commit `3b767ff9b5261d71645e2ec49d87d298d955238d`) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusión para generación de imágenes: un transformador de imagen que actúa como denoiser y un codificador de texto Qwen3-VL-4B-Instruct que convierte el prompt en embeddings condicionantes. El VAE compartido (0,34 GB, fp32, bytes sin modificar respecto al upstream) decodifica las latentes en píxeles. La cuantización afecta solo al transformador y al codificador de texto; el VAE y el tokenizer se mantienen intactos y se comparten entre las tres variantes mediante el directorio `common/`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla y no se ha publicado documentación adicional. La innovación técnica de esta reproducción concreta es el empaquetado MLX con cuantización a 8, 6 y 4 bits, orientado a memoria unificada de Apple Silicon, junto con un manifiesto `quantum-model.json` que registra tamaños y hashes SHA-256 de cada archivo para verificación de integridad. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 a partir de un prompt descriptivo.
- Aceptación de imágenes de referencia opcionales además del texto (condicionamiento multimodal vía Qwen3-VL).
- Tres niveles de cuantización para ajustar el uso de memoria a 16 GB de memoria unificada.
- Verificación de integridad de pesos mediante hashes SHA-256 en el manifiesto de cada variante.
- No soporta tool calling ni function calling: es un modelo de difusión, no un LLM de propósito general.
- No soporta razonamiento multi-paso ni modo de agente.
- No se documentan capacidades de audio ni de vídeo en esta ficha (el codificador incluye un `video_preprocessor_config.json`, pero no se especifica su uso).

## Casos de uso

- Generación de ilustraciones en local para artistas y diseñadores en Mac con Apple Silicon: las variantes q4 (6,06 GB de descarga) y q6 (8,26 GB) caben en equipos con 16 GB de memoria unificada, lo que permite trabajar sin conexión ni GPU dedicada.
- Prototipado rápido de conceptos visuales en estudios pequeños: el flujo texto-a-imagen a 1024×1024 con la variante q8 (10,45 GB) ofrece la mayor fidelidad dentro de la familia y requiere el mismo mínimo de 16 GB.
- Creación de material gráfico para proyectos personales o de código abierto: la licencia permite uso no comercial sin restricciones de ingresos, por lo que encaja en repositorios públicos y portfolios.
- Evaluación comparativa de cuantizaciones: al publicarse q4, q6 y q8 del mismo modelo base con hashes verificables, sirve para medir la pérdida de calidad por bit en pipelines de investigación sobre cuantización.
- Integración en Quantum Image Studio para flujos de trabajo de escritorio: el manifiesto `quantum-model.json` y el almacén compartido de modelos permiten instalar y cargar las variantes desde la aplicación con aceptación previa de licencia.
- Generación de imágenes condicionada por referencia para variaciones de estilo: el codificador Qwen3-VL-4B admite imágenes de referencia junto al prompt, útil para mantener coherencia visual entre iteraciones.
- Docencia y demostraciones de difusión en hardware de consumo: el tamaño reducido de la variante q4 y el soporte MLX facilitan ejecutar ejemplos en portátiles Mac sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para las tres variantes (q8, q6 y q4), según la model card.
- Descarga total por variante (incluye VAE y tokenizer compartidos): q8 10,45 GB; q6 8,26 GB; q4 6,06 GB.
- Pesos del transformador: 5,90 GB (q8), 4,51 GB (q6), 3,12 GB (q4).
- Pesos del codificador de texto: 4,21 GB (q8), 3,40 GB (q6), 2,60 GB (q4).
- VAE: 0,34 GB en fp32, compartido entre variantes.
- Hardware objetivo: Apple Silicon con MLX. No se documenta soporte para GPU NVIDIA (A100, H100) ni RTX 4090 en este repositorio; para esas plataformas debe usarse el modelo original en PyTorch/diffusers.
- Despliegue: exclusivamente a través de Quantum Image Studio (Quantum Suite). No es compatible como drop-in con PyTorch, diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FLUX-3-Image-Klein-Quantum-MLX (esta ficha) | No disponible | No disponible | FLUX Kommunity v1.0 | safetensors MLX (q4/q6/q8) | Hugging Face, uso via Quantum Image Studio |
| black-forest-labs/flux-3-image-klein (original) | No disponible | No disponible | FLUX Kommunity v1.0 | safetensors PyTorch/diffusers | Hugging Face (gated) |
| Alternativas de difusión texto-a-imagen de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia restrictiva: FLUX Kommunity v1.0 solo permite uso comercial a "Qualifying Users" con ingresos anuales brutos agregados (propios y de filiales) inferiores a 5 millones de dólares. Por encima de ese umbral se requiere licencia comercial de Black Forest Labs.
- Los derechos de uso los concede Black Forest Labs directamente, no quantum-suite; la aceptación es click-through en las aplicaciones de la suite.
- Uso sujeto a la Acceptable Use Policy de Black Forest Labs (https://bfl.ai/legal/usage-policy).
- Las salidas deben pasar un filtro de contenido, que las aplicaciones mantienen activado para este modelo; hay que declarar que las imágenes son generadas por IA cuando la ley lo exija.
- No es una release oficial de Black Forest Labs: la cuantización puede introducir degradación de calidad respecto al modelo original, especialmente en q4, aunque no se publican métricas que la cuantifiquen.
- No es compatible con PyTorch, diffusers ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI); queda atado a Quantum Image Studio y a MLX.
- No se documentan sesgos conocidos, tasas de alucinación visual ni cobertura idiomática del codificador de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La fecha de creación indicada (2026-12-11) debe tratarse con cautela a efectos de trazabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/FLUX-3-Image-Klein-Quantum-MLX
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Commit del modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein/tree/3b767ff9b5261d71645e2ec49d87d298d955238d
- Licencia FLUX Kommunity v1.0: https://huggingface.co/quantum-suite/FLUX-3-Image-Klein-Quantum-MLX/blob/main/LICENSE.md
- Acceptable Use Policy de Black Forest Labs: https://bfl.ai/legal/usage-policy
- Licencia Apache 2.0 del codificador de texto: https://huggingface.co/quantum-suite/FLUX-3-Image-Klein-Quantum-MLX/blob/main/LICENSE_APACHE
