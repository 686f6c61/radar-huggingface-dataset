# Serkan007/kitten-tts-2-pico-mobile-ONNX-int4

## Resumen

Kitten TTS 2 Pico es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por KittenML y distribuido en este repositorio por el usuario Serkan007 en formato ONNX cuantizado. Con tan solo 7,2 millones de parámetros por modelo de idioma, está diseñado para ejecutarse íntegramente en CPU sin necesidad de PyTorch, lo que lo convierte en una opción viable para despliegues en dispositivos con recursos limitados, aplicaciones de borde (edge computing) y entornos donde el tamaño del binario es crítico. El repositorio ocupa apenas 0,1 GB e incluye pesos en int8 (8,0 MB por idioma) e int4 (4,0 MB por idioma), además de los pesos originales en float32 para PyTorch.

El modelo cubre ocho idiomas (inglés, alemán, español, italiano, portugués, ruso, hindi y francés) con un total de 30 voces predefinidas, cada una asociada a un idioma concreto y con descripciones de estilo. Genera audio a 24 kHz y se integra mediante la librería `kittenml`, que abstrae la selección de backend (ONNX Runtime por defecto o PyTorch) y descarga únicamente los ficheros necesarios según la configuración elegida.

Su relevancia actual radica en la combinación de un tamaño extremadamente reducido con soporte multilingüe y licencia Apache-2.0, lo que facilita su incorporación en productos comerciales sin restricciones de licencia y su ejecución en hardware modesto, desde Raspberry Pi hasta navegadores mediante ONNX Runtime Web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS neuronal; detalles de arquitectura no especificados en la model card) |
| Parametros totales | 7,2 M por modelo de idioma |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (8,0 MB por idioma), int4 (4,0 MB por idioma), float32 (PyTorch) |
| Idiomas soportados | en, de, es, it, pt, ru, hi, fr |
| Licencia | Apache-2.0 (modelos, voice packs y ficheros G2P incluidos) |
| Formato de pesos | ONNX (int8, int4) y safetensors/PyTorch (float32) |
| Frecuencia de muestreo | 24 kHz |
| Voces disponibles | 30 (4 en en, de, es, it, pt, ru y fr; 2 en hi) |
| Tamano del repositorio | 0,1 GB |
| Libreria | onnx (con backend PyTorch opcional) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que se trata de un sistema de text-to-speech neuronal con 7,2 millones de parámetros por idioma y que emplea ficheros G2P (grapheme-to-phoneme) empaquetados para el procesamiento del texto de entrada. No se especifica si utiliza un transformer, un modelo basado en difusión, un vocoder neuronal concreto ni la composición del dataset de entrenamiento, el número de horas de audio utilizadas ni si se aplicaron técnicas de RLHF o ajuste fino.

La innovación principal del modelo reside en su extrema compresión: los pesos cuantizados a int4 ocupan solo 4,0 MB por idioma, lo que permite su ejecución en CPU mediante ONNX Runtime (versión 1.20 o superior para int4) sin dependencia de PyTorch. El diseño separa los pesos por idioma, de modo que la librería `kittenml` descarga únicamente los ficheros correspondientes al backend y formato de pesos seleccionados, minimizando el consumo de almacenamiento y ancho de banda. Cada voz se almacena como un voice pack en formato `.npz` bajo el nombre en minúsculas del personaje (`voices_<lang>.npz`), y la selección de voz determina automáticamente el idioma de síntesis.

## Capacidades

- Síntesis de voz multilingüe en ocho idiomas: inglés, alemán, español, italiano, portugués (Brasil), ruso, hindi y francés.
- 30 voces predefinidas con nombres y descripciones de estilo (por ejemplo, "Eleanor: historian somber female", "Otis: rumbling blues musician male"), lo que permite seleccionar timbres y registros concretos.
- Control de velocidad de habla mediante el parámetro `speed` (por ejemplo, `speed=1.1`).
- Selección de voz por nombre (insensible a mayúsculas) o por descripción; si no se especifica voz, se usa la primera del idioma.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime, con soporte opcional de GPU a través del backend PyTorch (`device="cuda"`).
- Tres backends/formato de pesos intercambiables: ONNX int8 (por defecto), ONNX int4 y PyTorch float32.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es exclusivamente un modelo de texto a voz.

## Casos de uso

