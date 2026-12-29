# stupid-zwl/jdi-decision-v1

## Resumen

JDI-Decision-V1 es un sistema multimodal de decisión desarrollado por JD Industrials (京东工业) y publicado en Hugging Face bajo el identificador `stupid-zwl/jdi-decision-v1`. Se basa en Qwen3.8-27B (arquitectura Qwen3.5) con adaptaciones propias de "arquitectura de decisión D3", pensadas para devolver elecciones estructuradas con probabilidades asociadas en lugar de texto libre, tanto sobre texto como sobre imágenes.

El sistema integra cuatro componentes internos: un codificador visual, un componente de reconocimiento de texto PaddleOCR v5 congelado (procedente del equipo PaddlePaddle de Baidu), un backbone de decisión y una etapa de lectura final en FP32. El modelo está orientado a tareas donde se requiere escoger entre opciones (por ejemplo, un criterio con etiquetas A/B/C), no a generación abierta.

Con 26.085.330.160 parámetros y un repositorio de 52,2 GB, es un modelo de gran tamaño que no cabe en GPU de consumo en precisión nativa. Su relevancia actual reside en que demuestra un patrón de producción industrial (OCR + visión + decisión estructurada en un único pipeline con latencias subsegundo), aunque su licencia CC BY-NC 4.0 restringe el uso comercial sin autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de decisión (base Qwen3.5, variante "D3 decision-architecture") con codificador visual, OCR congelado PaddleOCR v5 y cabeza de lectura FP32 |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no se especifica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponibles (la model card está en chino e inglés, pero no declara lista de idiomas) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial, con atribución; requiere permiso separado para uso comercial) |
| Formato de pesos | safetensors (librería pytorch), repositorio de 52,2 GB |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como un sistema de decisión multimodal basado en Qwen3.8-27B con adaptaciones D3. El flujo de inferencia procesa imágenes decodificadas y convertidas a RGB, con redimensionado previo hasta un límite de píxeles, y las envía a dos ramas paralelas: un codificador visual que extrae características de imagen y un componente congelado PaddleOCR v5 que transcribe texto. La transcripción se inyecta como `state.image_text_transcription` junto al estado original. El backbone de decisión procesa las características visuales junto con el texto, la pregunta y las opciones, y una etapa de lectura en FP32 produce la respuesta estructurada y las probabilidades de cada opción.

Cada petición se ejecuta en una única GPU y las características visuales solo se reutilizan dentro de la misma petición; la transcripción OCR suplementa la información de la imagen, no la sustituye. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras fases de ajuste. Tampoco se describen innovaciones como decodificación especulativa o atención lineal. Los módulos OCR conservan las licencias upstream de Baidu/PaddlePaddle.

## Capacidades

- Decisión estructurada por opciones: devuelve respuestas en un formato con criterios etiquetados (por ejemplo, `{"A": "STOP", "B": "GO"}`) y probabilidades asociadas.
- Procesamiento multimodal de imagen: recibe imágenes y las procesa mediante codificador visual.
- Reconocimiento de texto en imagen (OCR): integra PaddleOCR v5 congelado para leer texto presente en la imagen.
- Combinación de imagen, texto, pregunta y opciones en una única pasada.
- Salida determinista con probabilidades explícitas, adecuada para selección entre alternativas.
- API de alto nivel: `ocr_inference.ComboEngine` expone el sistema completo; `inference.D3Engine` expone el modelo de decisión interno sin OCR.
- Carga via `AutoModel.from_pretrained(..., trust_remote_code=True)` con dependencias fijadas.
- No se declaran capacidades de tool calling, uso de agentes, multi-step reasoning ni modo thinking en la información proporcionada.
- No se declaran capacidades de audio ni generación de texto libre como caso principal.

## Casos de uso

- Clasificación de señales y letreros: dada una imagen de un cartel y un conjunto de etiquetas candidatas, el modelo devuelve la etiqueta correcta con probabilidad; el OCR integrado lee el texto de la señal y la rama visual aporta contexto gráfico.
- Verificación de documentación industrial: extraer texto de facturas, albaranes o etiquetas con PaddleOCR y decidir automáticamente entre categorías definidas (por ejemplo, "correcto", "incompleto", "ilegible") devolviendo probabilidades para umbralizar en producción.
- Control de calidad visual con reglas categóricas: dado un set de criterios (A/B/C) sobre una pieza fotografiada, el modelo asigna la categoría con probabilidad asociada, útil en líneas de inspección donde se requiere una decisión con nivel de confianza.
- Enrutado automático de tickets con captura: peticiones que llegan con una captura de pantalla y una pregunta cerrada se resuelven en una sola API, sin exponer el pipeline OCR por separado.
- Asistentes de formularios: mostrar una imagen de formulario y opciones válidas del campo para obtener la respuesta con confianza, integrándolo en sistemas de gestión documental.
- Evaluación rápida de decisiones en entornos no comerciales: dado que la licencia es CC BY-NC 4.0, encaja en investigación académica sobre sistemas de decisión multimodal con benchmarks reproducibles (el repositorio incluye `REPRODUCE.md` y artefactos de resultados).
- Integración en pipelines de validación con probabilidades: el modelo devuelve probabilidades por opción, lo que permite fijar umbrales (por ejemplo, P > 0.9) y derivar a revisión humana en el resto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index Vision (suite publica) | 79,7313 |
| Peticiones exitosas | 12.210 / 12.210 en 11 benchmarks |
| Latencia media (H200, un worker por réplica) | 326,0 ms |
| Latencia P50 | 263,4 ms |
| Latencia P80 | 401,1 ms |
| Latencia P90 | 583,0 ms |

