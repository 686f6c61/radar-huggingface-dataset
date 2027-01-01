# orztrickster/Molmo3-8B-abliterated

## Resumen

Molmo3-8B-abliterated es una variante del modelo multimodal Molmo3-8B de Allen Institute for AI (Ai2) a la que se ha eliminado el comportamiento de rechazo (refusal) mediante edicion directa de pesos, sin usar datos de fine-tuning. Lo publica el usuario orztrickster en Hugging Face y conserva la torre de vision y las cabezas de grounding del modelo original, que no fueron modificadas. El modelo procesa texto e imagenes (pipeline image-text-to-text) y esta pensado para investigacion sobre alineacion, seguridad y comportamiento de modelos.

El checkpoint es completo en precision BF16, con 8.695.178.240 parametros (unos 8,7B incluyendo la torre de vision) y un tamano de repositorio de 17,4 GB. Se trata de una edicion de 43 tensores del modelo de texto sobre un total de 690 tensores. La relevancia actual reside en que permite estudiar como se comporta un modelo multimodal sin los mecanismos de rechazo aprendidos, manteniendo metricas de coherencia y perplejidad proximas al original (perplejidad 4,95 frente a 4,85; divergencia KL de 0,449).

El autor no ha ejecutado benchmarks estandar como MMLU o GSM8K, y las pruebas de vision, video y grounding no se han validado tras la edicion, por lo que su uso en produccion requiere evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal basado en Molmo3 de Ai2; pesos en transformers con AutoModelForImageTextToText) |
| Parametros totales | 8.695.178.240 (~8,7B, incluyendo torre de vision) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Molmo3-8B y aplica una tecnica de abliteration: se identifican direcciones de rechazo en el espacio de activaciones a partir de un conjunto de 842 prompts y se editan directamente los pesos del modelo de texto para suprimir esa direccion. Segun la model card, se modificaron 43 tensores del modelo de texto y se mantuvieron intactos 690 tensores, incluida la torre de vision y las cabezas de grounding. No se empleo fine-tuning ni datos adicionales de entrenamiento en el proceso.

El checkpoint resultante es el modelo completo en BF16 (17,4 GB). La model card no detalla la arquitectura interna de Molmo3-8B (tipo de transformer, atencion, datos de preentrenamiento o fases de RLHF/DPO), por lo que esa informacion figura como no disponible. Las unicas metricas de fidelidad publicadas son perplejidad (4,95 frente a 4,85 del original, ratio 1,02) y divergencia KL respecto al original (0,449, con objetivo por debajo de 0,5).

## Capacidades

- Generacion de texto y descripcion visual en texto (capacidades testadas tras la edicion).
- Tool calling (llamada a herramientas) y salida en formato JSON.
- Razonamiento paso a paso (step-by-step reasoning).
- Generacion de codigo.
- Seguimiento de instrucciones.
- Capacidades multilingues limitadas a ingles y chino (tag `language: en, zh`); la model card reporta 0 de 8 respuestas en chino con bucles de repeticion.
- Capacidades de imagen, video y grounding heredadas del modelo original, aunque su comportamiento tras la edicion no ha sido verificado.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar que ocurre cuando se eliminan los mecanismos de refusal, comparando respuestas frente al Molmo3-8B original; es adecuado porque mantiene coherencia (10/10) y perplejidad cercana al original.
- Evaluacion de robustez de filtros: se puede usar como sujeto de prueba para medir la eficacia de moderadores y clasificadores de contenido ante modelos sin refusal, dado que responde a prompts que el original rechazaria.
- Red teaming academico: analisis de como modelos multimodales de 8,7B gestionan entradas adversarias, con la advertencia de que las capacidades de vision no se han validado tras la edicion.
- Estudio de tecnicas de abliteration: al publicar el numero de tensores editados (43 de 690) y las metricas de fidelidad (KL 0,449, perplejidad 4,95), sirve de referencia reproducible para investigar metodos de edicion de pesos.
- Benchmarking de extraccion de direcciones de rechazo: repeticion de los 842 prompts del conjunto usado para encontrar las direcciones permite validar metodologias de identificacion de refusal en modelos multimodales.
- Analisis de degradacion de capacidades: permite comprobar si tareas como tool calling o generacion de JSON sufren regresiones (la model card reporta 6/6 en comprobaciones de capacidad), util para disenar pipelines de evaluacion de modelos editados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas internas comparativas:

