# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976

## Resumen

`webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976` es un checkpoint de ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. El modelo está especializado en la tarea WebShop, un entorno de compra en línea simulado en el que un agente debe navegar por un catálogo de productos y ejecutar acciones para completar objetivos sintéticos. El checkpoint corresponde al paso 6.000 de un plan de entrenamiento de 9.976 pasos, entrenado sobre 15.678 filas expertas del conjunto Early Experience de WebShop.

El interés de esta publicación es de investigación: se trata de un artefacto de reproducibilidad de un experimento de aprendizaje por imitación (IL) a largo plazo sobre un modelo pequeño de 3,6 mil millones de parámetros. No es un modelo de propósito general ni una versión oficial de Meta; es un snapshot intermedio de un pipeline experimental concreto, con hiperparámetros y configuración documentados en el repositorio del autor.

La relevancia práctica es limitada fuera de ese contexto experimental: el modelo solo ha visto datos de una única tarea de agente y su rendimiento declarado en WebShop es de 34,4 de éxito y 57,9 de puntuación sobre 256 episodios de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado con SFT completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 6.000 de 9.976 (snapshot intermedio) |
| Dataset de entrenamiento | 15.678 filas expertas de osunlp/early-experience (webshop/expert_sft.jsonl) |
| Descargas / likes | 27 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 B de parámetros con atención causal estándar y RoPE. Sobre esa base se aplica un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso.

El entrenamiento consume 15.678 filas expertas del conjunto Early Experience de WebShop, lo que a 4 filas por paso y 9.976 pasos programados equivale a aproximadamente 1,53 épocas sobre ese conjunto. El checkpoint publicado es un snapshot tomado en el paso 6.000, es decir, antes de completar el plan; el estado del optimizador no se publica, solo los pesos. El repositorio incluye una carpeta `resume/` con la configuración exacta, hashes del dataset y el commit de git del experimento. No se documenta ningún uso de RLHF, DPO ni decodificación especulativa.

La innovación técnica no está en la arquitectura, que es la estándar de Llama 3.2, sino en el protocolo experimental: el nombre del modelo codifica benchmark, modelo base, brazo experimental (`ILlong`), batch y la etapa de entrenamiento (`IL.6000.9976`), lo que permite rastrear el checkpoint dentro de una campaña de reproducción concreta.

## Capacidades

- Generación de texto autoregresiva en el estilo del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: selección de productos, navegación por el catálogo y acciones de compra guiadas por objetivos sintéticos.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos, según la configuración de evaluación declarada.
- Capacidad de seguir instrucciones heredada del modelo base Instruct, aunque degradada por el ajuste específico a WebShop.
- Soporte multilingüe: no disponible de forma explícita; se hereda lo que tenga el modelo base, pero no hay evaluación ni documentación al respecto.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint sirve como referencia reproducible de un punto intermedio de entrenamiento (paso 6.000 de 9.976) para estudiar curvas de aprendizaje en WebShop comparando snapshots.
- Evaluación de agentes de compra simulada: se puede cargar el modelo en el entorno WebShop de verl-agent y reproducir la métrica declarada (34,4 de éxito, 57,9 de puntuación) con 256 episodios, semillas 1000+ y temperatura 0,4.
- Línea base en experimentos de agentes de navegación web: al ser un fine-tune de un modelo de 3,6 B, es un punto de comparación barato frente a modelos más grandes en tareas de decisión secuencial.
- Estudio de sobreajuste y olvido catastrófico: al ser un full fine-tune sobre un dominio muy estrecho, permite medir cuánta capacidad general del modelo base se pierde tras 6.000 pasos de SFT específico.
- Reproducción de pipelines de entrenamiento con LlamaFactory: la configuración publicada (lr 1e-5, bf16, paged AdamW 8-bit, max length 4.096) sirve como plantilla para reproducir el experimento en otras GPUs.
- Docencia y demostraciones de agentes LLM en entornos simulados: el tamaño reducido (3,6 B) permite ejecutar el modelo en una GPU de consumo y mostrar el ciclo completo de un agente de compra sin infraestructura grande.
- Auditoría de artefactos de investigación: el nombre codificado y la carpeta `resume/` facilitan verificar la procedencia del checkpoint en revisiones de reproducibilidad.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los de WebShop, evaluados sobre 256 episodios con la validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos y temperatura 0,4:

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Tasa de exito | 34,4 |
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Puntuacion | 57,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (3,6 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque la model card no documenta cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con 8-16 GB de VRAM es suficiente; cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o A100/H100 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en bf16/fp16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: al ser pesos safetensors de Llama 3.2, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión), aunque no hay artefactos GGUF publicados en el repositorio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976 | 3,6 B | 4.096 tokens (entrenamiento) | Agente WebShop (IL) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 tokens (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, modelo oficial |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Propósito general, instrucciones | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Propósito general, instrucciones | Apache 2.0 | Hugging Face |

El checkpoint aquí descrito comparte arquitectura y licencia con Llama 3.2 3B Instruct, pero difiere en contexto efectivo (4.096 frente a 128.000 tokens) y en especialización: es un agente de dominio estrecho, no un modelo de propósito general. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y la ausencia de evaluación general en este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Llama 3.2, arrastra los sesgos de su corpus de entrenamiento, agravados por un ajuste fino sobre un único dominio.
- Riesgo de alucinación: alto fuera de WebShop; el modelo ha sido ajustado exclusivamente sobre filas expertas de una tarea de compra simulada y no se ha evaluado su comportamiento general.
- Limitaciones de contexto: el entrenamiento usa 4.096 tokens como máximo; aunque el modelo base soporta 128.000, no hay garantía de que el fine-tune preserve ese comportamiento.
- Limitaciones de idioma: no documentadas; la evaluación solo cubre WebShop en inglés.
- Restricciones de licencia: licencia llama3.2, con las condiciones de uso de la licencia comunitaria de Llama 3.2, que incluyen política de uso aceptable y requisitos de atribución; el uso comercial está sujeto a esas condiciones.
- Caveat de producción: es un snapshot intermedio (paso 6.000 de 9.976), no un modelo final; no se publica el estado del optimizador, solo los pesos.
- Caveat de reproducibilidad: el rendimiento declarado (34,4 de éxito, 57,9 de puntuación) depende de la configuración de evaluación de verl-agent (256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4); cambios en esa configuración pueden alterar los resultados.
- Uso responsable: no debe desplegarse como asistente general ni como agente de compra real sin evaluación adicional; su dominio de entrenamiento es un simulador.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Entorno de evaluación verl-agent: no disponible como enlace directo en la información proporcionada.
