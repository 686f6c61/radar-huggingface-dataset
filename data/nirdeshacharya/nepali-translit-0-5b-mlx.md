# nirdeshacharya/nepali-translit-0.5b-mlx

## Resumen

Nepali translit 0.5B MLX es un modelo especializado en transliteración de nepalí romanizado (conocido coloquialmente como "Nepalish") a escritura devanagari. Lo desarrolla nirdeshacharya como un fine-tune LoRA del modelo Qwen2.5-0.5B-Instruct, fusionado y cuantizado a 4 bits para su uso con la librería MLX de Apple. El modelo resuelve un problema muy concreto: convertir texto informal de chat escrito con caracteres latinos a la escritura nativa nepalí, empleando el contexto completo de la frase para desambiguar grafías y palabras polisémicas.

Se trata de un modelo compacto de 494 millones de parámetros totales (arquitectura transformer densa, sin mezcla de expertos), pensado para ejecutarse en Apple Silicon con un consumo de memoria de aproximadamente 400 MB y un tamaño en disco de 277 MB. Su relevancia radica en que aborda una tarea de nicho con un rendimiento medido: un 7,0 % de tasa de error de carácter (CER) sobre 198 mensajes de chat no vistos durante el entrenamiento, superando a alternativas más grandes como Gemma 3 1B (8,3 %) entrenada con los mismos datos.

El modelo no está pensado para generación libre de texto ni para conversación general, sino exclusivamente para la tarea de transliteración, con un prompt de sistema fijo y decodificación voraz. Su licencia Apache 2.0 facilita su integración en productos y flujos de trabajo sin restricciones comerciales significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Nepalí (ne), con entrada en nepalí romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas draft_lexicon.json para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de 24 bloques. Sobre esa base se aplicó un fine-tune LoRA con rango 16, escala 20 y dropout 0,05 en todas las proyecciones de atención y MLP de los 24 bloques. El entrenamiento consistió en 3.000 actualizaciones con 8 × 2 micro-lotes sobre 32.000 filas, tasa de aprendizaje de 1e-4, calentamiento de 200 actualizaciones y decaimiento coseno, calculando la pérdida únicamente sobre la respuesta. El proceso completo requirió unas 2,5 horas en un MacBook Pro M4 con 16 GB de memoria unificada. Posteriormente, el adaptador se fusionó con el modelo base y se mantuvo en cuantización de 4 bits.

Los datos de entrenamiento combinan frases semilla de chat escritas a mano y un léxico propio, artículos de Wikipedia en nepalí (CC BY-SA 4.0), grafías del corpus AI4Bharat Aksharantar (CC BY 4.0), y aproximadamente 2.700 mensajes de chat realistas más 2.100 palabras de chat generadas con Gemini, todas romanizadas en múltiples estilos ruidosos. La innovación técnica destacable es el uso de decodificación especulativa apoyada en un léxico Roman → Devanagari (`draft_lexicon.json`) que acelera la generación sin alterar la salida, junto con reutilización de caché KV de prefijo en el servidor de referencia.

## Capacidades

- Transliteración de nepalí romanizado informal a devanagari, usando el contexto completo de la frase.
- Manejo de grafías ruidosas, jerga de chat y préstamos del inglés (por ejemplo, "recharge", "bro").
- Desambiguación contextual de palabras polisémicas como "ma" (म / -मा), "ho" (हो / हौ) o "saya" (सय / साया).
- Procesamiento de una sola línea de chat por llamada, con prompt de sistema fijo.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para agentes.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada: entrada en nepalí romanizado y salida en devanagari; no se documenta soporte para otras lenguas.

## Casos de uso

