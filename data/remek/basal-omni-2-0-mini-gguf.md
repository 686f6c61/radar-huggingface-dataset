# Remek/basal-omni-2.0-mini-GGUF

## Resumen

basal-omni-2.0-mini-GGUF es la distribucion en formato GGUF del modelo basal-omni-2.0-mini, un modelo de decision tipada desarrollado por el autor Remek (usuario de Hugging Face) y construido sobre una base Gemma 4 E4B. No es un modelo conversacional generalista al uso: esta disenado para emitir decisiones estructuradas y calibradas (clasificacion, eleccion entre opciones, puntuaciones, invocacion de herramientas) leyendo el estado de la pregunta en dos direcciones antes de responder. Esta version GGUF contiene unicamente los pesos de texto; los codificadores de imagen y audio del modelo original no estan incluidos.

El propio autor marca esta publicacion como experimental y no recomendada. La razon es tecnica: el modelo base lee el estado en dos sentidos, mientras que llama.cpp y Ollama procesan el contexto de izquierda a derecha, de modo que estos ficheros ejecutan los mismos pesos con una lectura mas debil y pierden precision de forma medible (por ejemplo, 0,869 frente a 0,961 en decisiones en polaco). La cuantizacion en si apenas degrada el resultado; la perdida proviene del modo de lectura unidireccional.

Con 7.463.013.674 parametros y un repositorio de 14,5 GB, el modelo esta pensado para despliegues en llama.cpp y Ollama con cuantizaciones Q8_0 y Q5_K_M. Su interes actual es acotado: sirve como referencia de como un modelo especializado en decisiones calibradas se comporta al portarse a runtimes de inferencia estandar, y como advertencia sobre la fidelidad de los ports GGUF en arquitecturas que dependen de lectura bidireccional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de llama-server con `-c 131072`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura transformer derivada de Gemma 4 E4B. Su rasgo diferencial no es la arquitectura en si, sino el modo de inferencia: el modelo base lee el estado de la decision en dos direcciones (bidireccionalmente) antes de emitir la respuesta, lo que el autor denomina "lectura en dos sentidos". Esta lectura bidireccional es la que sostiene las cifras de precision publicadas en la model card del modelo principal. Los ficheros GGUF de este repositorio, al ejecutarse en llama.cpp u Ollama, solo pueden leer en un sentido, por lo que reproducen los mismos pesos con una capacidad de decision reducida.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo esta especializado en decisiones tipadas con calibracion: la model card menciona tipos de pregunta `choice`, `noul`, `score`, `multi`, `act` y `tool`, con soporte de hasta 255 opciones (20 en Ollama) y claves de opcion ocultas. La calibracion se materializa en un fichero `CALIBRATION.json` que, segun el autor, no se incluye en este repositorio porque fue ajustado sobre lecturas bidireccionales y no es valido para la lectura unidireccional.

## Capacidades

- Generacion de decisiones tipadas: eleccion entre opciones (`choice`), preguntas sin opcion valida (`noul`), puntuaciones (`score`), seleccion multiple (`multi`), acciones (`act`) e invocacion de herramientas (`tool`).
- Clasificacion calibrada con umbrales de confianza para automatizar decisiones y diferir las inciertas.
- Lectura de probabilidades de los codigos de opcion para obtener una distribucion sobre alternativas.
- Soporte de hasta 255 opciones por pregunta en llama.cpp (20 en Ollama) y claves de opcion ocultas.
- Capacidades multilingues limitadas a polaco (pl) e ingles (en).
- Procesamiento exclusivamente de texto en esta version GGUF: los codificadores de imagen y audio del modelo base no estan incluidos.
- Integracion con llama.cpp y Ollama mediante el motor basal, que renderiza el prompt y lee las probabilidades de los codigos de opcion.
- No se documentan en la informacion disponible capacidades de agente multi-paso, modo de razonamiento extendido ni function calling generico mas alla del tipo de pregunta `tool`.

## Casos de uso

