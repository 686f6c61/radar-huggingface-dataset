# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_mc_o0-lr5e-6-letter-full_SFT

## Resumen

`rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_mc_o0-lr5e-6-letter-full_SFT` es un ajuste fino (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213 el 28 de diciembre de 2026. El nombre del checkpoint y la ejecución de Weights & Biases referenciada (`spatial_reasoning@SFT-full`) apuntan a un entrenamiento orientado a razonamiento espacial y a la interacción con imágenes y texto, aunque la model card no documenta el conjunto de datos ni los objetivos concretos.

El modelo conserva la arquitectura Qwen2.5-VL de 3.000 millones de parámetros y la interfaz conversacional de imagen-a-texto del modelo base, y se distribuye en formato safetensors para la librería `transformers`. Es relevante como ejemplo de adaptación ligera mediante TRL sobre un VLM de tamaño pequeño, pensada para ejecutarse en hardware de consumo, aunque su escasa documentación (0 descargas, 0 likes, licencia no declarada de forma explícita) limita su uso en producción sin una evaluación propia.

El repositorio ocupa 45,1 GB, un tamaño desproporcionado respecto a un modelo de 3B parámetros en safetensors, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento adicionales; no se dispone de inventario de archivos para confirmarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal visión-lenguaje); detalles internos no disponibles en la model card |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre indica base Qwen2.5-VL-3B-Instruct) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo safetensors en el repo; no se listan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el campo YAML contiene el literal `licence: license`, sin licencia concreta) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct`, un VLM de la familia Qwen2.5-VL con pipeline `image-text-to-text`. El ajuste se realizó mediante SFT con TRL 1.3.0 sobre Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2. El nombre del checkpoint codifica hiperparámetros de entrenamiento (`lr5e-6`, `mc_o0`, `c_false`, `g1`, `full_SFT`) y variantes de bloques (`only_blocks_ver7_tx_F12s`), y el run de W&B se denomina `spatial_reasoning@SFT-full`, lo que indica un ajuste con tasa de aprendizaje 5e-6 y posiblemente congelación selectiva de bloques.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas propias. Tampoco se documentan cambios en la arquitectura respecto al modelo base, por lo que se asume que el preentrenamiento multimodal, la ventana de contexto y el tokenizador son los heredados de Qwen2.5-VL-3B-Instruct (datos que no figuran en la información proporcionada).

## Capacidades

- Generación de texto condicionada por imágenes (pipeline `image-text-to-text`).
- Conversación multi-turno en formato de chat (`conversational`).
- Razonamiento espacial, según el nombre del experimento de entrenamiento (`spatial_reasoning`), aunque no se aportan métricas que lo confirmen.
- Compatibilidad con Text Generation Inference y endpoints compatibles (`text-generation-inference`, `endpoints_compatible`).
- Capacidades específicas de Qwen2.5-VL-3B-Instruct (visión, OCR, grounding, tool calling) no verificadas en este ajuste concreto: no disponible.
- Soporte de modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de razonamiento espacial en imágenes: usar el modelo para responder preguntas sobre posiciones relativas, conteo de objetos o relaciones espaciales en escenas, aprovechando el ajuste orientado a `spatial_reasoning`.
- Prototipado de asistentes visuales conversacionales: integrar el modelo vía `transformers` `pipeline("image-text-to-text")` o TGI para construir un chatbot que describa imágenes en formato de chat multi-turno.
- Investigación en SFT de VLMs: reutilizar la receta (TRL 1.3.0, lr 5e-6, ajuste completo o selectivo de bloques) como referencia para reproducir experimentos de ajuste fino sobre Qwen2.5-VL-3B.
- Análisis de documentos con imágenes en entornos con recursos limitados: el tamaño de 3B permite desplegar un VLM en una GPU de consumo para tareas de extracción de información de capturas o figuras, siempre que se valide su precisión.
- Generación de descripciones y respuestas sobre imágenes en pipelines de accesibilidad: producir texto alternativo o respuestas a preguntas del usuario sobre contenido visual en una aplicación interactiva.
- Evaluación comparativa de checkpoints: usar el modelo como variante experimental frente al Qwen2.5-VL-3B-Instruct original para medir el efecto del SFT en tareas visuales concretas mediante un banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un VLM de 3B en precisión BF16 se necesitarían del orden de 6-8 GB incluyendo overhead de activaciones, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: probable por el tamaño nominal de 3B, pero no verificado ni documentado; el repo de 45,1 GB implica descarga y almacenamiento considerables antes de cargar pesos.
- Opciones de despliegue: `transformers` (pipeline `text-generation`/`image-text-to-text`), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`); no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SFT sobre Qwen2.5-VL-3B-Instruct) | No verificado (base 3B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B (según el nombre del modelo base) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base oficial) |
| Otras alternativas de VLM de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta dataset, métricas de evaluación ni comparación con el modelo base, por lo que no hay evidencia pública de que el ajuste mejore el rendimiento.
- Licencia no declarada de forma explícita (`licence: license` en el YAML): no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no disponibles; la herencia del tokenizador y del preentrenamiento de Qwen2.5-VL-3B-Instruct no está confirmada en la documentación.
- Riesgo de alucinación inherente a los VLM de 3B parámetros no cuantificado para este checkpoint.
- Sesgos no documentados ni evaluados.
- Repositorio de 45,1 GB sin inventario de archivos; posible presencia de checkpoints intermedios o artefactos de entrenamiento que complican el despliegue.
- Cero descargas y cero likes en el momento del registro: no existe validación comunitaria del artefacto.
- No se garantiza compatibilidad con versiones de Transformers distintas de 4.57.6 ni con cuantizaciones GGUF/AWQ, al no haberlas publicado.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_mc_o0-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/l0tuiuwc
- TRL: https://github.com/huggingface/trl
