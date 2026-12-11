# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una distribucion cuantizada del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un conjunto de pesos reempaquetados y cuantizados en formatos block-floating-point (BFP4 y BFP8) que aprovechan las unidades matriciales de los NPU de Tenstorrent a traves de las pilas tt-metal, ttnn y tt-forge.

El modelo hereda la arquitectura y el conocimiento del Mistral-7B-v0.3 original: un transformer decoder-only de aproximadamente 7.000 millones de parametros, con una ventana de contexto de 32.768 tokens en su version 0.3. La aportacion de Xylolabs consiste en ofrecer los pesos en formatos bfloat4_b y bfloat8_b, con carpetas separadas para cada formato y variantes "packed" almacenadas como tiles de Tensix, de modo que el despliegue sobre hardware Tenstorrent no requiera conversion adicional.

La relevancia actual radica en la escasez de pesos optimizados para NPU de Tenstorrent: la mayoria del ecosistema de cuantizacion (GGUF, GPTQ, AWQ, EXL2) esta pensado para GPU convencionales. Este repositorio cubre ese hueco con metricas de divergencia KL frente a BF16 y con scripts de empaquetado y verificacion, lo que permite evaluar la perdida de calidad de forma objetiva antes de desplegar en produccion sobre silicio Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3) |
| Parametros totales | Aproximadamente 7.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el modelo base v0.3; no se detalla en la model card de la cuantizacion) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes packed en tiles Tensix |
| Idiomas soportados | No disponible en la model card (el modelo base es multilingue; la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-7B-v0.3 original: un transformer decoder-only con atencion de ventana deslizante (sliding window attention) y contexto extendido a 32.768 tokens en la version 0.3. Xylolabs no reentrena el modelo; aplica un proceso de cuantizacion post-entrenamiento (denominado tensix-bfp-gptq en el repositorio de codigo asociado) que convierte las matrices de atencion y MLP a formatos block-floating-point bfloat4_b y bfloat8_b, manteniendo el resto de tensores en bf16.

La innovacion tecnica principal es el empaquetado en tiles Tensix: las carpetas `bfp4-packed/` y `bfp8-packed/` almacenan los mismos valores que sus equivalentes sin empaquetar, pero en el formato de tile nativo del hardware, de modo que se cargan directamente con tensix-runner (version 1cd8d64 o posterior). La model card reporta que, tras descomprimir y comparar tensor a tensor, los valores son identicos a los de la carpeta original salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision del formato sin empaquetar son aplicables al empaquetado. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata exclusivamente de una redistribucion cuantizada.

## Capacidades

- Generacion de texto autoregresiva: continuacion de texto y generacion libre, ya que se distribuye el modelo preentrenado sin plantilla de chat.
- Razonamiento y conocimiento general heredados de Mistral-7B-v0.3 (sin evaluacion especifica publicada en esta cuantizacion).
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta version cuantizada.
- Multilingue: el modelo base es multilingue; la evaluacion KL de esta cuantizacion cubre texto en ingles y coreano.
- Sin soporte documentado de tool calling ni function calling nativo (el modelo base v0.3 no incluye plantilla de herramientas).
- Sin modo "thinking" explicito ni etiquetas think.
- Sin capacidades de vision ni audio.
- Compatibilidad con el ecosistema Hugging Face Transformers para carga en bf16 (las carpetas sin empaquetar) y con ttnn/tt-metal para ejecucion sobre Tensix.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: el formato packed permite cargar los pesos directamente como tiles Tensix con tensix-runner, evitando conversion en tiempo de ejecucion y aprovechando las unidades matriciales del NPU.
- Investigacion en cuantizacion block-floating-point: las metricas de divergencia KL (0,01882 para BFP4 y 0,00040 para BFP8 frente a BF16) permiten estudiar el compromiso entre tamano y calidad en un modelo de referencia de 7B.
- Servicio de generacion de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 4,463 GB empaquetada, lo que facilita alojar el modelo en DRAM limitada de un NPU o en sistemas embebidos con acelerador Tensix.
- Prototipado de pipelines de inferencia sobre tt-metal/ttnn: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la integridad de los pesos y el round-trip en dispositivo antes de integrar en produccion.
- Evaluacion comparativa de formatos de cuantizacion: al incluir BFP4 y BFP8 en el mismo repositorio con la misma metodologia KL, es util para decidir que formato emplear segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Fine-tuning o adaptacion posterior sobre el modelo base: al estar bajo Apache 2.0 y mantener el formato safetensors estandar en las carpetas sin empaquetar, se puede partir de estos pesos para experimentos de ajuste y luego recuantizar.

## Benchmarks y rendimiento

La model card reporta unicamente divergencia KL frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| BFP4 | 4,463 | 0,01882 |
| BFP4 packed | 4,466 | 0,01882 |
| BFP8 | 7,953 | 0,00040 |
| BFP8 packed | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: aproximadamente 4,5 GB para BFP4 y 8 GB para BFP8 en formato empaquetado; el modelo base en bf16 requiere en torno a 14 GB.
- Aceleradores objetivo: NPU Tenstorrent Wormhole y Blackhole (arquitectura Tensix), con las pilas tt-metal, ttnn y tt-forge.
- Carga en GPU convencional: posible con las carpetas sin empaquetar (`bfp4/`, `bfp8/`) usando Transformers con `dtype="bfloat16"` y `device_map="auto"`, aunque el beneficio de compresion solo se materializa en Tensix.
- Despliegue en Tensix: tensix-runner version 1cd8d64 o posterior para las carpetas packed.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no documentadas para estos formatos BFP; la cuantizacion no es compatible con GGUF ni con los kernels estandar de esas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix | ~7B | 32.768 (heredado) | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| mistralai/Mistral-7B-v0.3 (base) | ~7B | 32.768 | bf16 / fp16 | Apache 2.0 | GPU / CPU |
| Mistral-7B-Instruct-v0.3 | ~7B | 32.768 | bf16 y derivados GGUF/AWQ | Apache 2.0 | GPU / CPU |
| Cuantizaciones GGUF Q4_K_M de Mistral-7B | ~7B | 32.768 | Q4_K_M (4 bits) | Apache 2.0 | CPU / GPU (llama.cpp) |

La comparativa directa con cuantizaciones GGUF es relevante porque la propia model card usa Q4_K_M como referencia para fijar el limite de KL aceptable. La diferencia clave es el hardware: este repositorio esta pensado para NPU Tensix, mientras que GGUF, AWQ y GPTQ apuntan a CPU y GPU convencionales. No se dispone de comparaciones de rendimiento en tareas entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no esta ajustado para instrucciones ni para conversacion; usarlo como asistente requiere formateo manual o fine-tuning.
- Perdida de calidad en BFP4: la divergencia KL media es de 0,01882, unas 47 veces superior a la de BFP8 (0,00040); para tareas sensibles a la precision conviene validar con eval propia.
- Evaluacion KL limitada: solo cubre 8.184 posiciones de ingles y coreano; no hay datos de otros idiomas ni de dominios especializados (codigo, matematicas, textos largos).
- Compatibilidad restringida: los formatos BFP y el empaquetado en tiles Tensix no son compatibles con vLLM, llama.cpp, Ollama ni TGI; el despliegue esta condicionado al ecosistema Tenstorrent.
- Riesgo de alucinacion: inherente al modelo base de 7B, sin mitigaciones adicionales documentadas en esta distribucion.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad para esta cuantizacion; se heredan los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y la atribucion al modelo base.
- Repositorio de gran tamano (40,1 GB): incluye las cuatro variantes (BFP4, BFP4 packed, BFP8, BFP8 packed); conviene descargar solo la carpeta necesaria con `--include`.
- Sin resultados de benchmarks de tareas: no es posible verificar el rendimiento en MMLU, HumanEval o GSM8K a partir de la informacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