Notas de la model card: se trata de una puntuación pública autodeclarada, no de un puesto confirmado en leaderboard ni de un "Full score". La evaluación privada y la validación oficial de latencia en RTX PRO 6000 están pendientes. El run de benchmarks se realizó con dos workers H200, cada uno con una réplica completa del sistema y una petición a la vez; cada petición permanece en una GPU y la latencia incluye decodificación, OCR, codificación visual y el forward de decisión, excluyendo carga, hashing de integridad y ejecuciones de profiler.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la model card. Con 26,08 mil millones de parámetros, en FP16/BF16 implica del orden de 52 GB de pesos más activaciones, buffer de KV y memoria del módulo OCR; el repositorio ocupa 52,2 GB.
- GPU recomendadas según la información disponible: H200 (la evaluación pública se hizo con dos H200, una réplica por GPU). La validación oficial en RTX PRO 6000 está pendiente.
- Cabe en GPU de consumo: no hay evidencia en la información disponible de que quepa en GPU de consumo en su precisión nativa dado el tamaño (~26B).
- Opciones de despliegue: la información proporcionada cubre la ejecución mediante el módulo Python `ocr_inference.ComboEngine` con Python 3.12 sobre CUDA, así como `AutoModel.from_pretrained(..., trust_remote_code=True)`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 326 ms y P90 de 583 ms en H200 con una petición simultánea por réplica. No se declara throughput agregado.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información proporcionada. Como referencia estructural, el sistema se declara basado en Qwen3.8-27B con cápas de decisión D3, añade un codificador visual y un PaddleOCR v5 congelado, y expone una salida restringida a opciones con probabilidades.

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JDI-Decision-V1 | 26,08B | no disponible | Decisión entre opciones con probabilidades + multimodal + OCR | CC BY-NC 4.0 | Hub Hugging Face (`stupid-zwl/jdi-decision-v1`) |
| Qwen3.8-27B (base declarada) | ~27B | no disponible | Generación de texto | no disponible en la información | no disponible en la información |
| PaddleOCR v5 (componente) | no disponible | no disponible | Detección y reconocimiento de texto | licencia upstream PaddlePaddle/Baidu | integrado como dependencia congelada |

No se dispone de comparativas cuantitativas con otros modelos de decisión multimodal en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial requiere autorización separada de JD Industrials. La atribución es obligatoria. Los componentes de terceros (PaddleOCR, headers de Paddle) conservan sus licencias propias.
- La puntuación de 79,7313 en Decision Index Vision es autodeclarada; no es un rango de leaderboard confirmado ni un "Full score". La evaluación privada está pendiente.
- La validación de latencia en RTX PRO 6000 también está pendiente; las latencias publicadas corresponden a H200.
- No se declara lista de idiomas soportados; la model card está redactada en chino e inglés, pero no confirma cobertura multilingüe del modelo.
- No se proporcionan datos de sesgos, tasas de alucinación, composición del dataset ni proceso de alineación.
- El modelo está diseñado para elegir entre opciones predefinidas; no es adecuado para generación de texto abierto.
- La carga requiere `trust_remote_code=True` y dependencias fijadas; el autor indica que la release pasó comparativas de regresión frente a la implementación original, pero el usuario debe reproducir el entorno (Python 3.12 + CUDA) siguiendo `REPRODUCE.md`.
- El sistema depende de un OCR congelado de PaddleOCR v5 cuyos pesos y hashes se descargan de servidores de Paddle; conviene verificar SHA256 como indica `ocr_inference/ocr_sources.json`.
- Las características visuales no se reutilizan entre peticiones, por lo que cada llamada repite decodificación, OCR y codificación visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stupid-zwl/jdi-decision-v1
- Dataset de resultados (evaluación pública): https://huggingface.co/datasets/stupid-zwl/JDI-Decision-V1/tree/427820d71f624baac1c747e9b484a75a8f744ba6/runs/vision-paddle-v5
- Organización: JD Industrials (京东工业) — https://www.jingdongindustrials.com/
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Guía de reproducción: `REPRODUCE.md` dentro del repositorio del modelo
- Configuración de OCR: `ocr_inference/ocr_sources.json` dentro del repositorio del modelo
- Model card en chino: `README.zh-CN.md` dentro del repositorio del modelo
