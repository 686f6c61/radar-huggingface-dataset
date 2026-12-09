# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado en el que un agente debe navegar por un catálogo de productos, interpretar objetivos en lenguaje natural y ejecutar acciones de búsqueda y selección. El checkpoint corresponde al paso 2.000 de un calendario de 5.053 pasos, por lo que se trata de una instantánea intermedia y no de un entrenamiento finalizado.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible dentro del proyecto github.com/patrickamadeus/imagined-experience. El nombre codifica la configuración experimental completa (benchmark, modelo base, brazo MemoSim, batch size 4, etapa ILSR con 2.000 de 5.053 pasos). Con 3.212.749.824 parámetros y un repositorio de 12,9 GB en safetensors, está pensado para evaluar la contribución de la memoria simulada (MemoSim) en agentes que operan en entornos de compra.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con una ventana de contexto de 128.000 tokens en el modelo base (aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens). Su licencia es llama3.2, la misma del modelo base, lo que impone las restricciones de uso comercial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con 3.212.749.824 parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se aplicaron etapas de RLHF ni DPO posteriores según la información disponible.

La etapa 1 (ILSR) combina 15.678 filas de experto del dataset osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, filtradas con el modelo base (decisiones D-108 y D-122). En total son 20.212 filas, lo que a batch efectivo 4 supone 5.053 pasos por época; el checkpoint publicado corresponde al paso 2.000, es decir, 0,40 épocas. El estado del optimizador no se publica; solo los pesos, junto con la configuración exacta, hashes del dataset y commit de git en el directorio `resume/`.

## Capacidades

- Generación de texto y razonamiento en el dominio de compras online simulado (WebShop).
- Ejecución de acciones de navegación y búsqueda sobre un catálogo de 1.000 productos sintéticos.
- Interpretación de objetivos en lenguaje natural y descomposición en pasos de búsqueda y selección.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Memoria simulada (MemoSim) como mecanismo experimental para reutilizar experiencias previas.
- Capacidades generales heredadas del modelo base Llama 3.2 3B Instruct (generación, código, matemáticas básicas), aunque no evaluadas específicamente en esta ficha.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible; no se documenta evaluación por idioma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de compra: el modelo sirve como punto de comparación reproducible para medir el efecto del brazo MemoSim frente a otras configuraciones del mismo proyecto, usando los mismos seeds y catálogo de 1.000 productos.
- Reproducción de experimentos: al publicarse la configuración exacta, hashes del dataset y commit de git en `resume/`, permite replicar el entrenamiento y verificar la curva de aprendizaje hasta el paso 2.000.
- Evaluación de checkpoints intermedios: útil para estudiar cómo evoluciona la tasa de éxito entre el paso 2.000 y el 5.053, y detectar mesetas o degradación.
- Baseline para ajustes finos sobre WebShop: sirve como referencia para comparar nuevas estrategias de SFT, filtrado de datos o generación de reflexiones sintéticas.
- Estudio de datos sintéticos: las 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base permiten analizar la calidad y el impacto de datos generados por un world model.
- Docencia y prototipado de agentes: con 3.200 millones de parámetros cabe en GPUs de consumo y permite montar entornos de experimentación con coste reducido, aunque no se recomienda para producción por su estado intermedio de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, 15 pasos, temperatura 0,4) | Success | 4,3 |
| WebShop (mismas condiciones) | Score | 6,3 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar. Los datos de WebShop corresponden al checkpoint del paso 2.000 de 5.053, por lo que no representan el rendimiento final del calendario de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (cuantizaciones no publicadas por el autor, requieren conversión manual).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y superiores; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF) y transformers con LlamaFactory.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053 | 3.212.749.824 | 128.000 (base) / 4.096 (entrenamiento) | WebShop, brazo MemoSim | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente WebShop del proyecto early-experience (osunlp) | no disponible | no disponible | WebShop | no disponible | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.053 (0,40 épocas), por lo que el modelo no ha completado su calendario de entrenamiento y su rendimiento no es el final.
- Métricas bajas: success 4,3 y score 6,3 en WebShop indican un rendimiento limitado incluso para la tarea especializada; no debe interpretarse como un agente de compras listo para uso real.
- Dominio muy restringido: entrenado exclusivamente con datos de WebShop (entorno simulado, 1.000 productos sintéticos); no generaliza a compras reales ni a otros entornos.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo de 3B, puede generar acciones o identificadores de producto inexistentes, especialmente fuera de la distribución de entrenamiento.
- Sesgos: no documentados por el autor; se heredan los del modelo base Llama 3.2 3B Instruct, sin evaluación específica.
- Idiomas: no se documenta evaluación multilingüe; el entrenamiento se realizó presumiblemente en inglés, dado el dataset WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución heredadas de Meta; revisar los términos antes de cualquier despliegue productivo.
- Estado del optimizador no publicado: solo se comparten los pesos, lo que limita la reanudación exacta del entrenamiento desde el checkpoint.
- Sin datos de cuantización oficiales: no se han publicado versiones GGUF, AWQ o GPTQ; cualquier cuantización requiere conversión y validación propias.
- Uso previsto: investigación y reproducibilidad; no apto para producción sin una evaluación adicional y un checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: https://www.llama.com/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