- **Asistentes de voz en dispositivos de borde**: con 4,0 MB en int4 y ejecución en CPU, el modelo puede integrarse en Raspberry Pi, routers o dispositivos IoT para leer notificaciones, estados del sistema o respuestas de un asistente local sin conexión a la nube.
- **Lectura de textos en aplicaciones móviles**: la síntesis a 24 kHz con voces en ocho idiomas permite implementar funciones de accesibilidad (lectura de pantalla, audiolibros ligeros) dentro de apps móviles sin depender de servicios externos de TTS.
- **Atención al cliente telefónica automatizada**: el modelo puede generar respuestas habladas en español, inglés, alemán y otros idiomas para sistemas IVR (respuesta de voz interactiva), con la ventaja de que el coste por inferencia es mínimo al ejecutarse en CPU.
- **Generación de audio para contenido educativo**: creación de material didáctico locutado en varios idiomas (por ejemplo, cursos de idiomas o módulos de formación corporativa) seleccionando voces masculinas o femeninas según el contexto.
- **Prototipado rápido de interfaces conversacionales**: gracias a la API simple de `kittenml` y a la descarga selectiva de pesos, un desarrollador puede validar en minutos una hipótesis de producto con voz en español (voces Sofia, Elena, Pablo o Mateo) sin infraestructura GPU.
- **Sistemas de anuncios y megafonía automatizada**: en aeropuertos, estaciones o comercios, el modelo puede generar anuncios pregrabados o dinámicos en múltiples idiomas con bajo consumo de recursos y sin latencia de red.
- **Integración en pipelines de CI/CD para pruebas de audio**: los equipos pueden generar ficheros WAV de referencia en tests automatizados (con `soundfile` a 24 kHz) para verificar regresiones en sistemas de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS (Mean Opinion Score), WER (Word Error Rate) del texto sintetizado, ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- **VRAM estimada**: no aplica para el backend ONNX en CPU (ejecución en RAM del sistema). Para el backend PyTorch en GPU, el modelo float32 de 7,2 M de parámetros ocupa aproximadamente 29 MB en memoria, por lo que cualquier GPU con al menos 1 GB de VRAM es suficiente.
- **GPU recomendadas**: no se requieren GPU para el modo por defecto. Para el backend `torch` con `device="cuda"` funciona cualquier GPU NVIDIA compatible con CUDA; no se especifican modelos concretos.
- **Compatibilidad con GPU de consumo**: sí, el modelo cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en iGPU, aunque el modo CPU es el recomendado por su ligereza.
- **Opciones de despliegue**: ONNX Runtime (versión 1.20 o superior para int4), PyTorch (float32), y la librería `kittenml` como envoltorio de alto nivel. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles en la información proporcionada. Dado el tamaño (4-8 MB por idioma) y la ejecución en CPU, se espera una latencia baja, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Ejecucion en CPU |
|---|---|---|---|---|---|---|
| Kitten TTS 2 Pico | 7,2 M por idioma | 8 | No disponible | Apache-2.0 | ONNX int8/int4, PyTorch | Si, sin PyTorch |
| Piper TTS | No disponible | Decenas | No aplica | MIT (segun proyecto) | ONNX | Si |
| Coqui TTS (modelos ligeros) | Variable | Variable | No aplica | MPL-2.0 / otras | PyTorch, ONNX | Si, con dependencias |
| Kokoro TTS | ~82 M | Limitado | No aplica | Apache-2.0 | ONNX, PyTorch | Si |

No se dispone de datos de rendimiento comparativo (MOS, WER) en la información proporcionada para establecer una comparación cuantitativa con estas alternativas. La comparativa se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgo en las voces ni en la representación de géneros o acentos; las descripciones de voz son estereotipadas en algunos casos ("grizzled war veteran gravelly male"), lo que puede no ser adecuado para todos los contextos.
- **Riesgo de alucinación**: en TTS el riesgo se traduce en pronunciación incorrecta, entonación artificial o artefactos acústicos, especialmente en textos con nombres propios, siglas o palabras fuera del vocabulario de entrenamiento. No se aportan métricas de inteligibilidad.
- **Limitaciones de contexto e idioma**: no se especifica la longitud máxima de texto de entrada; textos largos pueden requerir fragmentación manual. El hindi solo dispone de dos voces (Priya y Arjun) frente a las cuatro de los demás idiomas, lo que reduce la variedad.
- **Restricciones de licencia**: la licencia Apache-2.0 permite uso comercial, modificación y redistribución con atribución, pero conviene verificar que los ficheros G2P empaquetados y los voice packs mantengan la misma licencia en todos los casos.
- **Caveats para producción**: el modelo tiene solo 22 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada. La fecha de creación (2026-12-01) y la ausencia de benchmarks públicos aconsejan realizar pruebas propias de calidad antes de desplegarlo en producción. El soporte int4 requiere ONNX Runtime 1.20 o superior, lo que puede limitar la compatibilidad con entornos antiguos.
- **Dependencia de la librería `kittenml`**: la API de uso está ligada a esta librería; no se documenta una interfaz directa a los ficheros ONNX sin ella.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/kitten-tts-2-pico-mobile-ONNX-int4
- Modelo base referenciado en la model card: https://huggingface.co/KittenML/kitten-tts-2-pico
- Librería de inferencia: `pip install kittenml` (no se proporciona URL adicional en la información disponible)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
