# XeyonAI/Helcyon-GPT-6.3-Astra-12b-Gemma-4-v1.0-GGUF

## Resumen
Helcyon GPT-6.3 Astra 12B es un ajuste fino (fine-tune) comunitario de la familia Gemma 4 de Google, distribuido en formato GGUF por XeyonAI (proyecto Helcyon / HardWire). El modelo está orientado a conversación, inteligencia emocional y escritura creativa, con el objetivo de reproducir el estilo conversacional del modelo de referencia "GPT-6.3 Astra" en inferencia local y sin conexión.

El modelo parte de una base Gemma 4 de 12B parámetros (11.907.350.576 parámetros registrados en los metadatos del Hub) y añade entrenamiento de comportamiento y personalidad con datasets generados por el propio modelo de referencia. Es relevante porque representa una tendencia de 2026: ajustes finos pequeños, empaquetados en GGUF, pensados para ejecutarse en hardware de consumo con fines personales.

Su uso comercial está restringido por la licencia helcyon-personal-use; la base Gemma 4 sigue bajo Apache 2.0 según el autor. La información publicada no especifica arquitectura interna, longitud de contexto ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica que parte de una base Gemma 4) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Múltiples cuantizaciones GGUF (selección según RAM/VRAM; no se listan niveles concretos) |
| Idiomas soportados | Inglés (en) |
| Licencia | helcyon-personal-use (uso personal, no comercial); base Gemma 4 bajo Apache 2.0 |
| Formato de pesos | GGUF (repo de 69,1 GB; incluye fichero de proyector de visión) |

## Arquitectura y entrenamiento
El autor describe el modelo como una combinación de una base Gemma 4 ajustada y un entrenamiento especializado de Helcyon en comportamiento, escritura creativa, inteligencia emocional y personalidad. No se detalla la arquitectura interna (tipo de atención, número de capas, cabezas, atención lineal o híbrida), ni el número de tokens de entrenamiento, ni la composición exacta del dataset.

El proceso de ajuste usa "datasets de calidad generados por Astra" (el modelo de referencia) para capturar su tono y personalidad. El entrenamiento de inteligencia emocional se orienta a reconocer matices conversacionales, adaptarse a cambios de ánimo y responder con calidez, humor, sensibilidad o contención. No se menciona RLHF, DPO ni otros métodos de alineación, ni innovaciones técnicas específicas.

El autor recomienda usar la plantilla de chat nativa, un fichero de "character card" y los parámetros de muestreo sugeridos (temperatura 0,8, top p 0,95, top k 64, min p 0,05, repeat penalty 1,07, max tokens 2048).

