# Xylolabs/gemma-4-26B-A4B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-MLX-8bit` es una cuantizacion en 8 bits del modelo multimodal `google/gemma-4-26B-A4B` de Google, convertida al formato MLX y empaquetada en safetensors para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer Mixture-of-Experts (MoE) de 26B de parametros totales con 4B activos por token, tal como indica su nomenclatura, y capacidad de entrada image-text-to-text. El repositorio lo mantiene Xylolabs y ocupa 26,8 GB.

El interes de esta ficha radica en que ofrece una alternativa de precision casi BF16 (KL de 0,004689 en WikiText-2 y 97,37% de coincidencia top-1 frente a los pesos BF16 de Transformers) con un peso que cabe en Mac Studio de 48 GB en adelante. Para desarrolladores e investigadores que trabajan en macOS, evita tener que recurrir a cuantizaciones de 4 bits (14,5 GB) cuando disponen de memoria unificada suficiente.

Es relevante ahora porque el pipeline `image-text-to-text` y el ecosistema MLX estan madurando rapido, y esta cuantizacion permite ejecutar localmente un MoE multimodal de 26B con contexto de 32K sin GPU dedicada ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura 26B-A4B del modelo base |
| Parametros totales | 26 mil millones (26B), segun nombre del modelo base |
| Parametros activos | 4 mil millones (4B) por token, segun nomenclatura A4B |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el mismo autor publica una variante 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |
| Tamano del repositorio | 26,8 GB |
| Modelo base | google/gemma-4-26B-A4B |
| Pipeline | image-text-to-text |
| Descargas | 423 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` es un Mixture-of-Experts de 26B parametros totales con 4B activos por token, orientado a tareas image-text-to-text (entrada multimodal con texto e imagen, salida textual). La model card de esta cuantizacion no detalla la arquitectura interna (atencion, capas, composicion del router) ni los datos de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones como decodificacion especulativa no estan documentados en la informacion disponible.

La cuantizacion a 8 bits en MLX la realiza Xylolabs sobre los pesos BF16 de Transformers. El proceso genera safetensors adaptados a MLX y se valida frente a los pesos BF16 originales en tres conjuntos (WikiText-2, chat en bruto y texto reservado), midiendo divergencia KL y coincidencia top-1. El modelo base fue entrenado por Google; Xylolabs solo convierte y cuantiza, tal como indica la clausula NOTICE del repositorio.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text, segun el pipeline declarado.
- Razonamiento y tareas de comprension de lenguaje, heredadas del modelo base Gemma 4.
- Procesamiento de contexto largo de hasta 32K tokens, segun la tabla de despliegue recomendada.
- Ejecucion local en Apple Silicon con MLX, sin necesidad de GPU dedicada.
- Integracion con `mlx-lm` (version 0.32.2 en el ejemplo de inicio rapido).
- Soporte de tool calling, agentes, generacion de codigo o matematicas: no documentado en la informacion disponible para esta cuantizacion.
- Capacidad de thinking mode o etiquetas think: no documentado.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en Mac Studio: ejecutar un MoE de 26B con 4B activos en memoria unificada de 48 GB o mas, con contexto de 32K, para prototipado de asistentes conversacionales sin depender de servicios externos.
- Analisis de documentos con imagenes en local: el pipeline image-text-to-text permite pasar capturas, graficos o paginas escaneadas junto con texto para resumen o extraccion de datos en entornos sin conexion.
- Investigacion sobre cuantizacion: la tabla de divergencia KL y coincidencia top-1 permite comparar 8 bits frente a 4 bits y BF16 con numeros reproducibles, util para estudiar el impacto de la cuantizacion en MoE.
- Desarrollo de aplicaciones macOS: al usar la libreria `mlx-lm` sobre Apple Silicon, se puede integrar el modelo en apps de escritorio nativas con el hardware unificado como unico recurso.
- Pipelines de evaluacion de calidad de modelos: usar el 8-bit como sustituto casi equivalente al BF16 (97,37% top-1 en WikiText-2) cuando no cabe espacio para los pesos completos.
- Procesamiento de texto largo en local: con 32K de contexto se pueden resumir informes, transcribir conversaciones extensas o mantener hilos de chat con historial amplio.
- Prototipado de agentes multimodal: integrar en `mlx-lm` un modelo capaza de recibir texto e imagen para flujos de asistencia visual en escritorio.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 de Transformers, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Raw chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 26,811 GB | 0,004689 | 97,373% | 0,004118 | 97,098% | 0,003810 | 97,255% |
| Xylolabs MLX 4-bit | 14,468 GB | 0,030878 | 92,902% | 0,026823 | 92,961% | 0,031417 | 91,686% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 48 GB de memoria unificada como minimo para la variante 8-bit (26,8 GB de pesos) con 32K de contexto; Mac Studio M5 Max de 40 nucleos GPU o superior.
- Mac Studio M5 Max de 32 nucleos GPU y 36 GB: usar la variante 4-bit (14,5 GB), segun la tabla del autor.
- Mac Studio M5 Ultra (96 GB - 512 GB): la variante 8-bit es la opcion recomendada.
- Compatibilidad con GPU NVIDIA o consumer GPU tipo RTX 4090: no disponible; el formato MLX esta pensado para Apple Silicon.
- Despliegue: `mlx-lm` (ejemplo con la version 0.32.2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Tamano | Licencia | Hardware | Rendimiento |
|---|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 26B totales / 4B activos | 32K | 8-bit MLX | 26,8 GB | Apache 2.0 | Apple Silicon (48 GB+) | KL 0,004689; 97,37% top-1 vs BF16 |
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 26B totales / 4B activos | 32K | 4-bit MLX | 14,5 GB | Apache 2.0 | Apple Silicon (36 GB+) | KL 0,030878; 92,90% top-1 vs BF16 |
| google/gemma-4-26B-A4B (BF16) | 26B totales / 4B activos | 32K | BF16 | no disponible | Apache 2.0 | GPU o mem. unificada amplia | referencia (base de la comparacion) |

No se dispone de datos de otras alternativas (por ejemplo MoE de tamano similar en otros formatos) en la informacion proporcionada; los unicos modelos comparables documentados son las variantes del mismo modelo base y cuantizacion.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al ser una cuantizacion del modelo base Gemma 4, hereda los sesgos del modelo original, que no se detallan.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; la divergencia KL de 0,004689 indica fidelidad alta frente a BF16, pero no elimina el riesgo propio del modelo base.
- Limitaciones de contexto e idioma: el contexto recomendado es de 32K tokens; los idiomas soportados no estan disponibles.
- Licencia: Apache 2.0, compatible con uso comercial. El repositorio incluye LICENSE y NOTICE con atribucion a Google por los pesos originales y a Xylolabs por la conversion y cuantizacion.
- Restricciones practicas: el formato MLX solo es utilizable en Apple Silicon; no hay pesos GGUF ni safetensors estandar de Transformers en este repositorio.
- Alcance del recuento de parametros sin verificar segun la informacion de Hugging Face: no inferir tamano de pesos ni VRAM a partir de el.
- El modelo es image-text-to-text segun el pipeline, pero la model card lo describe como "text-only MLX weights"; conviene verificar la capacidad multimodal real antes de usarlo en produccion.
- La cuantizacion 8-bit reduce fidelidad de forma marginal frente a BF16 (97,37% top-1), pero la 4-bit cae por debajo del 93%: en tareas sensibles a precision conviene validar con el conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
