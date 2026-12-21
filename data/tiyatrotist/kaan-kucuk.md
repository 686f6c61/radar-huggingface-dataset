# Tiyatrotist/kaan-kucuk

## Resumen

Kaan-küçük v0.3.3 es un modelo de lenguaje pequeño de 109,5 millones de parámetros entrenado desde cero exclusivamente con texto en turco por el autor Tiyatrotist. Utiliza una arquitectura de tipo GPT con RoPE, SwiGLU y RMSNorm, un tokenizador Unigram de 32.000 piezas y una ventana de contexto de 1.024 tokens. El preentrenamiento se realizó sobre aproximadamente 2.000 millones de tokens usando 2 × Tesla T4 durante unas 21 horas, y posteriormente se afinó con ejemplos de diálogo, preguntas y respuestas con fuentes y definiciones breves.

El modelo está pensado para ejecutarse en local, incluso sin GPU, y su autor lo describe explícitamente como un modelo de investigación y aprendizaje. No está orientado a producción ni a tareas que requieran fiabilidad factual: el propio autor advierte de que puede generar detalles plausibles pero incorrectos y de que su razonamiento, cálculo y coherencia en textos largos son débiles. El proyecto está congelado y no se planean nuevas versiones.

Su relevancia radica en ser un ejemplo reproducible de entrenamiento desde cero para un idioma con menos recursos como el turco, con código abierto (MIT) y pesos publicados, lo que lo hace útil como base educativa y de experimentación más que como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 109,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` de PyTorch) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT para el código; pesos sujetos a nota de datos (`mit-kod-ve-veri-notu`) |
| Formato de pesos | PyTorch (`model.pt`), tokenizador SentencePiece (`tokenizer.model`, `tokenizer.vocab`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo GPT con atención por rotación posicional (RoPE), activación SwiGLU y normalización RMSNorm. El tokenizador es un Unigram de SentencePiece con un vocabulario de 32.000 piezas diseñado específicamente para turco. El preentrenamiento consumió aproximadamente 2.000 millones de tokens en 2 × Tesla T4 durante unas 21 horas. Posteriormente se aplicó un ajuste fino con ejemplos de diálogo, preguntas y respuestas con fuentes y definiciones cortas; el sistema de chat se define en el archivo `komut.json`.

Los datos de entrenamiento provienen de Wikipedia y Wikcionario (CC BY-SA), Wikisource y FineWeb-2 en turco (ODC-By). El autor reconoce además el uso de una cantidad pequeña de texto del diccionario de la TDK y del Belleten (TTK), cuyos derechos pertenecen a las instituciones correspondientes y cuya licencia no es abierta. Parte de los diálogos de ajuste fino se generaron con Gemma-4-12B-it (Apache-2.0). No se documentan innovaciones técnicas destacadas más allá de la configuración estándar descrita.

## Capacidades

- Generación de texto en turco: saludos, definiciones breves, conversación sencilla y generación de frases de ejemplo.
- Ajuste fino orientado a diálogo, con un sistema de chat definido en `komut.json`.
- Ejecución local sin GPU, pensada para equipos de consumo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso; el autor indica que el razonamiento y el cálculo son débiles.
- Capacidad multilingüe limitada al turco; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Experimentación educativa en entrenamiento de modelos desde cero: sirve para estudiar el ciclo completo de tokenización, preentrenamiento y ajuste fino en un idioma con menos recursos, con un coste de cómputo bajo (2 × T4, ~21 horas).
- Generación de frases de ejemplo en turco: útil para crear corpus sintéticos pequeños o ejercicios de idioma, dado que el modelo produce oraciones gramaticales sencillas.
- Prototipado de interfaces de chat locales: el repositorio incluye `baslat.py`, que abre una página de chat en el navegador, lo que permite probar conversaciones multi-turno breves (contexto de 1.024 tokens) sin infraestructura en la nube.
- Evaluación de técnicas de ajuste fino: el modelo parte de un checkpoint pequeño y documentado, por lo que es adecuado para comparar métodos de fine-tuning en diálogo con un presupuesto reducido.
- Demostración de despliegue en CPU: al ejecutarse sin GPU, sirve para validar pipelines de inferencia en entornos con recursos limitados.
- Base para investigación sobre sesgos y alucinación en modelos pequeños: el autor documenta explícitamente fallos factuales y de razonamiento, lo que lo convierte en un caso de estudio controlado.

## Benchmarks y rendimiento

El autor publica únicamente mediciones manuales sobre una muestra pequeña (Kaan-Konuşma-Test v1, temperatura 0,7):

| Metrica | Valor |
|---|---|
| Tasa de bucle | 0 % |
| Diversidad (distinct-2) | 0,74 |
| Puntuación humana a ciegas | 3,10 / 5 (20 escenarios; 1,35 en la versión anterior) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 millones de parámetros en precisión completa (fp32) el peso ronda los 0,44 GB, y en fp16 aproximadamente 0,22 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor indica que funciona sin GPU; el entrenamiento se realizó en 2 × Tesla T4.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre en fp16, y también en CPU.
- Opciones de despliegue: el repositorio oficial (`kaan-lm`) incluye `baslat.py` para lanzar una interfaz de chat local; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, se trata de un modelo de ~110 M de parámetros, contexto de 1.024 tokens, solo turco y licencia MIT para código con restricciones en los pesos por la nota de datos; no se dispone de cifras de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Fiabilidad factual baja: el autor advierte de que puede producir detalles plausibles pero incorrectos (años, países, fundadores).
- Razonamiento, cálculo y coherencia en textos largos débiles.
- Tendencia a desviar el tema en lugar de responder "no lo sé" cuando no conoce algo; también puede producir humor inapropiado.
- No debe usarse para afirmaciones sobre personas reales sin verificación externa.
- Contexto muy limitado (1.024 tokens), lo que restringe conversaciones largas y documentos extensos.
- Licencia: el código es MIT, pero los pesos incluyen datos de la TDK y del Belleten (TTK) cuyos derechos no son abiertos; el autor recomienda obtener asesoramiento legal antes de usar los pesos con fines comerciales.
- Proyecto congelado: no se planean nuevas versiones ni mantenimiento.
- Solo turco; no hay soporte multilingüe declarado.
- No se documentan mecanismos de seguridad ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Tiyatrotist/kaan-kucuk
- Repositorio de código: https://github.com/Tiyatrotist/kaan-lm
