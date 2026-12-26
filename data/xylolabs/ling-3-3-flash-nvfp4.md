# Xylolabs/Ling-3.3-flash-NVFP4

## Resumen

Ling-3.3-flash-NVFP4 es la cuantización en NVFP4 del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por Xylolabs para su uso con vLLM. El modelo base es un mixture-of-experts (MoE) nativo multimodal de 560 000 millones de parámetros totales con 25 000 millones activos por token, capaz de procesar texto, imágenes y vídeo dentro de una ventana de contexto de 1 millón de tokens. La cuantización reduce el peso de descarga de 566,7 GB a 341,8 GB.

La relevancia de esta release radica en que hace viable el despliegue del modelo en un número reducido de aceleradores: según el autor, cuatro GPU de 96 GB son el mínimo para los pesos más una petición de 32 000 tokens, y se ha verificado su ejecución en cuatro NVIDIA H200 de 141 GB. Además, la versión NVFP4 conserva una fidelidad alta frente al modelo FP8 de referencia (KL de 0,0642 en chat y 92,7 % de coincidencia top-1).

El modelo incorpora modo de razonamiento (etiquetas think), soporte de tool calling y parsing específico para agentes (`--reasoning-parser ling3`, `--tool-call-parser ling3`), y mantiene la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), texto + imagen + vídeo |
| Parametros totales | 560 000 millones (560B) |
| Parametros activos | 25 000 millones por token (25B) |
| Longitud de contexto | 1 000 000 de tokens (modelo base); 131 072 en la configuración de ejemplo de vLLM |
| Tipos de cuantizacion | NVFP4 (4 bits, `modelopt_fp4`), cuantizado desde pesos FP8 (revisión `3fa15f8820`) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizados en NVFP4), repo de 341,8 GB |
| Librería | vLLM |
| Pipeline | image-text-to-text |
| Modelo base | inclusionAI/Ling-3.3-flash |
| Backend MoE recomendado | marlin (en H100 y H200) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts nativo multimodal de 560B parámetros totales con 25B activos por token, identificado en los tags como `bailing_moe_v3_vl`. Acepta entradas de texto, imagen y vídeo y opera con una ventana de contexto de 1 millón de tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La release de Xylolabs es una cuantización NVFP4 realizada con ModelOpt a partir de los pesos FP8 publicados por inclusionAI. La innovación destacable es la fidelidad de la cuantización: sobre NVIDIA H200, los expertos mantienen sus entradas en BF16 y el modelo cuantizado alcanza una KL de 0,0642 en chat, 0,0337 en WikiText-2, 0,0255 en held-out y 0,0286 en secuencias de 32K tokens, con un 92,7 % de coincidencia top-1 respecto al modelo FP8. Las cifras no se han evaluado con entradas de 4 bits, como ocurre en Blackwell, y no existe release en BF16.

## Capacidades

- Generación de texto y razonamiento multimodal con entradas de texto, imagen y vídeo.
- Modo de razonamiento activado por defecto, con etiquetas think; se desactiva mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Soporte de tool calling y auto-selección de herramientas, con parser dedicado `ling3`.
- Capacidad de automatización de flujos multi-paso (AutomationBench-AA 78,7).
- Razonamiento científico y resolución de problemas complejos (Terminal-Bench-Science 0.1 y HLE Diamond).
- Comprensión de documentos profesionales (GDP.pdf: 38,0 % de tareas con todos los requisitos cumplidos).
- Multilingüe limitado a inglés y chino.
- Soporte de prompts largos: se ha verificado una entrada de 120 118 tokens.

## Casos de uso

- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno sobre una ventana muy amplia de contexto, con imágenes o capturas como entrada.
- Automatización de flujos de trabajo multi-paso: su puntuación de 78,7 en AutomationBench-AA lo hace adecuado para agentes que encadenan herramientas y decisiones.
- Comprensión de documentos profesionales: análisis de informes, tablas y planos con entrada imagen/texto; el modelo cumple todos los requisitos en el 38 % de las tareas de GDP.pdf.
- Generación y análisis de vídeo: clasificación o descripción de secuencias, dado que el modelo base acepta vídeo como modalidad de entrada.
- Razonamiento científico y técnico: tareas de física, matemáticas o ciencias aplicadas, con modo de razonamiento activo.
- Investigación con contexto muy largo: análisis de repositorios, libros o informes largos (se ha probado con prompts de 120 000 tokens).
- Asistentes de código con tool calling: integración en herramientas de desarrollo mediante los parsers `ling3` de vLLM y el soporte de auto-tool-choice.