- Normalización de chats para moderación: convertir mensajes romanizados a devanagari antes de aplicar filtros de contenido o clasificadores entrenados en escritura nativa, aprovechando el bajo coste de memoria del modelo.
- Teclados y métodos de entrada en dispositivos Apple: integración como capa de transliteración en tiempo real dentro de una app de escritura, con latencia de unos 70 ms por línea en un M4.
- Procesamiento de corpus de redes sociales: transformar grandes volúmenes de comentarios romanizados a devanagari para análisis lingüístico o entrenamiento de otros modelos, dividiendo previamente por puntuación en líneas de más de 12 palabras.
- Accesibilidad y localización: permitir que usuarios que escriben en nepalí romanizado generen contenido en escritura nativa para publicaciones o formularios oficiales.
- Enriquecimiento de datasets para PNL en nepalí: generar pares romanizado-devanagari que alimenten corpus paralelos o sistemas de traducción automática.
- Asistentes de mensajería en macOS: usar el servidor incluido con atajo de teclado y bucle de corrección para transliterar mensajes antes de enviarlos, apoyándose en la decodificación especulativa para mantener la fluidez de escritura.
- Preprocesado en pipelines de búsqueda: normalizar consultas romanizadas a devanagari para mejorar la recuperación sobre índices en escritura nativa.

## Benchmarks y rendimiento

Tasa de error de carácter (CER, ignorando puntuación) sobre 198 mensajes de chat no vistos en entrenamiento:

| Modelo | CER ↓ | Exactos ↑ |
|---|---|---|
| Este modelo (v4) | 7,0 % | 88/198 |
| Gemma 3 1B, mismos datos | 8,3 % | 76/198 |
| Gemma 3 270M, mismos datos | 14,8 % | 55/198 |
| Mismo 0.5B, solo datos sintéticos + Aksharantar (v2) | 18,6 % | 32/198 |

El autor advierte que los mensajes de prueba y sus referencias fueron redactados por un LLM (Gemini), por lo que arrastran sus convenciones de grafía y espaciado; los detalles y salvedades están en FINDINGS.md del repositorio de GitHub.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 400 MB de memoria unificada en inferencia (277 MB en disco).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4); el autor reporta unos 70 ms por línea de chat en un M4 con decodificación especulativa.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA sin conversión previa.
- Opciones de despliegue: MLX (`mlx-lm`) y el servidor `server.py` del repositorio del autor, con caché KV de prefijo y decodificación especulativa; otras plataformas requieren conversión, por ejemplo a GGUF.
- Latencia y throughput: unos 70 ms por línea en M4; no se documentan cifras para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v4) | 494 M | no disponible | 7,0 % | Apache 2.0 | Hugging Face (MLX) |
| Gemma 3 1B, mismos datos | ~1 B | no disponible | 8,3 % | Gemma license | Requiere fine-tune propio |
| Gemma 3 270M, mismos datos | ~270 M | no disponible | 14,8 % | Gemma license | Requiere fine-tune propio |
| Mismo 0.5B, datos v2 | 494 M | no disponible | 18,6 % | Apache 2.0 | No publicado como modelo final |

## Limitaciones y advertencias

- Entrenado para nepalí informal de chat; el texto formal o técnico, los nombres propios y las palabras poco frecuentes rinden peor.
- El espaciado sigue convenciones comunes que no todos comparten (por ejemplo, `आउँदै छु` frente a `आउँदैछु`).
- Las palabras dependientes del contexto se resuelven generalmente bien, pero no siempre.
- Los datos incluyen jerga informal y vulgar; el modelo transliterará esos términos si aparecen en la entrada.
- Solo translitera: no debe usarse para generar texto libre.
- Exclusivo de Apple Silicon (MLX); otras plataformas necesitan conversión.
- Riesgo de alucinación y de omisión de cláusulas en mensajes largos con palabras repetidas; se recomienda dividir por puntuación las líneas de más de 12 palabras.
- Requiere el prompt de sistema exacto `Romanized Nepali to Devanagari.`, entrada en minúsculas y decodificación voraz para un funcionamiento óptimo.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento (Wikipedia, Aksharantar y datos generados por Gemini).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b-mlx
- Repositorio con código, datos y hallazgos: https://github.com/nirdeshacharya/nepali-translit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen2.5-0.5B-Instruct-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- Dataset AI4Bharat Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
