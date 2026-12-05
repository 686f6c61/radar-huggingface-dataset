# VladShash/ape-warm-start-extended-no-hints-sft-2ep

## Resumen

ape-warm-start-extended-no-hints-sft-2ep es un ajuste fino supervisado (SFT) publicado por el usuario VladShash en Hugging Face. Se construye sobre el modelo VladShash/ape-warm-start-extended-cleaned-2ep, que a su vez parte de la familia Qwen3 (la etiqueta `qwen3` aparece en los metadatos del repositorio). El modelo tiene 4.022.468.096 parametros totales segun los pesos en safetensors, lo que lo situa en la franja de 4B, y se distribuye en un repositorio de 8,8 GB.

El nombre del modelo sugiere un entrenamiento orientado a seguir instrucciones sin pistas adicionales ("no hints"), es decir, un SFT sobre un dataset conversacional etiquetado como "sft". El autor no documenta la composicion del dataset, los idiomas soportados ni los resultados de evaluacion, y la model card es practicamente la plantilla autogenerada por el Trainer de Hugging Face.

La relevancia de esta ficha es limitada pero util como referencia: se trata de un modelo de investigacion de nicho, sin descargas ni likes en el momento de la consulta, con licencia "other" y sin benchmarks publicados. Resulta adecuado para quien quiera reproducir el pipeline de ajuste (llama-factory, entrenamiento completo en 8 GPU) o inspeccionar el estado intermedio de una cadena de fine-tuning sobre Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3, segun la etiqueta `qwen3` incluida en los metadatos del repositorio. El modelo base inmediato es VladShash/ape-warm-start-extended-cleaned-2ep, y este ajuste se ha realizado con llama-factory en modo "full" (fine-tuning completo de todos los parametros, no LoRA). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO posteriores al SFT.

Los hiperparametros declarados en la model card son: learning rate 1e-05, batch size total 8 (1 por dispositivo en 8 GPU), 2 epocas, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5 %, semilla 42. El entrenamiento se ejecuto en modo multi-GPU con 8 dispositivos y se genero con Transformers 4.57.6, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2. No se documenta ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el formato es conversacional, por lo que el modelo esta pensado para diálogos multi-turno.
- Ajuste supervisado sobre dataset "sft": se espera que siga instrucciones, aunque no se detalla el esquema de prompts ni el formato de chat exacto.
- Hereda las capacidades del modelo base Qwen3 subyacente (razonamiento, codigo, matematicas), si bien no se han verificado ni documentado para este checkpoint concreto.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre fine-tuning completo: sirve como checkpoint de referencia para estudiar el efecto de un SFT de 2 epocas sobre un modelo base Qwen3 de 4B, comparando con el checkpoint anterior (ape-warm-start-extended-cleaned-2ep).
- Reproduccion de pipelines con llama-factory: los hiperparametros estan documentados, lo que permite replicar el entrenamiento en un cluster de 8 GPU y validar la receta.
- Generacion de texto conversacional en entornos controlados: para prototipos internos de chatbot donde no se requiere licencia comercial clara y se acepta la ausencia de benchmarks.
- Evaluacion comparativa de checkpoints intermedios: util para medir deriva (drift) entre el modelo base y el ajustado en tareas de instrucciones.
- Base para posteriores ajustes (DPO, RLHF o LoRA): al ser un modelo de 4B en safetensors, se puede tomar como punto de partida para etapas adicionales de alineamiento.
- Experimentacion academica sobre "no hints": si el nombre refleja el objetivo del dataset, puede emplearse para estudiar como afecta eliminar pistas en el prompt de entrenamiento al comportamiento del modelo.

## Benchmarks y rendimiento

El model-index de la model card declara el nombre "ape-no-hints-full-sft-2ep" pero con la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos (4,02B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: unos 4-5 GB de pesos; en 4 bits: unos 2,5-3 GB. No se publican versiones cuantizadas oficiales, por lo que habria que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia de gran lote; para inferencia individual basta una RTX 4090 (24 GB) o incluso una RTX 3090/4080 en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en 8 GB o mas si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama si se generan pesos GGUF, y vLLM para servir en produccion.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| ape-warm-start-extended-no-hints-sft-2ep | 4,02B | no disponible | other | no | Hugging Face (0 descargas) |
| Qwen3-4B (modelo de referencia de la familia) | ~4B | no disponible en esta ficha | segun Qwen3 | no consultado | Hugging Face |
| VladShash/ape-warm-start-extended-cleaned-2ep (modelo base) | no disponible | no disponible | no disponible | no | Hugging Face |

La comparacion con Qwen3-4B es aproximada: la informacion disponible solo confirma la etiqueta `qwen3` y el tamano de 4,02B, sin que se pueda verificar la variante exacta ni el contexto. No se dispone de datos de rendimiento para ninguno de los tres, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen3, es previsible que arrastre sesgos del corpus original, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no evaluado; la ausencia de benchmarks impide estimar la fiabilidad factual.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento fuera del ingles o del dataset de entrenamiento.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial no esta claro y requiere contactar con el autor o revisar el modelo base.
- Estado de publicacion: 0 descargas y 0 likes, model card autogenerada sin secciones completadas ("More information needed" en descripcion, usos y datos), lo que indica un checkpoint de investigacion no validado.
- Sin versiones cuantizadas ni pesos GGUF: el despliegue en entornos de bajo consumo requiere conversion manual.
- Trazabilidad limitada: el modelo base es a su vez otro checkpoint del mismo autor, sin documentacion publica sobre el dataset "sft" utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/ape-warm-start-extended-no-hints-sft-2ep
- Modelo base: https://huggingface.co/VladShash/ape-warm-start-extended-cleaned-2ep
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