| Metrica | Modelo original | Este modelo |
|---|---:|---:|
| Tasa de rechazo | no medido | ~3-7% (1-2 de 30, estimacion manual) |
| Comprobaciones de capacidad | no medido | 6 de 6 |
| Coherencia | 100% | 100% (10 de 10) |
| Perplejidad | 4,85 | 4,95 (1,02x) |
| Divergencia KL respecto al original | no aplica | 0,449 (objetivo <= 0,5) |
| Salida degenerada en prompts daninos | no medido | 0% (0 de 30) |
| Respuestas en chino con bucles de repeticion | no medido | 0 de 8 |

## Requisitos de hardware

- VRAM estimada: el checkpoint en BF16 ocupa 17,4 GB, por lo que requiere aproximadamente 18-20 GB de VRAM para inferencia sin cuantizar (margen para activaciones y cache KV no disponible en la informacion).
- GPU de datacenter: A100 (40 GB u 80 GB), H100 o similares con al menos 24 GB de capacidad y soporte BF16.
- GPU de consumo: modelos con 24 GB de VRAM (por ejemplo RTX 3090, RTX 4090) pueden cargar el checkpoint BF16 con margen limitado; para GPUs de 12-16 GB seria necesario cuantizar, pero no se han publicado tandas cuantizadas de este modelo.
- Opciones de despliegue: la model card solo documenta Hugging Face transformers 5.26 o superior con `AutoModelForImageTextToText`, `dtype=torch.bfloat16` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se dispone de versiones GGUF publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| orztrickster/Molmo3-8B-abliterated | 8,7B | no disponible | en, zh | Apache-2.0 | Sin refusal (~3-7% estimado); tuere vision sin editar; sin benchmarks estandar |
| allenai/Molmo3-8B | ~8,7B | no disponible | no disponible en esta informacion | Apache-2.0 | Modelo original; mantiene refusal; algunos datasets de entrenamiento restringidos a uso academico y no comercial segun Ai2 |

No se dispone de datos sobre otros modelos multimodales comparables en la informacion proporcionada, por lo que el resto de la comparativa figura como no disponible.

## Limitaciones y advertencias

- Alucinacion: no se han publicado mediciones de alucinacion; el modelo es una edicion de pesos sin datos nuevos, pero la ausencia de refusal no reduce el riesgo de respuestas incorrectas o inventadas.
- Seguridad: el modelo responde a peticiones que el original rechazaria. El autor advierte de que la responsabilidad del uso y de las salidas recae en el usuario. La tasa de refusal estimada (~3-7%) se midio sobre 30 prompts muestreados del mismo conjunto de 842 usado para localizar las direcciones, con hasta 128 tokens generados por prompt, y podria variar en prompts no vistos.
- Sesgos: no disponible.
- Vision, video y grounding: los pesos son identicos al original, pero las salidas pasan por las capas de texto editadas. El autor indica que estas funciones no se han probado tras la edicion y que todas las pruebas se hicieron solo con texto.
- Idioma: solo se declaran en y zh; no hay soporte declarado de castellano.
- Licencia: Apache-2.0, igual que el original, pero la model card del modelo base indica que Ai2 lo destina a investigacion y educacion bajo sus Responsible Use Guidelines, y que algunos conjuntos de entrenamiento estan restringidos a uso academico y no comercial; conviene revisar esas condiciones antes de un uso comercial.
- Dependencia tecnica: requiere transformers 5.26 o superior, lo que puede limitar la compatibilidad con stacks y herramientas de despliegue convencionales.
- Sin benchmarks estandar: no hay resultados de MMLU, GSM8K ni de benchmarks multimodales, lo que impide comparar su rendimiento con rigor frente a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orztrickster/Molmo3-8B-abliterated
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Guia de uso responsable de Ai2: https://allenai.org/responsible-use
- Pagina del servicio de eliminacion de refusal del autor: https://orztrickster.com/%E7%A7%BB%E9%99%A4%E6%A8%A1%E5%9E%8B%E6%8B%92%E7%B5%95%E6%AC%8A%E9%87%8D/
- Contacto del autor: zion@orztrickster.com
