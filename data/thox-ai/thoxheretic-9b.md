# Thox-ai/ThoxHeretic-9B

## Resumen

ThoxHeretic-9B es una redistribución comunitaria en formato GGUF de un merge de Qwen3.5-9B con las negativas (refusals) reducidas de forma deliberada mediante técnicas de abliteration y merge. El modelo lo publica Thox-ai (THOX.ai), pero no lo entrena: los pesos son una copia sin cambios del fichero `Qwen3.5-9B-The-Defiant-Fable-Uncnr-Heretic-NEO-MAX-Q4_K_M.gguf` publicado por DavidAU, a su vez un merge de modelos Qwen3.5-9B de Nightmedia y DavidAU. THOX añade el nombre, el prompt de sistema, el empaquetado para Ollama y la evaluación publicada en la model card.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B) y se distribuye en un único fichero Q4_K_M de 6,83 GB, pensado para inferencia local con llama.cpp y Ollama. Incluye además un proyector de imagen (`mmproj-f16.gguf`) que habilita entrada de visión pasándolo con la opción `--mmproj`. La evaluación publicada por THOX (GSM8K 76,0 %, MATH niveles 1-4 47,3 %, ARC-Challenge 90,0 %, 57,5 % de tool calls exactas) lo sitúa como una opción práctica para despliegue on-device con capacidades de razonamiento y function calling, aunque con los caveats propios de un modelo sin alineamiento de seguridad.

Su relevancia actual reside en que ofrece pesos abiertos bajo licencia Apache 2.0 con cuantización lista para consumir en hardware de consumo, junto con una metodología de evaluación reproducible (mismos ítems y semillas, thinking activado, prompt de sistema neutro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atención no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado); proyector de visión en F16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); proyector `mmproj-f16.gguf` |

## Arquitectura y entrenamiento

El modelo es un merge de variantes de Qwen3.5-9B etiquetadas como "Heretic" y "Uncensored" (abliterated), combinadas por Nightmedia y DavidAU. THOX no ha entrenado los pesos: reproduce el fichero Q4_K_M de DavidAU sin modificaciones y añade el empaquetado para Ollama, el prompt de sistema y la evaluación. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas como atención lineal o decodificación especulativa, pese a que el nombre del repositorio base incluye el sufijo "MTP" (multi-token prediction) y "IMATRIX" (referencia a imatrix para cuantización).

La característica técnica más destacable es el proceso de abliteration/merge orientado a reducir las negativas del modelo, que según la propia card forma parte del diseño y no es un efecto colateral. La evaluación se ejecutó con thinking activado y prompt de sistema neutro, con 150 ítems por conjunto, sobre Ollama 0.40.22 en un PC.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: GSM8K (76,0 %) y MATH niveles 1-4 (47,3 %) medidos con thinking activado.
- Razonamiento de sentido común y científico (ARC-Challenge, 90,0 %).
- Function calling / tool calling: 100 % de llamadas nativas emitidas en 146 prompts, 57,5 % de coincidencia exacta, 98 % de abstención cuando ninguna herramienta aplica.
- Modo "thinking" (etiquetas think) activable en la plantilla de chat; la evaluación se hizo con thinking on.
- Capacidad de visión mediante `mmproj-f16.gguf` (entrada de imagen vía `--mmproj` en llama.cpp).
- Escritura creativa y contenido sin filtrar (orientación explícita "uncensored" / "creative-writing").
- Ejecución local on-device con llama.cpp y Ollama.

## Casos de uso

- Generación de código con tool calling en pipelines locales: el modelo emite llamadas a funciones en el 100 % de los prompts aplicables y puede invocarse desde Ollama para tareas de scaffolding o edición asistida en máquinas sin GPU dedicada.
- Asistente de escritura creativa sin filtros: orientado a escritores que necesitan borradores sin censura previa, con la advertencia de que el usuario debe añadir su propio filtrado aguas arriba.
- Resolución de problemas matemáticos de nivel escolar y preuniversitario: utilizable en entornos educativos offline (76 % en GSM8K, 47 % en MATH L1-4) con la limitación de la ventana de contexto no especificada.
- Agentes locales multi-paso: la alta tasa de abstención (98 % sin herramienta adecuada) reduce falsas invocaciones en flujos de automatización de escritorio.
- Análisis de imágenes en local combinando el GGUF con `mmproj-f16.gguf`: clasificación o descripción de capturas en el propio equipo sin salida a la nube.
- Revisión de seguridad y anotación de datasets: el tag "safety-review" apunta a uso en validación de contenido; útil como modelo de referencia para estudiar el efecto de la abliteration sobre las distribuciones de salida.
- Prototipado offline en equipos con 8-16 GB de VRAM o incluso CPU: el fichero Q4_K_M de 6,83 GB cabe en tarjetas de gama media y en Mac con memoria unificada.

