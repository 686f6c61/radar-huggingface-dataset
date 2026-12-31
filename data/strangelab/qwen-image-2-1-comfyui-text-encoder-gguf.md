# strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF

## Resumen

Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF es una cuantización GGUF del codificador de texto y visión Qwen3-VL-8B-Instruct, publicada por el usuario strangelab para su uso como text encoder del pipeline Qwen-Image 2.1 dentro de ComfyUI. Su función es sustituir al codificador INT8 por defecto (`qwen3vl_8b_int8_convrot.safetensors`) en flujos de edición de imagen con imagen de referencia (image-to-image), reduciendo el peso en disco de 9,35 GB a 6,01 GB, es decir, 3,35 GB menos.

El modelo tiene 8.144.793.840 parámetros en precisión completa y se distribuye como GGUF cuantizado en Q4 con atención en Q8. Se carga con el plugin estándar ComfyUI-GGUF (city96) mediante el nodo `CLIPLoaderGGUF` sin necesidad de mmproj separado ni de otro plugin de text encoder. La ficha declara compatibilidad con inglés y chino, licencia Apache 2.0 y un pipeline de image-to-image.

Su relevancia ahora es práctica: permite ejecutar la edición de Qwen-Image 2.1 en equipos con menos VRAM y sin la penalización de fidelidad del encoder W4A8 nativo de ComfyUI, que en las pruebas del autor solo alcanza una similitud coseno media de 0,8613 frente al INT8 de referencia, mientras que esta cuantización llega a 0,9670.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, texto + visión) cuantizado en GGUF |
| Parametros totales | 8.144.793.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 con capas de atención en Q8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de 8.144.793.840 parámetros que actúa como codificador de texto y de imagen en el pipeline Qwen-Image 2.1. La cuantización aplica Q4 al conjunto de los pesos y mantiene la atención en Q8, una decisión que el autor justifica con las métricas de fidelidad: la atención en Q8 preserva mejor la similitud coseno de las condicionales positivas que se envían al modelo de difusión. El archivo resultante ocupa 6,01 GB en decimal, frente a los 9,35 GB del encoder INT8 de referencia y los 6,31 GB del W4A8 de ComfyUI.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada, ya que se trata de una reedición cuantizada de un modelo base ajeno. La innovación destacable es de ingeniería de despliegue: un único archivo GGUF que carga con el plugin estándar ComfyUI-GGUF mediante `CLIPLoaderGGUF`, seleccionando `qwen_image` en configuración manual, sin mmproj adicional ni plugins extra de text encoder. El autor advierte que, en ComfyUI 0.50.0 con Manager 4.7, el flujo de trabajo asociado requiere un loader específico de leejet para el modelo de difusión, porque el loader de city96 rechaza el archivo de difusión con el error `Unknown model architecture!`.

## Capacidades

- Codificación de texto y de imagen como encoder de condicionamiento para Qwen-Image 2.1 en tareas de image-to-image.
- Edición de imagen con imagen de referencia y prompts de texto en ComfyUI.
- Procesamiento de entradas mixtas: fotos, prompts de texto y ediciones que pasan por el VAE.
- Carga mediante el nodo `CLIPLoaderGGUF` del plugin ComfyUI-GGUF (city96).
- Compatibilidad con los idiomas inglés y chino declarados en la model card.
- Integración con caché automática en ComfyUI 0.50.0: el autor reporta 39 aciertos de caché en 40 pasos de muestreo.
- No se declara soporte de tool calling, agentes, modo de razonamiento ni otras capacidades de texto general: el uso previsto es exclusivamente como encoder del pipeline de imagen.

## Casos de uso

- Edición de fotografías con referencia en ComfyUI: el encoder suministra las condicionales de texto e imagen al modelo de difusión de Qwen-Image 2.1, con una fidelidad media de 0,9670 (coseno) frente al INT8 de referencia sobre ocho fotos reservadas.
- Despliegue en estaciones de trabajo con VRAM limitada: reduce el peso del encoder en disco de 9,35 GB a 6,01 GB, lo que permite cargarlo en equipos donde el INT8 no cabe junto al modelo de difusión y el VAE.
- Flujos de trabajo de edición con prompt en chino e inglés: los dos idiomas declarados cubren los casos de prompt en ambos idiomas sin cambiar de encoder.
- Pipelines de ComfyUI ya existentes con ComfyUI-GGUF instalado: al usar los mismos nombres de nodo, se integra en lugar del encoder por defecto sin añadir plugins de text encoder adicionales.
- Ediciones con múltiples pasos de muestreo: con la caché automática de ComfyUI 0.50.0, el autor midió 39 aciertos en 40 pasos y una reducción de tiempo de 521,791 s a 335,551 s en una edición de 512 por 512 píxeles sobre un Apple M4 de 24 GB.
- Sustitución directa del encoder W4A8: cuando se necesita más fidelidad que el W4A8 nativo (0,8613 de coseno media) sin volver al INT8 de 9,35 GB, este GGUF ofrece 0,9670 con un archivo de menor tamaño que el W4A8.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo. Entorno: ComfyUI 0.49.0 sobre CPU Apple M4, resolución 256, ocho fotos Kodak reservadas, cinco prompts de texto y tres casos con VAE. Se mide la similitud coseno de la condicional positiva enviada al modelo de imagen; no se realizó muestreo de difusión. Ninguna métrica está marcada como verificada.