## Benchmarks y rendimiento

El autor publica la siguiente tabla de fidelidad de la cuantización frente al modelo FP8 de referencia, evaluado en NVIDIA H200:

| Cuantizacion | Tamano | KL, chat | KL, WikiText-2 | KL, held-out | KL, 32K tokens | Top-1, chat |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 341,8 GB | 0,0642 | 0,0337 | 0,0255 | 0,0286 | 92,7 % |

Los benchmarks del modelo base Ling-3.3-flash comparado con Ling-3.2-flash, según la model card, son los siguientes:

| Metrica | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1 % | 39,0 % |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas cumplidas) | 24,8 % | 38,0 % |
| AA-Omniscience tasa de alucinación | 34,7 % | 20,8 % |
| AA-Omniscience exactitud | 31,8 % | 34,0 % |

Además, el autor indica 10 de 11 tareas de verificación superadas en vLLM sobre cuatro H200, incluida una entrada de 120 118 tokens; la undécima se truncó a 6 000 tokens. Los datos completos están en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 81,6 GiB por GPU en un despliegue con tensor-parallel-size 4 sobre cuatro NVIDIA H200 de 141 GB.
- Mínimo calculado por el autor: cuatro GPU de 96 GB para los pesos más una petición de 32 000 tokens (`--max-model-len 32768`).
- GPU recomendadas: NVIDIA H100 y H200 con backend MoE `marlin` (en Blackwell la cuantización NVFP4 opera con entradas de 4 bits, no evaluado); requiere controlador NVIDIA 595 o superior (CUDA 13.2).
- No cabe en GPU de consumo de gama alta: el tamaño de 341,8 GB exige hardware de centro de datos.
- Despliegue: vLLM; la versión 0.36.0 no carga el modelo, hay que usar una build posterior (PR #77379; ejemplo con `vllm==0.36.0rc1.dev872+g999a4e760`). No se mencionan alternativas como llama.cpp, Ollama o TGI.
- Configuración de referencia: `--tensor-parallel-size 4 --max-model-len 131072 --max-num-seqs 16 --gpu-memory-utilization 0.92 --moe-backend marlin`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Ling-3.3-flash-NVFP4 (Xylolabs) | 560B totales / 25B activos | 1M (modelo base) | MIT | NVFP4, safetensors | Publicado |
| Ling-3.3-flash (inclusionAI) | 560B totales / 25B activos | 1M | MIT | FP8 (566,7 GB) | Publicado |
| Ling-3.2-flash (inclusionAI) | igual escala (no especificada) | no disponible | no disponible | no disponible | Publicado |

No se dispone de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card reporta una tasa de alucinación del 20,8 % en AA-Omniscience para el modelo base Ling-3.3-flash; sigue siendo un riesgo relevante en producción.
- Idiomas: solo inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: MIT, la misma que el modelo original; el uso comercial está permitido sin restricciones adicionales conocidas.
- La cuantización NVFP4 no se ha evaluado con entradas de 4 bits (Blackwell); las métricas de fidelidad son válidas solo para H200 con entradas de expertos en BF16.
- En capas 64 a 71 algunas activaciones de expertos superan 7 y el kernel por defecto de vLLM en H100/H200 las recorta en 7; el límite real del modelo es 10, por lo que es obligatorio `--moe-backend marlin`.
- `custom_code` y `--trust-remote-code`: la carga exige ejecutar código del autor.
- Requiere una versión de vLLM posterior a 0.36.0 y CUDA 13.2 (controlador 595+); en H200 con controlador 580 fue necesario recompilar una extensión con CUDA 13.0.
- 341,8 GB de pesos: no es desplegable en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/77379
- Perfil de inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Modelo en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Ruedas de vLLM: https://wheels.vllm.ai/999a4e760afe903c0e887dbf1969166fb621f077
