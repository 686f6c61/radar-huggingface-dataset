# Rubapp/arabic-ad-semiotics-qwen2.5-vl

## Resumen
`Rubapp/arabic-ad-semiotics-qwen2.5-vl` es un adaptador LoRA de visión y lenguaje creado por Rubapp que se monta sobre la base cuantizada `unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit` (familia Qwen2.5-VL, 7B parámetros). Su objetivo es analizar imágenes publicitarias en árabe aplicando el marco semiótico de Roland Barthes, distinguiendo el nivel denotativo (lo visible) del connotativo (las asociaciones culturales). El resultado se expresa como 31 etiquetas binarias: 17 de denotación (`D_*`) y 14 de connotación (`C_*`).

El modelo es relevante para tareas de análisis de marketing regionalizado: permite automatizar la lectura cultural de la publicidad árabe sin entrenar un clasificador desde cero, aprovechando las capacidades visuales del backbone para describir escenas, objetos, personas y contexto cultural. El adaptador ocupa 0,2 GB en el repositorio, lo que indica que solo se distribuyen los pesos LoRA (más, eventualmente, la configuración), no el modelo completo de 7B.

El entrenamiento se realizó con QLoRA de 4 bits mediante Unsloth sobre un dataset pequeño (118 imágenes publicitarias, 31 etiquetas binarias, 82 imágenes de evaluación). Idiomas declarados: árabe (`ar`) e inglés (`en`). No hay información de licencia ni de benchmarks del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen2.5-VL (transformer multimodal); adaptador LoRA sobre `unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit` |
| Parametros totales | 7B (modelo base); rango LoRA `r=16`, `lora_alpha=16` (adaptador de 0,2 GB en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit QLoRA en entrenamiento; carga en 4-bit (`load_in_4bit=True`) en inferencia; otros formatos no disponible |
| Idiomas soportados | ar, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA de 0,2 GB) |

## Arquitectura y entrenamiento
El modelo se construye sobre `Qwen2.5-VL-7B-Instruct` en su versión cuantizada a 4 bits de `unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit`. El ajuste se hizo con QLoRA (4 bits) mediante la librería Unsloth (`FastVisionModel`), con rango `r=16`, `lora_alpha=16` y aplicación en capas de atención, MLP y de lenguaje. El entrenamiento duró 3 épocas (90 pasos).

El dataset contiene 118 imágenes publicitarias. Las etiquetas se dividen en dos niveles barthesianos: 17 clases de denotación (`D_female`, `D_male`, `D_nobody`, `D_perfume`, `D_clothing`, `D_bag_shoes`, `D_jewelry`, `D_studio`, `D_nature`, `D_city`, `D_heritage`, `D_text`, `D_food`, `D_car`, `D_phone`, `D_realestate`, `D_tourism`) y 14 clases de connotación (`C_luxury`, `C_freedom`, `C_traditional_feminine`, `C_youth`, `C_heritage`, `C_seduction`, `C_nature_purity`, `C_modern`, `C_power_status`, `C_family_warmth`, `C_happiness_belonging`, `C_success_ambition`, `C_adventure_escape`, `C_trust_security`). Se menciona una línea base con `openai/clip-vit-large-patch14` como clasificador multi-etiqueta, con 78,35 % de Macro F1 en las 82 imágenes de evaluación.

## Capacidades
- Análisis semiótico de imágenes publicitarias en dos niveles: denotación (qué aparece) y connotación (qué significa culturalmente).
- Clasificación multi-etiqueta con 31 salidas binarias predefinidas.
- Descripción visual de escenas con personas, objetos de consumo, entornos (estudio, naturaleza, ciudad, patrimonio) y texto presente en la imagen.
- Razonamiento multimodal en árabe con soporte secundario de inglés.
- Capacidades heredadas del backbone Qwen2.5-VL-7B-Instruct (generación de texto, conversación multimodal, lectura de texto en imagen), aunque el adaptador está especializado en el dominio publicitario.
- Tool calling, agentes y modo de razonamiento extendido: no documentados para el adaptador (capacidades del backbone, se recomienda precaución).

