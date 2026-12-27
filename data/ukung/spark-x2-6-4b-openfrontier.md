# ukung/Spark-X2.6-4B-OpenFrontier

## Resumen
Spark-X2.6-4B-OpenFrontier es un modelo de generacion de texto de 4.112.079.360 parametros derivado de XHToken/Spark-X2.6-4B, un modelo base con arquitectura propia denominada spark2_5. Lo publica el usuario ukung y consiste en un merge completo en precision 16 bits de un adaptador LoRA entrenado sobre el conjunto de datos aimar00/OpenFrontier-10K. El resultado es un modelo auto-contenido que no requiere adaptadores adicionales y se carga directamente con la libreria transformers.

El modelo se ha afinado mediante SFT (supervised fine-tuning) con LoRA de rango 16 durante 300 pasos, con una perdida que descendio de 1,63 a 0,895. Esta orientado a tareas de razonamiento y generacion conversacional, con soporte declarado para ingles e indonesio. Su licencia apache-2.0 y su tamano de 4B lo situan en el segmento de modelos pequeños que pueden ejecutarse en GPU de consumo si se evita la cuantizacion de 4 bits, que segun el autor rompe la atencion de spark2_5.

Es relevante ahora porque muestra un flujo de trabajo reproducible de ajuste y merge de un modelo base con arquitectura personalizada (requiere trust_remote_code), y porque documenta limitaciones concretas de la arquitectura y de la configuracion de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spark2_5 (transformer con implementacion custom; requiere trust_remote_code) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens (longitud maxima usada en el entrenamiento del dataset) |
| Tipos de cuantizacion | fp16 (merge 16-bit); cuantizacion 4-bit desaconsejada (NF4 rompe la atencion) |
| Idiomas soportados | ingles (en), indonesio (id) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 8,23 GB en fp16) |

## Arquitectura y entrenamiento
La arquitectura es spark2_5, una implementacion personalizada que exige cargar el modelo con trust_remote_code=True. El modelo base es XHToken/Spark-X2.6-4B. Sobre el se ha entrenado un adaptador LoRA de rango 16 (r=16) durante 300 pasos, seguido de un merge completo en 16 bits a los pesos base, generando este repositorio listo para usuario final.

El dataset de entrenamiento es aimar00/OpenFrontier-10K, con un maximo de 2048 tokens por muestra y 4.528 filas efectivas. El ajuste fue de tipo SFT (supervised fine-tuning) en formato conversacional. La perdida de entrenamiento paso de 1,63 a 0,895. No hay evidencia en la informacion disponible de fases de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la composicion del dataset mas alla del nombre y volumen.

## Capacidades
- Generacion de texto y fines conversacionales en formato chat.
- Orientado a tareas de razonamiento (tag reasoning) y ajuste supervisado (tag sft).
- Soporte bilingue declarado (ingles e indonesio).
- Los tags incluyen merged, lo que indica que el modelo esta integrado y listo para inferencia directa sin adaptador.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- No se declara soporte de codigo o matematicas como capacidades especificas.

## Casos de uso
- Prototipado conversacional local: el modelo se puede cargar con transformers o Unsloth en una GPU de consumo (evitando 4 bits) para pruebas de generacion de texto sin depender de APIs.
- Evaluacion de modelos base con arquitectura custom: util para desarrolladores que quieran probar la arquitectura spark2_5 y el flujo de merge de LoRA a 16 bits.
- Generacion en idioma indonesio: el modelo declara soporte de indonesio, lo que lo hace adecuado para pruebas de generacion y chat en ese idioma combinado con ingles.
- Base para reajuste (fine-tuning) posterior: al ser un merge completo en fp16, puede servir como punto de partida para nuevos SFT con LoRA sin partir del base original.
- Pruebas de razonamiento dialogo: con contexto de 2048 tokens, adecuado para conversaciones cortas y cadenas de razonamiento breves.
- Documentacion de pipelines de SFT: el repositorio documenta bug de top_k=-1 y la incompatibilidad de NF4, por lo que sirve como ejemplo practico de ajustes de configuracion en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en fp16, aproximadamente 8,23 GB de pesos, mas overhead de activaciones y KV cache; se estima en torno a 10-12 GB para inferencia con contexto de 2048.
- GPU recomendadas: no se especifican en la informacion; por tamano, encaja en GPUs de 16 GB o superiores (por ejemplo RTX 4080/4090, A10, L4). En GPUs de 24 GB (RTX 4090) queda holgado.
- GPU de consumo: si, en GPUs de 16 GB o mas siempre que se use fp16; la cuantizacion 4-bit NF4 esta desaconsejada segun el autor.
- Opciones de despliegue: transformers con trust_remote_code=True y Unsloth (FastModel). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible. Requiere ajustar GenerationConfig (top_k=50, top_p=0.9, temperature=0.7) porque el generation_config.json base trae top_k=-1 que transformers rechaza.

## Comparativa con modelos similares
No hay modelos comparables identificados en la informacion proporcionada aparte del modelo base XHToken/Spark-X2.6-4B y el adaptador LoRA ukung/Spark-X2.6-4B-OpenFrontier-lora.

| Modelo | Parametros | Contexto | Licencia | Idioma | Estado |
|---|---|---|---|---|---|
| ukung/Spark-X2.6-4B-OpenFrontier | 4,11B | 2048 | apache-2.0 | en, id | merge fp16 listo para uso |
| XHToken/Spark-X2.6-4B | 4,11B | no disponible | no disponible | no disponible | modelo base |
| ukung/Spark-X2.6-4B-OpenFrontier-lora | no disponible | 2048 | apache-2.0 | en, id | adaptador LoRA |

## Limitaciones y advertencias
- Requiere trust_remote_code=True: la arquitectura spark2_5 es custom, por lo que importa codigo remoto en la carga.
- Cuantizacion 4-bit no recomendada: el autor indica que NF4 rompe la atencion de spark2_5.
- Bug de configuracion en generation_config.json: top_k=-1 provoca rechazo en transformers; hay que sobrescribirlo.
- Contexto limitado a 2048 tokens: no apto para tareas de contexto largo.
- Cobertura de idiomas limitada a ingles e indonesio; no se declara castellano.
- Dataset de ajuste pequeno (4.528 filas) y de un solo origen: riesgo de sobreajuste y sesgos heredados del dataset aimar00/OpenFrontier-10K, cuya composicion no se detalla.
- Riesgo de alucinacion presente como en cualquier modelo de 4B; no se han publicado evaluaciones de seguridad ni de sesgo.
- Licencia apache-2.0 permite uso comercial, pero la carga de codigo remoto exige revisar el codigo de la arquitectura spark2_5 antes de desplegar en produccion.
- Sin resultados de benchmarks, no es posible comparar rendimiento con otros modelos de la misma talla.

## Enlaces
- Hugging Face: https://huggingface.co/ukung/Spark-X2.6-4B-OpenFrontier
- Adaptador LoRA: https://huggingface.co/ukung/Spark-X2.6-4B-OpenFrontier-lora
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset: aimar00/OpenFrontier-10K (no se ha proporcionado URL directa en la informacion disponible)
