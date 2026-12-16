# thetemirbolatov/luna-v2

## Resumen

LUNA v2 (Луна) es un modelo de lenguaje especializado en analisis financiero, desarrollado por Muhammad Temirbulatov (@thetemirbolatov) en el estudio MIRAJE X. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen2, con 7.615.616.512 parametros, orientado a realizar analisis tecnico y fundamental paso a paso de acciones rusas y pares de divisas, combinando indicadores matematicos (retrocesos de Fibonacci, RSI, EMA 20/50) con noticias macroeconomicas y politicas.

El modelo esta disenado para el mercado ruso: cubre 46 instrumentos liquidos de la Bolsa de Moscu, incluyendo pares de divisas como CNY/RUB, USD/RUB, EUR/RUB y TRY/RUB, asi como 42 blue chips rusas (Sberbank, Gazprom, Lukoil, Yandex, T-Technologies, Polyus, Norilsk Nickel, entre otras). Su ventana de contexto es de 2.048 tokens y soporta los idiomas ruso e ingles.

Su relevancia radica en que es un ejemplo de modelo de dominio especifico ajustado con QLoRA sobre un modelo base generalista, publicado en dos formatos (16-bit Safetensors y 4-bit MLX para Apple Silicon). Sin embargo, el dataset de entrenamiento es muy pequeno (2.123 ejemplos), lo que limita su generalizacion y hace necesario tratar sus salidas con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, segun tag de la model card) |
| Parametros totales | 7.615.616.512 (7.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | 16-bit (Safetensors, ~15.2 GB) y 4-bit (MLX, ~4.4 GB) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (version principal) y MLX (version cuantizada) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer Qwen2 de 7.6B parametros. El ajuste fino se realizo mediante QLoRA con rango r=16 y lora_alpha=16, manteniendo el tokenizador ruso original y una tasa de aprendizaje baja (lr=5e-5). Segun la model card, esta configuracion permitio conservar la erudicion general de la modelo base e incorporar logica financiera especifica sin sobreajuste.

El dataset de entrenamiento consta de 2.123 casos analiticos estructurados, construidos a partir de cotizaciones historicas de la Bolsa de Moscu durante 4 anos y 46 instrumentos liquidos, mas casos macroeconomicos. El loss final reportado es de 0.16. No se menciona en la informacion disponible si hubo fases de RLHF o DPO, ni se detalla la composicion exacta del dataset mas alla de la distribucion ilustrada en la model card.

## Capacidades

- Analisis tecnico con retrocesos de Fibonacci: evaluacion de rebotes y rupturas en niveles 0.236, 0.382, 0.5, 0.618 y 0.786.
- Evaluacion de indicadores: interpretacion de RSI(14) para sobrecompra/sobreventa y direccion de tendencia mediante EMA 20 y EMA 50.
- Pronostico de precios a 1 dia, 7 dias y 30 dias.
- Analisis de impacto de noticias: valoracion de decisiones del Banco Central de Rusia, paquetes de sanciones y geopolitica sobre los mercados de divisas y bolsa.
- Generacion de texto conversacional en ruso e ingles con formato de chat (apply_chat_template).
- Capacidad de razonamiento paso a paso en el dominio financiero (el modelo card describe un enfoque de analisis por etapas).
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento extendido en la informacion disponible.

## Casos de uso

- Analisis tecnico de divisas para mesas de trading: el modelo puede recibir precio actual, tendencia, RSI y nivel de Fibonacci y devolver un pronostico estructurado a 1, 7 y 30 dias, utiles como borrador de analisis para un trader que luego valida manualmente.
- Generacion de informes diarios de mercado ruso: integrado en un pipeline que alimente cotizaciones de la Bolsa de Moscu y titulares macro, el modelo puede redactar resumenes en ruso para boletines internos.
- Asistente conversacional de educacion financiera en ruso: gracias a su formato de chat y ventana de 2.048 tokens, puede mantener conversaciones multi-turno explicando conceptos como Fibonacci, RSI o EMA a usuarios no expertos.
- Prototipado de estrategias sobre blue chips rusas: el modelo puede evaluar escenarios hipoteticos ("si RSI cae por debajo de 30 y el precio toca 0.618, que orientacion de precio sugiere?") para generar hipotesis que luego se contrastan con backtesting.
- Analisis de sensibilidad a noticias macro: dado un titular sobre sanciones o decisiones del Banco Central, el modelo puede estimar el impacto cualitativo sobre pares como USD/RUB o CNY/RUB.
- Despliegue local en Apple Silicon: la version 4-bit MLX (~4.4 GB) permite ejecutar el modelo en portatiles con chip M1-M5 para analisis offline sin depender de la nube.
- Filtrado y priorizacion de senales en un pipeline de alertas: el modelo puede clasificar y comentar senales tecnicas generadas por reglas, anadiendo contexto narrativo en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un grafico de benchmark MLX (`./assets/benchmark_mlx.png`) y un grafico de perdida de entrenamiento (`./assets/training_loss.png`), pero no se proporcionan cifras numericas ni comparaciones con otros modelos en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en precision 16-bit (FP16/BF16) para la version Safetensors; aproximadamente 4-5 GB para la version 4-bit MLX.
- GPU recomendadas: para la version 16-bit, GPU con al menos 16 GB de VRAM (RTX 4080/4090, A100, H100). Para la version 4-bit MLX, chips Apple Silicon (M1-M5) con memoria unificada de 8 GB o superior.
- Cabe en GPU de consumo: si, en RTX 4080/4090 con la version 16-bit; en GPUs de 8-12 GB seria necesario cuantizar a 8-bit o 4-bit (no se ofrece oficialmente una version GGUF, aunque podria generarse a partir de los pesos Safetensors).
- Opciones de despliegue: transformers (segun la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`) y MLX para Apple Silicon. No se menciona soporte oficial de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUNA v2 | 7.6B | 2.048 | ru, en | No disponible | Hugging Face (Safetensors, MLX) |
| Qwen2-7B (base) | 7.6B | 32.768 (tipico en Qwen2-7B) | Multiidioma | Apache 2.0 (segun Qwen2) | Hugging Face |
| Qwen2.5-7B-Instruct | 7.6B | 32.768 (tipico en Qwen2.5) | Multiidioma | Apache 2.0 (segun Qwen2.5) | Hugging Face |

Nota: los datos de Qwen2-7B y Qwen2.5-7B-Instruct se incluyen como referencia de la familia base; no se dispone de comparaciones de rendimiento entre LUNA v2 y estos modelos en la informacion proporcionada. No se han identificado otros modelos financieros rusos comparables en la informacion disponible.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (2.123 ejemplos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los patrones del conjunto de entrenamiento.
- Riesgo de alucinacion en pronosticos financieros: las salidas del modelo no son recomendaciones de inversion y deben tratarse como hipotesis, no como predicciones fiables.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para analisis con historicos largos o documentos extensos.
- Cobertura geografica y de instrumentos restringida al mercado ruso (46 instrumentos de la Bolsa de Moscu); no esta entrenado para otros mercados.
- Idiomas limitados a ruso e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La model card no reporta benchmarks numericos, por lo que no hay evidencia cuantitativa de rendimiento frente a modelos comparables.
- El modelo base Qwen2 tiene su propia licencia (Apache 2.0 en la familia Qwen2), pero la licencia del fine-tuning no se especifica, lo que genera incertidumbre legal.
- El aviso de la model card indica que los pronosticos no constituyen recomendacion individual de inversion; en produccion es necesario anadir avisos legales adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/thetemirbolatov/luna-v2
- Version MLX (4-bit): https://huggingface.co/thetemirbolatov/luna-v2-mlx (referenciada en la model card)
- Perfil del autor: https://huggingface.co/thetemirbolatov
