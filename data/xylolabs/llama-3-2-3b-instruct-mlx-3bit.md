# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo original lo desarrolla Meta y forma parte de la coleccion Llama 3.2 de modelos generativos de texto en tamanos de 1B y 3B parametros, optimizados para casos de uso de dialogo multilingue, incluyendo recuperacion agentica y tareas de resumen.

Esta release concreta aplica una cuantizacion de 3 bits (por debajo de 4,5 bits por peso) para entornos con memoria muy limitada, empaquetando el modelo en 1,68 GB de pesos. El objetivo es permitir la ejecucion del modelo en dispositivos Apple Silicon con poca memoria unificada mediante la libreria mlx-lm, manteniendo una fidelidad razonable frente a la referencia BF16.

Su relevancia actual reside en que ofrece una alternativa ultraligera de un modelo conversacional de 3,21B parametros con ventana de contexto de 8k en la version cuantizada, con licencia Llama 3.2 Community License que permite uso comercial bajo condiciones, y con datos de fidelidad de cuantizacion medidos (KL divergencia y top-1 agreement) frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo optimizado (Llama 3.2), con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3,21B (modelo base; tamano del recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8k tokens en la version cuantizada de Llama 3.2 (128k en el modelo original sin cuantizar) |
| Tipos de cuantizacion | 3 bits (MLX); existen variantes del mismo autor en 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (oficialmente); el modelo base se entreno con una coleccion mas amplia de idiomas |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada de Meta) |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Llama 3.2 3B es un transformer autoregresivo con arquitectura optimizada, Grouped-Query Attention (GQA) para mejorar la escalabilidad en inferencia y embeddings compartidos. Las versiones instruction-tuned se alinearon mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para ajustarse a preferencias humanas de utilidad y seguridad. El modelo se entreno con una mezcla nueva de datos publicos en linea, con hasta 9T tokens de preentrenamiento y fecha de corte de conocimiento en diciembre de 2023.

Sobre esta base, Xylolabs ha realizado una conversion y cuantizacion a 3 bits para MLX, partiendo del commit `0cb88a4f764b` de meta-llama/Llama-3.2-3B-Instruct. La model card reporta metricas de fidelidad frente a la referencia BF16: KL divergencia de 0,097052 en WikiText-2 con 85,86% de top-1 agreement, KL de 0,104113 en Chat con 86,78% de top-1, KL de 0,112110 en held-out con 81,71% de top-1, y una verificacion de respuestas de 7/7. El autor advierte explicitamente que esta cuantizacion esta por debajo de 4,5 bits por peso y esta pensada para uso con memoria limitada.

## Capacidades

- Generacion de texto conversacional multi-turno y respuestas instructivas.
- Razonamiento general, generacion de codigo y matematicas (capacidades heredadas del modelo base Llama 3.2 3B Instruct).
- Soporte multilingue en los 8 idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Optimizado para casos de uso de dialogo multilingue, incluyendo recuperacion agentica y resumen.
- Capacidad de ejecucion local en Apple Silicon mediante mlx-lm.
- No dispone de capacidades de vision ni audio (modelo text-in/text-out).

## Casos de uso

- Asistentes conversacionales en local para portatiles Apple Silicon: el modelo ocupa 1,68 GB de pesos, por lo que puede ejecutarse en equipos con memoria unificada reducida usando mlx-lm, gestionando conversaciones multi-turno dentro de la ventana de 8k tokens.
- Prototipado rapido de chatbots en entornos de desarrollo sin acceso a GPU dedicada: al ser un modelo instruct de 3B, permite iterar prompts y evaluar respuestas en local con latencia baja en chips M-series.
- Resumen de documentos y correos en aplicaciones de escritorio: el modelo soporta tareas de resumen en varios idiomas, adecuado para integrarse en herramientas nativas de macOS.
- Generacion asistida de codigo en editores locales: hereda la capacidad de generacion de codigo del modelo Llama 3.2 Instruct, aunque con la perdida de fidelidad propia de una cuantizacion a 3 bits.
- Traduccion y atencion al cliente multilingue basica: cubre los 8 idiomas oficiales de Llama 3.2 y permite despliegues en dispositivo para escenarios de privacidad de datos.
- Evaluacion educativa de tecnicas de cuantizacion: el modelo es util como caso de estudio para investigadores que comparan fidelidad entre cuantizaciones de 3, 4, 6 y 8 bits del mismo modelo base, con metricas KL y top-1 ya publicadas por el autor.

