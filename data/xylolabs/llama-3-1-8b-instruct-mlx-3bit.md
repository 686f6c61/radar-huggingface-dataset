# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen

Llama-3.1-8B-Instruct-MLX-3bit es una cuantizacion de 3 bits (4,20 bits efectivos por peso) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion eficiente en hardware Apple Silicon. El modelo base es un transformer autorregresivo de 8.030.261.248 parametros desarrollado por Meta, afinado con SFT y RLHF para uso conversacional, con una ventana de contexto de 128.000 tokens y capacidad multilingue (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).

El problema que resuelve esta variante es el de la huella de memoria: al comprimir los pesos a aproximadamente 4,2 GB, permite ejecutar un modelo de 8B en equipos con memoria unificada limitada (Mac con 16 GB o menos) donde la version BF16 (unos 16 GB) no cabria con comodidad. La cuantizacion se ha calibrado con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques con group_size=64, y aplica precision mixta: embeddings y lm_head en 8 bits, v_proj en 6 bits y el resto de proyecciones de atencion y MLP en 3 bits, con las normas en float16.

Es relevante ahora porque el ecosistema MLX permite aprovechar la GPU unificada de los Mac para inferencia local de modelos de 8B con contexto largo, y esta ficha documenta el compromiso real entre tamano y calidad: frente a la variante de 4 bits del mismo autor, la de 3 bits pierde aproximadamente 2,5 puntos de acuerdo top-1 en WikiText-2 y uno de los 7 aciertos de la comprobacion de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), base Llama 3.1 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 3 bits afin con group_size=64 (4,20 bits efectivos/peso); mezcla: embed_tokens y lm_head 8 bits, v_proj 6 bits, q/k/o_proj y gate/up/down_proj 3 bits, norms float16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun model card del base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (model.safetensors, 4,2 GB de repo) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original de Meta: transformer denso autorregresivo con GQA para mejorar la escalabilidad de la inferencia, entrenado sobre mas de 15 billones de tokens de una mezcla nueva de datos publicos en linea, con corte de conocimiento en diciembre de 2023. La version Instruct se alineo mediante supervised fine-tuning (SFT) y RLHF para preferencias humanas de utilidad y seguridad. Esta publicacion concreta no reentrena el modelo: solo convierte los pesos a MLX y los cuantiza, por lo que las capacidades linguisticas y de razonamiento son las del base, degradadas por la compresion.

La innovacion tecnica de esta ficha esta en el pipeline de cuantizacion: calibracion con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques, con un esquema de precision mixta que protege las capas mas sensibles (embeddings, lm_head y v_proj) mientras comprime agresivamente el resto. El resultado son 4,20 bits efectivos por peso y un fichero de 4,221 GB. El autor declara explicitamente que por debajo de 4,5 bits por peso el modelo esta pensado para entornos con memoria limitada y recomienda comparar con su variante de 4 bits (4,643 GB) cuando la memoria lo permita.

## Capacidades

