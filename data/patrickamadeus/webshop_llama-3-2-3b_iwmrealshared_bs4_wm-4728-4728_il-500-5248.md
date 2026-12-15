# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.500.5248

## Resumen

Checkpoint intermedio (paso 500 de un calendario de 5.248) de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark WebShop, publicado por el usuario patrickamadeus dentro de un experimento de investigación denominado `imagined-experience`. El modelo se entrena en dos etapas: primero como modelo del mundo (world model) sobre 18.911 transiciones (estado, acción) -> siguiente observación, y después con ajuste supervisado sobre 15.678 trayectorias expertas del conjunto Early Experience de WebShop. El objetivo es que un modelo de 3B parámetros actúe como agente de compra online en un entorno simulado.

Es relevante como artefacto de investigación reproducible más que como modelo de producción: el nombre codifica la configuración exacta (brazo IWMrealshared, batch efectivo 4, etapas WM e IL), el repositorio incluye la configuración de entrenamiento, hashes de dataset y commit de git, y se publica una evaluación concreta (32,4 de éxito y 61,4 de puntuación en 256 episodios de WebShop). No es un modelo generalista: está especializado en el dominio de WebShop y su uso fuera de ese entorno no está caracterizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones derivadas no publicadas por el autor) |
| Idiomas soportados | No disponible (hereda el multilingüismo de Llama 3.2, no verificado para este checkpoint) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |
| Pipeline | No disponible |
| Descargas / likes | 28 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6B parámetros con contexto nativo de 128K en el modelo base, aunque el entrenamiento aquí se limita a 4.096 tokens. El ajuste es completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, paged AdamW de 8 bits y semilla 0.

El entrenamiento tiene dos etapas secuenciales. La etapa 1 (`WM.4728.4728`) entrena al modelo como world model sobre 18.911 filas de transiciones (estado, acción) -> siguiente observación, combinando transiciones expertas con la observación real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct con el resultado que devolvió el entorno real; se completa una época (4.728 pasos de 4.728). La etapa 2 (`IL.500.5248`) aplica imitation learning sobre 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`), de las cuales el checkpoint publicado cubre 500 pasos de 5.248 (0,13 épocas). El nombre del checkpoint indica que los pesos son una instantánea a mitad del calendario de la segunda etapa, no el modelo final.

## Capacidades

- Generación de texto y razonamiento en el dominio de compra online simulada (WebShop): interpretar instrucciones de producto, elegir acciones y navegar el entorno.
- Predicción de la siguiente observación dado un estado y una acción (etapa world model).
- Ejecución de políticas de agente en episodios de hasta 15 pasos con temperatura de muestreo 0,4.
- Capacidades heredadas de Llama-3.2-3B-Instruct (chat, instrucciones, tool calling básico) potencialmente degradadas por el ajuste específico de dominio; no verificadas para este checkpoint.
- Multilingüismo: no disponible como capacidad verificada para este checkpoint.
- No se documenta soporte de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación en agentes de compra online: el modelo sirve como política base para reproducir o comparar experimentos de WebShop, dado que el repositorio documenta configuración, hashes y commit exactos.
- Estudio de world models para planificación: la etapa 1 permite evaluar la calidad de la predicción de observaciones en entornos de comercio electrónico simulados.
- Ablaciones de imitation learning: el checkpoint a paso 500 de 5.248 es útil para analizar la curva de aprendizaje frente al checkpoint final y a la etapa world model.
- Generación de datos sintéticos de transiciones: el modelo puede proponer acciones alternativas en un estado dado, como se hizo durante el entrenamiento de la etapa 1.
- Benchmarking de métodos de entrenamiento de agentes: comparar el brazo IWMrealshared con otras variantes del mismo experimento bajo la misma evaluación (256 episodios, semillas 1000+).
- Prototipado de asistentes de compra en entornos controlados: solo dentro de la distribución de WebShop (1.000 productos, objetivos sintéticos); no apto para producción real sin validación adicional.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Success rate | 32,4 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 61,4 | Misma configuración |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, 10-16 GB según longitud de contexto y batch.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2,5 GB. No hay GGUF publicados por el autor, pero el formato safetensors es convertible con herramientas estándar.
- GPU recomendadas: A100 40GB, H100, L40S para evaluación por lotes; RTX 4090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en bf16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversión a GGUF) y Transformers con `device_map`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWMrealshared) | 3,6B | 4.096 (entrenamiento) | Agente WebShop (world model + IL) | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Chat e instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Chat e instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Agentes WebShop publicados (p. ej. baselines de osunlp/early-experience) | Variable | Variable | Agente WebShop | Según autor | Repositorios de investigación |

La comparación directa de rendimiento con otros agentes WebShop no está disponible en la información proporcionada; el único dato es el 32,4 de éxito y 61,4 de puntuación de este checkpoint frente a los baselines del conjunto Early Experience, cuyos valores no se incluyen aquí.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 5.248 de la etapa de imitation learning (0,13 épocas), por lo que no representan el modelo final del experimento.
- Especialización estrecha: entrenado exclusivamente para WebShop; su comportamiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinación en observaciones predichas: el componente world model puede generar observaciones plausibles pero incorrectas, lo que afecta a la planificación si se usa en bucle.
- Sesgos: no documentados por el autor; hereda los sesgos de Llama-3.2-3B-Instruct y de los datos expertos de WebShop.
- Idiomas: no verificados; el entrenamiento se realizó sobre datos en inglés del benchmark.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); revisar antes de cualquier despliegue.
- Contexto efectivo limitado a 4.096 tokens durante el entrenamiento, muy por debajo de los 128K del modelo base.
- Reproducibilidad: el autor conserva el estado del optimizador en su máquina, no en el Hub; la réplica exacta requiere el repositorio `github.com/patrickamadeus/imagined-experience` y los hashes de dataset.
- Sin pipeline declarado en el Hub ni cuantizaciones oficiales; el uso requiere configurar manualmente el formato de chat de Llama 3.2.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.500.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Referencia de evaluación (verl-agent): no disponible como enlace directo en la información proporcionada
