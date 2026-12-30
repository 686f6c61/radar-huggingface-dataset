# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix es una cuantizacion del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, distribuida por Xylolabs como proyecto comunitario independiente. El modelo convierte los pesos del SLM original a los formatos de coma flotante por bloques (BFP) propios de los aceleradores Tenstorrent y los empaqueta como tiles Tensix, de modo que puedan ejecutarse directamente sobre chips Blackhole y Wormhole.

La relevancia de esta infraestructura radica en que demuestra que un modelo de 4B de parametros puede ejecutarse en inferencia en un solo chip Tenstorrent p300c (limite de 180 W) con 45,2 tok/s en decodificacion con BFP8 y 51,2 tok/s con BFP4, a un consumo medido entre 52 y 55 W y entre 0,99 y 1,17 J/token. La variante BFP8 conserva una KL media de 0,00080 frente a BF16 y un 98,56% de acuerdo top-1; la variante BFP4 ocupa solo 3,75 GB con una KL media de 0,08036 y un 84,95% de acuerdo top-1.

El modelo base es un transformer hibrido (atención más Mamba) entrenado por NVIDIA con fecha de corte de datos en septiembre de 2024 y diseñado como modelo unificado para tareas de razonamiento y de generacion directa. La ficha cubre tanto la cuantizacion BFP como las caracteristicas conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion y bloques Mamba (modelo base NVIDIA Nemotron-3-Nano-4B) |
| Parametros totales | 4B (segun el identificador del modelo; recuento exacto no disponible) |
| Parametros activos | No aplica: no se describe como MoE en la informacion disponible |
| Longitud de contexto | No disponible en la cuantizacion; el model card reporta metricas con ventanas de 512 tokens y decodificacion evaluada a 4096 tokens |
| Tipos de cuantizacion | BFP8 y BFP4, empaquetados como tiles Tensix; en la variante bfp4-packed las matrices de atencion y las proyecciones de salida de Mamba se mantienen en BFP8 |
| Idiomas soportados | No disponibles; el model card menciona evaluacion con preguntas en coreano e ingles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Safetensors (transformers), con carpetas bfp8-packed/ y bfp4-packed/; tamano total del repo 8,8 GB |
| Tamano de cada variante | BFP8: 4,99 GB; BFP4: 3,75 GB |
| Pipeline | text-generation |
| Libreria | transformers |
| Hardware objetivo | Tenstorrent (Tensix, Blackhole, Wormhole) con tensix-runner |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 es un modelo de lenguaje pequeno entrenado desde cero por NVIDIA Corporation entre diciembre de 2025 y enero de 2026, concebido como modelo unificado para tareas de razonamiento y de respuesta directa sin razonamiento. La cuantizacion de Xylolabs conserva las proyecciones de Mamba y las matrices de atencion, lo que indica una arquitectura hibrida que combina atencion y capas estado-espacio recurrentes, una aproximacion habitual para reducir el coste de memoria del contexto en modelos pequenos.

El proceso de cuantizacion es de tipo GPTQ sobre formatos de coma flotante por bloques de Tenstorrent (BFP8 y BFP4), con empaquetado posterior en tiles Tensix indexados para las unidades de computo Tensix. Xylolabs reporta la distancia KL y el acuerdo top-1 frente a la precision BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas retenidas (held-out), todas de 512 tokens. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre tecnicas de alineacion como RLHF o DPO del modelo base. El model card cita una frescura de datos de septiembre de 2024.

Los kernels de ejecucion se distribuyen por separado en el repositorio tensix-kernels (version 0.3.0 en las mediciones) y se ejecutan con tensix-runner v0.4.0 o posterior. La primera ejecucion compila los kernels, por lo que el arranque inicial tiene una latencia mayor. El proyecto se integra ademas en oTensix con el nombre corto nemotron3-nano:4b.

## Capacidades

