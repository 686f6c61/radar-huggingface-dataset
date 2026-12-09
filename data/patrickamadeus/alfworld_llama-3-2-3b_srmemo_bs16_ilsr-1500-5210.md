# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5210

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de ALFWorld, un entorno de referencia para agentes que deben resolver tareas domésticas descritas en lenguaje natural mediante comandos textuales. El autor, patrickamadeus, lo publica como parte de un experimento de investigación sobre entrenamiento de agentes con filas de experiencia experta combinadas con filas de reflexión generadas por el propio modelo base. No es un modelo generalista de propósito amplio, sino un artefacto de investigación orientado a evaluar el comportamiento agéntico en un benchmark concreto.

El checkpoint corresponde al paso 1.500 de un calendario de 5.210 pasos, es decir, aproximadamente 0,58 épocas sobre 41.666 filas de entrenamiento (21.335 filas expertas del conjunto `osunlp/early-experience` y 20.331 filas de reflexión generadas por el modelo base). Se trata, por tanto, de un modelo a mitad de entrenamiento, no de un modelo final convergido. La relevancia actual es metodológica: documenta una receta de SFT con datos de reflexión sintéticos y ofrece una métrica de éxito en ALFWorld (78,9 sobre 128 episodios del split visto) que permite reproducir y comparar el enfoque.

Arquitectura transformer decoder-only de 3.212.749.824 parámetros (3B), con licencia Llama 3.2 y pesos en safetensors. El repositorio ocupa 12,9 GB e incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes de dataset y commit de git, lo que facilita la trazabilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (hereda los del modelo base Llama-3.2-3B-Instruct, sin confirmacion explicita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3B parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 16 filas por paso, y cada paso equivale a una actualización del optimizador.

El conjunto de datos de la etapa 1 (`ILSR`) mezcla y baraja dos fuentes: 21.335 filas expertas publicadas en `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`) y 20.331 filas de reflexión escritas por el propio `Llama-3.2-3B-Instruct` base a partir de resultados de MemoSim r2, con un modelo de mundo Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (decisión D-108). El checkpoint publicado es un snapshot en el paso 1.500 de un calendario de 5.210 pasos; el estado del optimizador no se publica, solo los pesos y la configuración en `resume/`.

## Capacidades

- Generación de texto y razonamiento de tipo agéntico en el dominio de ALFWorld (tareas domésticas descritas en lenguaje natural).
- Ejecución de secuencias de acciones textuales multi-paso dentro de entornos tipo TextWorld.
- Aprendizaje por imitación de trayectorias expertas combinado con datos de reflexión autogenerados.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación, código, matemáticas básicas), aunque el ajuste fino puede haber desplazado la distribución hacia el dominio de ALFWorld.
- Soporte de tool calling: no documentado en la información proporcionada.
- Capacidades multilingües: no documentadas específicamente para este checkpoint.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en agentes basados en lenguaje: el modelo sirve como punto de comparación en experimentos de SFT con datos de reflexión frente a SFT solo con expertos, dentro del benchmark ALFWorld.
- Reproducción de experimentos: la carpeta `resume/` con configuración, hashes y commit permite replicar el entrenamiento y verificar la métrica reportada.
- Evaluación de checkpoints intermedios: al ser un snapshot en el paso 1.500 de 5.210, es útil para estudiar la dinámica de aprendizaje a mitad de calendario.
- Estudio de transferencia desde modelos generalistas: permite analizar cuánto del conocimiento de Llama-3.2-3B-Instruct se conserva tras un ajuste fino centrado en un dominio estrecho.
- Generación de trayectorias sintéticas para destilación: el modelo puede emplearse para producir rollouts en ALFWorld que alimenten posteriores etapas de entrenamiento.
- Análisis de fallos en planificación: al estar a mitad de entrenamiento, es adecuado para diagnosticar errores de planificación y compararlos con el modelo final.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de exito | 78,9 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en la actualizacion 1500 de 5210 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 6,5 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o A6000 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB o superiores en bf16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque no se documentan conversiones oficiales a GGUF en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_SRmemo) | 3,21B | no disponible | SFT para agentes en ALFWorld | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (modelo base) | Instrucción generalista | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/early-experience (datos) | no aplica | no aplica | Dataset de experiencia experta para ALFWorld | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de otros checkpoints de la misma familia en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.210, por lo que el modelo no ha completado su calendario de entrenamiento y su rendimiento puede ser inferior al de un modelo final.
- Dominio estrecho: el ajuste fino está orientado a ALFWorld; el rendimiento en tareas generales puede haberse degradado respecto al modelo base.
- Sesgos: no documentados por el autor; hereda los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinación: presente, especialmente en la generación de acciones no válidas dentro del entorno.
- Limitaciones de contexto e idioma: no documentadas para este checkpoint; el entrenamiento usó 4.096 tokens como longitud máxima.
- Licencia: Llama 3.2, con las restricciones de uso comercial y de atribución que impone dicha licencia.
- Trazabilidad: el estado del optimizador no se publica, solo los pesos y la configuración en `resume/`, lo que limita la reanudación exacta del entrenamiento.
- Uso en producción: no recomendado como modelo generalista; su valor es principalmente de investigación y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5210
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia experta: https://huggingface.co/datasets/osunlp/early-experience
