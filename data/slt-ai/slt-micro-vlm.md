# SLT-AI/SLT-MICRO-VLM

## Resumen

SLT-MICRO-VLM es un modelo de visión-lenguaje (VLM) de escala mínima desarrollado por SLT-AI y entrenado íntegramente desde cero ("from-scratch"). Sigue el layout estándar `LlavaForConditionalGeneration` de Hugging Face, con un total de 22,26 millones de parámetros de inferencia (42,5 MB en FP16) y entrada de imagen de 128x128 píxeles. El modelo se presenta como bilingüe (ruso e inglés), si bien toda la ingesta de datos de entrenamiento con imágenes registrada corresponde únicamente al inglés.

Su relevancia es experimental y didáctica: demuestra que es posible ensamblar y entrenar un pipeline multimodal completo (torre de visión CLIP, proyector MLP y modelo de lenguaje Llama) con un presupuesto de parámetros y cómputo muy reducido, usando datasets públicos de captioning y VQA. La arquitectura es compatible con el ecosistema LLaVA, lo que facilita su exportación a GGUF con `mmproj` y su ejecución en entornos de recursos limitados.

El contexto declarado del modelo de lenguaje es de 512 dimensiones ocultas, 6 capas y vocabulario BPE de 8.192 tokens; la longitud máxima de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (`LlavaForConditionalGeneration`): torre de vision CLIP + proyector MLP GELU de 2 capas + `LlamaForCausalLM` |
| Parametros totales | 22.257.664 (22,26 M) de inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona compatibilidad con el flujo GGUF + mmproj) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`); exportacion GGUF anunciada en repo separado |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques: una torre de visión `CLIPVisionModel` con parches de 16x16 sobre entradas de 128x128 (64 parches), 5 capas, dimensión 256 y FFN de 768 (3,51 M de parámetros); un proyector de 2 capas GELU MLP (256 -> 512 -> 512, 0,39 M); y un modelo de lenguaje `LlamaForCausalLM` con dimensión 512, 6 capas, atención GQA en configuración 8:4, FFN de 1.024, embeddings atados y tokenizador BPE de vocabulario 8.192 (18,36 M). No hay innovaciones de decodificación especulativa ni atención lineal documentadas.

El entrenamiento consta de tres etapas. La etapa 0 (warmup de texto) procesó un total de 63.316.585 tokens de texto, con 115,8 M de caracteres en ruso y 63,0 M en inglés. La etapa 1 (alineamiento + ITC) consumió 174.850 ejemplos en inglés y 0 en ruso, con 9.751 pasos y 936.096 muestras vistas. La etapa 2 (instruct/VQA con 25% de replay) consumió 68.218 ejemplos en inglés y 0 en ruso, con 4.442 pasos y 426.432 muestras vistas. El corpus de imágenes únicas asciende a 94.286 imágenes JPEG de 128x128 (418,6 MB) y las fuentes de datos son principalmente variantes de Flickr30k y de mixes LLaVA Instruct. El registro de métricas marca `eff_ru_share: 0.0` y `best_ru: None` en ambas etapas multimodales, lo que indica que la porción rusa no aportó datos efectivos en el entrenamiento de visión; no se documenta RLHF ni DPO.

## Capacidades

- Generación de texto condicionada a imagen (image-to-text): captioning descriptivo y respuesta conversacional breve.
- Diálogo multimodal de un solo turno o corto, orientado al estilo LLaVA Instruct.
- Comprensión de imágenes de baja resolución (128x128), suficiente para escenas y objetos dominantes.
- Idiomas declarados: ruso e inglés. No obstante, los ejemplos de validación muestran salida en inglés con muy baja fidelidad, y las etapas multimodales no contaron con datos en ruso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking (etiquetas think): no disponible.
- Capacidades de audio o vídeo: no disponible.
- Compatible con el pipeline `image-text-to-text` de Transformers y con endpoints compatibles de Hugging Face.

## Casos de uso

- Demostración didáctica de entrenamiento multimodal from-scratch: sirve como referencia reproducible para mostrar cómo se construye un VLM mínimo con tres componentes desacoplados.
- Prototipado rápido de pipelines LLaVA: permite validar código de carga, proyección de parches y generación antes de escalar a modelos mayores, sin requerir infraestructura GPU relevante.
- Pruebas de compatibilidad GGUF + mmproj: útil para verificar la conversión y ejecución de un VLM en `llama.cpp` u Ollama con el menor consumo posible de memoria.
- Investigación sobre sesgos y alucinación a escala mínima: sus ejemplos de validación, con descripciones claramente erróneas respecto a la imagen de referencia, lo convierten en un caso de estudio controlado sobre fidelidad visual y límites del alineamiento.
- Baseline en experimentos de ablación de datos: permite comparar configuraciones de etapas (S0/S1/S2) y tasas de replay (25%) con un coste computacional de minutos.
- Educación y divulgación sobre arquitecturas multimodales: el tamaño de 42,5 MB permite inspeccionar los pesos y visualizar los componentes en talleres y cursos.
- Generación de subtítulos aproximados en entornos embebidos: con advertencia expresa de que la fidelidad es muy baja y requeriría validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Únicamente se reportan métricas internas de entrenamiento cuantificadas como `best_en` / `best_mix` (2,8777 en la etapa 1 y 2,8587 en la etapa 2), sin que la model card identifique la métrica utilizada ni valores comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (pesos de 42,5 MB más overhead de activaciones y el procesador de imagen); valores exactos de pico no disponibles.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) ejecuta el modelo con holgura; también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las GPUs con más de 1 GB de VRAM; incluso en Apple Silicon y equipos integrados.
- Opciones de despliegue: `transformers` (pipeline `image-text-to-text`), exportación a GGUF mediante el repositorio `SLT-AI/SLT-MICRO-VLM-GGUF` (marcado como "not built" en el momento de la consulta), `llama.cpp` con archivo `mmproj` y servidores compatibles con el formato LLaVA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-MICRO-VLM | 22,26 M | No disponible | Sin benchmarks publicados | No disponible | Repo Hugging Face con 0 descargas |
| SmolVLM-256M | ~256 M | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| LLaVA-1.5-7B | ~7 B | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| moondream2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Comparativa de referencia sobre la misma categoría (VLM); los datos de contexto y rendimiento de la columna de alternativas no proceden de la información proporcionada y se indican como no disponibles.

## Limitaciones y advertencias

- Fidelidad visual muy baja: los ejemplos de validación comparan una página manuscrita de árboles de sufijos con la descripción "un hombre en camiseta blanca montando en monopatín", lo que evidencia alucinación grave.
- Idioma ruso no entrenado en visión: `eff_ru_share` es 0.0 y `best_ru` es None en ambas etapas multimodales; aunque el modelo se declara bilingüe, la rama rusa no dispone de datos efectivos.
- Resolución de entrada de 128x128, insuficiente para texto, interfaces de usuario o detalles finos.
- Riesgo elevado de alucinación y de deriva en razonamiento ("considering the presence of...") incluso con peticiones simples.
- Longitud de contexto no documentada: puede provocar truncamientos en conversaciones multi-turno.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Repositorio con 0 descargas y 0 "likes", creado el 2026-12-31; sin historial de uso ni mantenimiento.
- Los archivos GGUF anunciados aparecen como "not built", por lo que la ruta de despliegue GGUF puede no estar operativa.
- El tamaño del repositorio declarado es de 0,0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que la información del Hub está incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/SLT-MICRO-VLM
- Repositorio GGUF: https://huggingface.co/SLT-AI/SLT-MICRO-VLM-GGUF
