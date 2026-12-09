# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compras online en el que un agente debe navegar por un catálogo de productos, buscar artículos y completar compras a partir de instrucciones en lenguaje natural. El objetivo del ajuste es mejorar la capacidad del modelo base para actuar como agente en ese entorno concreto, no para uso general.

El entrenamiento se realizó con LlamaFactory mediante SFT (supervised fine-tuning) en precisión bf16, con un learning rate de 1e-5, programación coseno con un 3% de warmup, AdamW 8-bit paginado y una longitud máxima de secuencia de 4.096 tokens. El conjunto de datos combina 15.678 filas expertas del dataset liberado Early Experience de WebShop (osunlp/early-experience) con 4.534 filas de reflexión generadas por un modelo Qwen3.8-27B-FP8, sumando 20.212 filas en total. Los pesos publicados corresponden al paso 5.000 de una programación de 5.053 pasos, aproximadamente 0,99 épocas.

Se trata de un artefacto de investigación con 26 descargas y 0 likes en el momento de la consulta, distribuido únicamente como safetensors (12,9 GB de repositorio) y sin pipeline declarado. Su relevancia es acotada: sirve como referencia reproducible de un experimento de ajuste fino para agentes en WebShop, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (contexto nativo de Llama 3.2 3B: 128.000 tokens, no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y RoPE, sin componentes MoE ni SSM. El ajuste es completo (todos los parámetros se actualizan), no un adaptador LoRA. El entrenamiento se ejecutó con LlamaFactory en bf16, learning rate 1e-5, programación coseno con 3% de warmup por etapa, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 4 filas (batch efectivo 4).

El dataset de la etapa ILSR combina 15.678 filas expertas de WebShop (osunlp/early-experience, webshop/expert_sft.jsonl) con 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, filtradas con el modelo base (decisiones D-108 y D-122 del proyecto). En total, 20.212 filas barajadas conjuntamente. Los pesos publicados son una instantánea del paso 5.000 de 5.053, es decir, 0,99 épocas sobre ese conjunto. El estado del optimizador no se publica; el directorio `resume/` del repo contiene la configuración exacta, los hashes del dataset y el commit de git. No se documenta RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en el dominio de compras online (WebShop): interpretar instrucciones de producto, navegar por el catálogo y seleccionar artículos.
- Ejecución de acciones de agente en un entorno de tienda simulada (búsqueda, selección, compra), orientada a la métrica de éxito de WebShop.
- Aprendizaje por imitación de trayectorias expertas más reflexión sintética, lo que refuerza la corrección de decisiones intermedias.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación general, instrucciones), aunque no se han evaluado en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes WebShop: reproducir el experimento de ajuste fino y comparar la política aprendida frente a la del modelo base en el mismo entorno y semillas.
- Evaluación de técnicas de reflexión sintética: usar el checkpoint para medir el impacto de las 4.534 filas de reflexión generadas por Qwen3.8-27B frente a un entrenamiento solo con datos expertos.
- Baseline para comparativas de agentes de compras: servir como referencia de un modelo de 3B ajustado por SFT frente a modelos mayores o enfoques con RL.
- Estudio de dinámicas de entrenamiento: al publicarse el paso exacto (5.000/5.053) y la configuración en `resume/`, permite analizar el efecto de la programación coseno y del batch efectivo 4.
- Reproducibilidad de pipelines: el nombre codifica benchmark, modelo, brazo, batch y etapa, lo que facilita integrar el checkpoint en scripts de evaluación automatizada.
- Docencia y divulgación: ejemplo compacto (3B, 12,9 GB en bf16) de full fine-tune con LlamaFactory para ilustrar el flujo completo desde datos hasta evaluación en un entorno de agente.

## Benchmarks y rendimiento

Resultados reportados por el autor en WebShop (256 episodios, validación al estilo de verl-agent, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0.4):

| Metrica | Valor |
|---|---|
| Tasa de exito (success) | 39,5 |
| Puntuación (score) | 57,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones directas con otros modelos en el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,21B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 8-10 GB para secuencias cortas.
- Cuantización a 8 bits: ~3,5 GB de pesos; a 4 bits: ~1,8 GB (no se distribuyen versiones cuantizadas en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) sobradas para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, siempre con contexto moderado.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no incluida), Transformers con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053 | 3,21B | 4.096 (entrenamiento) | WebShop (agente de compras) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 | Propósito general | llama3.2 | Hugging Face, safetensors |
| osunlp/early-experience (modelos de referencia WebShop) | no disponible | no disponible | WebShop | no disponible | Hugging Face |

No se dispone de resultados comparativos de benchmarks entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: su rendimiento fuera de WebShop no está evaluado y probablemente degrade respecto al modelo base.
- Instantánea intermedia: los pesos corresponden al paso 5.000 de 5.053, no al final de la programación; pueden existir diferencias con el checkpoint final.
- Dataset pequeño y sintético en parte: 4.534 de las 20.212 filas provienen de reflexiones generadas por otro modelo, con posible propagación de sesgos o errores del generador.
- Riesgo de alucinación: como todo modelo de 3B, puede inventar productos, precios o acciones no válidas en el entorno.
- Idiomas: no se documenta soporte multilingüe específico; el entrenamiento se realizó presumiblemente en inglés (WebShop es en inglés).
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluida la política de uso aceptable y los requisitos de atribución ("Built with Llama").
- Sin datos de sesgos, robustez ni evaluación de seguridad en la información disponible.
- No se publican versiones cuantizadas ni pipeline declarado, lo que añade trabajo de integración para producción.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: osunlp/early-experience (webshop/expert_sft.jsonl), referenciado en la model card
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
