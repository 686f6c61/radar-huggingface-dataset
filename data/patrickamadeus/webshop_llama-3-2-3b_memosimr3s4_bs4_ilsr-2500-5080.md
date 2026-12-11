# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080

## Resumen

`webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en la tarea de compra online simulada WebShop, un entorno de referencia para agentes que deben navegar por un catálogo de productos, interpretar instrucciones en lenguaje natural y ejecutar acciones de búsqueda y selección hasta completar un pedido. No se trata de un modelo de propósito general, sino de un artefacto de investigación asociado a un experimento de entrenamiento concreto identificado como `NR_RUN=srrwsmemoqr3s4`, rama `MemoSimR3S4`.

El checkpoint corresponde al paso 2.500 de un calendario de 5.080 pasos, es decir, aproximadamente 0,49 épocas sobre un conjunto de 20.319 filas. La receta combina 15.678 filas expertas del dataset Early Experience de WebShop (`osunlp/early-experience`) con 4.641 filas de reflexión generadas por un modelo Qwen3.8-27B-FP8 que actúa como modelo del mundo, filtradas posteriormente con el modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, ajuste completo, bf16 y AdamW paginado de 8 bits.

Su relevancia es acotada pero clara para quien investiga agentes basados en modelos de lenguaje: documenta una receta reproducible de ajuste fino para WebShop, con convención de nombres explícita que codifica etapa, paso y tamaño de lote, y con resultados medidos en el propio entorno (éxito 16,0 y puntuación 24,9 sobre 256 episodios). No obstante, al ser un snapshot intermedio de un entrenamiento y no un modelo publicado con garantías de producción, debe tratarse como material de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; la ventana nativa de Llama 3.2 3B es 128K, no verificada en este ajuste) |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.212 millones de parámetros con atención causal estándar y RoPE. Sobre esa base se aplica un ajuste fino completo (no LoRA ni adaptadores) con LlamaFactory en modo SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El estado del optimizador no se publica; solo los pesos.

Los datos de la etapa 1 (`ILSR`) mezclan y barajan 15.678 filas expertas del split `webshop/expert_sft.jsonl` de `osunlp/early-experience` con 4.641 filas de reflexión escritas por un Qwen3.8-27B-FP8 que actúa como modelo del mundo (MemoSim r3, con reglas de dominio S4, sin U2, decisión D-126) y filtradas con el modelo base (decisiones D-108 y D-122). El batch efectivo es de 4 filas por paso, con lo que 2.500 pasos equivalen a 10.000 actualizaciones de fila sobre 20.319 filas, es decir, 0,49 épocas. El checkpoint es por tanto un snapshot a mitad del calendario, no un modelo convergido.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretar instrucciones de compra, emitir acciones de búsqueda y selección y completar pedidos.
- Razonamiento multi-paso dentro de una trayectoria de agente (hasta 15 pasos por episodio en la evaluación).
- Seguimiento de instrucciones en formato de conversación, al estar ajustado sobre una base Instruct.
- Soporte de tool calling y function calling: no documentado específicamente para este ajuste; disponible solo en la medida en que lo herede del modelo base.
- Capacidades multilingües: no evaluadas; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como política de referencia en WebShop para comparar recetas de ajuste fino (datos expertos frente a datos de reflexión) y medir éxito y puntuación con el protocolo de verl-agent.
- Reproducción de experimentos: al incluir `resume/` con la configuración exacta, hashes de dataset y commit de git, permite replicar el entrenamiento y auditar la receta.
- Generación de datos de reflexión: el modelo puede emplearse para producir trayectorias etiquetadas en WebShop que alimenten posteriores iteraciones de entrenamiento.
- Evaluación de robustez de agentes: con temperatura 0,4 y 15 pasos por episodio, es útil para estudiar la varianza de la política y los modos de fallo en entornos con objetivos sintéticos.
- Baseline para comparativas de ajuste eficiente: al ser un full fine-tune de 3B, sirve de contraste frente a variantes LoRA o QLoRA sobre la misma base.
- Estudio de la dinámica de entrenamiento: al ser un snapshot en el paso 2.500 de 5.080, permite analizar cómo evoluciona el rendimiento a mitad de calendario frente al checkpoint final.
- Prototipado de asistentes de compra en dominios controlados: con la debida cautela, puede integrarse en entornos simulados para probar flujos de búsqueda y selección antes de pasar a sistemas reales.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Success rate | 16,0 |
| WebShop (mismo protocolo) | Score | 24,9 |

Los resultados corresponden a los pesos del paso 2.500 de 5.080. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto el consumo práctico se sitúa aproximadamente entre 8 y 10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos, con consumo total en torno a 5-6 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB de pesos, con consumo total en torno a 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue por lotes; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16 y 6 GB en cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (requiere conversión a GGUF, no incluida en el repo), Transformers con `accelerate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080 | 3.212 M | 4.096 tokens de entrenamiento | Agente WebShop | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128K tokens | Propósito general | llama3.2 | Hugging Face, ampliamente distribuido |
| Modelos WebShop de osunlp/early-experience | no disponible | no disponible | Agente WebShop | no disponible | Hugging Face |

La comparación con otros ajustes específicos de WebShop no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 2.500 de 5.080), no un modelo convergido; el rendimiento puede diferir del checkpoint final.
- El éxito del 16,0 en WebShop es bajo en términos absolutos y refleja una política parcialmente entrenada; no es adecuado para uso en producción sin evaluación adicional.
- El ajuste está especializado en WebShop y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinación inherente a la base Llama 3.2 3B, agravado por el ajuste en un entorno sintético con objetivos generados.
- No se han publicado evaluaciones multilingües ni de sesgo para este ajuste.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento.
- No se incluyen cuantizaciones GGUF ni artefactos listos para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
