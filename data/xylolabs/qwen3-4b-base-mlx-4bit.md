# Xylolabs/Qwen3-4B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-4bit es una cuantizacion en 4 bits del modelo base Qwen/Qwen3-4B-Base, preparada por Xylolabs para su ejecucion con MLX, el framework de arrays y aprendizaje automatico de Apple para silicio propio (series M). El problema que resuelve es el de desplegar un modelo de 4.000 millones de parametros en equipos Apple con memoria unificada limitada: los pesos cuantizados ocupan 2,48 GB frente a los 4,27 GB de la variante de 8 bits del mismo autor, lo que permite inferencia local en portatiles y equipos de sobremesa con Apple silicon.

El modelo conserva la arquitectura y el entrenamiento del Qwen3-4B-Base original, pero no es un modelo afinado para instrucciones: es un modelo base, pensado para generacion de texto y para servir como punto de partida de tareas de continuacion, evaluacion de perplejidad o ajuste posterior. La ficha del autor documenta una evaluacion de fidelidad frente a la referencia en BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out, con resultados de 0,024561 y 91,70% en WikiText-2 respectivamente.

Su relevancia ahora es doble: por un lado, la cuantizacion en 4 bits con calidad medida permite ejecutar modelos de la familia Qwen3 en hardware de consumo Apple sin salir del ecosistema MLX; por otro, la licencia Apache-2.0 del modelo base facilita el uso comercial y la redistribucion, algo poco frecuente en modelos de este tamano con contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B-Base) |
| Parametros totales | no disponible (el autor del modelo base declara 4B en el nombre; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; la informacion disponible se limita a que se trata de una cuantizacion de Qwen/Qwen3-4B-Base con `base_model_relation: quantized`, empaquetada para `mlx-lm`. Por la nomenclatura del modelo base se trata de un transformer decoder-only de la familia Qwen3, pero no se detallan en la informacion proporcionada el numero de capas, dimensiones, atencion, composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada es la propia cuantizacion en 4 bits y su evaluacion de fidelidad frente a la referencia en BF16. El autor publica divergencia KL y acuerdo top-1 sobre WikiText-2 y sobre un conjunto held-out, ademas de un CSV completo (`accuracy-by-size.csv`) y un `BENCHMARKS.md` con comparativas frente a otras cuantizaciones. El changelog indica que el 2026-12-02 se sustituyeron los pesos de 4 bits por una compilacion de 2,48 GB. No se documenta en la informacion disponible el metodo exacto de cuantizacion (por ejemplo, grupo de cuantizacion o calibracion).

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts, tal como corresponde a un modelo base.
- Contexto de hasta 32K tokens segun la tabla de la model card, adecuado para documentos largos y conversaciones multi-turno.
- Ejecucion nativa en MLX sobre Apple silicon, con la libreria `mlx-lm` y el comando `mlx_lm.generate`.
- Cuantizacion 4-bit con peso de 2,48 GB, lo que reduce la huella de memoria frente a la variante de 8 bits (4,27 GB).
- Capacidad de ajuste posterior: al ser un modelo base con licencia Apache-2.0, puede servir de punto de partida para fine-tuning.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada (el modelo es base y no se documentan estas capacidades).

## Casos de uso

- Generacion local en portatiles Apple: con 2,5 GB de pesos en 4 bits, el modelo cabe comodamente en la memoria unificada de un Mac con 16-32 GB, lo que permite prototipar generacion de texto sin GPU dedicada ni conexion a la nube.
- Continuacion de texto y autocompletado en documentos largos: el contexto de 32K permite procesar articulos, informes o transcripciones completas y generar continuaciones coherentes con el material previo.
- Evaluacion de perplejidad y calidad de cuantizaciones: el autor publica divergencia KL y acuerdo top-1, de modo que el modelo sirve como referencia propia para comparar otras cuantizaciones del mismo Qwen3-4B-Base.
- Ajuste fino posterior (fine-tuning) en pipelines de investigacion: al ser un modelo base, es un candidato natural para SFT o LoRA sobre dominios especificos, con la ventaja de una licencia Apache-2.0 y de pesos que caben en un solo equipo.
- Banco de pruebas de despliegue MLX: permite validar el flujo `mlx-lm` (generacion, servidor, integracion en aplicaciones) antes de escalar a modelos mayores de la familia Qwen3.
- Generacion de texto en el borde (edge) para dispositivos Apple: la combinacion de 2,48 GB y MLX lo hace viable en escenarios de inferencia local sin servidor, como aplicaciones de escritorio o asistencia off-line.
- Comparacion de sistemas de cuantizacion: los datos de KL y top-1 frente a la referencia BF16 permiten medir el impacto de las cuantizaciones de 4 y 8 bits en tareas de lenguaje.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70% | 0,019352 | 93,04% |
| Xylolabs MLX 8-bit | 4,27 GB | 0,001638 | 97,18% | 0,001325 | 97,52% |

La referencia de comparacion es BF16. No se han publicado en la informacion disponible resultados de benchmarks de tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: 2,48 GB de pesos en cuantizacion 4-bit; la model card recomienda equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada, aunque por tamano de pesos el modelo cabria en equipos de mucha menor memoria; no se detallan los requisitos minimos.
- GPU recomendadas: no se documentan GPU NVIDIA o AMD; el modelo esta pensado para Apple silicon con MLX.
- Compatibilidad con GPU de consumo: el modelo cabe en Apple silicon de gama de consumo por tamano de pesos (2,48 GB), siempre que el formato MLX sea compatible; no se indica compatibilidad con RTX 4090 u otras GPU.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y el ecosistema MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4B (segun el nombre del base) | 32K | apache-2.0 | safetensors (MLX, 4-bit) | Hugging Face, 431 descargas |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4B (segun el nombre del base) | 32K | apache-2.0 | safetensors (MLX, 8-bit) | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B (segun el nombre) | no disponible | apache-2.0 | safetensors | Hugging Face |

La comparativa con otros modelos de 4B no cuantizados o de otros proveedores no esta disponible en la informacion proporcionada. En calidad de cuantizacion, la variante de 4 bits presenta mayor divergencia KL (0,024561 frente a 0,001638 en WikiText-2) y menor acuerdo top-1 (91,70% frente a 97,18%) que la de 8 bits, a cambio de reducir el tamano de 4,27 GB a 2,48 GB.

## Limitaciones y advertencias

- Es un modelo base, no afinado para instrucciones: no se debe esperar un comportamiento de asistente ni seguimiento fiable de instrucciones sin ajuste posterior o prompting muy controlado.
- La cuantizacion 4-bit introduce perdida de calidad respecto a BF16: divergencia KL de 0,024561 y acuerdo top-1 del 91,70% en WikiText-2 implican que aproximadamente un 8,3% de las predicciones top-1 difieren de la referencia.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de generacion segura; al ser un modelo base, la coherencia no garantiza correccion.
- Idiomas: la informacion sobre idiomas soportados no esta disponible.
- Licencia Apache-2.0: permite uso comercial y redistribucion con atribucion; el autor indica que los cambios se listan en `NOTICE`, por lo que conviene revisar ese archivo antes de redistribuir.
- Portabilidad: los pesos estan en formato MLX y requieren Apple silicon y `mlx-lm`; no se documenta conversion a GGUF ni soporte para otros frameworks.
- Alucinacion y sesgos concretos del modelo base Qwen3-4B-Base: no disponibles en la informacion proporcionada.
- El tamano del repo es de 2,5 GB y el recuento de parametros del repo no esta verificado; las cifras de parametros proceden del nombre del modelo base, no de un conteo confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
