# nirdeshacharya/nepali-translit-0.5b-mlx

## Resumen

Nepali translit 0.5B MLX es un modelo especializado en transliteración de nepalí romanizado (conocido coloquialmente como "Nepalish") a escritura devanagari. Lo desarrolla nirdeshacharya como un fine-tune LoRA de Qwen2.5-0.5B-Instruct, fusionado y mantenido en cuantización de 4 bits para su ejecución con MLX sobre Apple Silicon. Resuelve un problema muy concreto: convertir mensajes de chat informales escritos con caracteres latinos a la grafía nativa nepalesa, usando el contexto completo de la frase para desambiguar palabras homógrafas.

El modelo tiene 494 millones de parámetros (0,5B) y una ventana de contexto heredada de Qwen2.5, aunque el autor no la detalla en la model card. Su relevancia radica en que aborda un caso de uso real y poco cubierto: la mayoría de hablantes de nepalí escriben en redes y mensajería con transliteración latina ruidosa, y los modelos generalistas cometen errores sistemáticos en esta tarea. Con un CER del 7,0% en su conjunto de evaluación, supera a alternativas más grandes como Gemma 3 1B con los mismos datos.

La limitación principal es de plataforma: al estar empaquetado en formato MLX, solo funciona en Macs con Apple Silicon. No hay demo alojada en Hugging Face porque los servidores de la plataforma no pueden ejecutar MLX. El modelo está pensado exclusivamente para transliterar, no para generar texto libre ni mantener conversaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | nepalí (romanizado y devanagari) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 24 bloques. Sobre esa base se aplicó un fine-tune LoRA de rango 16, escala 20 y dropout 0,05 en todas las proyecciones de atención y MLP de los 24 bloques. El entrenamiento consistió en 3.000 actualizaciones con 8 × 2 micro-lotes sobre 32.000 filas, tasa de aprendizaje 1e-4, calentamiento de 200 actualizaciones y decaimiento coseno, calculando la pérdida solo sobre la respuesta. Todo el proceso tardó unas 2,5 horas en un MacBook Pro M4 con 16 GB de memoria unificada.

Los datos de entrenamiento combinan frases semilla de chat escritas a mano, un léxico propio, Wikipedia en nepalí (CC BY-SA 4.0), grafías de AI4Bharat Aksharantar (CC BY 4.0) y aproximadamente 2.700 mensajes de chat realistas más 2.100 palabras de chat generadas con Gemini, todas romanizadas en múltiples estilos ruidosos. El adaptador LoRA se fusionó con los pesos base y se mantuvo en 4 bits, dando como resultado un artefacto de 277 MB en disco y unos 400 MB de memoria en ejecución.

Una innovación destacable es el uso de decodificación especulativa mediante `draft_lexicon.json`, un mapa de palabras romanizadas a devanagari que solo sirve para proponer tokens candidatos y acelerar la generación, sin alterar la salida final. El servidor companion del repositorio GitHub también implementa reutilización de caché KV de prefijo. El autor reporta unos 70 ms por línea de chat en un M4 con esta configuración.

## Capacidades

- Transliteración de nepalí romanizado a devanagari usando el contexto de la frase completa.
- Manejo de grafías ruidosas, jerga de chat y préstamos del inglés (por ejemplo, "recharge" o "data").
- Desambiguación contextual de palabras homógrafas como "ma" (म / -मा), "ho" (हो / हौ) o "saya" (सय / साया).
- Procesamiento de mensajes de chat informales de una sola línea o frase.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión ni audio.
- No es un modelo conversacional: cualquier entrada, incluido el inglés, se translitera a devanagari.

## Casos de uso

- Normalización de mensajes de chat para moderación: un sistema de moderación que necesite analizar texto en nepalí puede usar el modelo para convertir entradas romanizadas a devanagari antes de aplicar clasificadores entrenados sobre esa escritura.
- Preprocesamiento para pipelines de NLP en nepalí: los modelos y datasets de procesamiento de lenguaje natural en nepalí suelen estar en devanagari, por lo que esta transliteración permite alimentar corpus de redes sociales escritos en caracteres latinos.
- Búsqueda y recuperación de información: indexar documentos en devanagari y permitir consultas escritas en romanizado, transliterando la consulta del usuario antes de buscar.
- Accesibilidad y corrección de escritura: ofrecer a usuarios que escriben en romanizado una conversión automática a devanagari para publicaciones formales o documentos.
- Herramienta de escritorio con atajo de teclado: el repositorio incluye una página web y un atajo de macOS que permiten transliterar texto seleccionado al vuelo, integrable en el flujo de trabajo diario de un usuario.
- Generación de datos de entrenamiento: crear corpus paralelos romanizado-devanagari a partir de texto existente para entrenar otros modelos de traducción o transliteración.
- Análisis de sentimiento en redes sociales nepalíes: convertir publicaciones informales a devanagari para aplicar modelos de análisis entrenados en esa grafía, reduciendo el ruido de la transliteración latina.

