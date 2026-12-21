# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo original lo desarrollo Meta y pertenece a la familia Llama 3.2, disenada para casos de uso conversacionales multilingues, incluyendo recuperacion agentica y tareas de resumen. Esta variante concreta esta pensada para ejecutarse en hardware de Apple mediante el framework MLX (mlx-lm), lo que permite inferencia local en chips de la serie M.

La cuantizacion a 6 bits reduce el peso del repositorio a 2,77 GB frente a los 3,41 GB de la version de 8 bits y los 1,85 GB de la de 4 bits, manteniendo una fidelidad alta respecto a la referencia en BF16: la divergencia KL en WikiText-2 es de 0,001929 con un 97,65 % de coincidencia top-1, y en el conjunto de chat de 0,002904 con un 97,80 % top-1. Es relevante porque ofrece un equilibrio entre calidad y huella de memoria para despliegues locales en macOS.

El modelo base tiene 3,21 mil millones de parametros, una ventana de contexto de 128k tokens en la version original (reducida a 8k en las versiones cuantizadas segun la model card de Meta) y fue entrenado con hasta 9 billones de tokens con un corte de conocimiento en diciembre de 2023.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3,21 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k en el modelo original; 8k en las versiones cuantizadas segun la model card de Meta |
| Tipos de cuantizacion | 6 bits (MLX); la familia Xylolabs ofrece tambien 8, 4 y 3 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (oficialmente); entrenado con una coleccion mas amplia |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo base Llama 3.2 3B Instruct es un transformer autorregresivo con atencion de consulta agrupada (GQA) para mejorar la escalabilidad en inferencia y embeddings compartidos entre entrada y salida. Se entreno con hasta 9 billones de tokens procedentes de una mezcla nueva de datos publicos en linea, con un corte de conocimiento en diciembre de 2023. La version instruct se alineo mediante ajuste supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF).

Esta publicacion de Xylolabs no reentrena el modelo: convierte y cuantiza los pesos del modelo base a 6 bits en formato MLX. La model card reporta metricas de fidelidad frente a la referencia en BF16 (divergencia KL y coincidencia top-1 en WikiText-2, chat y un conjunto held-out), lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo asistente.
- Razonamiento y resumen de documentos.
- Generacion de codigo y texto tecnico (el modelo base produce texto y codigo multilingue).
- Aplicaciones agenticas, incluyendo recuperacion aumentada (RAG) y flujos con multiples pasos.
- Soporte multilingue en los 8 idiomas oficialmente soportados por Llama 3.2.
- Ejecucion local en hardware Apple mediante MLX (mlx-lm).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en esta variante.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.generate` en chips Apple Silicon, gestionando conversaciones multi-turno con una ventana de contexto de 8k tokens en la version cuantizada.
- Resumen de documentos en local: su ventana de contexto permite procesar articulos, informes o correos sin enviar datos a la nube, aprovechando la cuantizacion de 6 bits para reducir el uso de memoria.
- Generacion de codigo en entornos de desarrollo locales: el modelo base produce codigo multilingue y puede integrarse en editores o scripts de automatizacion que corran en un Mac.
- Prototipado de pipelines RAG: el modelo base esta optimizado para recuperacion agentica y resumen, por lo que sirve para validar flujos de recuperacion y generacion antes de escalar a modelos mayores.
- Traduccion y atencion multilingue: cubre los 8 idiomas oficiales de Llama 3.2, util para aplicaciones de soporte en espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Evaluacion comparativa de cuantizaciones: al existir versiones de 8, 6, 4 y 3 bits con metricas KL publicadas, permite medir el compromiso entre tamano y calidad en un entorno de desarrollo concreto.
- Automatizacion de tareas de texto en dispositivos con recursos limitados: la huella de 2,77 GB facilita desplegar el modelo en equipos con memoria unificada moderada.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| Xylolabs MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | no disponible |
| Xylolabs MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | no disponible |
| Xylolabs MLX 3-bit | 1,680 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,8 GB en disco; en memoria unificada de Apple se requiere espacio adicional para el contexto y las estructuras de inferencia, por lo que conviene disponer de al menos 4-6 GB libres.
- GPU recomendadas: chips Apple Silicon (serie M) con memoria unificada suficiente; el modelo usa el framework MLX, disenado para Apple Silicon.
- Compatibilidad con GPU consumer: pensado para Apple Silicon; no esta orientado a GPU NVIDIA/AMD con CUDA/ROCm, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), segun la model card; no se documentan otras opciones de despliegue en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3,21B | 8k (cuantizado) | 6 bits MLX | Llama 3.2 Community License | Hugging Face, 271 descargas |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 8k (cuantizado) | 8 bits MLX | Llama 3.2 Community License | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 8k (cuantizado) | 4 bits MLX | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | BF16 | Llama 3.2 Community License | Hugging Face |

La comparativa principal es entre las distintas cuantizaciones de la misma familia: la version de 6 bits ofrece un tamano intermedio (2,77 GB) con una fidelidad cercana a la de 8 bits y muy superior a la de 4 bits, cuyo top-1 en WikiText-2 cae al 90,15 %. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: el top-1 en held-out baja al 96,71 % frente al 97,75 % de la version de 8 bits.
- La version cuantizada reduce el contexto a 8k tokens segun la model card de Meta, frente a los 128k del modelo original.
- La model card no detalla sesgos especificos; el modelo base puede heredar sesgos de los datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas de razonamiento complejo.
- Restricciones de licencia: se rige por la Llama 3.2 Community License y su Acceptable Use Policy; es una licencia comercial personalizada con condiciones que deben revisarse antes de uso en produccion.
- El formato MLX limita el despliegue a entornos Apple; no es directamente portable a CUDA sin reconversion.
- La model card advierte de que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El uso comercial y en produccion exige cumplir la licencia y la politica de uso aceptable de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Llama 3.2 Community License: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Llama Models README: https://github.com/meta-llama/llama-models/blob/main/README.md
- Llama recipes: https://github.com/meta-llama/llama-recipes
- Version 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Version 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
