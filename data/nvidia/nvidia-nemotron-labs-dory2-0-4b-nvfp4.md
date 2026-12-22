# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es la version cuantizada en NVFP4 del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.000 millones de parametros con arquitectura hibrida de Gated DeltaProduct (GDP) y atencion, disenado para razonamiento general con una huella de memoria reducida. Su rasgo diferencial es el "looping" elastico: un bloque compartido de 24 capas se ejecuta entre 1 y 4 veces por peticion, de modo que un unico checkpoint permite ajustar el coste computacional en inferencia sin cambiar de modelo ni reentrenar.

El modelo se distribuye en precision mixta NVFP4 y MXFP8 para los pesos (segun la matriz) con activaciones en BF16, y soporta hasta 256K tokens de contexto. La version NVFP4 reduce el tamano del repositorio a 3,5 GB, lo que facilita su despliegue en GPU de consumo y en entornos con restricciones de VRAM. NVIDIA lo publica bajo licencia OpenMDW 1.1, apta para uso comercial y no comercial.

Es relevante ahora porque propone una via distinta para escalar capacidad de razonamiento en modelos pequenos: en lugar de aumentar parametros, incrementa el computo por token mediante recurrencia latente. Segun la model card, con cuatro loops el modelo alcanza 94,6 en AIME25 y 65,5 en SWE-bench Verified, compitiendo con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de Gated DeltaProduct (GDP) y atencion, con bloque recurrente compartido (looped) |
| Parametros totales | 4B (3.055.869.248 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 en pesos (mixta por matriz), activaciones BF16; disponible tambien en BF16 y GGUF |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW 1.1 (uso comercial y no comercial) |
| Formato de pesos | safetensors (transformers); GGUF disponible en otra variante |

## Arquitectura y entrenamiento

La arquitectura de Dory2.0 combina un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (con k entre 1 y 4, elegido por peticion) y un bloque de salida de 14 capas, seguido de la cabeza LM. En cada loop se reinyecta la salida del bloque de entrada (h_in) y se anade una condicion de loop (c_i) que codifica la posicion y el presupuesto de loops. El modelo emplea capas hibridas de Gated DeltaProduct y atencion, y fue entrenado con Elastic Latent Recurrence, tecnica que permite variar el numero de loops en inferencia sin reentrenar.

Los datos de entrenamiento provienen de los conjuntos nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO (las fechas de corte aparecen como TODO en la model card). Entre las innovaciones tecnicas destacadas figuran el cacheo KV solo en el ultimo loop (la memoria de atencion se mantiene en la huella de un solo loop independientemente del numero de loops), la decodificacion autoespeculativa (el mismo checkpoint genera borradores con un loop y los verifica con mas loops) y la eficiencia en tokens de razonamiento, ya que el computo extra se invierte en "pensar" en espacio latente en lugar de generar salidas mas largas.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento matematico avanzado (AIME25, AIME26, IMO-AnswerBench) y resolucion de tareas de ingenieria de software (SWE-bench Verified).
- Razonamiento agente y multi-paso (evaluado en tau3-Banking y AA-LCR).
- Computo de inferencia elastico: el numero de loops se ajusta por peticion para equilibrar precision y coste.
- Decodificacion autoespeculativa sin modelo borrador adicional.
- Cacheo KV eficiente en memoria mediante last-loop KV caching.
- Capacidad multilingue limitada al ingles.
- No se mencionan soporte de vision, audio, tool calling ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico en produccion: con cuatro loops el modelo alcanza 94,6 en AIME25, por lo que puede emplearse en sistemas de resolucion de problemas matematicos o verificacion de calculos donde se prioriza precision sobre latencia.
- Agentes de automatizacion de tareas de software: con 65,5 en SWE-bench Verified a cuatro loops, es adecuado para pipelines que generan parches o resuelven issues en repositorios, ajustando el numero de loops segun la dificultad de la tarea.
- Atencion al cliente y asistentes conversacionales: la ventana de 256K tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos en un unico contexto.
- Despliegue en GPU de consumo: el formato NVFP4 reduce el peso a 3,5 GB, lo que permite servir el modelo en tarjetas con 8-12 GB de VRAM para prototipos, demos o entornos de borde.
- Procesamiento de documentos largos: la combinacion de contexto de 256K tokens y cacheo KV eficiente facilita tareas de resumen, extraccion de entidades o analisis de contratos e informes extensos.
- Sistemas con presupuesto computacional variable: al elegir k entre 1 y 4 por peticion, un mismo despliegue puede atender consultas rapidas con un loop y consultas complejas con cuatro, optimizando el coste por tarea resuelta.
- Evaluacion e investigacion en recurrencia latente: util para investigadores que estudian tecnicas de looping, decodificacion especulativa o cuantizacion NVFP4 sobre arquitecturas hibridas GDP.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Dory2.0-4B en K=1 a K=4 frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Los datos disponibles en la informacion proporcionada son parciales (la tabla aparece truncada); los valores explicitos son:

| Benchmark | K=1 | K=2 | K=3 | K=4 |
|---|---|---|---|---|
| AIME25 | 74,8 | no disponible | no disponible | 94,6 |
| SWE-bench Verified | 47,1 | no disponible | no disponible | 65,5 |

La model card afirma que, a cuatro loops, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con mas parametros. No se dispone de los valores numericos completos del resto de benchmarks ni de los modelos de comparacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB para los pesos en NVFP4 (tamano del repositorio); con cache KV y overhead de runtime, el consumo real sera mayor, especialmente a contextos largos.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPU de consumo como RTX 4090, RTX 4080 o RTX 3090, y para GPU de datacenter como A100, H100 o L40S si se busca mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM o superiores, gracias a la cuantizacion NVFP4.
- Opciones de despliegue: transformers (libreria declarada); se menciona disponibilidad en GGUF, lo que habilita llama.cpp u Ollama; no se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion autoespeculativa y el ajuste de loops permiten modular el rendimiento, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory2.0-4B (NVFP4) | 4B | 256K | OpenMDW 1.1 | Hugging Face (BF16, NVFP4, GGUF) |
| Qwen3.5 4B | 4B | no disponible | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | no disponible | no disponible |
| Gemma4 26B-A4B | 26B (MoE, 4B activos) | no disponible | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (MoE, 3B activos) | no disponible | no disponible | no disponible |

Los modelos de comparacion aparecen en la tabla de benchmarks de la model card, pero no se dispone de sus especificaciones detalladas en la informacion proporcionada. Segun la model card, Dory2.0-4B supera a estos modelos en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR cuando se ejecuta con cuatro loops.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- El rendimiento depende del numero de loops: con K=1 los resultados son notablemente inferiores (AIME25 74,8 frente a 94,6 con K=4), por lo que el ajuste de k debe validarse por caso de uso.
- La cuantizacion NVFP4 puede introducir perdida de precision frente a la version BF16; se recomienda evaluar en la tarea concreta antes de desplegar.
- La model card no documenta sesgos conocidos, fechas de corte de los datos (aparecen como TODO) ni detalles de composicion del dataset de entrenamiento.
- Licencia OpenMDW 1.1: permite uso comercial y no comercial, pero conviene revisar sus terminos completos antes de integrarlo en productos.
- No se mencionan soporte de tool calling, vision ni audio; no asumir estas capacidades.
- El modelo tiene muy pocas descargas y likes en el Hub (2 descargas, 1 like en el momento de la consulta), por lo que el ecosistema de terceros y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Version BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
