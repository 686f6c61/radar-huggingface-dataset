# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus dentro del proyecto de investigación github.com/patrickamadeus/imagined-experience. El modelo está especializado en la resolución de tareas de compra online en el entorno WebShop, un benchmark que simula la navegación por un catálogo de productos y la ejecución de compras guiadas por objetivos sintéticos. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a agentes que operan en entornos web estructurados.

El nombre del repositorio codifica toda la genealogía del entrenamiento: benchmark (webshop), modelo base (Llama-3.2-3B), brazo experimental (MemoSimInv), tamaño de batch (bs4) y estado del checkpoint (paso 2.500 de una agenda de 5.062 pasos). Esto indica que los pesos publicados son una instantánea intermedia, no un modelo final convergido: representan aproximadamente 0,49 épocas sobre un conjunto de 20.246 filas.

La relevancia de este modelo es acotada y fundamentalmente metodológica. Su interés radica en documentar un experimento de ajuste fino con datos expertos más filas de reflexión generadas por un modelo del mundo (Qwen3.8-27B-FP8), y en publicar los pesos intermedios junto con las métricas de éxito en WebShop. Para desarrolladores que buscan un modelo de chat o de código, este checkpoint no es adecuado; para investigadores en agentes y aprendizaje por imitación, sí resulta un artefacto reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 (dato real de safetensors) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó max length 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del base, sin evaluación publicada) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tipo de ajuste | full fine-tune (LlamaFactory SFT) |
| Checkpoint | paso 2.500 de 5.062 (0,49 épocas) |
| Tamaño del repo | 12,9 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de 3.212.749.824 parámetros. El ajuste se realizó con LlamaFactory en modo SFT y full fine-tune, sin LoRA ni adaptadores, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento de la primera etapa (ILSR) combinan 15.678 filas expertas publicadas en osunlp/early-experience (webshop/expert_sft.jsonl) con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, usando a Qwen3.8-27B como modelo del mundo. Las alternativas inválidas se representaron como la página sin cambios (MEMOSIM_INVALID=unchanged, decisión D-125) y se filtraron con el modelo base (decisiones D-108 y D-122). El total asciende a 20.246 filas mezcladas y barajadas. El batch efectivo es de 4 filas por paso, y el paso 2.500 corresponde a 0,49 épocas. No se documenta RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del base Llama-3.2-3B-Instruct.
- Ejecución de tareas de compra online en el entorno WebShop: selección de productos, navegación por categorías y finalización de compra guiada por objetivo.
- Seguimiento de instrucciones multi-paso en episodios de hasta 15 pasos de interacción con el entorno.
- Formato de conversación instruct (heredado del base), con soporte de etiquetas think según la model card del modelo original.
- Capacidades multilingües: no evaluadas en este checkpoint; se asume el perfil del base, pero no hay datos publicados.
- Tool calling y function calling: no documentado para este ajuste.
- Capacidades de agente multi-paso: sí, específicamente en el dominio WebShop, no en dominios generales.
- Visión y audio: no soportados.

## Casos de uso

- Investigación en agentes web: reproducir los experimentos del proyecto imagined-experience usando este checkpoint como referencia intermedia para comparar curvas de aprendizaje en WebShop.
- Evaluación de aprendizaje por imitación con datos de reflexión: analizar cómo influyen las 4.568 filas de reflexión generadas por Qwen3.8-27B en el éxito de la política comparado con el base sin ajustar.
- Baseline para ablaciones: servir como punto de comparación frente a otros brazos del mismo proyecto (por ejemplo, variantes sin MemoSim o con otros filtros de datos).
- Estudio de checkpoints intermedios: analizar el comportamiento en el paso 2.500 frente al modelo final de 5.062 pasos para entender la dinámica de convergencia en tareas de agente.
- Generación de trayectorias sintéticas: usar el modelo para producir episodios de compra que alimenten pipelines de datos para otros agentes o para evaluación offline.
- Docencia y divulgación: ilustrar un caso completo de ajuste fino con datos expertos y de reflexión en un entorno controlado y reproducible, dado que el repo incluye hashes de dataset y commit de git en `resume/`.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Configuración |
|---|---|---|---|
| WebShop | Tasa de éxito | 27,3 | 256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 51,2 | Misma configuración |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparación numérica con el modelo base ni con otros brazos del proyecto en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para secuencias de contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, unos 2 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores en bf16; en RTX 3060 8 GB o RTX 4060 8 GB conviene cuantizar a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21 B | no disponible (entrenado a 4.096) | Agente WebShop | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (según model card oficial) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/early-experience (datos) | no aplica | no aplica | Dataset de experiencia temprana para agentes | según repo | Hugging Face |

No se dispone de datos de rendimiento comparables entre este checkpoint y el modelo base en WebShop dentro de la información proporcionada, por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.062, es decir, 0,49 épocas; no es un modelo convergido ni el resultado final del experimento.
- Dominio muy restringido: el ajuste está orientado exclusivamente a WebShop; el rendimiento en tareas generales de chat, código o razonamiento puede degradarse respecto al base.
- Sin evaluación de sesgos ni de alucinación: no se han publicado análisis de seguridad, sesgo o robustez para este checkpoint.
- Idiomas: no hay evaluación multilingüe publicada; el comportamiento fuera del inglés es incierto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Sin datos de cuantización publicados: no se han validado versiones GGUF ni cuantizaciones de 4 u 8 bits, por lo que la degradación en esos formatos es desconocida.
- Reproducibilidad parcial: el estado del optimizador no se publica (queda en la máquina de entrenamiento); solo se incluyen configuración, hashes de dataset y commit en `resume/`.
- Uso previsto: investigación y reproducción experimental; no recomendado como modelo de producción para atención al cliente ni aplicaciones generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
- Convención de nombres y campos de subida: HF_UPLOAD.md en el repositorio del proyecto
- Documentación de diseño y decisiones: report/DESIGN.md y report/DECISIONS.md en el repositorio del proyecto
