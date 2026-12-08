# Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF

## Resumen

Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF es una cuantizacion en formato GGUF del modelo Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc, una version "decensored" (abliterated) del modelo Qwen3.5-2B de Alibaba, generada con la herramienta Heretic v2.1.0. El autor, Peymandc, publica esta variante con el objetivo de reducir el numero de rechazos del modelo original manteniendo el comportamiento lo mas cercano posible al de referencia. Segun la model card, Heretic redujo los rechazos de 97/100 a 4/100 con una divergencia KL de solo 0,0136.

El modelo es un vision-language model (pipeline image-text-to-text) con 1.881.825.088 parametros totales, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion local. Incluye un proyector de vision (mmproj) que permite el procesamiento de imagenes ademas de texto, y se distribuye en cuantizaciones BF16, Q8_0, Q6_K y Q4_K_M para adaptarse a distintos presupuestos de memoria.

Es relevante ahora porque combina tres tendencias: modelos multimodales de tamano reducido que caben en hardware de consumo, el creciente ecosistema de variantes abliterated para aplicaciones que requieren menos restricciones de contenido, y el formato GGUF con soporte directo en llama.cpp, LM Studio y Ollama, lo que simplifica el despliegue local sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (vision-language model, base Qwen3.5) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que procesa texto e imagenes mediante un proyector de vision separado (mmproj). La variante aqui descrita no reentrena el modelo desde cero: aplica una tecnica de abliteration con Heretic v2.1.0, que modifica los pesos para eliminar la direccion de rechazo en el espacio de activaciones. Segun la model card, se empleo Arbitrary-Rank Ablation (ARA) y se midio el resultado con una divergencia KL de 0,0136 respecto al original, lo que indica que el comportamiento general se mantiene muy proximo al modelo de referencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la informacion proporcionada. La model card menciona que los parametros de muestreo recomendados son los que el equipo de Qwen publico para el Qwen3.5-2B original y que no se han ajustado de forma independiente para esta variante. El modelo soporta modo thinking y modo no-thinking, con ajustes de muestreo distintos para cada uno y para uso con o sin vision.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj incluido en el repositorio.
- Modo thinking y modo no-thinking, con parametros de muestreo diferenciados.
- Razonamiento y codigo (heredados del modelo base Qwen3.5-2B, aunque no se detallan evaluaciones especificas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Reduccion de rechazos: 4/100 frente a 97/100 del original segun la evaluacion de Heretic (solo prompts de texto).

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en llama.cpp u Ollama con cuantizacion Q6_K (1,56 GB) y gestionar conversaciones multi-turno en hardware de consumo, lo que lo hace adecuado para prototipos de chatbots sin dependencia de la nube.
- Descripcion y analisis de imagenes en local: con el mmproj BF16 (671 MB) y llama-mtmd-cli, permite enviar fotos y obtener descripciones o respuestas sobre su contenido sin enviar datos a terceros.
- Procesamiento de documentos con contexto largo: su ventana nativa de 262.144 tokens permite ingerir documentos extensos, aunque en la practica el contexto se limitara segun la memoria disponible (los ejemplos de la model card usan 8.192 tokens).
- Aplicaciones que requieren baja tasa de rechazo: al reducir los rechazos de 97/100 a 4/100, es util para tareas creativas, roleplay o generacion de contenido donde el modelo original se negaria con frecuencia, manteniendo una divergencia KL baja respecto al comportamiento base.
- Despliegue en movil o dispositivos de baja memoria: la cuantizacion Q4_K_M (1,29 GB) esta pensada explicitamente para telefonos y equipos con poca RAM, lo que permite inferencia local en el borde.
- Servidor compatible con OpenAI: mediante llama-server con --jinja se puede exponer una API compatible con OpenAI en el puerto 8080, integrable en pipelines existentes que ya consuman ese formato.
- Experimentacion con tecnicas de abliteration: util para investigadores que quieran comparar el comportamiento del modelo original frente a la variante Heretic con la misma arquitectura y pesos de vision.

## Benchmarks y rendimiento

La model card solo publica las metricas de la evaluacion de Heretic sobre prompts de texto (no cubre comportamiento con imagenes):

| Metrica | Este modelo | Modelo original (Qwen3.5-2B) |
|---|---|---|
| Rechazos (menor es mejor) | 4/100 (4%) | 97/100 (97%) |
| Divergencia KL (menor es mejor) | 0,0136 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): BF16 ~3,78 GB; Q8_0 ~2,01 GB; Q6_K ~1,56 GB; Q4_K_M ~1,29 GB. El proyector de vision anade ~671 MB si se usa entrada de imagen.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y similares; tambien en Apple Silicon y CPU.
- Cabe en GPU de consumo: si, en todas las cuantizaciones; Q4_K_M esta pensado para telefonos y dispositivos de baja memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama-mtmd-cli), Ollama (ollama run hf.co/...), LM Studio y otras aplicaciones compatibles con GGUF. Se requiere una build reciente de llama.cpp con soporte para Qwen3.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF (este) | 1,88 B | 262.144 | Apache 2.0 | GGUF | Vision + texto, abliterated, rechazos 4/100 |
| Qwen3.5-2B (original) | 1,88 B | 262.144 | Apache 2.0 | safetensors | Vision + texto, rechazos 97/100 |
| Qwen3.5-0.8B-Heretic-Uncensored-GGUF (Peymandc) | no disponible | no disponible | no disponible | GGUF | Variante menor del mismo autor, vision-language |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones con requisitos estrictos de moderacion sin capas adicionales de filtrado.
- La evaluacion de Heretic solo cubre prompts de texto; el comportamiento con imagenes no esta caracterizado y podria diferir del medido.
- La divergencia KL de 0,0136 indica cercania al original, pero no garantiza ausencia de degradacion en tareas especificas; las cuantizaciones pueden desviarse ligeramente de las metricas del BF16.
- Los parametros de muestreo recomendados son los del Qwen3.5-2B original y no se han ajustado para esta variante.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos en la documentacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado por una variante sin censura.
- El contexto nativo es de 262.144 tokens, pero en la practica se limita por la memoria del hardware; los ejemplos de la model card usan 8.192 tokens.
- Se requiere una build reciente de llama.cpp con soporte Qwen3.5; versiones antiguas pueden no cargar el modelo correctamente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Modelo base (safetensors): https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Heretic: https://heretic-project.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
- Referencia externa (variante 0.8B del mismo autor): https://corehu.com/run/peymandc--qwen3.5-0.8b-heretic-uncensored-gguf?lang=zh
