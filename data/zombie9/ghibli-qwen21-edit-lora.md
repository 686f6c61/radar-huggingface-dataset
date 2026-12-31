# zombie9/ghibli-qwen21-edit-lora

## Resumen

`ghibli-qwen21-edit-lora` es un adaptador LoRA de edición de imagen por pares (image-to-image) entrenado por el usuario `zombie9` sobre el modelo base `Qwen/Qwen-Image-2.1`. Su función es convertir una fotografía de entrada en una ilustración de estilo anime pintado a mano tipo Studio Ghibli, preservando la composición original, y manteniendo en las fotos con personas la identidad, la pose y la ropa. El adaptador está pensado para escenarios separados: paisajes vacíos (sin añadir personas) y retratos/figuras (sin eliminar personas).

El repositorio publica un único checkpoint LoRA (paso 1500 de 1660 totales, EMA en float32, 167,9 MB) que se carga sobre el pipeline `QwenImage21Pipeline` de diffusers o sobre ComfyUI mediante `LoraLoaderModelOnly`. El entrenamiento se hizo desde el propio modelo base (no desde un modelo intermedio) sobre 415 pares de imágenes limpiados, con dos captions diferenciados por escenario y sin palabra de activación adicional.

Su relevancia radica en el lavado de datos descrito por el autor: las versiones previas añadían personas a paisajes vacíos por culpa de un caption homogéneo, y este volumen corrige ese fallo mediante revisión automática con un modelo de visión-lenguaje. Además, el modelo base es un modelo de difusión con codificador de texto multimodal (`qwen3vl_8b`) y 224 bloques transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un transformer de difusión (Qwen-Image 2.1, 224 bloques `transformer_blocks`) |
| Parametros totales | Adaptador LoRA: 167,9 MB en float32 (número de parámetros totales del base: no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; el codificador de texto base tiene 8B) |
| Tipos de cuantizacion | El LoRA se publica sin cuantizar (float32). El base se usa en int8 (`qwen_image_2.1_int8_convrot.safetensors`) o bfloat16 con diffusers |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | `qwen-research` (marcada como "other" en el repositorio) |
| Formato de pesos | safetensors (`ghibli_qwen21_edit_step1500.safetensors`, SHA256 `ad91d283f7fb87b196d88d728aa200767dd26f524cf5844fccfe11c284c1d770`) |

## Arquitectura y entrenamiento

El adaptador es un módulo LoRA aplicado exclusivamente al `transformer` del pipeline de Qwen-Image 2.1. Las claves de peso tienen la forma `transformer.transformer_blocks.*` y abarcan 224 bloques, con factores `.alpha`. El modelo base combina un transformer de difusión con un codificador de texto de 8B basado en Qwen3-VL y un VAE bf16. No es un modelo de lenguaje ni un MoE; es un modelo generativo de imágenes condicionado por texto e imagen de referencia, y en el repositorio se describe como "配对图像编辑 LoRA" (edición por pares).

El entrenamiento se realizó con el trainer OmniChar en modo control (edición por pares) durante 1660 pasos repartidos en 4 épocas, usando el checkpoint int8 del modelo base de Comfy-Org (`qwen_image_2.1_int8_convrot.safetensors`) y su VAE y codificador de texto. El conjunto de datos final son 415 pares limpios: 200 de paisaje y 215 de personas. La limpieza eliminó 48 pares donde el objetivo añadía personas a un paisaje vacío, otros 14 pares dudosos, y reasignó a la categoría "personas" 15 pares de paisaje que ya tenían figuras humanas; además añadió 77 pares limpios procedentes de otro lote de 250. Cada imagen tiene un caption específico de su categoría, lo que anula el error del modelo anterior, que usaba un único caption con "Keep the same people" y tendía a inventar personas. El checkpoint publicado corresponde al paso 1500, elegido porque sus resultados eran más próximos al estilo pintado a mano del modelo `Qwen-Image-Edit-2511` también entrenado por el autor. No se indica número de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Transferencia de estilo fotografía a ilustración tipo Studio Ghibli con preservación de la composición.
- Edición image-to-image condicionada por un prompt de texto corto y una imagen de referencia.
- Escenarios diferenciados por prompt: paisaje vacío sin generar figuras humanas, y personas con retención de pose y ropa.
- Captions en chino e inglés; el autor proporciona dos captions fijos en inglés (uno por escenario) que deben usarse sin mezclar.
- No requiere palabra de activación adicional.
- Integración con diffusers (`QwenImage21Pipeline`) y con ComfyUI (nodos `LoraLoaderModelOnly` y `TextEncodeQwenImage21`).
- Inferencia con CFG 1.0 (el prompt negativo no participa), 40 pasos y seed fija recomendada 42.
- No se declaran capacidades de visión, audio, tool calling, agentes, razonamiento multi-paso ni matemáticas; es un modelo de generación de imágenes.

