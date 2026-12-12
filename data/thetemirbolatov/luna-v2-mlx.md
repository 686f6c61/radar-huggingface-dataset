# thetemirbolatov/luna-v2-mlx

## Resumen

LUNA v2 MLX es una versión cuantizada a 4 bits de la modelo financiera LUNA v2, desarrollada por Muhammad Temirbulatov bajo el sello MIRAJE X. Está específicamente optimizada para ejecutarse en equipos Mac con chips Apple Silicon (M1 a M5) mediante el framework Apple MLX, lo que la hace especialmente relevante para desarrolladores que trabajan en análisis financiero local sin depender de GPUs NVIDIA.

El modelo parte de una base Qwen2 de aproximadamente 7.600 millones de parámetros y ha sido afinado sobre 2.123 escenarios analíticos de 46 activos líquidos del mercado de Moscú, incluyendo pares de divisas (CNY/RUB, USD/RUB, EUR/RUB, TRY/RUB) y 42 acciones rusas. Su especialización cubre análisis técnico (niveles de Fibonacci, RSI(14), EMA 20/50), análisis fundamental y de noticias, y proyección de objetivos de precio a 1, 7 y 30 días.

La relevancia actual del modelo radica en su enfoque: inferencia local en hardware de consumo Apple con un consumo de memoria de aproximadamente 4,4 GB y una velocidad declarada de unos 29 tokens por segundo en un MacBook Air, lo que lo sitúa como una opción práctica para prototipado y análisis financiero en entornos macOS sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | 4-bit (4.501 bits por peso) |
| Idiomas soportados | ru, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, y se distribuye en formato MLX cuantizado a 4 bits con un promedio de 4.501 bits por peso. Esta cuantización reduce el uso de memoria de aproximadamente 15,2 GB (versión de 16 bits) a unos 4,4 GB, manteniendo, según el autor, la precisión en los cálculos.

El afinamiento se realizó sobre 2.123 escenarios analíticos construidos a partir de 46 activos del mercado de Moscú, con lógica de razonamiento paso a paso codificada mediante etiquetas think. Los datos de entrenamiento cubren cálculo de niveles de Fibonacci (0.236, 0.382, 0.5, 0.618, 0.786), RSI(14), medias móviles EMA 20 y EMA 50, así como evaluación del impacto de eventos políticos, sanciones y decisiones del Banco Central de Rusia. No se especifica el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento financiero especializado en activos del mercado ruso.
- Análisis técnico: cálculo e interpretación de niveles de Fibonacci, RSI(14) y medias móviles EMA 20/50.
- Análisis fundamental y de noticias: evaluación del impacto de eventos políticos, sanciones y decisiones del Banco Central de Rusia.
- Proyección de objetivos de precio a 1, 7 y 30 días.
- Modo de razonamiento paso a paso mediante etiquetas think.
- Soporte bilingüe ruso e inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Análisis técnico automatizado de pares de divisas: el modelo puede recibir datos de precio, tendencia, RSI y niveles de Fibonacci y devolver una interpretación estructurada con objetivos a 1, 7 y 30 días, aprovechando su entrenamiento específico en estos indicadores.
- Seguimiento de acciones rusas: con 42 acciones del mercado de Moscú en su dataset de entrenamiento, puede generar informes de análisis fundamental y técnico para carteras locales.
- Evaluación de impacto de noticias macroeconómicas: el modelo está entrenado para valorar cómo afectan sanciones, decisiones del Banco Central y eventos políticos al rublo y a las cotizaciones.
- Prototipado de asistentes financieros en macOS: gracias a su formato MLX y su bajo consumo de memoria (~4,4 GB), permite desplegar un asistente de análisis en un MacBook Air o Mac mini sin infraestructura adicional.
- Investigación y docencia en mercados emergentes: útil para estudiar la aplicación de modelos de lenguaje al análisis de activos con lógica de razonamiento explícita (etiquetas think).
- Generación de informes diarios de mercado: con una ventana de 2.048 tokens, puede procesar un resumen de indicadores y noticias y producir un informe acotado para uso interno.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento entre la versión de 16 bits y la versión MLX de 4 bits, pero no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | luna-v2 (16-bit) | luna-v2-mlx (4-bit) |
|---|---|---|
| Memoria (RAM/VRAM) | ~15,2 GB | ~4,4 GB |
| Velocidad en MacBook Air (serie M) | ~11,5 tok/s | ~29,0 tok/s |
| Plataforma | Windows / Linux (CUDA) | macOS (Apple Silicon) |
| Ventana de contexto | 2.048 tokens | 2.048 tokens |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,4 GB en cuantización 4-bit.
- GPU recomendadas: chips Apple Silicon M1, M2, M3, M4 y M5 (el modelo está optimizado para MLX y no para CUDA).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; el autor reporta funcionamiento en MacBook Air.
- Opciones de despliegue: Apple MLX mediante `mlx-lm` (librería oficial de ejemplo en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~29,0 tokens/s en MacBook Air con chip de la serie M, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| luna-v2-mlx (este modelo) | ~7,6 B | 2.048 | no disponible | macOS (MLX) | Especializado en finanzas del mercado ruso, 4-bit |
| luna-v2 (16-bit) | ~7,6 B | 2.048 | no disponible | Windows/Linux (CUDA) | Versión original sin cuantizar del mismo autor |
| Qwen2-7B (base) | ~7,6 B | 32.768 (típico en Qwen2-7B) | Apache 2.0 (típico) | Multiplataforma | Modelo generalista base; el contexto y la licencia deben verificarse en la ficha oficial |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (2.048 tokens), lo que limita el análisis de documentos largos o conversaciones multi-turno extensas.
- Especialización muy estrecha en el mercado de Moscú y en activos concretos; su rendimiento fuera de ese dominio no está documentado.
- Idiomas limitados a ruso e inglés; no se garantiza un comportamiento adecuado en castellano.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en un contexto financiero donde las proyecciones de precio no deben interpretarse como recomendaciones de inversión.
- El autor declara explícitamente que las conclusiones del modelo no constituyen asesoramiento de inversión individual.
- Solo disponible para Apple Silicon vía MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Sin datos publicados sobre sesgos, composición exacta del dataset ni procesos de alineación (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/thetemirbolatov/luna-v2-mlx
- Modelo original 16-bit: `thetemirbolatov/luna-v2` (referenciado en la model card, sin URL directa en la información disponible)
- Repositorio de Apple MLX: no disponible en la información proporcionada
- Paper o blog técnico: no disponible
- Demo: no disponible
