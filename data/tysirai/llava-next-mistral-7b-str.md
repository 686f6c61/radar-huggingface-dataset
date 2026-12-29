# tysirai/LLaVA-NeXT-Mistral-7B-STR

## Resumen

LLaVA-NeXT-Mistral-7B-STR es un modelo de visión-lenguaje (VLM) de tipo image-to-text desarrollado por el usuario tysirai y especializado en reconocimiento de texto en escena (scene text recognition, STR). Se construye a partir de la arquitectura LLaVA-NeXT con un backbone Mistral de 7.000 millones de parámetros, adaptado específicamente para transcribir texto presente en imágenes. El modelo se distribuye en Hugging Face con licencia Apache-2.0 y está etiquetado como "hosted", lo que sugiere que se ofrece como servicio gestionado dentro del ecosistema tysirai más que como pesos autónomos de gran tamaño.

Su relevancia radica en que cubre una tarea concreta —la lectura de texto en imágenes— con resultados medidos en los benchmarks clásicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y Union14M-L). En la fecha de la ficha (diciembre de 2026) es uno de los pocos modelos de 7B con arquitectura VLM generalista presentado específicamente para STR, lo que facilita su integración en pipelines de OCR y document understanding sin recurrir a modelos propietarios. El repositorio tiene 517 descargas y 0 likes, lo que indica adopción temprana y escasa validación por parte de la comunidad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM basada en LLaVA-NeXT con backbone de lenguaje Mistral-7B (transformer multimodal) |
| Parámetros totales | 7B (según nombre del modelo; no disponible el desglose exacto del proyector y encoder visual) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no revelados ("undisclosed") |
| Formato de pesos | safetensors |

Nota: el repositorio figura con un tamaño de 0,0 GB, por lo que los pesos no están empaquetados de forma descargable en el propio repositorio y el modelo se ofrece como servicio "hosted".

## Arquitectura y entrenamiento

El modelo sigue el patrón LLaVA-NeXT: un codificador visual (no especificado en la información disponible, en LLaVA-NeXT suele ser CLIP/SigLIP) conectado mediante un proyector a un modelo de lenguaje Mistral-7B, con entrenamiento instruccional multimodal en dos fases típicas de esta familia. La model card declara las tags "str/recognition", "vlm" y "image-to-text", y la versión v2 del modelo, por lo que se trata de una iteración afinada específicamente sobre tareas de reconocimiento de texto en escena.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (como decodificación especulativa o atención lineal). Los datos de entrenamiento están marcados explícitamente como "undisclosed" en la propia model card. La evaluación declarada procede del "TysirAI str board 2026.6" (run ee381a7e0934ab1b), un tablero propio del autor.

## Capacidades