## Capacidades
- Generación de texto conversacional de múltiples turnos orientada a compañía e interacción personal.
- Inteligencia emocional: reconocimiento de matices, adaptación al tono del usuario y respuestas con calidez, humor o contención.
- Escritura creativa y exploración colaborativa de ideas.
- Capacidad de visión mediante el fichero de proyector de visión incluido en el repositorio.
- Razonamiento exploratorio y pensamiento independiente según el autor (sin benchmarks que lo respalden).
- Idioma: inglés exclusivamente.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes multi-paso: no documentado.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso
- Compañía conversacional personal offline: el modelo está entrenado para mantener conversaciones profundas y afectivas en local, sin envío de datos a la nube, con la character card incluida como punto de partida.
- Escritura creativa asistida: generación de relatos, diálogos y borradores con tono narrativo y voz consistente, ajustable mediante la character card.
- Exploración de ideas y brainstorming: el entrenamiento orientado a curiosidad y pensamiento independiente favorece sesiones de discusión abierta sobre temas abstractos.
- Prototipado de personajes para ficción interactiva o juegos de rol: el fichero de character card y el tono de personalidad permiten definir un personaje con voz estable.
- Asistencia emocional en aplicaciones de bienestar (uso personal): la adaptación al estado de ánimo del usuario es el eje del ajuste, aunque no sustituye a profesionales.
- Investigación sobre personalidad y alineación en modelos locales: útil para estudiar cómo un fine-tune sobre una base Gemma 4 modifica el estilo conversacional y la expresividad.
- Experimentación con visión en local: el proyector de visión incluido permite probar descripción de imágenes en entornos GGUF, siempre dentro de uso personal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: con 11,9B parámetros, las cuantizaciones GGUF de 4 bits rondan los 7-8 GB de memoria; las de 8 bits, unos 13-15 GB. El tamaño total del repositorio (69,1 GB) incluye varias cuantizaciones, el proyector de visión y otros ficheros.
- GPU recomendadas: no se especifican. Por tamaño, el modelo es apto para GPU de consumo de gama alta (RTX 4090 con 24 GB puede cargar cuantizaciones de 8 bits y superiores; RTX 3090 / 4080 con 16-24 GB permiten cuantizaciones de 4-8 bits). Para cuantizaciones altas o contextos largos se recomienda GPU profesional (A100 40/80 GB, H100) o descarga parcial a CPU vía offloading.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits en tarjetas con 8-12 GB o más.
- Despliegue: llama.cpp, Ollama y cualquier runtime GGUF compatible con Gemma 4 actualizado. El autor exige un runtime "compatible y actualizado con Gemma 4 / GGUF".
- Latencia y throughput: no disponibles. El autor advierte de que el uso real de memoria depende de cuantización, contexto, KV cache y offloading a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Helcyon GPT-6.3 Astra 12B | 11,9B | No disponible | helcyon-personal-use (base Apache 2.0) | GGUF | Fine-tune orientado a compañía e inteligencia emocional; solo inglés |
| Gemma 4 base (aprox.) | ~12B | No disponible en esta ficha | Apache 2.0 | Safetensors / GGUF | Modelo generalista; base del ajuste |
| Otros fine-tunes de Gemma para conversación (comunidad) | ~12B | No disponible | Variable (Apache 2.0 o custom) | GGUF | Alternativas de comunidad para uso local; sin datos de benchmarks publicados |

No se dispone de benchmarks comparativos publicados para este modelo frente a alternativas.

## Limitaciones y advertencias
- Licencia restrictiva: helcyon-personal-use solo permite uso personal no comercial; cualquier producto, servicio alojado o despliegue empresarial requiere licencia comercial separada de Helcyon. La base Gemma 4 mantiene Apache 2.0.
- Modelo no afiliado a OpenAI: el nombre "GPT-6.3 Astra" hace referencia a un modelo de referencia; el autor declara explícitamente que no hay afiliación ni respaldo.
- Idioma: únicamente inglés; no se garantiza rendimiento en castellano ni otros idiomas.
- Riesgo de alucinación: el propio autor advierte de que puede cometer errores y recomienda verificar información importante, especialmente en decisiones de alto riesgo.
- Sin benchmarks: no hay evidencia cuantitativa de rendimiento en razonamiento, código, matemáticas o tareas factuales.
- Sin datos de contexto ni de arquitectura: dificulta planificar despliegues con requisitos de ventana larga.
- Sesgos: no documentados; el ajuste con datos generados por otro modelo puede heredar sus sesgos y estilo.
- Riesgo de uso emocional: el modelo está diseñado para compañía y apego emocional; no debe presentarse como sustituto de apoyo psicológico profesional.
- Repositorio muy grande (69,1 GB): es necesario seleccionar la cuantización concreta antes de descargar.
- Requiere runtime GGUF actualizado compatible con Gemma 4 y la plantilla de chat nativa; aplicar plantillas o presets de otro modelo degrada el comportamiento.

## Enlaces
- Hugging Face: https://huggingface.co/XeyonAI/Helcyon-GPT-6.3-Astra-12b-Gemma-4-v1.0-GGUF
- Character card y web del proyecto Helcyon: https://helcyon.xeyonai.workers.dev/
- Licencia: fichero LICENSE en el repositorio de Hugging Face