## Casos de uso

- **Conversión de retratos personales a estilo Ghibli**: a partir de una foto de una persona se generan ilustraciones conservando su pose, ropa y configuración de la escena, gracias al prompt de personas y a la preservación explícita descrita por el autor.
- **Estilización de paisajes vacíos**: para fondos, cabeceras web o ilustraciones editoriales, usando el prompt de "Empty landscape, no people, no person", que evita la aparición de figuras no deseadas.
- **Rediseño de material fotográfico para merchandising**: tarjetas postales, portadas o calendarios, con el adaptador cargado en ComfyUI y un pipeline por lotes a 1024 píxeles de lado mayor.
- **Generación de prototipos visuales para cómic y animación**: crear paneles preliminares en estilo Ghibli a partir de localizaciones reales o de concept art, manteniendo la composición.
- **Uso educativo y de prototipado de LoRA en difusión**: el repositorio documenta el pipeline completo (diffusers, ComfyUI, prompt, parámetros y limpieza de datos) y sirve como referencia técnica para otros adaptadores sobre Qwen-Image 2.1.
- **Pruebas de sensibilidad de prompts y CFG**: al publicarse captions fijos y recomendaciones (40 pasos, CFG 1.0, seed 42), el adaptador sirve para evaluar la estabilidad del modelo base en tareas de style transfer.
- **Edición por pares en entornos con recursos limitados**: al ser un LoRA de 167,9 MB sobre un base cuantizado a int8, se puede ejecutar en una estación de trabajo con GPU de consumo sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor no incluye métricas cuantitativas (FID, CLIP score, SSIM, etc.); solo describe evaluaciones visuales en pasos 250, 500, 750, 1000, 1250, 1500 y 1660, con las impresiones cualitativas de que los pasos 1500 y 1660 ofrecen el estilo pintado a mano más marcado y de que en los paisajes no aparece gente inventada.

## Requisitos de hardware

- **VRAM estimada**: no hay mediciones publicadas. El LoRA añade solo 167,9 MB en disco. El base de Qwen-Image 2.1 en int8 y su codificador de texto de 8B condicionan el consumo real; no se reporta el valor en VRAM total.
- **GPU recomendadas**: no disponibles en la documentación. El autor usa `enable_model_cpu_offload()` en diffusers y el flujo int8 en ComfyUI, lo que indica que está pensado para ejecutarse con descarga de memoria a CPU.
- **Compatibilidad con GPU de consumo**: plausible con el base int8 y `cpu_offload`, pero el autor no confirma modelos concretos (RTX 4090, 3090, etc.). No disponible.
- **Opciones de despliegue**: diffusers (`QwenImage21Pipeline` de la rama principal) y ComfyUI (nodos `LoraLoaderModelOnly` y `TextEncodeQwenImage21`), con el conjunto de archivos de Comfy-Org. No se documenta vLLM, llama.cpp, Ollama ni TGI porque el modelo es de difusión, no de lenguaje.
- **Latencia y throughput**: no disponibles. Se recomienda 40 pasos de muestreo, sin datos de tiempo medido.
- **Consideraciones de memoria**: el código diffusers del autor no se probó realmente para generar imágenes (solo se validó el flujo en OmniChar); conviene realizar una primera prueba en diffusers y ComfyUI antes de integrarlo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamaño | Licencia | Prompt especializado | Estado en el repositorio |
|---|---|---|---|---|---|---|
| `ghibli-qwen21-edit-lora` | LoRA de edición por pares | Qwen-Image 2.1 | 167,9 MB | `qwen-research` | Sí, dos captions de escenario | Publicado |
| `ghibli-qwen-edit-lora` (mismo autor) | LoRA de edición | Qwen-Image-Edit-2511 | No disponible | No disponible | "Versión limpia" equivalente | Referenciado en la card |
| `Qwen/Qwen-Image-2.1` | Modelo base de difusión | Propio | No disponible | No disponible en la card | No aplica | Modelo base |