## Benchmarks y rendimiento

Tasa de error de carácter (CER, ignorando puntuación) sobre 198 mensajes de chat reservados que ningún modelo vio en entrenamiento:

| Modelo | CER ↓ | Exactos ↑ |
|---|---|---|
| Este modelo (v4) | 7,0% | 88/198 |
| Gemma 3 1B, mismos datos | 8,3% | 76/198 |
| Gemma 3 270M, mismos datos | 14,8% | 55/198 |
| Mismo 0,5B, solo datos sintéticos + Aksharantar (v2) | 18,6% | 32/198 |

El autor advierte que los mensajes de test y sus referencias fueron escritos por un LLM (Gemini), por lo que arrastran sus hábitos de ortografía y espaciado. Los detalles y caveats completos están en FINDINGS.md del repositorio GitHub. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 400 MB de memoria en ejecución para el modelo en 4 bits; 277 MB de descarga.
- Plataforma: exclusivamente Apple Silicon (MLX). No funciona en GPUs NVIDIA ni en CPU x86 sin conversión previa.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4); el autor reporta unos 70 ms por línea de chat en un M4 con decodificación especulativa.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluso con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (CLI y API de Python), servidor propio `server.py` del repositorio GitHub con caché KV de prefijo y decodificación especulativa, y demo en navegador vía Hugging Face Spaces que se ejecuta en el dispositivo del usuario.
- Para otras plataformas sería necesaria una conversión, por ejemplo a GGUF para llama.cpp u Ollama, que el autor no proporciona.
- Latencia y throughput: aproximadamente 70 ms por línea de chat en M4 Mac con la configuración del servidor companion.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nepali translit 0.5B MLX (este) | 494 M | no disponible | 7,0% | Apache 2.0 | MLX, solo Apple Silicon |
| Gemma 3 1B (fine-tune con mismos datos) | 1B | no disponible | 8,3% | Gemma license | multiplataforma |
| Gemma 3 270M (fine-tune con mismos datos) | 270 M | no disponible | 14,8% | Gemma license | multiplataforma |
| Qwen2.5-0.5B-Instruct (base sin fine-tune específico) | 494 M | 32.768 tokens (según Qwen) | no evaluado en esta tarea | Apache 2.0 | multiplataforma |

La comparación con Gemma 3 1B y 270M proviene del propio autor, que los fine-tuneó con los mismos datos para establecer una línea base. El modelo base Qwen2.5-0.5B-Instruct no está evaluado en esta tarea específica en la información disponible.

## Limitaciones y advertencias

- Entrenado para chat informal en nepalí: el texto formal, técnico, nombres propios y palabras raras funcionan peor.
- El espaciado sigue convenciones comunes que no todos comparten (por ejemplo, `आउँदै छु` frente a `आउँदैछु`).
- Las palabras dependientes del contexto (`ma` = म / -मा, `ho` = हो / हौ, `saya` = सय / साया) suelen resolverse bien pero no siempre.
- Los datos de entrenamiento incluyen jerga informal y vulgar porque la gente la escribe, por lo que el modelo transliterará ese vocabulario si aparece en la entrada.
- Solo translitera: no está pensado para generar texto libre ni para mantener conversaciones.
- No es un modelo de chat: cualquier entrada, incluido el inglés, se convierte a devanagari.
- Solo funciona en Apple Silicon (MLX); otras plataformas requieren conversión manual.
- Riesgo de alucinación en el sentido de inventar grafías o saltarse cláusulas en mensajes largos; el autor recomienda dividir en frases los mensajes de más de unas 12 palabras.
- Sesgos conocidos: no se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento (Wikipedia, Aksharantar y datos generados con Gemini).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia enlazada remite a la de Qwen2.5-0.5B-Instruct, por lo que conviene verificar las condiciones de la licencia base para usos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b-mlx
- Demo en navegador: https://huggingface.co/spaces/nirdeshacharya/nepalish-to-devanagari
- Repositorio GitHub (código, datos de entrenamiento y hallazgos): https://github.com/nirdeshacharya/nepali-translit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base en 4 bits para MLX: https://huggingface.co/mlx-community/Qwen2.5-0.5B-Instruct-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Wikipedia en nepalí: https://huggingface.co/datasets/wikimedia/wikipedia
