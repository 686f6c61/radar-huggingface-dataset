# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen

Llama-3.1-8B-MLX-6bit es una versión cuantizada a 6 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada en formato MLX para su ejecución sobre Apple Silicon. No se trata de un modelo nuevo, sino de una conversión de pesos que preserva la arquitectura y el comportamiento del modelo original de Meta mientras reduce el espacio en disco a 6,90 GB y permite inferencia local en hardware de Apple mediante la librería MLX.

El modelo subyacente, Llama 3.1 8B, es un transformer autorregresivo con Grouped-Query Attention (GQA), entrenado sobre más de 15 billones de tokens con una ventana de contexto de 128 000 tokens. La versión instruction-tuned fue alineada mediante SFT y RLHF. Esta conversión concreta mantiene la licencia Llama 3.1 Community License y está pensada para desarrolladores que quieren ejecutar el modelo en Macs sin depender de GPUs dedicadas.

La relevancia de esta ficha radica en que la cuantización a 6 bits busca un equilibrio entre tamaño y fidelidad: según los datos del autor, la divergencia KL frente a la referencia BF16 en GPU completa es de 0,002927 en WikiText-2, con una tasa de coincidencia top-1 del 97,12%. Es, por tanto, una opción orientada a preservar calidad frente a cuantizaciones más agresivas de 4 o 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) |
| Parametros totales | 8 030 261 248 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica tambien variantes de 8, 4 y 3 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun el modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original: un transformer autorregresivo con GQA para mejorar la escalabilidad de la inferencia, entrenado sobre una mezcla nueva de datos online publicos que suma mas de 15 billones de tokens, con corte de conocimiento en diciembre de 2023. Las versiones instruction-tuned se alinearon con SFT y RLHF para ajustarse a las preferencias humanas en cuanto a utilidad y seguridad.

Esta release no reentrena ni modifica el modelo: Xylolabs convierte y cuantiza los pesos originales (commit `d04e592bb4f6`) al formato MLX con precision de 6 bits. La innovacion tecnica de la ficha es, por tanto, la propia cuantizacion y su evaluacion: el autor reporta metricas de divergencia KL y coincidencia top-1 frente a una referencia BF16 ejecutada en GPU completa, con un control de auto-KL de 0,000000, lo que permite valorar la perdida de fidelidad de forma cuantitativa. No se detalla en la informacion disponible el algoritmo exacto de cuantizacion empleado (por ejemplo, si es GPTQ, group-wise o de otro tipo).

## Capacidades

- Generacion de texto y conversacion multi-turno en ocho idiomas declarados por el modelo base.
- Generacion de codigo y tareas de texto-a-codigo, ya que el modelo base se entrena sobre texto y codigo multilingue.
- Razonamiento general y respuesta a instrucciones, gracias al ajuste SFT y RLHF del modelo original.
- Soporte de contexto largo de hasta 128 000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidad de servir como modelo base para generacion de datos sinteticos y destilacion, segun la model card de Meta.
- No se declara soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible; estas capacidades deben validarse contra el modelo base y no se atribuyen a esta conversion.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar en formato MLX y ocupar 6,90 GB, permite ejecutar un modelo de 8B en equipos Apple sin GPU dedicada, usando la libreria MLX como runtime.
- Prototipado de asistentes conversacionales: la ventana de 128 000 tokens permite mantener historiales largos y contexto de documentos en una sola sesion durante el desarrollo.
- Procesamiento de documentos largos en local: resumen y extraccion de informacion de contratos, informes o articulos que superan la ventana de modelos mas pequenos, con la ventaja de no enviar datos a la nube.
- Generacion de codigo en entornos de desarrollo sobre macOS: el modelo base cubre texto y codigo multilingue, y la cuantizacion de 6 bits mantiene una coincidencia top-1 del 97,12% en WikiText-2, lo que reduce el riesgo de degradacion frente a variantes de 4 o 3 bits.
- Evaluacion y comparacion de cuantizaciones: util para equipos que quieran medir el impacto de 6 bits frente a 8, 4 y 3 bits usando las metricas KL y top-1 publicadas por el autor.
- Generacion de datos sinteticos y destilacion: el modelo base esta autorizado para mejorar otros modelos mediante datos sinteticos, y esta variante permite hacerlo en hardware de consumo Apple.
- Traduccion y atencion multilingue: con soporte declarado de espanol, ingles, aleman, frances, italiano, portugues, hindi y thai, puede usarse para tareas de traduccion o asistencia en esos idiomas.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa, no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 6,90 GB | 0,002927 | 97,12% | 0,001657 | 97,94% | 0,002140 | 97,20% | 6/7 |
| MLX 8-bit | 8,54 GB | 0,000621 | 98,10% | 0,000415 | 98,69% | 0,000571 | 98,10% | no disponible |
| MLX 4-bit | 4,64 GB | 0,038611 | 90,68% | 0,024559 | 92,86% | 0,027745 | 90,04% | no disponible |
| MLX 3-bit | 4,164 GB | 0,129544 | 85,14% | 0,075244 | 88,33% | 0,102968 | 83,92% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 6,90 GB de pesos en 6 bits; conviene reservar memoria adicional para el contexto y los estados intermedios, por lo que se recomienda un minimo practico de 10-12 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante la libreria MLX; no esta pensado para GPUs NVIDIA o AMD con CUDA.
- Cabe en equipos de consumo Apple con al menos 16 GB de memoria unificada; en configuraciones de 8 GB el margen sera muy ajustado, especialmente con contextos largos.
- Despliegue: runtime MLX; no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs Llama-3.1-8B-MLX-6bit | 8B | 128k | 6,90 GB | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | 8,54 GB | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | 4,64 GB | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-3bit | 8B | 128k | 4,164 GB | Llama 3.1 Community | MLX safetensors |

La comparativa natural es con las otras cuantizaciones del mismo autor: la variante de 6 bits ofrece mejor fidelidad que las de 4 y 3 bits (KL de 0,002927 frente a 0,038611 y 0,129544 en WikiText-2) con un coste de tamano moderado, y queda por debajo de la de 8 bits en calidad pero con 1,64 GB menos de peso. No se dispone de datos para comparar con cuantizaciones MLX de otros autores ni con modelos de otros formatos.

## Limitaciones y advertencias

- Al ser una cuantizacion a 6 bits, existe una perdida de fidelidad medible frente a BF16: KL de 0,002927 en WikiText-2 y coincidencia top-1 del 97,12%, con 6/7 en la comprobacion de respuestas.
- El modelo base es estatico, con corte de conocimiento en diciembre de 2023; no incorpora informacion posterior.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo corrige y puede amplificarlo ligeramente en casos limite.
- La licencia Llama 3.1 Community License impone condiciones para uso comercial (incluida la politica de uso aceptable en `USE_POLICY.md`); es necesario revisarlas antes de desplegar en produccion.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente portable a CUDA ni a runtimes como vLLM o llama.cpp sin conversion adicional.
- No se declaran capacidades de tool calling, agentes, vision ni audio; no deben asumirse sin validacion.
- La informacion sobre idiomas procede de la model card del modelo base; no se han publicado evaluaciones multilingues especificas de esta cuantizacion.
- El numero de descargas (54) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README de Meta Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