- Generacion de texto en modo secuencia a secuencia con transformers y con el runner nativo de Tenstorrent.
- Tareas de razonamiento y respuestas directas sin razonamiento, segun la descripcion del modelo base de NVIDIA.
- Inferencia en decodificacion codiciosa trazada (traced greedy decoding) sobre chips Tenstorrent, con prestaciones medidas a 512 y 4096 tokens de contexto.
- Procesamiento multilingue limitado: el model card solo documenta evaluacion con preguntas en coreano e ingles, sin lista formal de idiomas.
- Capacidad de ejecucion bajo restriccion energetica: 52,6 a 54,5 W medidos sobre un p300c con limite de 180 W.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni uso en agentes o razonamiento multi-paso.

## Casos de uso

- Inferencia de baja potencia en hardware Tenstorrent: en una TT-QuietBox 2 con un chip Blackhole p300c, el modelo sostiene 53,1 tok/s en BFP4 a 52,6 W y 0,99 J/token, lo que lo hace adecuado para escenarios donde el consumo por token es la restriccion principal, como despliegues en bordes o entornos con presupuesto termico estricto.
- Sustitucion de precision BF16 en pipelines ya desplegados: la variante BFP8 presenta una KL media de 0,00080 y un 98,56% de acuerdo top-1 con BF16, por lo que puede reemplazar al modelo original en tareas de generacion donde se necesita equilibrar fidelidad y tamano de pesos (4,99 GB frente a los pesos BF16 del modelo base).
- Evaluacion de modelos en placas de desarrollo Tenstorrent: con tensix-runner v0.4.0 y los kernels de tensix-kernels 0.3.0, el modelo sirve para validar la cadena de herramientas (compilacion de kernels, empaquetado de tiles, traza de ejecucion) sobre una carga real de 4B de parametros, no solo sobre modelos de juguete.
- Experimentacion con cuantizacion BFP a 4 bits: la variante bfp4-packed (3,75 GB, KL media 0,08036) permite estudiar el compromiso entre tasa de bits y calidad con ventanas de 512 tokens, e incluye un regimen que preserva atencion y proyecciones de salida de Mamba en 8 bits.
- Generacion de texto con ventanas prolongadas en chip: las mediciones a 4096 tokens (44,6 tok/s en BFP8, 50,3 tok/s en BFP4) indican una degradacion muy pequena frente a 512 tokens, util para generacion larga sobre un unico chip sin reubicar el modelo en memoria.
- Prototipos de investigacion en modelos hibridos estado-espacio: al ser una cuantizacion de un modelo que combina Mamba y atencion, permite analizar la sensibilidad diferencial de ambos tipos de capa a la precision BFP y decidir que modulos conservar en 8 bits.

## Benchmarks y rendimiento

El model card publica precision frente a BF16 (divergencia KL y acuerdo top-1) y rendimiento sobre un chip Tenstorrent Blackhole p300c. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

Precision frente a BF16 (ventanas de 512 tokens):

| Cuantizacion | Carpeta | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 | bfp8-packed/ | 4,99 GB | 0,00084 | 0,00072 | 0,00083 | 0,00080 | 98,56% |
| Xylolabs BFP4 | bfp4-packed/ | 3,75 GB | 0,08578 | 0,06626 | 0,08905 | 0,08036 | 84,95% |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, chip p300c, limite 180 W, un usuario, decodificacion codiciosa trazada, ttnn 0.83.0, tensix-runner y tensix-kernels 0.3.0, CPU boost desactivado):

| Cuantizacion | Prompt 512 tok | Decode | Decode 4096 tok | Sostenido 512 tok | Consumo | Energia |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 | 102,4 tok/s | 45,2 tok/s | 44,6 tok/s | 46,7 tok/s | 54,5 W | 1,17 J/token |
| Xylolabs BFP4 | 101,8 tok/s | 51,2 tok/s | 50,3 tok/s | 53,1 tok/s | 52,6 W | 0,99 J/token |

Nota adicional del model card: BF16 responde correctamente 29 de las 33 preguntas en coreano e ingles.

## Requisitos de hardware