- Clasificacion automatizada de documentos en polaco: el modelo puede asignar categorias a documentos reales con una precision reportada de 0,950 en el conjunto PL-Real (lectura unidireccional), adecuado para triaje de tickets o correo.
- Toma de decisiones con umbral de confianza: gracias a los umbrales de calibracion reajustados para esta version, en torno al 52% de las preguntas `noul` se deciden automaticamente con un error observado del 1,9-2,0%, lo que permite automatizar solo los casos claros y derivar el resto.
- Enrutamiento de consultas en sistemas de atencion al cliente: usando el tipo `choice` para dirigir cada consulta al departamento o flujo correspondiente, con la ventaja de que el modelo devuelve una distribucion de probabilidad sobre las opciones.
- Evaluacion de examenes y conocimiento en polaco: el conjunto PL general (conocimiento, examenes, lectura) alcanza 0,738 en lectura unidireccional, util para clasificar respuestas o preguntas de test.
- Seleccion de herramientas en pipelines: el tipo `tool` permite elegir entre herramientas disponibles, aunque el autor advierte que los umbrales del 5% para `choice` no se mantuvieron y esas decisiones se difieren.
- Despliegue local en hardware de consumo: al ser un GGUF de ~7,5 mil millones de parametros en Q5_K_M, puede ejecutarse en llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, para prototipos de clasificacion en ingles y polaco.
- Investigacion sobre fidelidad de ports GGUF: sirve como caso de estudio reproducible de como la lectura unidireccional degrada modelos disenados para inferencia bidireccional.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el motor basal 3.0.2 sobre un NVIDIA H100 en bf16, comparando lectura en dos sentidos (modelo principal) frente a un sentido (esta version):

| Benchmark | Dos sentidos | Un sentido | Misma respuesta top |
|---|---|---|---|
| PL decisions (7.081 items) | 0,961 | 0,869 | 88,3% |
| PL general (3.079 items) | 0,753 | 0,738 | 84,6% |
| PL-Real (300 documentos) | 0,970 | 0,950 | 96,7% |
| EN corpus test (1.479 items) | 0,720 | 0,677 | 84,0% |
| EN external panel (3.842 items) | 0,819 | 0,760 | 84,8% |

Resultados de los ficheros GGUF sobre las 8.560 decisiones retenidas, cada una leida una vez en el orden de opciones dado:

| Lectura | Precision | Igual a dos sentidos (bf16) | Igual a un sentido (bf16) |
|---|---|---|---|
| Dos sentidos, motor basal, bf16 (repo principal) | 0,919 | – | 87,5% |
| Un sentido, motor basal, bf16 | 0,833 | 87,5% | – |
| Un sentido, Q8_0 (llama.cpp) | 0,833 | 87,5% | 99,2% |
| Un sentido, Q5_K_M (llama.cpp) | 0,832 | 87,2% | 97,5% |
| Un sentido, Q8_0 (Ollama) | 0,832 | 87,5% | 99,2% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 7,46 mil millones de parametros, Q8_0 ocupa aproximadamente 8 GB y Q5_K_M en torno a 5-6 GB de pesos, mas overhead de contexto.
- GPU de referencia en las mediciones: NVIDIA H100 (para el modelo base en bf16 con el motor basal).
- GPU de consumo: el modelo cabe en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) usando Q5_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99` y gramatica `root ::= [A-Za-z]+`), Ollama, y el motor basal como capa delante de ambos; para el modelo completo, `basal-serve` con modos `fast`, `fast-nocompile` o `eager`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| basal-omni-2.0-mini-GGUF | 7,46 B | 131.072 | apache-2.0 | Port GGUF experimental, lectura unidireccional, precision 0,833 |
| basal-omni-2.0-mini (repo principal) | 7,46 B | 131.072 | apache-2.0 | Lectura bidireccional con motor basal, precision 0,919 |
| basal-omni-2.0-mini-MLX | no disponible | no disponible | apache-2.0 | Version para Apple Silicon citada por el autor |

No se dispone en la informacion proporcionada de comparaciones con modelos de decision de otros desarrolladores.

## Limitaciones y advertencias

- El autor marca explicitamente esta version como experimental y no recomendada para uso en produccion; recomienda servir el repositorio principal con el motor basal.
- La lectura unidireccional de llama.cpp y Ollama degrada la precision de forma medible (por ejemplo, 0,869 frente a 0,961 en decisiones en polaco).
- El fichero `CALIBRATION.json` no esta incluido: los umbrales del 1% y del 5% para preguntas `choice` no se mantuvieron y esas decisiones se difieren; solo los umbrales del 5% para `noul` estan reajustados.
- Solo procesa texto: los codificadores de imagen y audio del modelo base no estan presentes en los ficheros GGUF.
- Idiomas limitados a polaco e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de clasificacion, el riesgo se traslada a decisiones mal clasificadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0, que permite uso comercial, pero las advertencias del autor sobre la perdida de precision desaconsejan su uso en produccion sin validacion propia.
- El limite de opciones es de 255 en llama.cpp y 20 en Ollama, lo que restringe escenarios con muchos candidatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Remek/basal-omni-2.0-mini-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-mini
- Version MLX: https://huggingface.co/Remek/basal-omni-2.0-mini-MLX
- Motor de inferencia (GitHub): https://github.com/rkinas/basal
- Sitio web del proyecto: https://basal.si5.pl/
