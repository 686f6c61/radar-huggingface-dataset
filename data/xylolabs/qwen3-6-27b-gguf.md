# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 26.895.998.464 parametros (aproximadamente 27B) orientado a generacion de texto conversacional, con soporte opcional de vision mediante proyectores multimodales separados (mmproj). El repositorio ofrece un abanico amplio de cuantizaciones, desde Q8_0 (28,596 GB) hasta IQ1_S (7,150 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo de 24 GB hasta aceleradores de centro de datos.

La relevancia de esta publicacion radica en la combinacion de un modelo de ~27B con cuantizaciones calibradas mediante imatrix y tecnicas OBS/GPTQ, acompanadas de metricas de fidelidad (KL divergence y top-1 agreement frente a los pesos BF16 de referencia). Ademas, el repositorio incluye proyectores de vision (mmproj) en F16 y Q8_0, lo que anade capacidades multimodales al modelo de texto. La licencia Apache 2.0 facilita el uso comercial y la integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.6-27B); no se detalla en la informacion disponible si es denso o MoE |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor (128K en configuraciones de 48 GB; 32K en 24 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q4_K_S, Q5_K_M, Q3_K_M, Q2_K, IQ4_NL, IQ3_XXS, IQ3_S, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base mas alla de identificarlo como Qwen/Qwen3.6-27B. Los pesos originales de referencia estaban en BF16 y Xylolabs realizo la conversion a GGUF y la cuantizacion, empleando matrices de importancia (imatrix) especificas: `Qwen3.6-27B-Q4_K_M.imatrix` para el archivo Q4_K_M, y `Qwen3.6-27B.imatrix` para Q6_K y Q8_0. La actualizacion del 7 de diciembre de 2026 indica que Q8_0 se mejoro con OBS/GPTQ (KL media 0,00208). El archivo Q4_K_M no incluye capa MTP (multi-token prediction).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La unica innovacion documentada en este repositorio es el proceso de cuantizacion calibrada con imatrix y OBS/GPTQ, con metricas de fidelidad publicadas frente a los pesos BF16.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3.6-27B; no se detallan benchmarks en la informacion disponible).
- Soporte de vision opcional mediante proyectores mmproj (F16 o Q8_0), que se pasan a llama.cpp con `--mmproj`; requiere usar Q8_0 o Q6_K del modelo de texto.
- Modo de razonamiento controlable: la linea de ejemplo usa `--reasoning off`, lo que indica que el modelo soporta etiquetas think para razonamiento explicito.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional (tag `conversational`).
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de 24 GB: usando Q4_K_M (16,8 GB) con 32K de contexto, el modelo cabe en una RTX 4090 o RTX 3090 y permite conversaciones multi-turno en ingles y coreano sin depender de la nube.
- Analisis de documentos e imagenes en local: combinando Q6_K o Q8_0 con el proyector mmproj-Qwen3.6-27B-Q8_0 (0,629 GB) se habilita entrada visual para tareas de descripcion de imagenes o extraccion de informacion, con 32K-128K de contexto segun VRAM.
- Despliegue en servidores con H100 (80 GB): usando Q8_0 (28,6 GB) se alcanzan 256K de contexto, adecuado para procesar documentos largos o historiales extensos en un unico prompt.
- Ejecucion en Apple Silicon de gama alta: en Mac Studio M5 Max o M5 Ultra con memoria unificada de 128 GB o mas, Q8_0 ofrece 256K de contexto con fidelidad cercana al BF16 (top-1 del 98,873% en held-out).
- Entornos con memoria muy limitada: las cuantizaciones IQ1_S (7,15 GB) e IQ2_XXS (8,43 GB) permiten ejecutar el modelo en GPUs de 8-12 GB o en portatiles, a costa de mayor divergencia respecto al BF16.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL divergence y top-1 agreement por archivo, lo que permite a investigadores medir el impacto de cada cuantizacion en sus propias tareas antes de elegir un archivo para produccion.
- Integracion en pipelines de generacion de texto con llama.cpp: la compatibilidad con llama-cli y la bandera `--jinja` facilitan el uso de plantillas de chat en aplicaciones de servidor o scripts.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (WikiText-2 KL, top-1, held-out KL y top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,596 GB | 0,002932 | 98,770% | 0,000940 | 98,873% |
| Q6_K | 22,431 GB | 0,005024 | 97,873% | 0,002893 | 97,833% |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569% | 0,019468 | 95,510% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio remite a BENCHMARKS.md para comparaciones externas, pero su contenido no esta incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~7,15 GB (IQ1_S) hasta ~28,6 GB (Q8_0) solo para pesos; el contexto adicional consume memoria proporcional, por lo que 256K de contexto requiere GPUs de 80 GB o mas.
- GPU recomendadas segun el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M (16,8 GB), contexto 32K.
  - RTX 5090 (32 GB): Q6_K (22,4 GB), contexto 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 (28,6 GB), contexto 128K.
  - H100 (80 GB): Q8_0, contexto 256K.
  - RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), GPU de centro de datos de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): Q8_0, contexto 256K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o cuantizaciones menores (IQ1-IQ3) para GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, con `--jinja` y `--mmproj` para vision); el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-GGUF | ~27B | hasta 256K | Apache 2.0 | GGUF, 15 cuantizaciones + mmproj |
| Qwen/Qwen3.6-27B (base) | ~27B | no disponible | Apache 2.0 | safetensors BF16 |
| Otros modelos de ~27B | no disponible | no disponible | no disponible | no disponible |

La unica alternativa identificable en la informacion proporcionada es el modelo base Qwen/Qwen3.6-27B, del que este repositorio es una cuantizacion GGUF. No se dispone de datos sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ1_M, IQ2_XXS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q2_K, Q3_K_M) estan marcadas como "pending" o "pending*" en la model card y destinadas a entornos con memoria limitada; su fidelidad no se publica y cabe esperar mayor degradacion.
- Varios archivos figuran como "pending", lo que indica que pueden no estar disponibles o no haber sido validados en el momento de la publicacion.
- El Q4_K_M no incluye capa MTP, por lo que no se beneficia de esa capacidad si el modelo base la ofrece.
- La vision requiere usar Q8_0 o Q6_K junto con un proyector mmproj; Q4_K_M no esta indicado para imagenes segun la model card.
- Riesgo de alucinacion: no se documenta; es una caracteristica general de los modelos de lenguaje y debe mitigarse en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; el repositorio incluye el archivo LICENSE.
- El contexto maximo de 256K depende del hardware; en GPUs de 24 GB el autor recomienda limitarse a 32K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/BENCHMARKS.md
