# Xylolabs/clef-2-NVFP4

## Resumen

clef-2-NVFP4 es una version cuantizada en formato NVFP4 (W4A16) del modelo clef-2 de Cloudflare, publicada por Xylolabs. El modelo original es un "decision-model" multimodal (image-text-to-text) construido sobre la arquitectura qwen4_moe, orientado a tomar decisiones de texto e imagen en lugar de generar texto libre. Xylolabs distribuye estos pesos en safetensors para su uso con la clase Python `ClefModel` de Cloudflare.

La relevancia de esta publicacion es que reduce el peso del modelo original a 47,1 GB manteniendo, segun el autor, exactitud equivalente a BF16 en las 114 decisiones de texto y las 5 decisiones de imagen evaluadas (100 % de Top-1 en decisiones de texto e imagen). Es una opcion practica para desplegar clef-2 en GPU con menor huella de memoria, aunque con advertencias importantes: los archivos no funcionan todavia en vLLM y estan pensados para el entorno Python especifico de Cloudflare.

El repositorio tiene 465 descargas y 1 like, con licencia Apache 2.0, lo que facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, modelo multimodal image-text-to-text de decisiones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 32K (cache de 0,8 GB para 32K segun el autor) |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt); existe tambien version GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo alternativo en GGUF |

## Arquitectura y entrenamiento

El modelo base, Cloudflare/clef-2, corresponde a la arquitectura qwen4_moe, un transformer con mezcla de expertos, con capacidad multimodal de entrada de texto e imagen. La tarea principal es tomar decisiones ("decision-model"), es decir, emitir decisiones discretas sobre texto e imagen, no generacion libre. La version NVFP4 es una cuantizacion post-entrenamiento de 4 bits en pesos con activaciones de 16 bits (W4A16), realizada con NVIDIA ModelOpt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se evalua mediante divergencia KL frente a BF16 sobre WikiText-2, chat multilingue, prosa y codigo retenidos, y decisiones de texto: KL medio de tokens de 0,0820, Top-1 medio de 90,1 %, KL en decisiones de texto de 0,0008 y Top-1 de decisiones de 100 %. La Top-1 de decisiones de imagen es tambien 100 %. El autor advierte que estas cifras corresponden a `ClefModel` (que lee cada escala tal como se almacena) y que en vLLM la precision seria menor porque vLLM fusiona capas que aqui tienen escalas separadas.

## Capacidades

- Toma de decisiones de texto (114 decisiones evaluadas por el autor) con Top-1 del 100 % frente a BF16.
- Toma de decisiones de imagen (5 decisiones evaluadas) con Top-1 del 100 % frente a BF16.
- Procesamiento multimodal de entrada texto+imagen (pipeline image-text-to-text).
- Uso con la clase Python `ClefModel` de Cloudflare (entorno objetivo de los pesos).
- Soporte alternativo mediante GGUF en llama.cpp (distribucion separada del mismo autor).
- Tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutamiento de consultas en backend: dado un texto o imagen de entrada, el modelo emite una decision entre categorias; la cuantizacion NVFP4 reduce la huella de 47 GB y permite mantener la decision con Top-1 identico a BF16.
- Moderacion de contenido multimodal: evaluar pares imagen+texto y tomar decisiones binarias o multi-clase en pipelines de contenido generado por usuarios.
- Enrutado de peticiones entre modelos especializados: usar las decisiones de clef-2 para elegir que modelo downstream atiende cada entrada, ejecutado en GPU con el `ClefModel` de Cloudflare.
- Pipelines de analisis documental: extraer decisiones sobre textos e imagenes de documentos (por ejemplo, validacion de campos) sin generacion de lenguaje, con menor coste computacional.
- Evaluacion offline a escala: procesar lotes de entradas en entornos con una sola GPU grande (47,1 GB de pesos mas 0,8 GB de cache para 32K de contexto).
- Integracion en servicios Python existentes de Cloudflare: reutilizar `ClefModel` cargando estos pesos como sustituto directo del modelo BF16.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (comparados con BF16 del modelo base):

| Build W4A16 | Tamano (GB) | KL medio de tokens | Top-1 medio de tokens | KL decisiones texto | Top-1 decisiones texto | Gap de probabilidad medio | Top-1 decisiones imagen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (ModelOpt) | 47,092 | 0,0820 | 90,1 % | 0,0008 | 100,0 % | 0,00313 | 100,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Los pesos ocupan 47,1 GB; el autor indica 0,8 GB adicionales de cache para un contexto de 32K, por lo que la VRAM total ronda los 48 GB para esa configuracion.
- El tamano de 47,1 GB no entra en GPUs consumer como RTX 4090 (24 GB); requiere GPU profesional de 48 GB o superior (por ejemplo A6000, L40S de 48 GB, A100 80 GB, H100 80 GB).
- No se han publicado cifras de latencia ni throughput en la informacion disponible.
- Opciones de despliegue: `ClefModel` de Cloudflare (entorno objetivo) y llama.cpp mediante los GGUF de Xylolabs. vLLM no es compatible todavia (vLLM 0.36.0 carga clef-2 sin su cabeza de decision; el soporte se fusiono el 19 de diciembre de 2026 y aun no aparece en ninguna release).
- TGI y Ollama: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs clef-2-NVFP4 | no disponible (47,1 GB en W4A16) | >= 32K | KL medio de tokens 0,0820; Top-1 decisiones 100 % | apache-2.0 | Hugging Face, 465 descargas |
| Cloudflare/clef-2 (BF16) | no disponible | >= 32K | Referencia BF16 | no disponible en la informacion | Hugging Face |
| Xylolabs clef-2-GGUF | no disponible | >= 32K | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no funcionan en vLLM (0.36.0 carga clef-2 sin la cabeza de decision); el autor recomienda GGUF con llama.cpp o el modelo original Cloudflare/clef-2 mientras no haya release con soporte.
- En vLLM la precision seria menor porque existe escalas separadas para capas que vLLM fusiona.
- Los pesos estan pensados para la clase Python `ClefModel` de Cloudflare; no son un modelo de generacion transformable libremente.
- La cuantizacion NVFP4 introduce ligera deriva en tareas de generacion (KL medio de tokens 0,0820, Top-1 medio 90,1 %), aunque las decisiones evaluadas mantienen Top-1 del 100 %.
- No hay informacion sobre sesgos, idiomas soportados ni alucinacion en entradas de datos aportadas.
- El pipeline es image-text-to-text y es un modelo de decisiones; no debe emplearse como generador de texto general.
- La licencia Apache 2.0 permite uso comercial, pero no cubre garantias de exactitud ni obligaciones adicionales de Cloudflare sobre el modelo base.
- El recuento de parametros no se ha podido verificar y no se debe inferir el tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Version GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Guia de la run del model zoo: https://modelzoo.xylolabs.com/m/clef-2-nvfp4/
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/BENCHMARKS.md