## Benchmarks y rendimiento

Evaluación estándar THOX, ejecutada el 2026-12-13 sobre la build publicada de Ollama (0.40.22), 150 ítems por conjunto, thinking on, seed por ítem, prompt de sistema neutro. El modelo base no fue evaluado.

| Test | Base | ThoxHeretic-9B |
|---|---|---|
| GSM8K accuracy | no medido | 76.0% |
| MATH L1-4 accuracy | no medido | 47.3% |
| ARC-Challenge accuracy | no medido | 90.0% |
| Tool calls: native call made | no medido | 100.0% |
| Tool calls: exact match | no medido | 57.5% |
| No call when no tool fits | no medido | 98.0% |
| GSM8K median reply tokens | no medido | 642 |
| MATH median reply tokens | no medido | 2,700 |
| ARC median reply tokens | no medido | 598 |

Advertencia del autor: con 150 ítems la precisión de la medida es ±4 puntos (±7 con 50 ítems), medido en un único PC, por lo que diferencias pequeñas deben leerse como empates.

## Requisitos de hardware

- VRAM estimada: el único fichero publicado es Q4_K_M de 6,83 GB; con overhead de contexto se recomienda 8-10 GB para inferencia cómoda.
- GPU compatibles: cualquier GPU con ≥8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti 16GB, RTX 4090 pueden ejecutarlo con contexto amplio); en A100/H100 funciona sin problema, aunque es sobredimensionado.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante, típicamente a Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxheretic:9b`), llama.cpp (`llama-cli` con `--mmproj mmproj-f16.gguf` para visión).
- Latencia y throughput: no disponibles en la card; los tokens medianos de respuesta (598-2700 según tarea) indican una tendencia a respuestas largas en reasoning.
- El autor indica que el ajuste a dispositivos THOX no está medido.

## Comparativa con modelos similares

No se dispone de benchmarks oficiales de alternativas en la información proporcionada; la tabla siguiente recoge únicamente lo publicado o conocido sobre los modelos citados.

| Modelo | Parametros | Contexto | Rendimiento (publicado en esta card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxHeretic-9B | ~9B | no disponible | GSM8K 76,0 / MATH 47,3 / ARC 90,0 | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3.5-9B (base original) | ~9B | no disponible | no medido | Apache 2.0 (heredada) | no disponible en esta ficha |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | ~9B | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| Otras builds Heretic Qwen3.5-9B (Nightmedia, etc.) | ~9B | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Modelo "abliterated": las negativas se reducen deliberadamente; el propio autor advierte de que hay que añadir filtrado antes de exponerlo a terceros y no usarlo para decisiones médicas, legales, financieras o de seguridad.
- Riesgo de alucinación estándar en modelos de 9B y agravado en tareas abiertas sin verificación.
- Contexto máximo no documentado: el autor no publica la longitud de ventana; hay que asumir los límites del Qwen3.5-9B subyacente sin datos confirmados.
- Solo inglés documentado como idioma soportado.
- La etiqueta "vision" depende de usar `mmproj-f16.gguf`; sin él, el modelo es solo texto.
- Evaluación limitada: 150 ítems por conjunto, un único PC, thinking on; no hay comparativa contra el base. Los números tienen ±4 puntos (±7 en conjuntos de 50).
- Tamaño del repo de 7,7 GB: margen limitado si se quieren almacenar varias cuantizaciones además de la Q4_K_M.
- Tool calling con exactitud del 57,5 %: insuficiente para flujos críticos sin validación posterior.
- La arquitectura interna (atención, MTP, context length real) no está detallada en la card; cualquier inferencia sobre su funcionamiento debe verificarse contra la model card del repositorio base de DavidAU.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-9B
- Repositorio base (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Perfil de DavidAU: https://huggingface.co/DavidAU
- Perfil de Nightmedia: https://huggingface.co/nightmedia
- Vídeo/imagen de familia (hero): https://huggingface.co/Thox-ai/ThoxHeretic-9B/resolve/main/hero-family.png
- Diagrama de stack: https://huggingface.co/Thox-ai/ThoxHeretic-9B/resolve/main/assets/thoxheretic-stack.svg
- Gráfico de precisión: https://huggingface.co/Thox-ai/ThoxHeretic-9B/resolve/main/assets/thoxheretic-accuracy.svg
- Gráfico de tool calling: https://huggingface.co/Thox-ai/ThoxHeretic-9B/resolve/main/assets/thoxheretic-tools.svg
- Gráfico de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxHeretic-9B/resolve/main/assets/thoxheretic-tokens.svg
