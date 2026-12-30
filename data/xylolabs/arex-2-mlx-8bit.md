# Xylolabs/AREX-2-MLX-8bit

## Resumen
AREX-2-MLX-8bit es una cuantizacion en 8 bits, formato MLX, del modelo multimodal BAAI/AREX-2, publicada por Xylolabs. El modelo base tiene arquitectura Qwen3.5 y pipeline image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto conversacional. Esta version concreta se distribuye como pesos cuantizados de 8 bits en safetensors, pensada para ejecutarse en Apple Silicon mediante la libreria MLX.

La cuantizacion utiliza cuantizacion afin de 8 bits con grupo g=64, manteniendo normas, escalas y sesgos en BF16. Frente a la version de 4 bits del mismo autor, la variante de 8 bits reduce drasticamente la divergencia de KL respecto al modelo BF16 de referencia: 0,00162 en WikiText-2 frente a 0,02398 en 4 bits. El repositorio ocupa 28,6 GB, lo que indica que esta orientado a equipos Apple con 48 GB o mas de memoria unificada.

Es relevante para desarrolladores que necesitan ejecutar un modelo multimodal de gran tamano en local sobre Mac, manteniendo una fidelidad numerica cercana al BF16 y sin depender de GPU dedicadas NVIDIA. La cuantizacion MLX 8-bit ofrece un equilibrio entre tamano yprecision util para prototipado e inferencia en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (segun tag `qwen3_5`); multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits MLX con cuantizacion afin, grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es BAAI/AREX-2, con arquitectura Qwen3.5 y pipeline image-text-to-text, lo que implica un componente visual integrado junto con el modelo de lenguaje. Esta version de Xylolabs no reentrena el modelo, sino que aplica cuantizacion MLX en 8 bits al checkpoint `d4e3502f` de BAAI/AREX-2.

La cuantizacion emplea cuantizacion afin de 8 bits con tamano de grupo 64, dejando normas, escalas y sesgos en BF16. Segun la model card, esta configuracion preserva la precision respecto al BF16 original: divergencia de KL media de 0,00162 y acuerdo top-1 del 98,42% en WikiText-2, y 0,00166 / 98,80% en texto held-out. La version hermana de 4 bits (OBS) alcanza 0,02398 y 0,04757 de KL respectivamente, con top-1 de 93,31% y 92,84%, lo que muestra la mejora de fidelidad de la variante de 8 bits. No se aportan datos sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Comprension de imagenes junto con texto: el pipeline es image-text-to-text.
- Razonamiento sobre entradas multimodales al estilo de la familia Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Ejecucion optimizada en Apple Silicon mediante MLX (mlx-lm).

## Casos de uso
- Asistente multimodal en local sobre Mac: el modelo puede responder preguntas sobre imagenes (capturas, diagramas) en conversaciones multi-turno, aprovechando la ventana de 32K y la ejecucion en memoria unificada de 48 GB o mas.
- Analisis de capturas de pantalla y documentacion visual: un desarrollador en MacBook Pro puede alimentar capturas de errores o diagramas tecnicos para obtener diagnostico y sugerencias de codigo directamente.
- Prototipado de aplicaciones image-text-to-text: con `mlx_lm.generate` se pueden construir demos rapidas de pipelines visuales sin GPU NVIDIA ni servicios en la nube.
- Privacidad de datos en escritorio: al ejecutar el modelo localmente con pesos de 28,6 GB en un Mac Studio de 128 GB, se evita enviar imagenes o textos confidenciales a APIs externas.
- Evaluacion comparativa de cuantizaciones: la disponibilidad conjunta de variantes 8-bit y 4-bit permite comparar rendimiento y precision (KL/top-1) en una misma maquina Apple.
- Inferencia offline en entornos de desarrollo con MLX: integrable en flujos de notebook o agentes de codigo (la model card incluye un prompt de "agente" y guia Model Zoo) para tareas de vision-lenguaje en local.
- Base para fine-tuning o clasificacion de imagenes: al mantener alta fidelidad numerica respecto al BF16 (98,4% top-1 en WikiText-2), sirve como referencia cuantizada fiel para estudios de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. Si se publican metricas de cuantizacion de la model card:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,00162 | 98,42% | 0,00166 | 98,80% |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,02398 | 93,31% | 0,04757 | 92,84% |

## Requisitos de hardware
- Memoria unificada estimada: el repositorio ocupa 28,6 GB, por lo que requiere al menos 48 GB de memoria unificada en Apple Silicon segun la propia model card.
- Equipos recomendados: MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB; en todos los casos la model card indica aptitud para contexto de 32K.
- GPU dedicadas NVIDIA o AMD: no aplica de forma nativa; el formato es MLX, orientado a Apple Silicon. No se recomienda su uso en GPUs CUDA sin conversion previa.
- Opciones de despliegue: `mlx-lm` (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/AREX-2-MLX-8bit --prompt "Hello"`). No se menciona vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Contexto | Rendimiento cuantizacion | Licencia |
|---|---|---:|---:|---|---|
| Xylolabs/AREX-2-MLX-8bit | MLX 8-bit | 28,58 GB | 32K | KL 0,00162 / top-1 98,42% (WikiText-2) | Apache-2.0 |
| Xylolabs/AREX-2-MLX-4bit | MLX 4-bit (OBS) | 15,49 GB | no disponible | KL 0,02398 / top-1 93,31% (WikiText-2) | Apache-2.0 |
| BAAI/AREX-2 (base BF16) | BF16 | no disponible | no disponible | referencia | Apache-2.0 |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de dicho recuento.
- Restriccion de plataforma: los pesos son MLX y estan orientados a Apple Silicon; no son directamente ejecutables en entornos CUDA convencionales.
- Requisito de memoria elevado: 28,6 GB de pesos implican un minimo practico de 48 GB de memoria unificada para contexto largo.
- Riesgo de alucinacion inherente a modelos generativos y multimodales; no se aportan evaluaciones de fidelidad factual ni de robustez visual.
- Idiomas soportados no documentados; se desconoce si hay buen rendimiento en castellano.
- Compromiso de cuantizacion: aunque la fidelidad es alta (98,4% top-1 en WikiText-2), no es identica al BF16; para tareas sensibles conviene validar.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de avisos; no se indican restricciones adicionales, pero deben revisarse los terminos del modelo base BAAI/AREX-2.
- No hay datos sobre tool calling, agentes o capacities de funcionamiento en produccion; deben validarse antes de integrar.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Variante 4-bit: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/arex-2-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit/blob/main/BENCHMARKS.md
