# tysirai/Hibou-B

## Resumen

Hibou-B es un codificador de vision transformers (ViT) de propósito general para patología computacional, desarrollado originalmente por HistAI y republicado en el Hub por tysirai como modelo alojado (*hosted*) bajo el identificador `tysirai/Hibou-B`. Concretamente, la entrada son parches de imágenes de histopatología teñidas con H&E y la salida es un vector de características de 768 dimensiones (el *class token* tras la última *layer norm*). Su función es servir de base para *linear probing* o *fine-tuning* en tareas de clasificación, recuperación y agrupamiento de tejidos.

El modelo no entrena nada nuevo: el repositorio `tysirai/Hibou-B` es una envoltura (capa de ejecución sobre el grafo de inferencia) que carga los pesos originales de `histai/hibou-b` en el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c` y verifica su SHA-256, de modo que los pesos no se copian en este repositorio (0,0 GB). La arquitectura subyacente es un ViT-B/14 con cuatro *register tokens* y activaciones SwiGLU, construida con `Dinov2WithRegistersModel` de transformers.

Es relevante porque la familia Hibou está pensada como *backbone* fundacional para patología (paper de Nechaev et al., arXiv:2406.05074), y esta republicación expone una interfaz simple (`images` → `features`) y un *recipe* de sonda lineal (`probe/1`) para evaluar el modelo sin reescribir el código de modelado. El uso declarado es exclusivamente de investigación, no diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 con 4 *register tokens* y SwiGLU (`Dinov2WithRegistersModel`) |
| Parametros totales | no disponible (la model card no indica el recuento; la arquitectura es ViT-B/14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de parches de 224 × 224 px) |
| Tipos de cuantizacion | no disponible (se documenta ejecución en float32 y float16 con `torch.autocast`) |
| Idiomas soportados | no disponibles (modelo de visión, sin salida textual) |
| Licencia | Apache-2.0 (código: Apache-2.0; pesos: Apache-2.0; datos de entrenamiento: *undisclosed*) |
| Formato de pesos | safetensors (`model.safetensors` de `histai/hibou-b`, commit `7fdc8cce`) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/14 con *register tokens* (cuatro tokens adicionales que absorben artefactos de atención) y capas feed-forward con SwiGLU. Se construye con la implementación `Dinov2WithRegistersModel` de la librería transformers, tal como declara la model card: el código remoto del repositorio original no se utiliza. La entrada son parches H&E redimensionados con interpolación bicúbica y recortados al centro a 224 × 224 px, normalizados con la media y desviación típica de su `preprocessor_config.json`. La salida es el *class token* tras la última *layer norm*, el `pooler_output` del modelo original, de 768 valores.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO; la model card indica explícitamente que los datos de entrenamiento son *undisclosed*. El autor de la republicación verifica la fidelidad numérica frente a la implementación original en 8 parches sintéticos de 224 × 224: coincidencia dentro de 4,8·10⁻⁶ en float32 y 7,5·10⁻³ en float16, con tolerancia de 0,05 para productos en float16 sobre otros dispositivos. Esta republicación añade una sonda lineal opcional (*recipe* `probe/1`) para construir un clasificador sobre las características.

## Capacidades

- Extracción de características de imágenes de histopatología teñidas con H&E: produce un vector de 768 dimensiones por parche (parche 224 × 224, ViT-B/14).
- *Linear probing*: las características sirven como entrada a clasificadores ligeros para tareas de patología (tipo de tejido, detección de artefactos, clasificación de lesiones).
- Búsqueda y recuperación (*image retrieval*): los embeddings pueden indexarse para consultar similitud entre parches o diapositivas.
- Agrupamiento no supervisado y análisis de vecindad en el espacio de características.
- Reutilización de la interfaz: se carga con `tysirai.load("hf://tysirai/Hibou-B@v1")` y devuelve `outputs["features"]` con forma `Tensor(B, F)`.
- Control de precisión: ejecución en float16 bajo `torch.autocast` (pesos en float32) o sin autocast a float32.
- No soporta: generación de texto, razonamiento, código, matemáticas, visión general de propósito general, *tool calling*, agentes ni capacidades multilingües.
- No incluye modo de razonamiento («thinking»); el modelo es un codificador de un solo paso.

## Casos de uso

- Extracción de embeddings de parches de biopsias: procesar diapositivas WSI segmentadas en parches de 224 × 224, obtener un vector de 768 dimensiones por parche y almacenarlos en un índice vectorial para análisis posteriores.
- Búsqueda por similitud en un archivo de patología: consultar un parche nuevo contra un corpus ya indexado para localizar casos morfológicamente parecidos.
- Clasificación de tipos tisulares con sonda lineal: entrenar un clasificador supervisado sobre las características congeladas, aprovechando el *recipe* `probe/1`, para tareas acotadas (epitelio, estroma, necrosis).
- Control de calidad de digitalización y detección de artefactos: agrupar o clasificar parches anómalos (desenfoque, tinción defectuosa) a partir de sus embeddings antes de enviarlos a un modelo de diagnóstico.
- Agrupamiento exploratorio de cohortes: reducir dimensionalidad sobre los embeddings generados y correr técnicas de clustering para descubrir subpoblaciones morfológicas en estudios retrospectivos.
- Investigación reproducible en patología computacional: usar la interfaz alojada y la verificación SHA-256 de pesos para replicar experimentos con la misma versión exacta de las características.
- Preprocesado para modelos descendientes: alimentar los embeddings como entrada a modelos de razonamiento multimodal o a clasificadores de múltiples instancias (MIL) en diapositivas completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta republicación no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de patología; el único dato cuantitativo publicado es el test de fidelidad frente a la implementación original (diferencia máxima de 4,8·10⁻⁶ en float32 y 7,5·10⁻³ en float16 sobre 8 parches sintéticos de 224 × 224).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia arquitectónica de un ViT-B/14 (tipo de 86 M de parámetros en la configuración habitual de ViT-B, dato no confirmado por la card), la inferencia por lotes pequeños se ejecuta en tarjetas de consumo actuales; sin embargo, no se publica una medición de VRAM.
- GPU recomendadas: no disponible explícitamente. La card indica que el modelo está pensado para GPU y que en CPU con autocast en float16 resultó unas diez veces más lento que en float32 (con timm ViT-B/16 y torch 2.15).
- GPU de consumo: el modelo no es de gran escala (ViT-B/14), por lo que cabe previsiblemente en tarjetas consumer modernas; no obstante, no hay cifras publicadas de consumo.
- CPU: la card advierte que en CPU debe fijarse el `dtype` del nodo `enc` a float32; los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPUs (issue #403).
- Distintivos de despliegue: no se listan vLLM, llama.cpp, Ollama ni TGI (el modelo es de visión y se ejecuta vía la librería `tysirai`); la ejecución se hace con `tysirai.load(...)` cargando externamente `model.safetensors` desde `histai/hibou-b`.
- Latencia y throughput: no disponibles.
- Acceso a pesos: el repositorio `histai/hibou-b` está restringido (*gated*); hay que aceptar sus términos en el Hub y configurar un token de Hugging Face.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Hibou-B | ViT-B/14 con register tokens | no disponible en la card | parches 224 × 224 px | Apache-2.0 (datos: *undisclosed*) | Hub `tysirai/Hibou-B` (hosted) + pesos externos `histai/hibou-b` |
| histai/hibou-b | ViT-B/14 con register tokens | no disponible en la card | parches 224 × 224 px | Apache-2.0 | Hub `histai/hibou-b`, repositorio restringido (*gated*) |
| Hibou family (H-optimus-0, H-optimus-1, etc.) | ViT de patología de la misma familia | no disponible en la información | parches 224 × 224 px | Apache-2.0 en el repositorio original | Hub de HistAI |

No se dispone de datos verificados de benchmarks de otros modelos de patología en la información proporcionada, por lo que la comparación se limita a parámetros estructurales y condiciones de licencia y acceso.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la card indica «Research use only; not for diagnosis». No es un dispositivo médico ni está validado para diagnóstico clínico.
- Los datos de entrenamiento son *undisclosed*: no se puede evaluar la composición del dataset, la representatividad por tipo de tejido, centro o población, ni sesgos potenciales.
- Riesgo de alucinación no aplica en sentido textual (no genera texto), pero existe riesgo de error en la clasificación posterior derivada de embeddings no representativos; la sonda lineal es necesaria y hay que validarla en datos locales.
- Dependencia externa: los pesos no se alojan en el repositorio de tysirai; se cargan de `histai/hibou-b` en el commit `7fdc8cce`. Si dicho repositorio cambia o se retira, o si no se dispone de token de Hugging Face para superar el *gating*, la carga falla.
- Precisión: el modo float16 bajo `torch.autocast` introduce desviaciones de hasta 7,5·10⁻³ en el test de fidelidad; la tolerancia documentada para productos en float16 en otros dispositivos es 0,05.
- Ejecución en CPU: el autocast en float16 puede ser unas diez veces más lento que float32 y los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPUs (issue #403). Debe fijarse `dtype` a float32.
- Código remoto: la implementación original (`modeling_dinov2.py` de `histai/hibou-b`) requiere transformers < 5; esta republicación evita ese código y usa `Dinov2WithRegistersModel`, pero cualquier comparación directa con implementaciones externas debe replicar las mismas transformaciones de preprocesado.
- Idiomas: no disponibles; el modelo no procesa texto.
- Licencia Apache-2.0 para código y pesos; los datos de entrenamiento quedan fuera del alcance de la licencia (*undisclosed*), lo que puede condicionar el uso comercial en función del origen real de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-B
- Modelo original en Hugging Face: https://huggingface.co/histai/hibou-b
- Commit de los pesos originales: https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Paper de referencia: Nechaev et al., «Hibou: A Family of Foundational Vision Transformers for Pathology», arXiv:2406.05074 — https://arxiv.org/abs/2406.05074
- Código original: https://github.com/HistAI/hibou