## Benchmarks y rendimiento

La model card del autor proporciona metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia, no benchmarks estandar de capacidades (MMLU, HumanEval, etc.). No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,68 GB | 0,097052 | 85,86% | 0,104113 | 86,78% | 0,112110 | 81,71% | 7/7 |
| Xylolabs MLX 4-bit | 1,85 GB | 0,037574 | 90,15% | 0,041731 | 91,31% | 0,050510 | 87,10% | - |
| Xylolabs MLX 6-bit | 2,77 GB | 0,001929 | 97,65% | 0,002904 | 97,80% | 0,002717 | 96,71% | 7/7 |
| Xylolabs MLX 8-bit | 3,41 GB | 0,001313 | 98,14% | 0,001379 | 98,69% | 0,001863 | 97,75% | - |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,7-2 GB de memoria para los pesos en 3 bits, mas la memoria del contexto KV cache (variable segun la longitud de contexto usada; el modelo cuantizado de Llama 3.2 declara contexto de 8k).
- GPU recomendadas: Apple Silicon (chips M-series) dado que es un formato MLX; en CPUs x86 o GPU NVIDIA no es el formato nativo (habria que recurrir a conversiones).
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada desde 8 GB, y en cualquier configuracion de memoria suficiente para 1,68 GB de pesos mas overhead.
- Opciones de despliegue: mlx-lm (libreria oficial del formato), con el comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit --prompt "Hello"`. No es compatible directamente con vLLM, TGI o llama.cpp sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Biblioteca |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct MLX 3-bit (este) | 3,21B | 8k | 1,68 GB | Llama 3.2 Community License | mlx |
| Xylolabs Llama-3.2-3B-Instruct MLX 4-bit | 3,21B | 8k | 1,85 GB | Llama 3.2 Community License | mlx |
| Xylolabs Llama-3.2-3B-Instruct MLX 8-bit | 3,21B | 8k | 3,41 GB | Llama 3.2 Community License | mlx |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | no disponible en la info | Llama 3.2 Community License | transformers |

La comparativa de los cuatro niveles de cuantizacion del mismo autor muestra un trade-off claro: el 3-bit ahorra un 9% de tamano frente al 4-bit (1,68 GB vs 1,85 GB) a costa de una caida notable en top-1 agreement (85,86% vs 90,15% en WikiText-2). Frente al 8-bit, el 3-bit reduce el tamano a menos de la mitad pero baja el top-1 de 98,14% a 85,86%.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma significativa: el top-1 agreement cae a 85,86% en WikiText-2 y a 81,71% en held-out, frente a mas del 97% en 6 y 8 bits. El propio autor la recomienda solo para entornos con memoria limitada.
- La version cuantizada de Llama 3.2 reduce la ventana de contexto a 8k tokens (frente a los 128k del modelo original BF16).
- Riesgo de alucinacion inherente a un modelo de 3B parametros; el modelo base es una instantanea estatica con corte de conocimiento en diciembre de 2023, por lo que no conoce eventos posteriores.
- La licencia Llama 3.2 Community License es una licencia comercial personalizada que impone condiciones de uso, incluida la politica de uso aceptable (USE_POLICY.md); cualquier despliegue comercial debe revisar sus terminos.
- Sesgos conocidos del modelo base no detallados en la informacion disponible; el modelo base se entreno con datos publicos de internet, con los sesgos asociados.
- Solo compatible nativamente con el ecosistema MLX (Apple Silicon); en otras plataformas requiere conversion de formato.
- Descargas muy bajas (471) y 0 likes en el momento de la consulta: no es una release ampliamente validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Licencia Llama 3.2 Community License: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio llama-models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Recetas Llama: https://github.com/meta-llama/llama-recipes
- Repositorio de tooling del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en los tags (arxiv): 2204.05149 y 2405.16406
