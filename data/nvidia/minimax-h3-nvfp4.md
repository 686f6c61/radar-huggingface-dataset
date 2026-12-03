# nvidia/MiniMax-H3-NVFP4

## Resumen

MiniMax-H3-NVFP4 es la versión cuantizada en NVFP4 del modelo MiniMax-H3 de MiniMax, un sistema generativo omni-modal que produce vídeo con audio estéreo nativo a partir de una descripción textual. La cuantización la ha realizado NVIDIA mediante su herramienta Model Optimizer (nvidia-modelopt v0.49.0rc0), y el resultado se distribuye en formato Diffusers con el transformer principal (H3-Omni-Transformer) convertido a NVFP4, mientras que el resto de componentes (text encoder, VAE de vídeo, VAE de audio y schedulers) permanecen idénticos al repositorio original.

El modelo original declara 33B de parámetros en el H3-Omni-Transformer, de los cuales aproximadamente 13B corresponden a las ramas AdaLN, y utiliza los pesos preentrenados de Qwen3-VL-32B como encoder de texto. El repositorio cuantizado contiene 26.025.296.640 parámetros en safetensors y ocupa 120,7 GB. Esta ficha cubre únicamente la variante text-to-video-and-audio (T2VA); las variantes FL2VA y Ref2VA no están incluidas en este repositorio.

La relevancia de esta publicación es doble: por un lado, ofrece una versión pre-cuantizada lista para despliegue en aplicaciones de generación de vídeo y pipelines creativos; por otro, restringe el hardware compatible a la microarquitectura NVIDIA Blackwell (B300, GB300) con TensorRT-LLM sobre Linux, lo que condiciona fuertemente su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (H3-Omni-Transformer); encoder de texto basado en Qwen3-VL-32B |
| Parametros totales | 33B en el H3-Omni-Transformer (unos 13B en ramas AdaLN); 26.025.296.640 en safetensors del repo cuantizado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (transformer principal); resto de componentes sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model Agreement (con licencia adicional MiniMax H3 Community License) |
| Formato de pesos | safetensors (formato Diffusers) |
| Version del modelo | NVFP4 1.0, cuantizado con nvidia-modelopt v0.49.0rc0 |
| Modalidades de entrada | Texto (string, prompt estructurado) |
| Modalidades de salida | Vídeo MP4 (4-15 s, 24 FPS, lado corto 768 px por defecto) y audio WAV (estéreo 32 kHz) |
| Runtime | TensorRT-LLM |
| Hardware compatible | NVIDIA Blackwell (B300, GB300) |
| Sistema operativo | Linux |
| Tamano del repositorio | 120,7 GB |

## Arquitectura y entrenamiento

El modelo se basa en el H3-Omni-Transformer de MiniMax-H3, un transformer que genera de forma conjunta vídeo y audio estéreo. El encoder de texto reutiliza los pesos preentrenados de Qwen3-VL-32B, y una parte sustancial de los parámetros del transformer (aproximadamente 13B de los 33B) reside en ramas AdaLN. La cuantización NVFP4 se aplica exclusivamente al transformer; el encoder de texto, los VAE de vídeo y audio y los schedulers conservan la precisión original.

El proceso de calibración de Model Optimizer utilizó el dataset VideoUFO (más de un millón de clips con captions). Solo se emplearon los textos: 64 captions reescritos por un LLM al formato de prompt estructurado de MiniMax-H3, con los que se generaron clips de 5 segundos usando el modelo BF16 y se capturaron las entradas del transformer en 8 niveles de ruido distribuidos sobre el schedule de 50 pasos de muestreo (512 pasadas del transformer en total). Los detalles sobre el dataset de entrenamiento original (modalidades, tamaño y métodos de recolección y etiquetado) están marcados como no divulgados en la model card.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con duraciones de 4 a 15 segundos a 24 FPS.
- Generación de audio nativo sincronizado con el vídeo, en estéreo a 32 kHz, incluyendo sonido ambiental y música descritos en el prompt.
- Generación conjunta texto-a-vídeo-y-audio (pipeline T2VA) en una sola pasada.
- Control mediante prompts estructurados que describen escena, sonido y música según la guía de prompts incluida en `docs/`.
- Resolución configurable con lado corto de 768 px por defecto (la evaluación se realizó a 1344×768).
- No incluye las variantes FL2VA (first-last frame to video-audio) ni Ref2VA (reference to video-audio) en este repositorio.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo multimedia, no un LLM conversacional.

## Casos de uso

