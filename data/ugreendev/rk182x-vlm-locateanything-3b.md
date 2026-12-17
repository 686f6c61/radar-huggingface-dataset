# UGREENDEV/RK182X-VLM-LocateAnything-3B

## Resumen

UGREENDEV/RK182X-VLM-LocateAnything-3B es una conversión cuantizada a RKNN del modelo nvidia/LocateAnything-3B, un modelo de visión-lenguaje (VLM) orientado a tareas de localización visual (detección y grounding de objetos mediante cajas delimitadoras). La publica UGREENDEV como artefacto listo para ejecutarse en el chip NPU RK1828 (familia RK182X) mediante RKNN Runtime v1.1.0, no como pesos entrenables o ejecutables en GPU genérica.

El modelo base tiene aproximadamente 3.000 millones de parámetros y pertenece a la categoría image-text-to-text: recibe una imagen y una instrucción en lenguaje natural y devuelve texto, incluyendo coordenadas de cajas delimitadoras generadas de forma autorregresiva. La conversión aplica cuantización w4a16 tanto a la torre de visión (resolución 448x448) como al LLM, con 8 núcleos NPU asignados a cada parte y una longitud de contexto de 4.096 tokens con KVCache en fp16.

Su relevancia es acotada pero concreta: permite desplegar un VLM de localización de objetos sobre hardware embebido con NPU RK1828 sin acceso a GPU, algo poco habitual en modelos de esta familia. El repositorio ocupa 2,9 GB e incluye checksums SHA-256 y licencias del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (torre de visión + LLM autorregresivo); detalles internos no disponibles en la información proporcionada |
| Parametros totales | ~3B (según el nombre del modelo base, nvidia/LocateAnything-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (LLM), según la configuración 448x448-w4a16-8-4096 |
| Tipos de cuantizacion | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (no comercial), heredada del modelo fuente; aplican además licencias de MoonViT, Qwen y del RKNN Toolkit/Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); etiquetas del repo: gguf, rknn |
| Resolucion de vision | 448x448 |
| Núcleos NPU | 8 (visión) + 8 (LLM) |
| Chips soportados | RK1828 (familia RK182X) |
| Runtime RKNN | v1.1.0 |

## Arquitectura y entrenamiento

La información disponible describe el artefacto como una conversión del modelo nvidia/LocateAnything-3B a formato RKNN para el chip RK1828. La arquitectura subyacente combina una torre de visión (los ficheros de licencia del repositorio mencionan MoonViT) con un LLM (se menciona Qwen en las notas de licencia), si bien la model card no detalla la configuración interna, el número de capas ni la dimensión de los embeddings.

En cuanto al entrenamiento, no se proporcionan datos sobre el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La única indicación técnica relevante es que la conversión usa decodificación autorregresiva de cajas delimitadoras y que **no** incluye la decodificación paralela de cajas PBD/MTP del modelo original, lo que implica una latencia mayor por objeto detectado que la versión sin cuantizar. La cuantización w4a16 reduce el peso del modelo a un tamaño de repositorio de 2,9 GB.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Localización visual: grounding y detección de objetos mediante cajas delimitadoras generadas de forma autorregresiva.
- Respuesta a instrucciones en lenguaje natural sobre el contenido de una imagen (preguntas abiertas y consultas de localización).
- Conversación de un solo turno o multiturno dentro del contexto de 4.096 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.
- Soporte de audio: no disponible.

## Casos de uso