| Metrica | Q4 con atencion Q8 (este archivo) | ComfyUI W4A8 | Template INT8 |
|---|---|---|---|
| Tamano del encoder (bytes) | 6.005.080.064 | 6.312.105.364 | 9.350.798.360 |
| Coseno medio, 8 fotos reservadas | 0,96705 | 0,861278 | Referencia |
| Coseno mínimo, 8 fotos reservadas | 0,954965 | 0,829585 | Referencia |
| Casos con coseno >= 0,95 (de 8) | 8 | 0 | Referencia |
| Coseno medio, 5 prompts de texto | 0,972493 | 0,897486 | Referencia |
| Coseno medio, 3 ediciones con VAE | 0,965209 | 0,878307 | Referencia |

Otras métricas declaradas para el mismo archivo (Q4 con Q8, con visión compacta):

| Metrica | Valor |
|---|---|
| Coseno medio, visión, 8 fotos reservadas | 0,940405 |
| Coseno mínimo, visión, 8 fotos reservadas | 0,921787 |
| Casos de visión con coseno >= 0,95 (de 8) | 1 |

Prueba de edición de tetera (ComfyUI 0.49.0, Apple M4 de 24 GB, 512 px, semilla 42):

| Metrica | Valor |
|---|---|
| MB cargados reportados, INT8 de plantilla | 8917,48 |
| MB cargados reportados, W4A8 nativo | 6019,5 |
| MB cargados reportados, GGUF compacto | 8948,35 |
| Porcentaje de píxeles azules en el recorte de la tetera (las tres variantes) | 100,0 |

Prueba de edición de tetera con caché (ComfyUI 0.50.0, Apple M4 de 24 GB, 512x512, 40 pasos, semilla 42, sin prueba en Windows):

| Metrica | Valor |
|---|---|
| Aciertos de caché automática en 40 pasos | 39 |
| Aciertos de caché con caché desactivada | 0 |
| Tiempo con caché automática (s) | 335,551 |
| Tiempo sin caché (s) | 521,791 |
| Píxeles distintos entre ambos modos (de 262.144 RGB) | 0 |

## Requisitos de hardware

- Peso del encoder en disco: 6,01 GB en decimal para el archivo GGUF; el repositorio completo ocupa 6,0 GB.
- El autor indica explícitamente que 6,01 GB es el tamaño del encoder y no predice el pico de memoria: hay que sumar el modelo de difusión, el VAE y, en su caso, el enhancer de prompt Qwen3.5 9B.
- Pruebas del autor realizadas en un Apple M4 de 24 GB (ComfyUI 0.49.0 y 0.50.0) y en CPU M4 para la comparación de condicionales.
- No se indican GPU concretas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; dato no disponible.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-GGUF de city96 (versión 1.1.10 instalada automáticamente por Manager 4.7), nodo `CLIPLoaderGGUF`, más el loader de leejet para el modelo de difusión en el flujo del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: edición de 512x512 con 40 pasos en Apple M4, 335,551 s con caché automática y 521,791 s sin caché. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tamano | Coseno medio en 8 fotos | Coseno minimo | Casos >= 0,95 | Formato | Licencia |
|---|---|---|---|---|---|---|
| Este archivo (Q4 con Q8) | 6,01 GB | 0,9670 | 0,9550 | 8 de 8 | GGUF | Apache 2.0 |
| ComfyUI W4A8 | 6,31 GB | 0,8613 | 0,8296 | 0 de 8 | safetensors | Apache 2.0 (Qwen-Image 2.1) |
| Template INT8 | 9,35 GB | Referencia | Referencia | Referencia | safetensors | Apache 2.0 (Qwen-Image 2.1) |

El W4A8 funciona en ComfyUI sin el plugin GGUF; este archivo requiere ComfyUI-GGUF. Para reproducir exactamente las características del INT8 hay que usar el archivo original. No se han facilitado comparativas con otros encoders de la misma categoría fuera de estos tres.

## Limitaciones y advertencias

- La comparación de fidelidad se hizo sobre la condicional positiva, no sobre imágenes finales: no se realizó muestreo de difusión en la medición de cosenos.
- Fidelidad de la rama de visión inferior a la de texto: coseno medio de 0,940405 y mínimo de 0,921787 en las ocho fotos, con un solo caso por encima de 0,95.
- Todas las métricas del model-index están marcadas como no verificadas y proceden del autor del repositorio.
- Este archivo sustituye únicamente a `qwen3vl_8b_int8_convrot.safetensors`: hay que mantener el modelo de difusión, el VAE y, si se usa, el enhancer Qwen3.5 9B.
- Incompatibilidad detectada: el loader de city96 rechaza el archivo de difusión del flujo de trabajo con `Unknown model architecture!`; el autor indica instalar el loader de leejet. Ambos plugins comparten nombres de nodo, lo que puede generar conflictos.
- Pruebas realizadas solo en macOS (Apple M4), sin prueba en Windows.
- El tamaño del archivo no predice el pico de memoria en ejecución.
- Sesgos y riesgo de alucinación no evaluados en la información disponible; el uso como encoder condiciona la generación al modelo de difusión, no produce texto libre.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct y el pipeline Qwen-Image 2.1 pueden tener condiciones propias que conviene revisar.
- No se indica longitud de contexto soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Plugin ComfyUI-GGUF (city96): https://github.com/city96/ComfyUI-GGUF
- Encoders oficiales de Qwen-Image 2.1 en Comfy-Org: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/text_encoders
