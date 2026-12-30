# tamperproofai/vit-base-patch16-224-safeguarded-seal

## Resumen

`vit-base-patch16-224-safeguarded-seal` es un paquete cifrado con formato `SEALPKG1` que empaqueta el modelo de clasificación de imágenes `google/vit-base-patch16-224` de Google, distribuido por tamperproofai. No es un modelo nuevo: reutiliza los pesos del ViT-Base (Vision Transformer con parches de 16x16 y resolución de entrada de 224x224) y le añade una barrera de seguridad compilada dentro del propio grafo cifrado que bloquea contenido NSFW y violento.

El interés del proyecto radica en el mecanismo de protección: los pesos viajan como un paquete cifrado de 93,79 MiB (SHA-256 `d196b09334f2a38f2fa347752bdfa845c8d5a7988491b3907ca1caa9c45d0eb2`) que se ejecuta en local mediante la herramienta `seal`, sin exponer los tensores en claro. La barrera de seguridad está integrada en el grafo y funciona en modo fail-closed: ante cualquier manipulación de un bit del paquete, la inferencia se aborta en lugar de devolver una predicción sin filtrar.

El modelo está orientado a despliegue local (se etiqueta con `local-inference`, `ollama` y `mlx`) y a casos donde la confidencialidad de los pesos y el cumplimiento de filtros de contenido son requisitos operativos, como pipelines de moderación de imágenes en dispositivos o entornos sin salida a Internet.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16x16, entrada 224x224) |
| Parámetros totales | no disponible (modelo base ViT-Base, aproximadamente 86 M según la arquitectura de referencia; no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; parche de 224x224 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquete cifrado `SEALPKG1` (no safetensors ni GGUF en claro); tamaño 93,79 MiB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/vit-base-patch16-224`, un Vision Transformer estándar con codificador tipo encoder-only que divide la imagen de 224x224 en parches de 16x16 y los procesa con atención completa para asignar una etiqueta de clase (ImageNet-1k en el modelo base). Sobre esa base, tamperproofai no ha realizado un reentrenamiento documentado; la model card describe un finetune respecto al modelo de Google, pero no detalla datasets, número de tokens ni procedimiento de entrenamiento.

La innovación declarada es el empaquetado: los pesos originales se cifran en un formato propietario `SEALPKG1` y se les incorpora una compuerta de seguridad NSFW/violencia compilada en el grafo. La model card reporta una similitud coseno `cos >= 0.9999` frente al modelo original en imágenes benignas y una salida redactada (`0.0`) en entradas inseguras, con comportamiento fail-closed ante alteraciones de un solo bit. No hay información sobre RLHF, DPO ni decodificación especulativa, dado que no es un modelo generativo.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (heredadas del modelo base).
- Filtro integrado de contenido NSFW y violento con salida redactada en caso de detección.
- Verificación de integridad del paquete cifrado con fallo seguro ante manipulación.
- Inferencia local sin exponer los pesos en claro.
- Integración declarada con las herramientas `seal`, `ollama` y `mlx`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes).

## Casos de uso

- Moderación de imágenes en dispositivos: el filtro NSFW/violencia compilado permite descartar contenido sensible antes de que la imagen salga del dispositivo, sin necesidad de un servicio remoto.
- Pipelines de triaje en entornos aislados: equipos con requisitos de confidencialidad de pesos (por ejemplo, modelos desplegados en instalaciones industriales sin salida a Internet) pueden operar el clasificador sin que el archivo de pesos quede legible en disco.
- Clasificación de activos visuales en catálogos internos: las etiquetas ImageNet-1k del ViT-Base permiten categorizar inventarios de fotografías con un coste de inferencia bajo (modelo de ~86 M de parámetros).
- Auditoría de cadena de custodia: la huella SHA-256 del paquete y el modo fail-closed facilitan demostrar que el modelo desplegado no ha sido sustituido ni alterado.
- Prototipado con MLX en Apple Silicon: el tag `mlx` indica soporte para ejecución nativa en chips de Apple, útil para demos locales sin GPU dedicada.
- Servicio compatible con Ollama: la orden `seal serve --seal-file hf://tamperproofai/vit-base-patch16-224-safeguarded-seal --port 11434` expone el modelo en el puerto estándar de Ollama, lo que permite reutilizar clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta dos métricas internas de la compuerta de seguridad: similitud coseno `>= 0.9999` frente a las salidas del modelo base en imágenes benignas y salida `0.0` redactada en entradas inseguras. No hay cifras de precisión sobre ImageNet ni de tasa de falsos positivos del filtro.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el paquete cifrado ocupa 93,79 MiB y el modelo base ViT-Base suele requerir del orden de 1-2 GB de VRAM en precisión FP32/FP16 (estimación de referencia, no confirmada por el autor).
- GPU recomendadas: no disponibles; al tratarse de un ViT-Base, cualquier GPU consumer moderna debería ser suficiente en términos de memoria.
- GPU consumer: es plausible que quepa en RTX 3060 o superiores, y en Apple Silicon mediante MLX, pero no hay requisitos oficiales publicados.
- Opciones de despliegue: herramienta `seal` (servidor local en el puerto 11434), MLX para Apple Silicon y compatibilidad declarada con Ollama. No se mencionan vLLM, llama.cpp ni TGI, y no serían aplicables al formato cifrado `SEALPKG1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `tamperproofai/vit-base-patch16-224-safeguarded-seal` | no disponible (ViT-Base) | no aplica (imagen 224x224) | Apache 2.0 | `SEALPKG1` cifrado | Filtro NSFW/violencia compilado, fail-closed |
| `google/vit-base-patch16-224` | no disponible (~86 M según arquitectura de referencia) | no aplica (imagen 224x224) | Apache 2.0 | safetensors / PyTorch | Modelo base original, sin filtros ni cifrado; requiere transformers |
| Otros clasificadores ViT-Base de la comunidad | no disponible | no aplica | variable | safetensors / pt | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparado; la ventaja declarada del paquete es operativa (confidencialidad de pesos y filtro integrado), no de precisión.

## Limitaciones y advertencias

- No se han publicado evaluaciones de precisión del modelo base ni del filtro de seguridad; no se conocen tasas de falsos positivos o negativos.
- El formato `SEALPKG1` es propietario y exige la herramienta `seal`; no es compatible con bibliotecas estándar como Transformers, saftensors o GGUF, lo que puede dificultar su integración en pilas existentes.
- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no genera texto ni responde preguntas sobre una imagen.
- La compuerta de seguridad redacta la salida completa ante detección (`0.0`), lo que puede impedir clasificaciones legítimas de contenido sensible en contextos médicos o de moderación.
- No hay información sobre sesgos de género, raza o cultura heredados del modelo base ni sobre su comportamiento en dominios fuera de ImageNet.
- El repositorio tiene 0 descargas y 0 likes y se creó el mismo día de la consulta (2026-12-29), por lo que no hay evidencia de uso en producción ni comunidad de soporte.
- La licencia Apache 2.0 aplica al paquete, pero el formato cifrado y la herramienta `seal` pueden tener condiciones adicionales no detalladas en la model card.

## Enlaces

- [Hugging Face: tamperproofai/vit-base-patch16-224-safeguarded-seal](https://huggingface.co/tamperproofai/vit-base-patch16-224-safeguarded-seal)
- [Modelo base: google/vit-base-patch16-224](https://huggingface.co/google/vit-base-patch16-224)
- Perfil del autor en Hugging Face: https://huggingface.co/tamperproofai (no verificado en la búsqueda)
- Paper de ViT: https://arxiv.org/abs/2010.11929 (referencia arquitectónica, no citada en la model card)