- Producción de clips publicitarios cortos: el modelo genera vídeo de 4-15 segundos con audio estéreo sincronizado a partir de un prompt estructurado, adecuado para anuncios para redes sociales donde se requiere sonido y locución ambiental en una sola generación.
- Previsualización de storyboards con sonido: estudios de animación y cine pueden generar versiones preliminares de escenas con audio integrado para validar ritmo, iluminación y ambiente sonoro antes de la producción final.
- Generación de contenido para plataformas multimedia: pipelines que necesitan clips cortos con audio nativo (intros, transiciones, bumpers) sin postproducción de sonido separada.
- Creación de material para videojuegos y experiencias interactivas: cinemáticas cortas o secuencias de ambiente con audio incorporado para prototipado rápido.
- Investigación en generación multimodal: el modelo sirve como referencia para estudiar la cuantización NVFP4 aplicada a modelos de difusión de vídeo y audio, comparando fidelidad frente a la versión BF16 con la misma semilla.
- Evaluación de infraestructura Blackwell: equipos que despliegan TensorRT-LLM en B300/GB300 pueden usar este repositorio como banco de pruebas de un pipeline de difusión multimodal cuantizado en producción.
- Generación de audio y vídeo para herramientas de accesibilidad o localización: creación de clips con descripciones sonoras a partir de texto para sustituir o complementar material audiovisual existente.

## Benchmarks y rendimiento

La model card describe una evaluación con 48 prompts de texto-a-vídeo-y-audio (24 centrados en calidad visual y 24 en calidad de audio) procedentes del conjunto de prompts de H3 acceleration arena. Cada prompt se generó una vez con el modelo BF16 y otra con este modelo NVFP4, con la misma semilla (42), a 1344×768, 124 frames (unos 5 segundos) a 24 FPS, 50 pasos de muestreo y con audio. El método de etiquetado fue preferencia humana ciega por pares. Sin embargo, en la información disponible no se publican los resultados numéricos de esa comparación.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 120,7 GB en safetensors, por lo que se requiere un entorno con memoria suficiente para cargar el transformer NVFP4 junto con el encoder de texto Qwen3-VL-32B y los VAE.
- GPU compatibles: exclusivamente NVIDIA Blackwell, modelos B300 y GB300 según la model card.
- No cabe en GPU de consumo: la compatibilidad declarada se limita a Blackwell de centro de datos; no se mencionan RTX 4090, RTX 5090 ni otras GPU consumer.
- Runtime: TensorRT-LLM sobre Linux.
- Opciones de despliegue: TensorRT-LLM; el repositorio está en formato Diffusers, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Hardware |
|---|---|---|---|---|---|
| MiniMax-H3-NVFP4 (este) | 26,0B en safetensors (33B declarados en el transformer original) | No disponible | Texto a vídeo + audio | NVIDIA Open Model Agreement + MiniMax H3 Community License | Blackwell B300/GB300, TensorRT-LLM |
| MiniMax-H3 (BF16) | 33B en H3-Omni-Transformer | No disponible | Texto a vídeo + audio; variantes FL2VA y Ref2VA | MiniMax H3 Community License | No disponible en la informacion proporcionada |
| Otros modelos texto-a-vídeo con audio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa de rendimiento entre MiniMax-H3 BF16 y esta versión NVFP4 no está publicada en la información disponible; la model card solo describe la metodología de evaluación por preferencia humana ciega.

## Limitaciones y advertencias

- Compatibilidad de hardware muy restringida: solo NVIDIA Blackwell (B300, GB300) con TensorRT-LLM sobre Linux; no se declara soporte para generaciones anteriores ni GPU de consumo.
- Solo se incluye la variante T2VA; FL2VA y Ref2VA no están disponibles en este repositorio.
- La cuantización NVFP4 puede introducir degradaciones de fidelidad visual o sonora frente al modelo BF16; la model card no publica los resultados numéricos de la comparación por pares.
- Los datos de entrenamiento originales están marcados como no divulgados, lo que limita el análisis de sesgos y de composición del corpus.
- Riesgo de alucinación visual y sonora inherente a los modelos generativos: el vídeo y el audio pueden no corresponder fielmente al prompt, especialmente en escenas complejas o con texto en pantalla.
- Idiomas soportados no documentados; el formato de prompt estructurado puede condicionar la calidad en idiomas distintos del inglés.
- Restricciones de licencia: el uso se rige por el NVIDIA Open Model Agreement, con la MiniMax H3 Community License como licencia adicional; es necesario revisar ambas antes de un uso comercial.
- El modelo no es propiedad de NVIDIA ni ha sido desarrollado por ella; se distribuye según los requisitos de un tercero, y la integración en sistemas de producción requiere pruebas específicas del caso de uso conforme a la metodología V-model citada en la model card.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse como sustituto de un LLM en esos escenarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nvidia/MiniMax-H3-NVFP4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
- Dataset de calibración VideoUFO: https://huggingface.co/datasets/WenhaoWang/VideoUFO
- Prompts de evaluación H3 acceleration arena: https://huggingface.co/spaces/multimodalart/h3-acceleration-arena/blob/main/prompts/prompts.json
