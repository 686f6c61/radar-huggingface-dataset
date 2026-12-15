# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4000.5248` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. El modelo está especializado en la tarea de compra en línea simulada de WebShop, un entorno de referencia para agentes que deben navegar un catálogo de productos y emitir acciones (búsquedas, clics, selección de artículos) para cumplir un objetivo expresado en lenguaje natural.

El entrenamiento se realizó en dos etapas secuenciales: una primera etapa de *world model* (24.860 filas de pares estado-acción con la observación real siguiente, incluidas transiciones propuestas por el propio Llama-3.2-3B-Instruct) y una segunda etapa de *imitation learning* sobre 15.678 filas expertas liberadas del dataset Early Experience de WebShop. Los pesos publicados son una instantánea del paso 4.000 de un calendario de 5.248 pasos, es decir, el entrenamiento de la segunda etapa no está completado.

El interés del modelo es metodológico más que de producto: documenta una receta reproducible de ajuste fino para agentes WebShop con trazabilidad completa (configuración, hashes de dataset y commit de git en el directorio `resume/`). No es un modelo de propósito general ni está pensado para despliegue en producción fuera del entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (~3,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin documentar en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal estándar, sin mecanismos híbridos ni mezcla de expertos. El ajuste es completo (no LoRA ni QLoRA), con precisión bf16, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-5, calendario coseno con un 3 % de calentamiento por etapa, semilla 0 y longitud máxima de 4.096 tokens, gestionado mediante LlamaFactory SFT.

El entrenamiento consta de dos etapas encadenadas. La primera, etiquetada `WM` en el nombre del checkpoint, se ejecutó sobre 24.860 filas de *world model* (pares estado-acción con la observación real siguiente), combinando transiciones expertas con alternativas propuestas por Llama-3.2-3B-Instruct y sus resultados reales; se completaron 6.215 pasos (1,00 época). La segunda, `IL`, se inicializó desde la anterior y usa 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`); el checkpoint publicado corresponde al paso 4.000 de un calendario de 5.248 pasos (1,02 épocas), por lo que la etapa no está finalizada. Cada paso equivale a una actualización del optimizador con un tamaño de lote efectivo de 4 filas.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de WebShop (interpretación de objetivos de compra y emisión de acciones).
- Formato de acción de agente: búsqueda de productos, clics en resultados y selección de artículos.
- Modelado de transiciones estado-acción-observación (la etapa `WM` entrena explícitamente esta capacidad).
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct.
- Capacidad multilingüe: no documentada en la model card; heredada del modelo base sin evaluación específica.
- Soporte de *tool calling* / *function calling*: no disponible (no documentado).
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como política entrenada para el entorno WebShop, permitiendo reproducir o comparar experimentos de *imitation learning* y *world models* sobre el benchmark.
- Evaluación de recetas de ajuste fino: al publicar configuración, hashes de dataset y commit de git, el checkpoint actúa como referencia reproducible para estudiar el efecto de entrenar primero con un world model y después con datos expertos.
- Generación de datos sintéticos de transiciones: la capacidad de la etapa `WM` para predecir la observación siguiente a partir de un estado y una acción permite usarlo como simulador auxiliar dentro de pipelines de investigación de agentes.
- Estudios de *mid-schedule checkpointing*: al ser una instantánea del paso 4.000 de 5.248, es útil para analizar cómo evoluciona el rendimiento a lo largo del entrenamiento.
- Base para *fine-tuning* posterior en dominios de comercio electrónico: al derivar de Llama-3.2-3B-Instruct con licencia Llama 3.2, puede servir como punto de partida para tareas de atención al cliente o búsqueda de productos, siempre que se respete la licencia.
- Docencia y formación en agentes LLM: el caso ilustra de forma completa un flujo de entrenamiento en dos etapas con trazabilidad total, adecuado para demostraciones prácticas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| WebShop (256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Tasa de éxito | 44,1 |
| WebShop (mismas condiciones) | Puntuación | 71,0 |

El autor indica que estos resultados corresponden a los pesos del paso 4.000 de 5.248. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más margen para KV cache y activaciones; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2,5 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para bf16 sin cuantizar; RTX 3090 o RTX 4080 también son suficientes para bf16 con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (el repo no incluye GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6 B | 4.096 | Agente WebShop (WM + IL) | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de la literatura (p. ej. los del paper Early Experience) | variable | no disponible | Agente WebShop | variable | no disponible en la información proporcionada |

El modelo base conserva una ventana de contexto nominal de 128.000 tokens, aunque el ajuste se realizó con longitud máxima de 4.096; el uso efectivo más allá de ese límite no está validado en la model card.

## Limitaciones y advertencias

- El checkpoint es una instantánea intermedia (paso 4.000 de 5.248): el rendimiento puede mejorar o degradarse al completar el calendario, y no se garantiza que sea la versión óptima.
- Especialización muy estrecha: fuera del entorno WebShop el modelo puede degradarse respecto al Llama-3.2-3B-Instruct original.
- Riesgo de alucinación en la predicción de observaciones del world model: las transiciones generadas pueden no corresponder a estados reales del entorno.
- Sesgos heredados del modelo base y de los datos expertos de WebShop; no se han documentado evaluaciones de sesgo.
- Idiomas soportados no documentados; no hay evaluación multilingüe.
- La licencia Llama 3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de cualquier despliegue.
- No se incluye el estado del optimizador ni scripts de inferencia específicos; solo pesos y configuración de reanudación.
- El pipeline no está definido en el Hub, por lo que la carga directa con `pipeline()` puede requerir configuración manual.
- El número de descargas (28) y de likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
