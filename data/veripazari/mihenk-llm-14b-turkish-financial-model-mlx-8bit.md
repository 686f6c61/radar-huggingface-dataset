# veripazari/Mihenk-LLM-14B-Turkish-Financial-Model-mlx-8Bit

## Resumen

Mihenk-LLM-14B es un ajuste fino (fine-tuning) del modelo Qwen3-14B de Alibaba, especializado en finanzas, criptomonedas y mercados bursátiles, con capacidad de operar en turco e inglés. Lo desarrolló originalmente AlicanKiraz0 y esta ficha corresponde a una versión archivada y redistribuida por VeriPazarı, que conserva la documentación original. El modelo parte de los 14.768.307.200 parámetros del Qwen3-14B base y aplica sobre él un entrenamiento supervisado (SFT) seguido de aprendizaje por refuerzo a partir de retroalimentación de IA (RLAIF).

El problema que aborda es la falta de modelos abiertos con conocimiento profundo del ecosistema financiero turco (BIST 100, regulación SPK, TCMB) combinado con mercados globales (NASDAQ, S&P 500, criptoactivos, DeFi). La mayoría de los modelos financieros abiertos están centrados en el mercado estadounidense y en inglés, por lo que un modelo bilingüe turco-inglés con cobertura regulatoria local cubre un hueco relevante para la comunidad de habla turca.

Esta versión concreta se distribuye en formato MLX de 8 bits, orientada a ejecución en hardware Apple Silicon, y con licencia MIT. Es relevante ahora porque permite desplegar localmente un modelo de 14B especializado en dominios financieros sin depender de servicios en la nube, aunque el repositorio no incluye resultados de benchmarks ni detalles cuantitativos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el repo declara además soporte llama-cpp y GGUF |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX 8-bit); GGUF referenciado vía gguf-my-repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-14B, con 14.768.307.200 parámetros. Sobre esa base se aplicó un proceso en dos fases descrito en la model card: primero un ajuste fino supervisado (SFT) con pares instrucción-respuesta financieros de alta calidad, y después un aprendizaje por refuerzo a partir de retroalimentación de IA (RLAIF) para mejorar la calidad de las respuestas y fomentar un tono equilibrado y consciente del riesgo en materia de asesoramiento financiero.

El dataset de SFT, según la documentación, tiene una distribución equilibrada entre ecosistema cripto (monedas principales, DeFi, Layer 2), BIST y mercados turcos, NASDAQ y mercados estadounidenses, mercados globales, análisis técnico y fundamental, y gestión de riesgos y regulación. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros. Tampoco se detalla si se emplearon técnicas adicionales como decodificación especulativa o atención lineal; la model card no aporta información sobre innovaciones arquitectónicas propias más allá del ajuste fino.

## Capacidades

- Generación de texto y razonamiento especializado en finanzas, criptomonedas y bolsa.
- Conocimiento de criptoactivos: Bitcoin, Ethereum, altcoins, protocolos DeFi, soluciones Layer 2, NFT y ecosistema GameFi.
- Conocimiento de mercados bursátiles: BIST 100, NASDAQ, S&P 500, análisis de acciones, ETF y estrategias de opciones.
- Análisis técnico: patrones gráficos, indicadores (RSI, MACD, bandas de Bollinger), ondas de Elliott y herramientas de Fibonacci.
- Análisis fundamental: ratios de valoración (P/E, P/B), análisis de estados financieros, DCF y tokenomics.
- Gestión de riesgos: optimización de cartera, dimensionamiento de posiciones y estrategias de cobertura.
- Regulación: marcos SPK, SEC y MiCA, y cuestiones de fiscalidad.
- Capacidad bilingüe turco-inglés.
- Soporte de conversación multi-turno mediante instrucciones de sistema (system prompt) detalladas.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Educación de inversores: el modelo explica conceptos de cripto y bolsa a usuarios no expertos, con un system prompt que fuerza disclaimers y evita recomendaciones personalizadas; encaja por su especialización y su capacidad bilingüe.
- Asistente de análisis técnico: describe patrones gráficos e indicadores (RSI, MACD, Fibonacci) y su interpretación general, útil en herramientas de formación o soporte a analistas junior.
- Análisis de mercado: interpreta dinámicas de mercado y resume el funcionamiento de instrumentos financieros en turco e inglés para informes internos o contenido editorial.
- Evaluación de riesgos: ayuda a estructurar planes de gestión de riesgos y dimensionamiento de posiciones a nivel conceptual, sin emitir consejo personalizado.
- Guía regulatoria: resume marcos como SPK, SEC o MiCA y aclara qué institución turca (TCMB, BDDK, SPK, TMSF) regula cada materia, con advertencia de que las normas cambian.
- Generación de contenido formativo: produce materiales de formación financiera, guiones de cursos o FAQ para plataformas educativas, aprovechando el tono controlado que induce el RLAIF.
- Despliegue local en Mac: al distribuirse en MLX 8-bit, permite ejecutar el modelo en equipos Apple Silicon para prototipos y demos sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al estar cuantizado a 8 bits con unos 14.768 millones de parámetros, el peso de los pesos ronda los 15,7 GB (tamaño del repo); se recomienda disponer de al menos 16-18 GB de memoria unificada o VRAM para inferencia.
- GPU recomendadas: para el formato MLX, hardware Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente); para otras GPU, A100, H100 o RTX 4090 con la versión adecuada de los pesos.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 16 GB o más de VRAM en cuantización de 8 bits (por ejemplo RTX 4080/4090), y en equipos Apple con memoria unificada de 16 GB o superior.
- Opciones de despliegue: MLX (formato nativo de esta versión), llama.cpp y Ollama vía GGUF, y transformers/torch para los pesos originales; vLLM y TGI no están confirmados para el formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mihenk-LLM-14B | 14,7B | no disponible | Finanzas turco/inglés | MIT | Hugging Face (archivo VeriPazarı) |
| Qwen3-14B (base) | 14,7B | no disponible | Propósito general | según Qwen3 | Hugging Face |
| Modelos financieros abiertos en inglés | variable | variable | Finanzas, principalmente inglés | variable | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible, ya que no se publicaron benchmarks. Frente a su base Qwen3-14B, Mihenk-LLM añade especialización financiera y cobertura del mercado turco, a costa de un posible estrechamiento de capacidades generales.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a la base o a alternativas no está verificado.
- Riesgo de alucinación en datos sensibles: tipos de interés, tipos impositivos, fechas y cifras regulatorias; la propia model card recomienda verificar y admitir desconocimiento.
- El modelo no debe usarse para asesoramiento financiero personalizado, recomendaciones de compra/venta, predicción de precios ni asesoría fiscal individual, según sus propias directrices.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no especificada, lo que dificulta planificar usos con documentos largos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-14B del que deriva.
- Esta ficha corresponde a una redistribución de archivo por parte de VeriPazarı; el mantenimiento y las actualizaciones dependen del autor original.
- El formato MLX 8-bit está orientado a Apple Silicon; para otros entornos habrá que recurrir a los pesos originales o a conversiones GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Mihenk-LLM-14B-Turkish-Financial-Model-mlx-8Bit
- Repositorio original del autor: https://huggingface.co/AlicanKiraz0/Mihenk-LLM-14B-Turkish-Financial-Model-mlx-8Bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Plataforma del redistribuidor: https://veripazari.com.tr