- VRAM estimada: el modelo esta orientado al chip Tenstorrent, no a GPU. Los pesos comprimidos ocuparian aproximadamente 4,99 GB (BFP8) y 3,75 GB (BFP4) de memoria de dispositivo, mas los buffers de estado y de activaciones, de tamano no documentado.
- GPU recomendadas: no disponible; la publicacion no reporta ejecucion en NVIDIA, AMD ni Apple, y el formato de tiles Tensix no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad con GPU de consumo: no documentada; la variante BFP4 (3,75 GB) cabria en teoria en GPUs de consumo con 8 GB o mas, pero no hay datos publicados de rendimiento.
- Hardware objetivo: chips Tenstorrent Blackhole (p300c en TT-QuietBox 2, limite 180 W); el model card cita Blackhole y Wormhole como marcas relevantes, aunque las mediciones son solo para Blackhole.
- Opciones de despliegue: tensix-runner v0.4.0 o posterior con tensix-kernels 0.3.0+, paquetes ttnn 0.83.0, y oTensix con el nombre corto nemotron3-nano:4b. La primera ejecucion compila los kernels y tarda mas.
- Latencia y throughput: 102,4 y 101,8 tok/s de prompt a 512 tokens; 45,2 y 51,2 tok/s en decodificacion; 46,7 y 53,1 tok/s sostenidos a 512 tokens; 44,6 y 50,3 tok/s a 4096 tokens (BFP8 y BFP4 respectivamente).

## Comparativa con modelos similares

Comparativa con el modelo base y con las dos variantes de cuantizacion del mismo autor; no se dispone de modelos comparables en otros ecosistemas con datos en la informacion proporcionada.

| Modelo | Parametros | Tamano de pesos | Precision frente al base | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | referencia | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix BFP8 | 4B | 4,99 GB | KL media 0,00080; top-1 98,56% | NVIDIA Nemotron Open Model License | Hugging Face (Xylolabs) |
| NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix BFP4 | 4B | 3,75 GB | KL media 0,08036; top-1 84,95% | NVIDIA Nemotron Open Model License | Hugging Face (Xylolabs) |

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad ni robustez en la informacion disponible; hereda el comportamiento del modelo base, entrenado por NVIDIA con corte de datos en septiembre de 2024.
- Alucinacion: no hay evaluaciones de tasas de alucinacion publicadas; como modelo de 4B de parametros, el riesgo en preguntas factuales debe considerarse alto.
- Idiomas: la lista de idiomas soportados no esta declarada; la unica evidencia es una evaluacion de 33 preguntas en coreano e ingles, lo que no constituye soporte verificado para otros idiomas, incluido el castellano.
- Dependencia de hardware muy especifica: la cuantizacion solo se distribuye en formato de tiles Tensix empaquetados, de modo que el modelo no es ejecutable sin un chip Tenstorrent y una version concreta de tensix-runner y tensix-kernels.
- Ausencia de listas de idiomas y de benchmarks estandar: no hay MMLU, HumanEval, GSM8K ni evaluaciones de instrucciones, por lo que la calidad en tareas reales no puede acotarse con datos del autor.
- Restricciones de licencia: se aplica la NVIDIA Nemotron Open Model License, no una licencia permisiva generica; las condiciones para uso comercial deben verificarse en el texto de la licencia antes de desplegar. Los cambios introducidos por Xylolabs se documentan en un fichero NOTICE.
- Compilacion en el primer arranque: la primera ejecucion compila los kernels y presenta latencia inicial alta, lo que afecta a despliegues con arranques frecuentes o autoscaling.
- Proyecto comunitario: el propio model card indica que no hay afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Metricas por texto disponibles solo en dos ficheros del repositorio (BENCHMARKS.md y accuracy-by-size.csv); la evaluacion de precision se limita a ventanas de 512 tokens, sin datos para contextos mas largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Proyecto oTensix: https://github.com/XylolabsInc/oTensix
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Coleccion de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Papers citados en los tags (arXiv): 2511.16664, 2504.03624, 2512.20856, 2512.20848, 2412.02595
