# Xylolabs/Qwen3-4B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-4bit es una cuantizacion en 4 bits del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple silicon mediante la libreria mlx-lm. El modelo conserva la arquitectura y el entrenamiento del original de Qwen; el trabajo de Xylolabs se limita a la cuantizacion y a la validacion de la perdida de calidad frente a la referencia en BF16.

La relevancia practica de esta variante es que reduce el checkpoint a 2,48 GB, lo que permite ejecutar un modelo de 4 mil millones de parametros en equipos con memoria unificada de Apple, con una ventana de contexto declarada de 32K tokens. La model card reporta una divergencia KL de 0,0246 sobre WikiText-2 y una coincidencia top-1 del 91,70 % frente al modelo BF16 de referencia.

Al tratarse de un modelo base (no instruct), no incorpora ajuste por instrucciones ni plantilla de chat: esta pensado para continuacion de texto y para servir de punto de partida a fine-tuning, no para uso conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, modelo base); detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B-Base) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del checkpoint | 2,48 GB |
| Modelo base | Qwen/Qwen3-4B-Base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3. Xylolabs no publica en la informacion disponible el metodo exacto de cuantizacion (por ejemplo, si se aplica GPTQ, AWQ o cuantizacion simple de pesos y activaciones), ni los hiperparametros empleados. El repositorio asociado en GitHub se denomina tensix-bfp-gptq, lo que sugiere el uso de GPTQ, aunque no se detalla en la model card.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF o DPO; al ser un modelo base, es esperable que no haya pasado por ajuste de instrucciones, pero no se confirma en la informacion proporcionada. La model card incluye un changelog que indica que el 2 de diciembre de 2026 se reemplazo un checkpoint de 4 bits de 2,26 GB por uno de 2,48 GB, reduciendo la KL de WikiText-2 de 0,0686 a 0,0246.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts, propio de un modelo base.
- Razonamiento y conocimiento general heredados del modelo Qwen3-4B-Base, sin datos cuantificados en la informacion disponible.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, no verificada con benchmarks en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible (los modelos base no suelen incluir plantillas de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria fine-tuning o un framework externo.
- Capacidades multilingues: no disponibles como dato declarado; el modelo base Qwen3 es multilingue, pero no se especifica en esta ficha.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Fine-tuning especifico de dominio en Apple silicon: el checkpoint de 2,48 GB permite adaptar el modelo base a tareas concretas (clasificacion, extraccion, generacion especializada) en equipos con memoria unificada, evitando el coste de entrenar desde cero.
- Prototipado local de aplicaciones de generacion de texto: con mlx-lm se puede lanzar inferencia en un Mac con 32K de contexto para validar prompts y flujos antes de pasar a produccion en GPU.
- Continuacion de texto y autocompletado en herramientas de escritura: al ser un modelo base, encaja en tareas de continuacion de parrafos o documentos tecnicos donde no se requiere formato conversacional.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir texto diverso a partir de prefijos para aumentar datasets de ajuste, con la ventaja de ejecutarse en hardware de consumo.
- Experimentacion academica con cuantizacion: sirve como referencia para medir el impacto de la cuantizacion 4-bit frente a BF16 usando las metricas KL y top-1 que publica el autor.
- Evaluacion de pipelines MLX: util para desarrolladores que quieran integrar mlx-lm en aplicaciones macOS y necesiten un modelo de 4B con contexto largo y huella de memoria reducida.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente al modelo BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70 % | 0,019352 | 93,04 % |
| Xylolabs MLX 8-bit | 4,27 GB | 0,001638 | 97,18 % | 0,001325 | 97,52 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 2,48 GB; con cache KV para 32K de contexto se recomienda al menos 8 GB de memoria unificada en Apple silicon, aunque la model card solo lista configuraciones de 128, 256 y 512 GB.
- GPU recomendadas: Apple silicon con memoria unificada (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se soporta en GPU NVIDIA o AMD mediante MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; no aplica a GPU dedicadas por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-Base-MLX-4bit --prompt "..."`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4B | 32K | MLX 4-bit (2,48 GB) | Apache-2.0 | Cuantizacion 4-bit para Apple silicon |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4B | 32K | MLX 8-bit (4,27 GB) | Apache-2.0 | Mayor fidelidad (KL 0,0016 en WikiText-2) |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de datos de comparacion con otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para seguir instrucciones ni para mantener conversaciones; usarlo como asistente requiere fine-tuning o tecnicas de prompting especificas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, sin datos cuantificados en la informacion disponible.
- La cuantizacion 4-bit introduce perdida de calidad medible: top-1 de 91,70 % en WikiText-2 frente al 97,18 % de la variante 8-bit; para tareas sensibles a la precision conviene usar 8-bit o BF16.
- Idiomas soportados no declarados en esta ficha; la cobertura multilingue del modelo base Qwen3 no se verifica aqui.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que se aplican los mismos terminos que el modelo base y que los cambios figuran en el archivo NOTICE.
- Compatibilidad limitada: solo funciona en Apple silicon mediante MLX; no es portable a otros backends sin reconvertir pesos.
- El recuento de parametros no esta verificado y el tamano del checkpoint no debe usarse para inferir el numero exacto de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
