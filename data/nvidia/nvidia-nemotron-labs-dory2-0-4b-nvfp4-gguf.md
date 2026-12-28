# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF es la version cuantizada en NVFP4 y empaquetada en formato GGUF para llama.cpp del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.116.203.024 parametros publicado el 28 de diciembre de 2026. Su rasgo diferencial es que se trata de un modelo "looped": aplica repetidamente un bloque compartido de capas durante la inferencia, de modo que el coste computacional por token puede ajustarse entre 1 y 4 bucles sin cambiar de checkpoint ni anadir parametros.

La arquitectura combina un bloque hibrido de Gated Delta Product (GDP) y atencion, organizado en un bloque de entrada de 14 capas, un bloque recurrente compartido de 24 capas que se ejecuta k veces y un bloque de salida de 14 capas. El modelo soporta contextos de hasta 256K tokens, esta entrenado unicamente en ingles y se distribuye con la licencia OpenMDW 1.1, que permite uso comercial.

Esta variante concreta (NVFP4 + GGUF) esta pensada para ejecutar el modelo con llama.cpp en hardware con soporte de FP4, reduciendo la huella de memoria respecto a la version BF16. El modelo es relevante porque demuestra una via poco explorada para escalar capacidad de razonamiento en modelos pequenos: en lugar de aumentar parametros, se aumenta el numero de bucles, y la misma comprobacion puede usarse para decodificacion especulativa interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + attention; bloque de entrada de 14 capas, bloque compartido de 24 capas ejecutado k veces, bloque de salida de 14 capas |
| Parametros totales | 4.116.203.024 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | NVFP4 (formato principal de esta variante); el modelo original tambien se publica en BF16 |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW License Agreement, version 1.1 (uso comercial permitido) |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye ademas en BF16 y NVFP4 |