## Casos de uso
- **Auditoría de campañas publicitarias en mercados árabes:** el modelo clasifica cada pieza en etiquetas denotativas (por ejemplo, `D_perfume`, `D_clothing`, `D_heritage`) y connotativas (`C_luxury`, `C_traditional_feminine`), permitiendo comparar rápidamente el posicionamiento simbólico de una campaña frente a la competencia.
- **Segmentación de catálogos creativos:** aplicar el modelo a miles de imágenes de un banco creativo para etiquetar automáticamente su contenido y sus valores asociados, y filtrar por combinaciones culturales (por ejemplo, `C_modern` + `C_success_ambition`).
- **Análisis de marketing intercultural:** detectar si una pieza pensada para el público árabe utiliza códigos culturales locales (`C_traditional_feminine`, `C_family_warmth`) o genéricos, útil para equipos creativos no nativos.
- **Investigación académica en semiótica visual:** uso como etiquetador asistido para estudios barthesianos a escala de imagen publicitaria, reduciendo el tiempo de codificación manual.
- **Control de calidad de creatividades antes de publicación:** revisión automática de que la pieza contiene los elementos y valores previstos en el brief (`D_text`, `C_trust_security`, etc.).
- **Análisis de tendencias temporales:** procesar imágenes de archivo por fechas para observar la evolución de las connotaciones dominantes (`C_youth`, `C_heritage`, `C_modern`) en el discurso publicitario árabe.
- **Asistente creativo con recuperación de referencias:** dado un brief, consultar una base de imágenes etiquetada por el modelo para localizar referencias con los códigos simbólicos deseados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del adaptador en la información disponible. La única métrica reportada corresponde a la línea base complementaria CLIP-Large, no al adaptador LoRA:

| Modelo | Tarea | Métrica | Valor |
|---|---|---|---|
| `openai/clip-vit-large-patch14` (línea base) | Clasificación multi-etiqueta | Macro F1 (82 imágenes de evaluación) | 78,35 % |
| `Rubapp/arabic-ad-semiotics-qwen2.5-vl` | Clasificación multi-etiqueta | no disponible | no disponible |

## Requisitos de hardware
- **VRAM estimada:** al cargar el adaptador sobre la base en 4 bits (`load_in_4bit=True`), el modelo requiere aproximadamente 6-8 GB de VRAM para inferencia en un modelo de 7B cuantizado a 4 bits, más el overhead de activaciones para visión (no se proporcionan cifras oficiales).
- **GPU recomendadas:** tarjetas de 16 GB o más (RTX 4080/4090, RTX A5000, L4) para cómodo margen; A100/H100 sobran para esta tarea; GPUs de 8-12 GB pueden funcionar con cuantización adicional y batch pequeño.
- **¿Cabe en GPU de consumo?** Sí: con la base en 4 bits cabe en RTX 3060 12 GB y RTX 4090 24 GB; en 8 GB puede requerir ajustes de batch y resolución de imagen.
- **Opciones de despliegue:** Unsloth (`FastVisionModel`, método documentado en la model card); vLLM/TGI/u otros pueden requerir fusionar el adaptador LoRA con la base en safetensors; `llama.cpp` y Ollama no están documentados para el adaptador.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares
No se dispone de benchmarks del adaptador que permitan una comparación directa. Referencias relevantes:

| Modelo | Tipo | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `Rubapp/arabic-ad-semiotics-qwen2.5-vl` | LoRA sobre Qwen2.5-VL-7B, dominio publicitario árabe | no disponible | no disponible | Publicado en HF, 0 descargas |
| `unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit` | Modelo multimodal general 7B base | no disponible en esta ficha | no disponible | Base pública |
| `openai/clip-vit-large-patch14` | Clasificador visión-lenguaje, línea base complementaria | n/a | no disponible | Público |
| Otros VLM árabes especializados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **Dataset muy pequeño:** 118 imágenes publicitarias en entrenamiento; riesgo alto de sobreajuste a las categorías y estilos presentes, con baja generalización a campañas muy distintas.
- **Etiquetas cerradas:** el modelo está entrenado para 31 etiquetas binarias concretas; no debe esperarse salida estructurada fuera de ese esquema sin validación.
- **Riesgo de alucinación:** heredado del backbone Qwen2.5-VL; las connotaciones culturales predichas deben revisarse humanamente, especialmente en producciones sensibles.
- **Idioma limitado:** soporte declarado solo para árabe e inglés; rendimiento en imágenes con mucho texto en árabe dialectal o mezclado no está documentado.
- **Licencia no disponible:** no se indica la licencia del adaptador, lo que bloquea su uso comercial sin aclaración del autor; además, el uso queda sujeto a la licencia del modelo base.
- **Qwen2.5-VL-7B-Instruct** tiene su propia licencia (licencia de Qwen) que no se documenta en esta ficha; consúltese en el repositorio de la base.
- **Cuantización modificada:** la base es una versión 4-bit de la comunidad; cualquier evaluación del adaptador debe hacerse en las mismas condiciones.
- **Aprovechamiento:** el autor no publica métricas del adaptador ni tarjeta de evaluación, por lo que no es posible verificar su rendimiento frente a la línea base CLIP.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rubapp/arabic-ad-semiotics-qwen2.5-vl
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit
- Librería Unsloth (referencia de entrenamiento): https://github.com/unslothai/unsloth
- Línea base CLIP-Large: https://huggingface.co/openai/clip-vit-large-patch14