- Reconocimiento de texto en escena (STR) en imágenes: lectura de palabras y cadenas de texto en entornos controlados y no controlados.
- Transcripción a texto de imágenes con métricas de precisión de palabra y similitud normalizada (1 - NED).
- Aplicable a imágenes con variaciones de perspectiva, orientación, estilo artístico y curvas (evaluado en benchmarks de Union14M-L).
- Capacidades multimodales heredadas de la base LLaVA-NeXT, aunque no documentadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalización de matrículas y letreros en movilidad: el modelo reconoce texto en imágenes de escena capturadas por cámaras de vehículos o dispositivos móviles, con resultados medidos en SVT (86,55 % de precisión de palabra) e IC13 (82,65 %), lo que lo hace adecuado para lectura de señalética y matrículas en condiciones controladas.
- Automatización de lectura de carteles y señalización en aplicaciones de accesibilidad: permite transcribir texto de fotografías tomadas por usuarios con discapacidad visual, con un rendimiento razonable en escenas no curvadas (1 - NED de 93,91 % en IIIT5K).
- Procesamiento de documentos fotografiados sin segmentación previa: al ser un VLM image-to-text, puede leer directamente la imagen y devolver texto, integrable en pipelines de digitalización de recibos y tickets en condiciones de buena iluminación.
- Extracción de texto en imágenes de redes sociales o publicaciones: útil para moderación y catalogación de contenido visual con texto superpuesto, aprovechando el rendimiento en CUTE80 (83,33 % de precisión de palabra).
- Investigación en STR: sirve como punto de partida y referencia reproducible para evaluar modelos de 7B en los benchmarks estándar (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, TextZoom, Union14M-L), gracias a que el autor publica sus resultados en un leaderboard propio.
- Detección de texto en escenas complejas con orientación variada: el modelo obtiene un 53,54 % de precisión de palabra en el subset "multi-oriented" de Union14M-L, por lo que puede usarse como primera pasada en pipelines de OCR con múltiples orientaciones, siempre con verificación posterior.
- Prototipado rápido de OCR basado en VLM: al estar disponible como servicio "hosted" y tener licencia Apache-2.0, permite a equipos evaluar la tarea sin desplegar infraestructura propia de pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el TysirAI str board 2026.6 (run ee381a7e0934ab1b), no verificados por Hugging Face:

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 88,07 | 93,91 |
| SVT | test | 86,55 | 94,10 |
| IC03 | test | 83,69 | 89,24 |
| IC13 | test | 82,65 | 89,55 |
| IC15 | test | 70,20 | 85,04 |
| SVTP | test | 77,98 | 88,83 |
| CUTE80 | test | 83,33 | 90,45 |
| SVHN | test | 31,98 | 33,36 |
| COCO-Text-V2 | valid | 51,54 | 68,46 |
| TextZoom | test | 70,97 | 82,12 |
| Union14M-L "curve" | benchmark_curve | 75,10 | 91,09 |
| Union14M-L "multi-oriented" | benchmark_multi_oriented | 53,54 | 72,34 |
| Union14M-L "artistic" | benchmark_artistic | 62,44 | (no disponible en la información proporcionada) |

No se dispone de comparación con modelos de referencia en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un VLM de 7B en fp16 suelen requerirse del orden de 14-16 GB de VRAM, pero este dato no está confirmado en la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ofrece como "hosted" dentro de la plataforma tysirai (librería `tysirai`), por lo que no se documentan opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI. El repositorio no incluye pesos en formato GGUF y su tamaño es de 0,0 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables (mismos parámetros, misma tarea o misma licencia), por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-STR | 7B (según nombre) | no disponible | Apache-2.0 | image-to-text (STR) | hosted, 517 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados por Hugging Face (`verified: false`), lo que reduce su fiabilidad como referencia pública.
- El rendimiento en texto de escena natural (SVHN: 31,98 % de word accuracy; COCO-Text-V2: 51,54 %) es notablemente inferior al obtenido en datasets controlados, por lo que no es adecuado para OCR en escenas complejas sin verificación posterior.
- El rendimiento en texto fuertemente orientado o curvo cae (multi-oriented: 53,54 %), lo que limita su uso en imágenes con rotaciones o curvaturas marcadas.
- Los datos de entrenamiento están marcados como "undisclosed", por lo que no se conocen sesgos, composición lingüística ni posibles contaminaciones con los benchmarks.
- No se especifican los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero se desconoce la licencia de los datos de entrenamiento ("undisclosed"), lo que introduce incertidumbre legal para producción.
- El repositorio tiene 0 likes y 517 descargas, sin validación comunitaria sustancial; el modelo es reciente (creado el 2026-12-04) y su robustez en producción no está contrastada.
- No se documentan requisitos de hardware ni formatos de cuantización, lo que dificulta el despliegue local.
- Existe riesgo de alucinación inherente a los modelos generativos: la salida de texto puede no corresponder exactamente a lo visible en la imagen, especialmente en escenas de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-STR
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluación referenciados: tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR, tysirai/Union14M-L-STR
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
