# staccs/Muse-Glimmer-30B-lecore-mlx

## Resumen

Muse-Glimmer-30B-lecore-mlx es una cuantizacion mixta en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por el usuario staccs dentro del denominado ecosistema QwenCoin. El modelo base cuenta con 27.854.780.928 parametros (aproximadamente 27,85 mil millones) y se distribuye bajo licencia Apache 2.0. Esta version concreta aplica una cuantizacion de precision mixta donde el ancho de bits de cada capa lineal se selecciona mediante medicion, dando como resultado un peso total de aproximadamente 16,01 GB en tres ficheros safetensors.

La relevancia de esta ficha radica en que ilustra una tecnica de cuantizacion guiada por metricas (denominada leCore Unicron `requantize`) que asigna bits de forma greedy minimizando el dano medido en la distribucion de siguiente token (divergencia KL frente a fp16), en lugar de aplicar un ancho de bits uniforme. El resultado declarado es una perplejidad en WikiText-2 de 8,4699 frente a 9,8255 de una cuantizacion MLX 3-bit estandar, con un tamano ligeramente superior.

El modelo esta pensado para inferencia en Apple Silicon mediante mlx-lm. Es una exportacion solo de texto: el puerto de mlx-lm para Muse-Glimmer no incluye torre de vision, por lo que las capacidades multimodales del modelo base no estan disponibles en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada del base Muse-Glimmer-30B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.854.780.928 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--max-kv-size 8192` y el calculo de KV se hace a 8.192 tokens |
| Tipos de cuantizacion | MLX affine de precision mixta, grupo 64; histograma de capas lineales: 416 tensores a 4 bits (0 a 2 bits, 0 a 3 bits, 0 a 8/16 bits); embeddings 4-bit, lm_head 6-bit |
| Idiomas soportados | en (segun etiqueta `language` de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 ficheros, ~14,91 GiB de pesos (16,01 GB declarados en la tabla de resultados) |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-30B, un transformer decoder de aproximadamente 27,85 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta no ha sido reentrenada: solo se ha cuantizado, tal como indica el autor.

La innovacion tecnica de este repositorio es el procedimiento de asignacion de bits. Cada tensor lineal del decoder se cuantizo de forma aislada (MLX affine, grupo 64 durante la medicion) a 2, 3 y 4 bits, y el dano se midio como divergencia KL entre fp16 y la version cuantizada sobre las distribuciones de siguiente token, usando una mezcla de calibracion de 3.066 tokens de entrenamiento de WikiText-2, 1.022 tokens de codigo Python y una sonda estructurada de leCore (prosa, codigo, SQL, markdown). Los bits se asignaron de forma greedy: partiendo de 4 bits en todas las capas, se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta ajustar el tamano al presupuesto. La conversion final se realizo con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generacion de texto y conversacion: pipeline declarado `text-generation` y `conversational`, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matematicas: los benchmarks reportados incluyen GSM8K con resultados del 96,0 % en modo estricto, lo que sugiere capacidad de resolucion de problemas matematicos de varios pasos.
- Conocimiento general: evaluado con MMLU 5-shot (81,8 % en el subconjunto reportado).
- Generacion de codigo: la perplejidad sobre codigo Python (3,4615) y la inclusion de codigo en la calibracion indican competencia en este dominio, aunque no se reportan benchmarks especificos de codigo como HumanEval.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma de la model card.
- Capacidades especiales: modo thinking no disponible; vision no disponible en esta exportacion MLX (el repo GGUF complementario incluye un proyector `mmproj` f16 para entrada de imagenes en llama.cpp).

## Casos de uso

- Asistencia conversacional en local sobre Apple Silicon: el modelo puede gestionar dialogos multi-turno en un Mac con 24 o 36 GB de memoria unificada, gracias a que los pesos ocupan unos 16 GB y la plantilla de chat ya viene incluida.
- Generacion de codigo en estaciones de trabajo de desarrollo: con una perplejidad baja en codigo Python y capacidad demostrada en GSM8K, es adecuado para autocompletado y generacion de funciones en entornos sin GPU dedicada, usando mlx-lm.
- Prototipado de razonamiento matematico y resolucion de problemas: el 96 % en GSM8K (subconjunto de 100 problemas) lo hace util para validar pipelines de razonamiento antes de desplegar en produccion.
- Evaluacion de tecnicas de cuantizacion: al publicar histogramas de bits, calibracion y perplejidades comparadas con 3-bit estandar, sirve como referencia reproducible para investigadores que estudien cuantizacion de precision mixta.
- Despliegue en entornos con restricciones de memoria: con 24 GB de memoria unificada el modelo cabe holgadamente (15,01 GiB incluyendo KV a 8.192 tokens), lo que permite ejecutarlo en portatiles de gama alta.
- Investigacion sobre eficiencia de inferencia: la comparacion entre el mix leCore y el 3-bit estandar permite analizar el compromiso entre tamano y calidad en tareas de texto.

## Benchmarks y rendimiento

Resultados reportados por el autor (lm-eval-harness 0.4.9, pesos desquantizados a bf16 en GPU). MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 81,8 % | 96,0 % | 96,0 % |
| 3-bit affine estandar, grupo 64 (simulado) | 78,6 % | 90,0 % | 90,0 % |

Perplejidad sobre held-out (WikiText-2 test y una porcion distinta de codigo Python, secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | Ppl WikiText-2 (32.704 tok) | Ppl codigo Python (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 8,2001 | 3,2983 |
| Este repo (leCore Unicron mix) | 16,01 | 4,597 | 8,4699 | 3,4615 |
| MLX 3-bit estandar, grupo 64 | 12,19 | 3,500 | 9,8255 | 4,1635 |

No se ejecutaron benchmarks de tareas downstream segun el autor.

## Requisitos de hardware

- VRAM/memoria estimada: 15,01 GiB en total (14,91 GiB de pesos mas 0,10 GiB de KV en fp16 a 8.192 tokens); el estado de atencion lineal no se contabiliza.
- GPU recomendadas: Apple Silicon mediante MLX (mlx-lm). El autor indica compatibilidad con Mac de 24 GB, 36 GB y 128 GB (Strix Halo con pool HIP medido de 107,87 GiB).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada. En un Mac de 36 GB puede requerirse elevar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Opciones de despliegue: mlx-lm (soporte actual). TensorFold (ROCm, MLX, MPS) esta en desarrollo con PRs abiertos (#4, #5, #6) y sin generacion de tokens verificada. La variante GGUF del mismo autor esta pensada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-lecore-mlx (este repo) | ~27,85 mil M | no disponible | MLX safetensors 3-bit mixto | Apache 2.0 | Hugging Face, 232 descargas |
| Muse-Glimmer-30B-lecore-GGUF (mismo autor) | ~27,85 mil M | no disponible | GGUF (llama.cpp), 36,63 GB | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B (base) | ~27,85 mil M | no disponible | safetensors (bf16) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la informacion proporcionada, por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: la perplejidad en WikiText-2 sube de 8,2001 (bf16) a 8,4699, y la de codigo Python de 3,2983 a 3,4615.
- Los benchmarks reportados usan subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido de muestreo estimado de ±2-4 puntos; no deben interpretarse como resultados completos.
- La exportacion MLX es solo de texto: no incluye torre de vision, por lo que no puede procesar imagenes aunque el modelo base sea multimodal.
- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta evaluado y podria degradarse.
- La perplejidad de contexto corto no captura toda la calidad del modelo; el autor recomienda verificar las salidas en el caso de uso concreto.
- El soporte de tool calling, agentes y modo thinking no esta documentado en la informacion disponible.
- El ecosistema QwenCoin y TensorFold asociado esta en estado temprano: los loaders de TensorFold siguen en PRs abiertos y no se ha generado ningun token desde ningun checkpoint segun la propia model card.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene verificar la model card original de meta-models/Muse-Glimmer-30B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Glimmer-30B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante GGUF: https://huggingface.co/staccs/Muse-Glimmer-30B-lecore-GGUF
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- QwenCoin: https://github.com/staccDOTsol/qwencoin
