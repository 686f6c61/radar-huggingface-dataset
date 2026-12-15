# tungnguyenlam/cvaicity-models

## Resumen

`tungnguyenlam/cvaicity-models` es un repositorio de checkpoints para recuperación texto-imagen de personas (text-to-image person retrieval), desarrollado por el usuario tungnguyenlam para el Track 4 del AI City Challenge 2026. Incluye dos variantes (M1 y M2) obtenidas mediante ajuste fino de `google/siglip2-so400m-patch14-384` con técnicas DoRA (Weight-decomposed Low-Rank Adaptation), una de ellas con una variante propia denominada WiSE-Ortho-DoRA.

El problema que resuelve es la búsqueda de personas en imágenes mediante descripciones textuales, una tarea clave en vigilancia urbana y análisis de vídeo. El modelo M2, la mejor variante individual del repositorio, alcanza 94,99 de mAP en el conjunto sintético val_syn_18x, 57,83 de mAP en el conjunto real ucc (PAB2025) y 78,08 de mAP en el servidor de evaluación PAB2026.

El repositorio ocupa 1,0 GB y se distribuye en formato PyTorch (`.pt`), no en safetensors. No se especifican licencia ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision-language encoder) con adaptadores DoRA / WiSE-Ortho-DoRA |
| Parametros totales | no disponible (modelo base SigLIP2 so400m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de retrieval, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint_latest.pt`) |
| Modelo base | google/siglip2-so400m-patch14-384 |
| Tamano del repositorio | 1,0 GB |
| Libreria | pytorch |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch14-384`, un encoder vision-language de la familia SigLIP2 con patch size 14 y resolución de entrada 384. Sobre ese backbone se aplican adaptadores DoRA (Weight-decomposed Low-Rank Adaptation), una variante de LoRA que descompone los pesos en magnitud y dirección para mejorar la estabilidad del ajuste fino. La variante M2 emplea además una técnica denominada WiSE-Ortho-DoRA, que según los resultados del autor mejora el rendimiento respecto a DoRA vanilla.

El entrenamiento se realizó sobre el dataset `tungnguyenlam/CVaicity`, orientado a la tarea de recuperación texto-imagen de personas del AI City Challenge 2026 Track 4. No se dispone de información sobre el número de tokens, composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de retrieval). Tampoco se especifican hiperparámetros de entrenamiento ni detalles del procedimiento de adaptación más allá de lo indicado.

## Capacidades

- Recuperación texto-imagen de personas: dado un texto descriptivo, devuelve las imágenes más relevantes del conjunto indexado.
- Recuperación imagen-texto (text-to-image retrieval) en el dominio de personas.
- Representaciones conjuntas texto-imagen mediante el encoder SigLIP2 ajustado.
- Ajuste específico para el benchmark AI City Challenge 2026 Track 4.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües declaradas.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda de personas en grabaciones de vigilancia: indexar los embeddings de las imágenes de cámaras y consultar mediante descripciones textuales ("hombre con chaqueta roja y mochila negra") para localizar candidatos en segundos.
- Sistemas de alerta y seguimiento en ciudades inteligentes: integrar el modelo en pipelines de análisis de vídeo urbano para filtrar frames relevantes antes de la revisión humana.
- Análisis forense de vídeo: recuperar fragmentos que coincidan con la descripción de un testigo, reduciendo el tiempo de revisión manual.
- Evaluación comparativa de modelos de retrieval: usar los checkpoints M1 y M2 como línea base reproducible para experimentos de adaptación (DoRA frente a WiSE-Ortho-DoRA) en tareas de person retrieval.
- Investigación académica en AI City Challenge: reproducir o superar los resultados del Track 4 con los checkpoints publicados y el código del repositorio asociado.
- Indexación multimodal de archivos de imagen: construir un buscador semántico sobre catálogos de imágenes de personas con consultas en lenguaje natural.
- Prototipado de sistemas de control de acceso o verificación asistida: como componente de búsqueda previa a la verificación biométrica, siempre con supervisión humana.

## Benchmarks y rendimiento

| Modelo | val_syn_18x mAP | ucc (PAB2025 real) mAP | PAB2026 eval server mAP |
|---|---|---|---|
| M1: SigLIP2 + DoRA vanilla (Stage 1) | 92,37 | 55,31 | 76,69 |
| M2: SigLIP2 + WiSE-Ortho-DoRA (Stage 1) | 94,99 | 57,83 | 78,08 |

No se han publicado resultados de benchmarks adicionales (R@1 ni otros) en la información disponible, aunque la model card menciona que cada carpeta contiene un README con resultados completos (mAP y R@1).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone SigLIP2 so400m con resolución 384 requiere típicamente entre 2 y 4 GB en fp16, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del backbone (so400m) es probable que quepa en GPUs de consumo modernas, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante `huggingface_hub` (`hf_hub_download`) o el script `scripts/hf_models.py` del repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tungnguyenlam/cvaicity-models (M2) | no disponible (base so400m) | no aplica | 94,99 mAP val_syn_18x; 78,08 mAP PAB2026 | no disponible | Hugging Face |
| google/siglip2-so400m-patch14-384 | so400m | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| Otros modelos de person retrieval | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es necesario contactar con el autor o revisar el repositorio de código antes de usarlo en producción.
- Modelo especializado en person retrieval: no es un modelo generativo ni un asistente conversacional; no debe usarse para tareas fuera de la recuperación texto-imagen de personas.
- Riesgo de sesgo: al entrenarse sobre un dataset específico de vigilancia urbana (CVaicity), puede heredar sesgos de representación demográfica, iluminación, ángulos de cámara y condiciones de captura del conjunto de entrenamiento.
- Rendimiento dependiente del dominio: la caída entre val_syn_18x (94,99 mAP) y ucc real (57,83 mAP) indica una brecha notable entre datos sintéticos y reales; el rendimiento en dominios distintos puede ser inferior.
- Riesgo de falsos positivos y negativos en tareas de identificación: cualquier uso en contextos de seguridad o vigilancia debe ir acompañado de supervisión humana y cumplimiento normativo (protección de datos, videovigilancia).
- Idiomas soportados no documentados: no se garantiza el rendimiento con consultas en castellano u otros idiomas distintos del inglés.
- Formato de pesos PyTorch (`.pt`): no se ofrecen versiones GGUF ni safetensors, lo que limita la integración con herramientas de inferencia optimizadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado, menor probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/tungnguyenlam/cvaicity-models
- Carpeta M1: https://huggingface.co/tungnguyenlam/cvaicity-models/tree/main/m1
- Carpeta M2: https://huggingface.co/tungnguyenlam/cvaicity-models/tree/main/m2
- Repositorio de código: https://github.com/tungnguyenlam/cv-aicity-track4
- Dataset: https://huggingface.co/datasets/tungnguyenlam/CVaicity
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
