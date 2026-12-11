# sky2274/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una cuantización del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por el usuario sky2274 para el runtime Strata. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros nominales, de los que aproximadamente 3.000 millones se activan por token, lo que permite una inferencia relativamente ligera pese al tamaño total. El repositorio incluye tres packs de cuantización (Compact, Balanced y Ultra) más ficheros auxiliares de tabla de búsqueda y un borrador opcional para decodificación especulativa.

La propuesta de valor de esta ficha es la ejecución local en hardware de consumo: según la model card, cada pack arranca en una GPU con 6 GB de VRAM o en un Mac con 16 GB de memoria unificada, y escala en velocidad con más memoria. El modelo base mantiene un modo de razonamiento (thinking) activado por defecto y ofrece recomendaciones de muestreo distintas según se use o no.

Es relevante ahora porque demuestra una estrategia de cuantización orientada a offloading selectivo (mantener las partes activas en GPU y el resto en RAM o disco) sobre un MoE de 35B, un enfoque que reduce drásticamente el umbral de hardware para modelos de esta categoría. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP (multi-token prediction) |
| Parámetros totales | 35B nominales; 20.480.395.008 según safetensors del repo |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Packs propietarios Strata (Compact, Balanced, Ultra) y GGUF (Q4, Q8_0) para la tabla de búsqueda |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .strata (packs) y .gguf (tabla de búsqueda PLE) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos en el que, por cada token, solo se activa una fracción de aproximadamente 3.000 millones de parámetros de los 35.000 millones totales. El repositorio incorpora además un fichero MTP (multi-token prediction) opcional que actúa como borrador para decodificación especulativa, acelerando la generación. La model card menciona también una "tabla de búsqueda" (PLE) en formato GGUF, disponible en Q4 (11,52 GB) y Q8_0 (21,76 GB), que el runtime carga en RAM y no consume VRAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card del pack cuantizado no detalla el proceso de entrenamiento del modelo original, solo el proceso de cuantización: cada pack se evalúa comparando el siguiente token predicho frente al modelo original en BF16 sobre 36 prompts de prueba, con 160 tokens por prompt.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto.
- Modo sin thinking para respuestas directas, con parámetros de muestreo distintos.
- Decodificación especulativa mediante fichero MTP opcional.
- Ejecución local con offloading selectivo: partes activas en GPU, resto en RAM o disco.
- Tres niveles de calidad/tamaño intercambiables según el hardware disponible.
- Compatibilidad con el runtime Strata (versión 0.2.26 o superior) en Windows, Linux y Mac.
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Asistente de chat local en PC de gaming: con el pack Compact (11,49 GB) y una GPU de 12 GB, el modelo puede mantener conversaciones multi-turno en local sin conexión ni cuenta, usando el modo thinking para consultas complejas.
- Razonamiento en estaciones de trabajo con 24 GB de VRAM: el pack Balanced (22,64 GB) ofrece una fidelidad del 96,8% respecto al original, adecuado para tareas de análisis y generación de texto donde se requiere buena calidad sin infraestructura de servidor.
- Despliegue en Mac con memoria unificada: con 16 GB o más, el runtime carga los packs y mantiene las partes activas en la GPU integrada, útil para desarrollo y pruebas en portátiles Apple.
- Prototipado de aplicaciones sobre MoE: investigadores pueden comparar el comportamiento de los tres packs frente al original BF16 para estudiar el impacto de la cuantización en la distribución de probabilidad (drift KL de 0,013 en Ultra frente a 0,213 en Compact).
- Generación de texto con decodificación especulativa: integrando el fichero MTP opcional se reduce la latencia en entornos con GPU limitada, manteniendo la calidad del pack elegido.
- Evaluación de calidad de cuantizaciones: el repositorio documenta una metodología reproducible (36 prompts, 5.760 tokens) que sirve como referencia para comparar estrategias de compresión en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente al modelo original en BF16:

| Pack | Mismo siguiente token | Top 5 del original en top 5 del pack | Drift (KL) | Cambia una palabra segura |
|---|---:|---:|---:|---:|
| Ultra (28,08 GB) | 97,622% | 100,000% | 0,013379 | 0,04% |
| Balanced (22,64 GB) | 96,788% | 99,983% | 0,026649 | 0,13% |
| Compact (11,49 GB) | 89,288% | 99,514% | 0,213052 | 3,69% |

El prompt más difícil de los 36 obtuvo 91,87% (Ultra), 90,62% (Balanced) y 75,62% (Compact). Estas métricas miden fidelidad respecto al original, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM mínima: 6 GB para arrancar cualquier pack (con offloading a RAM o disco).
- VRAM recomendada por pack: 12 GB (Compact), 24 GB (Balanced), 32 GB (Ultra).
- Mac: 16 GB de memoria unificada como mínimo.
- RAM adicional: la tabla de búsqueda PLE ocupa 11,52 GB (Q4) o 21,76 GB (Q8_0) y no consume VRAM.
- GPU de consumo: cualquier tarjeta con 6 GB o más; los packs están optimizados para 12, 24 y 32 GB respectivamente.
- GPU de datacenter (A100, H100): no mencionadas en la información disponible.
- Despliegue: runtime Strata (app de escritorio o CLI `strata launch`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card indica que con menos memoria las respuestas son más lentas pero equivalentes en contenido.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento absoluto ni modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El pack Compact pierde calidad de forma notable: cambia una palabra "segura" en el 3,69% de los casos y solo coincide con el original en el 89,3% de los tokens.
- Las métricas de fidelidad se basan en un único conjunto de 36 prompts y no reflejan el comportamiento en todo tipo de tareas.
- Con menos memoria de la recomendada el modelo sigue funcionando, pero con mayor latencia por el offloading a RAM o disco.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base.
- El modelo depende del runtime Strata (versión 0.2.26 o superior); no se documentan formatos alternativos de despliegue.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sky2274/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub de Strata: https://github.com/Niko1221/Strata
- Descargas de la app Strata: https://github.com/Niko1221/Strata/releases/latest
