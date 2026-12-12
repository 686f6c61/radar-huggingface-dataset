# thetemirbolatov/luna-v2

## Resumen

LUNA v2 (Луна) es un modelo de lenguaje especializado en análisis financiero, desarrollado por Muhammad Temirbulatov bajo el sello MIRAJE X. Está construido sobre una base Qwen2 de 7.615.616.512 parámetros (aproximadamente 7,6B) y afinado mediante QLoRA para realizar análisis técnico y fundamental de activos rusos: 42 valores líquidos del mercado de Moscú y cuatro pares de divisas (CNY/RUB, USD/RUB, EUR/RUB y TRY/RUB). El modelo combina indicadores matemáticos (retrocesos de Fibonacci, RSI(14), EMA 20/50) con contexto macroeconómico y geopolítico.

El problema que aborda es la generación de informes estructurados de análisis bursátil en ruso, con horizontes de predicción explícitos a 1, 7 y 30 días. Su relevancia es limitada pero concreta: cubre un nicho poco atendido (análisis financiero en ruso sobre el mercado ruso) y ofrece una variante cuantizada en 4 bits para Apple Silicon mediante MLX, lo que facilita la inferencia local en portátiles Mac.

La arquitectura es un transformer decoder-only de la familia Qwen2, con una ventana de contexto declarada de 2.048 tokens y pesos en safetensors de 16 bits (unos 15,2 GB). El modelo se distribuye con licencia no especificada, lo que constituye un obstáculo importante para su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | 16 bits (safetensors) y 4 bits (MLX) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (16 bits) y MLX (4 bits) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen2 de 7,6B parámetros, un transformer decoder-only denso con atención causal estándar. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA, configurado con r=16 y lora_alpha=16, una tasa de aprendizaje de 5e-5 y preservación del tokenizador ruso original. Según la model card, el objetivo era conservar la erudición general de la base e incorporar la lógica financiera específica sin sobreajuste; el loss final reportado es de 0,16.

El conjunto de datos de ajuste consta de 2.123 casos analíticos estructurados, construidos a partir de cotizaciones históricas de la Bolsa de Moscú correspondientes a cuatro años y a 46 instrumentos (42 acciones y 4 pares de divisas). No se documentan detalles sobre el volumen total de tokens de entrenamiento, la composición exacta del corpus, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de análisis técnico paso a paso sobre acciones rusas y pares de divisas.
- Evaluación de niveles de Fibonacci (0,236; 0,382; 0,5; 0,618; 0,786) para identificar rebotes y rupturas.
- Interpretación combinada de RSI(14) y medias móviles EMA 20 y EMA 50 para detectar sobrecompra, sobreventa y dirección de tendencia.
- Predicción de objetivos de precio a horizontes de 1, 7 y 30 días.
- Incorporación de contexto macroeconómico y geopolítico: decisiones del Banco Central de Rusia, paquetes de sanciones y eventos geopolíticos.
- Conversación multi-turno con plantilla de chat y mensaje de sistema.
- Capacidades multilingües limitadas a ruso e inglés, con claro predominio del ruso en el dominio financiero.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Análisis técnico automatizado de acciones del mercado de Moscú: el modelo recibe precio, tendencia, RSI y nivel de Fibonacci y devuelve un informe con escenarios de rebote o ruptura y objetivos a 1, 7 y 30 días, aprovechando su ajuste específico sobre 42 valores rusos.
- Seguimiento de pares de divisas del rublo: para CNY/RUB, USD/RUB, EUR/RUB y TRY/RUB puede generar comentarios diarios que combinan el nivel técnico con noticias del Banco Central, adecuado para mesas de tesorería que operan en rublos.
- Generación de notas de mercado en ruso: un analista puede introducir los indicadores del día y obtener un borrador estructurado en ruso que después revisa y publica, reduciendo el tiempo de redacción.
- Asistente educativo para traders noveles: explica por qué un nivel de Fibonacci actúa como soporte o resistencia y cómo se interpreta un RSI en zona neutra, con un registro conversacional en ruso.
- Enriquecimiento de boletines financieros: integrado en un pipeline que inyecta cotizaciones e indicadores, produce párrafos de análisis para newsletters dirigidas a inversores rusoparlantes.
- Prototipado local en Apple Silicon: gracias a la variante MLX de 4 bits (unos 4,4 GB), permite experimentar con análisis financiero en un MacBook sin conexión a servicios en la nube, útil para investigación y demostraciones.
- Análisis de impacto de noticias: dado un titular sobre sanciones o tipos de interés, el modelo estima su efecto sobre divisas y valores concretos dentro de su universo de 46 instrumentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona gráficos de pérdida de entrenamiento y de rendimiento en MLX, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones financieras comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 15-16 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 20-24 GB.
- GPU recomendadas para la versión completa: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contextos cortos.
- Versión cuantizada MLX de 4 bits: aproximadamente 4,4 GB, cabe en Apple Silicon con 8 GB o más de memoria unificada (M1 a M5).
- En GPU de consumo: la versión de 16 bits no cabe en tarjetas de 8-12 GB; la de 4 bits podría ejecutarse con llama.cpp u Ollama si se generan pesos GGUF, aunque el autor solo publica MLX.
- Opciones de despliegue: transformers (referencia), MLX para macOS, text-generation-inference (el repo incluye la etiqueta endpoints_compatible) y vLLM de forma no verificada.
- Latencia y throughput: no disponibles; el contexto de 2.048 tokens limita la longitud de las conversaciones y favorece respuestas rápidas en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUNA v2 | ~7,6B | 2.048 | Finanzas rusas | No disponible | Hugging Face (16 bits y MLX) |
| Qwen2-7B (base) | ~7,6B | 32.768 (tipico en la familia) | Generalista | Apache 2.0 (familia Qwen2) | Hugging Face |
| FinGPT / modelos financieros abiertos | Variable (3B-13B) | Variable | Finanzas en inglés | Variable | Hugging Face |

La comparación directa con la base Qwen2-7B es la más informativa: LUNA v2 hereda su tamaño pero reduce drásticamente el contexto declarado a 2.048 tokens y sustituye la licencia permisiva de la familia por una licencia no especificada. Frente a modelos financieros abiertos de propósito general, su ventaja es la especialización en el mercado ruso y en ruso; su desventaja es la ausencia de benchmarks públicos y de documentación sobre licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial, la redistribución ni la modificación; esto bloquea su adopción en producción sin aclaración del autor.
- Riesgo elevado de alucinación en predicciones de precios: el modelo genera objetivos numéricos que no deben tratarse como recomendaciones de inversión, tal como advierte el propio autor.
- Contexto muy corto (2.048 tokens): insuficiente para análisis con historiales largos de cotizaciones o conversaciones extensas.
- Sesgo de dominio y geográfico: entrenado exclusivamente con datos de la Bolsa de Moscú y pares del rublo; su comportamiento fuera de ese universo no está validado.
- Sesgo idiomático: el ruso domina el ajuste fino; el rendimiento en inglés y en otros idiomas es incierto.
- Conjunto de datos pequeño (2.123 ejemplos): riesgo de sobreajuste a plantillas y de escasa generalización, a pesar del loss final de 0,16.
- Sin datos de benchmarks ni evaluaciones independientes: no es posible verificar la calidad frente a alternativas.
- Trazabilidad limitada: repositorio con 0 descargas y sin paper ni documentación técnica adicional; la model card es la única fuente.
- Advertencia regulatoria: en la Unión Europea, la generación de análisis financiero puede quedar sujeta a normativa sobre recomendaciones de inversión; conviene revisar el marco aplicable antes de su uso público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/luna-v2
- Variante MLX 4 bits (referenciada en la model card): https://huggingface.co/thetemirbolatov/luna-v2-mlx
- Perfil del autor: https://huggingface.co/thetemirbolatov
- Documentación de MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Qwen2 (base arquitectónica): https://github.com/QwenLM/Qwen2