- Generacion de texto conversacional multi-turno, con el formato de chat instruct de Llama 3.1.
- Razonamiento y respuesta a preguntas en ocho idiomas, incluido el espanol.
- Generacion de codigo y texto tecnico (modalidad de salida texto y codigo).
- Soporte de contexto largo de hasta 128.000 tokens, aunque la calidad en contextos muy largos puede degradarse mas que en el modelo BF16 por la cuantizacion de 3 bits.
- Uso como asistente tipo chat con instrucciones del sistema.
- Capacidades de tool calling y function calling: no confirmadas en la informacion disponible para esta variante cuantizada; el modelo base Llama 3.1 las soporta, pero no se documenta su preservacion tras la cuantizacion.
- Modo thinking: no disponible (el modelo base no lo incorpora).
- Vision y audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistente conversacional local en Mac: con 4,2 GB de pesos, el modelo cabe en equipos Apple Silicon de 16 GB de memoria unificada y permite un chatbot privado sin conexion, usando mlx-lm para la inferencia.
- Procesamiento de documentos largos en local: la ventana de 128.000 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en un portatil, sin enviar datos a la nube.
- Prototipado rapido de aplicaciones de IA generativa: desarrolladores que trabajan en macOS pueden iterar sobre prompts y flujos conversacionales con un modelo de 8B real antes de desplegar en servidores con GPUs.
- Generacion de codigo en entornos con restricciones de memoria: el modelo puede completar funciones y explicar fragmentos de codigo en un portatil, aunque para produccion conviene validar la salida por la perdida de calidad de la cuantizacion.
- Traduccion y redaccion multilingue en local: cubre espanol, ingles, frances, aleman, italiano, portugues, hindi y thai, util para equipos que manejan documentacion en varios idiomas sin infraestructura cloud.
- Educacion y experimentacion: sirve para que estudiantes e investigadores ejecuten un LLM alineado de 8B en hardware de consumo y estudien el impacto de la cuantizacion comparando las variantes de 3, 4, 6 y 8 bits del mismo autor.
- Filtrado y clasificacion de texto por lotes en local: con throughput moderado en Apple Silicon, puede clasificar correos, resenas o tickets en un Mac de sobremesa sin coste de API.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos contra la referencia BF16 de meta-llama/Llama-3.1-8B-Instruct (bos=128000, step=256):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Aciertos de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4,2 GB solo para los pesos; con overhead de MLX y cache KV para contexto largo, prever 6-8 GB de memoria unificada como minimo y bastante mas para aprovechar los 128.000 tokens de contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra) por el backend MLX. No esta pensado para GPUs NVIDIA o AMD, ya que el formato de pesos es MLX y no GGUF.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 16 GB o superior; en 8 GB de Mac resulta muy justo y limita el contexto util.
- Opciones de despliegue: mlx-lm (libreria oficial, comando mlx_lm.generate) y herramientas del ecosistema MLX como mlx_lm.server para exponer una API compatible. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Formato | Licencia |
|---|---|---:|---:|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 3-bit | 8,03B | 128k | 4,221 GB | MLX safetensors | Llama 3.1 Community |
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8,03B | 128k | 4,643 GB | MLX safetensors | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8,03B | 128k | ~16 GB | safetensors | Llama 3.1 Community |

La variante de 4 bits del mismo autor ofrece mejor fidelidad (88,53 % de top-1 en WikiText-2 frente al 86,02 % de la de 3 bits) con solo 0,42 GB mas, por lo que la de 3 bits solo tiene sentido cuando la memoria es el factor limitante. El modelo BF16 original es la referencia de calidad pero requiere aproximadamente cuatro veces mas memoria. No se dispone de datos de benchmarks estandar que permitan comparar con otros modelos de 8B como Mistral o Qwen en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: el acuerdo top-1 cae al 86,02 % en WikiText-2 y al 84,87 % en el conjunto held-out, y la comprobacion de respuestas baja a 5/7 frente a 6/7 de las variantes de 4, 6 y 8 bits.
- Mayor riesgo de alucinacion y de errores en tareas de razonamiento o codigo que el modelo BF16, especialmente en generaciones largas.
- La degradacion puede ser mas acusada en contextos muy largos, ya que la cuantizacion afecta a todas las proyecciones de atencion y MLP.
- El modelo base es estatico, con corte de conocimiento en diciembre de 2023; no conoce eventos posteriores.
- Sesgos heredados de los datos de entrenamiento de Llama 3.1, no mitigados por la cuantizacion.
- Licencia Llama 3.1 Community: permite uso comercial con condiciones (incluida la clausula de 700 millones de usuarios mensuales y las obligaciones de atribucion "Built with Llama"); es necesario revisar LICENSE y USE_POLICY.md antes de desplegar en produccion.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no es portable directamente a otras plataformas sin reconversion.
- El autor advierte explicitamente que por debajo de 4,5 bits por peso el modelo es para uso con memoria limitada, no para maxima calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de recetas de Llama: https://github.com/meta-llama/llama-recipes
- README de Llama 3: https://github.com/meta-llama/llama3
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
