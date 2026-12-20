# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo original es un transformer de tipo MoE (arquitectura `nemotron_h`) con 30.000 millones de parametros totales y 3.000 millones activos por token, disenado por NVIDIA para generacion de texto y conversacion.

La relevancia de esta variante concreta es que permite ejecutar un modelo de 30B en Macs con memoria unificada de 48 GB o superior, manteniendo una fidelidad alta respecto al BF16 de referencia: la model card reporta una divergencia KL media de 0,004752 y un 97,17% de acuerdo top-1 en WikiText-2. El repositorio ocupa 33,56 GB y la cuantizacion usa affine de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16.

Se trata de un modelo derivado y cuantizado, no de un entrenamiento nuevo: no se han publicado datos de licencia especificos mas alla de `other`, ni de idiomas, ni de benchmarks de tareas (solo metricas de fidelidad de cuantizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`nemotron_h`) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | Hasta 32K tokens en Mac con 64 GB o mas; 8K en Mac con 48 GB (segun la model card) |
| Tipos de cuantizacion | 8-bit affine, grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado en los tags como `nemotron_h`, con 30B de parametros totales y 3B activos por token. Esta variante es una cuantizacion post-entrenamiento del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revision `a9904d24`), realizada por Xylolabs con cuantizacion affine de 8 bits y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. La model card de esta variante solo documenta el proceso de cuantizacion y su evaluacion de fidelidad frente al BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y prosa reservada), sin detalles adicionales de innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: capacidades esperables del modelo base, aunque no documentadas en la model card de esta variante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es exclusivamente de texto.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 64 GB de memoria unificada, sin depender de la nube, usando `mlx_lm.generate` o `mlx_lm.server`.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran validar prompts y flujos conversacionales en un MacBook Pro o Mac Studio antes de desplegar en infraestructura GPU, aprovechando que la cuantizacion 8-bit conserva un 97% de acuerdo top-1 con el BF16.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse integramente en local via MLX, es adecuado para procesar documentos sensibles que no pueden salir del dispositivo.
- Evaluacion de calidad de cuantizaciones: el par 8-bit/4-bit de Xylolabs y las metricas KL publicadas sirven como referencia para equipos que comparan tecnicas de cuantizacion sobre modelos MoE.
- Servidor de inferencia local para equipos pequenos: con `mlx_lm.server` se puede exponer una API compatible con OpenAI en una Mac Studio de 128 GB o 256 GB para uso interno de un equipo de desarrollo.
- Razonamiento y generacion de codigo asistida: al ser un MoE de 3B activos, ofrece latencia reducida por token en comparacion con modelos densos de 30B, lo que lo hace util para autocompletado y generacion de codigo interactiva en local (capacidad no verificada en la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 33,56 GB | 0,004752 | 97,17% | 0,005568 | 97,06% |
| Xylolabs MLX 4-bit (OBS) | 18,87 GB | 0,019470 | 94,25% | 0,019010 | 94,65% |

## Requisitos de hardware

- Memoria unificada estimada: 33,56 GB de pesos; la model card indica que cabe en 48 GB (contexto 8K) y en 64 GB o mas (contexto 32K).
- Equipos recomendados segun la model card: MacBook Pro o Mac mini con 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB.
- GPU consumer NVIDIA: no aplica directamente; el formato MLX esta pensado para Apple Silicon. Para GPU NVIDIA habria que usar el modelo base BF16 o generar una cuantizacion GGUF/AWQ propia.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` (libreria ml-explore/mlx-lm); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Xylolabs MLX 8-bit) | 30B totales / 3B activos | 8K-32K segun memoria | MLX safetensors, Apple Silicon | other | 33,56 GB; KL 0,004752 en WikiText-2 |
| Xylolabs MLX 4-bit (OBS) | 30B totales / 3B activos | no disponible | MLX safetensors, Apple Silicon | other | 18,87 GB; KL 0,019470 en WikiText-2 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | safetensors BF16 | no disponible | Modelo base de referencia; requiere mas memoria |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos concretos en la informacion disponible; es necesario revisar la licencia del modelo base de NVIDIA antes de cualquier uso comercial.
- La cuantizacion 8-bit introduce una divergencia pequena pero no nula respecto al BF16 (KL 0,004752; 2,83% de desacuerdo top-1 en WikiText-2), que puede amplificarse en tareas sensibles a tokens exactos como codigo o matematicas.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPU NVIDIA o AMD sin reconvertir.
- El contexto maximo practico depende de la memoria del equipo: solo 8K en Macs de 48 GB.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; aplican las precauciones habituales de un modelo de lenguaje en produccion.
- El recuento de parametros del repositorio figura como no verificado en los metadatos de Hugging Face; los datos de 30B/3B provienen del nombre del modelo.
- No hay informacion sobre tool calling, agentes ni modo thinking en esta variante; conviene verificar estas capacidades en la model card del modelo base antes de disenar flujos que dependan de ellas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-8bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