- **Detección de objetos en dispositivos embebidos**: el modelo se ejecuta sobre la NPU RK1828 con cuantización w4a16, lo que permite localizar objetos en imágenes de 448x448 sin GPU ni conexión a la nube, por ejemplo en cámaras inteligentes o equipos de inspección industrial.
- **Análisis de imágenes en el borde para robótica o automatización**: con 4.096 tokens de contexto y salida de cajas delimitadoras, el modelo puede recibir una instrucción del tipo "localiza la pieza defectuosa" y devolver coordenadas que un brazo robótico utilice para actuar.
- **Etiquetado asistido de datasets**: el modelo puede generar cajas delimitadoras sobre lotes de imágenes para preanotar datasets de visión por computador, que después se revisan manualmente; su naturaleza autorregresiva lo hace adecuado para consultas puntuales más que para pipelines de alto throughput.
- **Control de calidad en líneas de producción**: sobre hardware RK1828 integrado en la línea, el modelo responde a consultas de localización de defectos o componentes concretos en imágenes fijas de 448x448.
- **Asistentes de accesibilidad en dispositivos locales**: un dispositivo con NPU RK1828 puede describir y localizar elementos de una escena a partir de una imagen capturada, respondiendo a preguntas del usuario sin salir del dispositivo.
- **Prototipado de aplicaciones VLM en hardware Rockchip**: el repositorio incluye checksums SHA-256 y configuración completa, lo que facilita validar la integración de un VLM de localización en la placa antes de invertir en un modelo propio o en la versión sin cuantizar.
- **Investigación y evaluación no comercial**: al estar bajo licencia NVIDIA no comercial, es adecuado para experimentos académicos de grounding visual en plataformas embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **NPU objetivo**: chip RK1828 (familia RK182X), con 8 núcleos NPU para la torre de visión y 8 para el LLM.
- **Runtime**: RKNN Runtime v1.1.0 y driver correspondiente; verificar con `rknn-smi -v` antes de ejecutar.
- **VRAM / memoria**: no se especifica el consumo de memoria en la model card; el repositorio completo ocupa 2,9 GB en disco.
- **GPU consumer**: no aplica; el artefacto está en formato RKNN y no está pensado para ejecutarse en GPU (A100, H100, RTX 4090, etc.).
- **Opciones de despliegue**: RKNN Runtime v1.1.0 sobre RK1828. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- **Latencia y throughput**: no disponibles; la model card advierte de que no se incluye la decodificación paralela de cajas PBD/MTP, por lo que la generación de cajas es secuencial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-VLM-LocateAnything-3B | ~3B | 4.096 tokens | RKNN, NPU RK1828 | NVIDIA no comercial | Conversión cuantizada w4a16, sin PBD/MTP |
| nvidia/LocateAnything-3B | ~3B | no disponible | Pesos originales (formato no especificado) | NVIDIA no comercial | Modelo fuente; incluye decodificación paralela de cajas PBD/MTP según la model card |
| Otros VLM de ~3B (p. ej. Qwen2.5-VL-3B) | ~3B | no disponible | safetensors, GGUF | según modelo | No disponibles en la información proporcionada; comparación no verificada |

La comparación con alternativas de la misma categoría no está respaldada por datos de la información proporcionada; la única comparación directa posible es con el modelo fuente nvidia/LocateAnything-3B.

## Limitaciones y advertencias

- **Licencia no comercial**: el modelo fuente está bajo NVIDIA License (non-commercial); los artefactos derivados mantienen las mismas restricciones. No es apto para uso comercial sin autorización.
- **Licencias adicionales**: aplican también las licencias de MoonViT, Qwen y del RKNN Toolkit/Runtime; las librerías de runtime no se incluyen en el paquete.
- **Hardware exclusivo**: solo funciona en RK1828 con RKNN Runtime v1.1.0; no es portable a GPU ni a otros aceleradores.
- **Sin decodificación paralela de cajas**: la model card indica que PBD/MTP no está incluido, lo que penaliza la latencia en escenas con muchos objetos.
- **Contexto limitado**: 4.096 tokens, insuficiente para conversaciones largas o imágenes con muchas consultas encadenadas.
- **Resolución fija**: la torre de visión trabaja a 448x448, lo que limita la detección de objetos pequeños.
- **Idiomas no especificados**: no hay información sobre el soporte multilingüe.
- **Riesgo de alucinación**: no se documenta; como VLM autorregresivo, puede generar cajas o descripciones incorrectas, por lo que conviene validar en producción.
- **Sesgos**: no disponibles en la información proporcionada.
- **Verificación obligatoria**: antes de desplegar, ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y confirmar que todas las entradas devuelven `OK`.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-LocateAnything-3B
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Documentación de configuración: `LocateAnything-3B-448x448-w4a16-8-4096/README.md` (dentro del repositorio)
- Documentación en chino: `LocateAnything-3B-448x448-w4a16-8-4096/README_CN.md` (dentro del repositorio)
- Licencias y atribución: `LICENSE`, `LICENSE-MoonViT`, `LICENSE-Qwen`, `NOTICE` (dentro del repositorio)