No se han identificado otros adaptadores comparables en la información disponible.

## Limitaciones y advertencias

- **Licencia**: la speech card declara `qwen-research`, una licencia de investigación de Qwen. No está garantizado el uso comercial y deben revisarse detenidamente sus términos antes de emplear el adaptador en productos o servicios.
- **Rendimiento no verificado fuera de OmniChar**: el autor indica explícitamente que los ejemplos y el estilo se generaron con OmniChar, y que el código diffusers y el flujo ComfyUI *no se han probado generando imágenes reales*. Debe validarse.
- **Incompatibilidad de nombres de peso en diffusers**: el archivo contiene el prefijo `transformer.`, y diffusers de la rama principal añade otro `transformer.` al cargarlo, por lo que el código de ejemplo elimina el prefijo en memoria; si no se hace, falla la carga.
- **Dependencia de la rama principal de diffusers**: el ejemplo usa `QwenImage21Pipeline` y requiere instalar desde git (`huggingface/diffusers`), no una versión estable publicada.
- **Posible desviación de resolución**: las pruebas se hicieron a ~1 millón de píxeles (1024×1024) y con el código del autor a 1024 de lado mayor; los resultados pueden variar.
- **Sensibilidad a los prompts**: usar el caption de paisaje con personas o el de personas con paisajes invalida la preservación de contenido. El autor advierte de no mezclarlos.
- **Tendencia residual al relleno de personas**: aunque el dataset se limpió, no hay evaluación cuantitativa de cuántas veces aparecen figuras humanas no deseadas en nuevas fotos; la validación descrita es cualitativa.
- **CFG 1.0 anula la influencia del prompt negativo**: el prompt negativo debe quedar vacío; introducir contenido negativo no tendrá efecto en la configuración recomendada.
- **Idiomas**: los captions publicados y probados están en inglés y chino; el uso en otros idiomas no está documentado.
- **Riesgo de alucinación de contenido**: como todo modelo de difusión condicionado por texto, puede añadir o eliminar detalles de la escena original; el autor no reporta métricas de fidelidad.
- **Licencia de terceros y código base**: el modelo base, el VAE y el codificador de texto se distribuyen por separado; el uso del adaptador queda sujeto a las licencias de todos los componentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zombie9/ghibli-qwen21-edit-lora
- Modelo base Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Adaptador relacionado del mismo autor (Qwen-Image-Edit-2511): https://huggingface.co/zombie9/ghibli-qwen-edit-lora
- Checkpoints de Comfy-Org para Qwen-Image 2.1: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Entrenador OmniChar: https://github.com/omnichar/OmniChar
- Repositorio diffusers (requerido desde la rama principal): https://github.com/huggingface/diffusers
- Educación de lanzamiento del flujo de ejemplo (imágenes de comparación): `examples/landscape_001_compare.jpg`, `examples/landscape_150_compare.jpg`, `examples/people_050_compare.jpg`, `examples/landscape_060_compare.jpg` dentro del repositorio