Otros datos del repositorio: pipeline `text-generation`, libreria `llama.cpp`, tamano del repositorio 4,6 GB, datasets de entrenamiento `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, articulo asociado `arxiv:2610.12582`. Fecha de publicacion: 28 de diciembre de 2026.

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina atencion con Gated Delta Product (GDP), un mecanismo de estado recurrente lineal. Sobre esa base, el modelo aplica "Elastic Latent Recurrence": un bloque compartido de 24 capas se ejecuta k veces (k entre 1 y 4, ajustable por peticion), y cada bucle recibe una condicion de bucle c_i que codifica su posicion y el presupuesto de computo, ademas de sumar de nuevo la salida h^in del bloque de entrada. El resultado es que la misma red puede operar con distinto coste computacional por token sin reentrenar.

El entrenamiento utiliza los datasets de preentrenamiento y postentrenamiento de la familia Nemotron v3 de NVIDIA (`nvidia/nemotron-pre-training-datasets`, `nvidia/nemotron-post-training-v3`). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, y deja los cortes temporales de los datos como "TODO". Entre las innovaciones tecnicas destacadas por el autor figuran la cache KV solo del ultimo bucle (que mantiene el uso de memoria de atencion equivalente al de un bucle independientemente de k), la decodificacion especulativa interna (el mismo checkpoint genera borradores con 1 bucle y los verifica con un numero mayor) y la eficiencia de tokens (mas computo en espacio latente en lugar de salidas mas largas).

## Capacidades

- Generacion de texto en ingles con razonamiento de proposito general, orientado a un presupuesto de computo pequeno (4B).
- Razonamiento matematico y de competicion (AIME, IMO) y resolucion de tareas de ingenieria de software (SWE-bench Verified).
- Razonamiento en tareas de agentes y bancos tipo tau3-Banking.
- Procesado de contexto largo de hasta 256K tokens, con atencion recurrente y cache KV optimizada.
- Ajuste del numero de bucles por peticion (1 a 4) para intercambiar precision por coste computacional.
- Decodificacion especulativa interna sin modelo borrador externo.
- Modo conversacional (la model card del repositorio incluye la etiqueta `conversational`).
- Compatible con endpoints y con el ecosistema llama.cpp (despliegue local).
- No se declaran capacidades de vision, audio ni multimodalidad en la informacion disponible.
- No se declara soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo escala entre 1 y 4 bucles para problemas AIME/IMO, pasando de 74,8 en AIME25 con 1 bucle a 94,6 con 4 bucles, lo que permite ajustar el coste a la dificultad del problema sin cambiar de modelo.
- Resolucion de incidencias de software en pipelines de desarrollo: con SWE-bench Verified de 47,1 en 1 bucle a 65,5 en 4 bucles, puede integrarse como agente de reparacion o propuesta de parches generados sobre contexto de hasta 256K tokens de codigo.
- Agentes de apoyo bancario y tareas de razonamiento multi-paso: el resultado destacado en tau3-Banking con 4 bucles lo hace adecuado para flujos conversacionales de banca con contexto largo y condicionado.
- Analisis de documentos largos: con 256K tokens de contexto y cache KV solo del ultimo bucle, es viable resumir o consultar informes extensos sin ampliar la huella de memoria de atencion al aumentar k.
- Despliegue local en estaciones de trabajo con llama.cpp: la variante NVFP4 GGUF (4,6 GB) reduce los requisitos de memoria frente al BF16 y permite inferencia en GPUs con soporte FP4.
- Asistente conversacional en ingles con presupuesto controlado: el modelo puede ejecutarse con k=1 para baja latencia y subir a k=2 para tareas que requieran mayor precision, optimizando el coste por tarea resuelta.
- Generacion de textos tecnicos y resumenes en ingles: al necesitar menos tokens generados con bucle, resulta util en entornos donde el coste por token de salida es alto.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de Dory2.0-4B con k=1..4 frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Los datos concretos disponibles en el extracto son:

| Metrica | 1 bucle | 4 bucles | Comentario |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Mejora de aproximadamente 20 puntos con 4 bucles |
| SWE-bench Verified | 47,1 | 65,5 | Mejora de 18,4 puntos con 4 bucles |

El autor indica que, con 4 bucles, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluidos modelos con mas parametros. La tabla completa de resultados por benchmark y comparativa (filas y columnas restantes, valores de K=2 y K=3, y el resto de modelos) aparece truncada en la informacion proporcionada, por lo que no se pueden reproducir sus numeros.

## Requisitos de hardware

- VRAM de inferencia: el repositorio NVFP4 GGUF ocupa 4,6 GB; con 4.116.203.024 parametros, la cuantizacion NVFP4 situa el peso alrededor de 4 GB, mas cache KV y activaciones. Con la cache KV solo del ultimo bucle, el pico de memoria de atencion no crece al pasar de k=1 a k=4.
- GPUs recomendadas: no disponible de forma explicita en la informacion; al requerir NVFP4, el resultado depende de las GPU con soporte nativo de FP4 de NVIDIA.
- GPU de consumo: no se confirma en la informacion proporcionada que quepa en GPU de consumo concretas como RTX 4090; el tamano de 4,6 GB queda por debajo de la mayoria de tarjetas con 8-24 GB, pero la compatibilidad FP4 debe verificarse segun generacion de GPU.
- Despliegue: llama.cpp (serie oficial del repositorio); no se mencionan vLLM, TGI, Ollama ni otros backends para esta variante.
- Latencia y throughput: no disponibles. Si se documenta que k=2 reduce el coste por tarea resuelta en la mayoria de benchmarks respecto a k=1, y que la decodificacion especulativa interna acelera la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B (k ajustable 1-4) | 4B | 256K | AIME25 74,8 (K=1) a 94,6 (K=4); SWE-bench Verified 47,1 a 65,5 | OpenMDW 1.1 (comercial) | BF16, NVFP4, GGUF (llama.cpp) |
| Qwen3.5 4B | 4B | no disponible | Comparece en la tabla de la model card; valores no reproducidos | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | Comparece en la tabla; valores no reproducidos | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | Comparece en la tabla; valores no reproducidos | no disponible | no disponible |
| Gemma4 26B-A4B | 26B totales, 4B activos (MoE) | no disponible | Comparece en la tabla; valores no reproducidos | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B totales, 3B activos (MoE) | no disponible | Comparece en la tabla; valores no reproducidos | no disponible | no disponible |

Los datos de los modelos alternativos son los que figuran como filas comparadas en la model card de Dory2.0; no se dispone de cifras detalladas en la informacion proporcionada. Llama la atencion que empresas comparan a Dory2.0-4B con modelos de 9B a 35B, lo que indica que la arquitectura looped se propone como alternativa de parametros pequenos que compite con modelos mas grandes a costa de mayor computo de inferencia.

## Limitaciones y advertencias

- Idiomas: el modelo esta entrenado solo en ingles; no se declara soporte de castellano ni de otros idiomas.
- Fechas de datos: la model card deja los cortes temporales de preentrenamiento y postentrenamiento marcados como "TODO"; no es posible verificar la frescura de los datos.
- Sesgos y alucinaciones: no se documentan analisis de sesgos ni tasas de alucinacion. Un modelo de 4B con razonamiento en espacio latente puede seguir produciendo salidas plausibles pero incorrectas, especialmente en contextos muy largos.
- Uso comercial: permitido bajo la OpenMDW 1.1; deben cumplirse los terminos del enlace a la licencia (https://openmdw.ai/license/1-1/).
- Compatibilidad de hardware: la variante NVFP4 depende de soporte FP4 en la GPU y del backend llama.cpp adecuado; en hardware sin FP4 puede requerir la version BF16 o una implementacion que emule la cuantizacion.
- Despliegue: el repositorio oficial esta orientado a llama.cpp; no se confirma compatibilidad con servidores de inferencia de mayor rendimiento como vLLM o TGI.
- Coste computacional: cada bucle adicional multiplica el computo por token; la mejora de calidad debe ponderarse frente a la latencia, especialmente en despliegues en tiempo real.
- Sobre benchmark: la tabla comparativa de la model card esta parcialmente truncada en la informacion disponible; las afirmaciones de superioridad frente a los modelos comparados no pueden verificarse en su totalidad.
- Repositorio recien publicado: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni comunidad consolidada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF
- Modelo base en NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Blog del modelo: https://research.nvidia.com/labs/nemotron/dory2.0/
- Articulo (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto completo de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
