# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de tipo híbrido experimental desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos abiertos: Gemma-3 (1B) y Qwen-3 (0.6B). La arquitectura resultante combina el cuerpo y los bloques MLP de Gemma-3 con la atención y la cabeza de Qwen, proyectada y alineada al tamaño oculto de Gemma. Sobre esa base se aplica un ajuste supervisado (SFT) orientado a razonamiento paso a paso, y esta variante "redux" añade una segunda fusión con Qwen3-0.6B junto con RoPE scaling basado en Yarn.

El modelo tiene 26 capas, dimensión oculta de 1152 y MLP de 6912, con la atención de estilo Qwen reagrupada en 4 cabezas de 256 dimensiones. Usa el tokenizador y la plantilla de chat de Gemma-3. Se distribuye bajo licencia OSL-3.0 y está orientado a investigación, seguimiento de instrucciones, código y análisis, además de servir como base para SFT o RLHF adicionales.

Su relevancia radica en que explora la fusión de pesos entre arquitecturas heterogéneas (Gemma y Qwen) sin adaptadores, un enfoque poco habitual que busca combinar las fortalezas de ambos linajes en un modelo pequeño desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: cuerpo y MLP de Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención de estilo Qwen reagrupada en 4 cabezas de 256 |
| Parametros totales | No disponible (repo de 12.0 GB; base Gemma-3 1B + Qwen-3 0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (usa Yarn-based RoPE scaling con ratio 1:1 desde max_position_embeddings) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; sin GGUF publicado en la informacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | Safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo es una fusión a nivel de pesos (sin adaptadores) entre Gemma-3 (1B) y Qwen-3 (0.6B). El diseño mantiene el backbone de Gemma-3 (26 capas, hidden 1152, MLP 6912) e incorpora la atención de Qwen reagrupada en 4 cabezas de 256 dimensiones, proyectada y alineada al tamaño oculto de Gemma. La variante redux añade una fusión adicional entre Qemma-sft y Qwen3-0.6B, más RoPE scaling de tipo Yarn con ratio 1:1 respecto a max_position_embeddings. Emplea el tokenizador y la plantilla de chat de Gemma-3.

El entrenamiento se realizó con TRL 0.25.0 y Transformers 4.57.1 sobre tres conjuntos de datos: O1-OPEN/OpenO1-SFT, yahma/alpaca-cleaned y Jackrong/gpt-oss-120b-reasoning-STEM-5K. El procedimiento consta de aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre OpenO1-SFT, 128 pasos de SFT con el dataset STEM de razonamiento y 256 pasos de SFT con OpenO1-SFT. El objetivo declarado es el seguimiento de instrucciones y el razonamiento paso a paso. El autor enmarca el desarrollo dentro de su marco teórico "Discrepancy Calculus", que no aporta garantías de rendimiento verificables.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones.
- Razonamiento paso a paso (stepwise reasoning) tras el SFT sobre datasets de razonamiento.
- Soporte basico de codigo y tareas de analisis, segun el uso previsto declarado por el autor.
- Capacidades conversacionales mediante la plantilla de chat de Gemma-3.
- Base para SFT o RLHF adicionales.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).

## Casos de uso

- Investigacion sobre fusion de pesos entre arquitecturas: el modelo sirve como caso de estudio reproducible para analizar como se comporta una fusion Gemma-3/Qwen-3 sin adaptadores en tareas de instruccion.
- Prototipado de asistentes conversacionales en ingles: con la plantilla de chat de Gemma-3 y un modelo de ~1B, es viable desplegar demos locales de bajo coste para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos de desarrollo: el autor lo orienta a "code/help", por lo que puede usarse en autocompletado o explicacion de fragmentos en ingles, siempre con revision humana dado el riesgo de alucinacion.
- Razonamiento paso a paso en problemas de tipo STEM: el SFT sobre Jackrong/gpt-oss-120b-reasoning-STEM-5K lo hace adecuado para experimentos de cadena de razonamiento en problemas matematicos y cientificos sencillos.
- Fine-tuning posterior como base de investigacion: al ser un checkpoint SFT con licencia OSL-3.0, puede servir de punto de partida para experimentos de RLHF o SFT adicionales en laboratorios.
- Analisis de texto en ingles en pipelines offline: su tamano reducido permite ejecutarlo en CPU o GPU consumer para tareas de resumen, clasificacion o extraccion en lotes, sin depender de APIs externas.
- Educacion e investigacion academica: util para estudiar tecnicas de RoPE scaling (Yarn) y fusion de tokenizadores/modelos en cursos o articulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 12.0 GB, aunque el modelo base es de ~1B parametros y en bfloat16 deberia requerir del orden de 2-3 GB de VRAM (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no se especifican; por tamano, cabria en GPUs consumer como RTX 3060/4060/4090 en bfloat16 o cuantizado.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo base (~1B), aunque no hay datos oficiales de consumo.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (tag text-generation-inference y endpoints_compatible en los tags del repo). No se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-redux | No disponible (~1B, fusion Gemma-3 1B + Qwen-3 0.6B) | No disponible (Yarn RoPE scaling) | Sin benchmarks publicados | OSL-3.0 | Hugging Face (transformers) |
| Gemma-3 1B | ~1B | No disponible en esta ficha | No disponible en esta ficha | Gemma license | Hugging Face |
| Qwen3-0.6B | 0.6B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (segun conocimiento general) | Hugging Face |
| Qemma-sft (modelo base) | No disponible | No disponible | Sin benchmarks publicados | OSL-3.0 | Hugging Face |

Los datos de los modelos comparables no se han extraido de la informacion proporcionada; se listan como referencia de categoria (modelos pequenos de ~1B para instruccion y razonamiento).

## Limitaciones y advertencias

- Riesgo de alucinacion reconocido explicitamente por el autor.
- No apto para decisiones criticas de seguridad, medicas, legales o financieras, segun la model card.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La fusion de pesos entre arquitecturas heterogeneas (Gemma y Qwen) es experimental y no hay benchmarks que validen su rendimiento frente a los modelos originales.
- La licencia OSL-3.0 impone condiciones que deben revisarse antes de uso comercial; el autor remite a las licencias de los datasets y modelos base.
- El marco "Discrepancy Calculus" del autor no constituye evidencia empirica de calidad; conviene evaluar el modelo con pruebas propias.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- El repo tiene 12.0 GB, muy superior a lo esperable para un modelo de ~1B, lo que puede indicar checkpoints intermedios o artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl
