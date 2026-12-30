# nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ5e

## Resumen

Granite-4.2-3B-DoomQuant-MLX-oQ5e es una cuantizacion de 6 bits del modelo base ibm-granite/granite-4.2-3b, realizada por el usuario nexus-syntegra con la metodologia DoomQuant y empaquetada en formato MLX para su ejecucion en Apple Silicon (M1 o superior). El modelo original tiene 3.659.737.600 parametros y una ventana de contexto de 131.072 tokens, y esta disponible bajo licencia Apache 2.0.

La version oQ5e ocupa 2,63 GB en disco frente a los 7,32 GB del original (un 64% menos) y conserva el 96,6% de las elecciones de siguiente token del modelo base en una evaluacion sobre 274.050 tokens no vistos durante el proceso de cuantizacion. El autor reporta una metrica propia de "drift" de 25,5 frente a 0 del original, y afirma que esta variante queda mas cerca del modelo original que 11 de los 14 archivos MLX publicados que comparo.

Es relevante porque permite ejecutar un modelo de 3,6 mil millones de parametros con contexto de 131k tokens en portatiles y equipos de sobremesa con chips Apple, mediante mlx-lm o LM Studio, sin necesidad de GPU dedicada. El repositorio esta orientado a generacion de texto conversacional en 12 idiomas y es compatible con el formato estandar de mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de ibm-granite/granite-4.2-3b) |
| Parametros totales | 3.659.737.600 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 6 bits; media de 5,75 bits por parametro (esquema DoomQuant oQ5e). Variantes del mismo autor: oQ3e (3 bits), oQ3.5e, oQ4e, oQ6e |
| Idiomas soportados | 12: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repositorio de 2,6 GB en disco, 2,63 GB de descarga) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion disponible; el repositorio solo indica que deriva de ibm-granite/granite-4.2-3b y que conserva el mismo numero de parametros (3.659.737.600) y la misma ventana de contexto (131.072 tokens). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta ficha es el metodo de cuantizacion DoomQuant, que segun el autor prioriza la fidelidad al modelo original antes que el tamano o la velocidad: cada version se calcula especificamente para su modelo y para el runtime que lo ejecuta, y se valida sobre texto no visto frente a archivos MLX publicados. El resultado para oQ5e es una media de 5,75 bits por parametro, un 96,6% de coincidencia en la eleccion del siguiente token respecto al original y una metrica de drift de 25,5 sobre una muestra de 274.050 tokens. El autor indica que el archivo se carga como un modelo MLX estandar sin dependencias adicionales, y que fue probado con mlx-lm 0.32.3.dev0+bd0c171.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Multilingue en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Compatible con el formato estandar de mlx-lm, lo que permite cargarlo con mlx_lm.chat y mlx_lm.server (API estilo OpenAI en http://localhost:8080).
- Soporte de tool calling, modo de razonamiento o capacidades de vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con mlx_lm.chat en un chip Apple M1 o superior y sostiene conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite adjuntar documentacion extensa sin truncar.
- Procesamiento de documentos largos en portatil: con 131k tokens de ventana y solo 2,63 GB en disco, es viable resumir contratos, informes o articulos extensos en un equipo sin GPU dedicada.
- Servidor de inferencia local para prototipos: mlx_lm.server expone una API compatible con OpenAI, de modo que se puede sustituir el endpoint de un servicio en desarrollo por una instancia local sin reescribir el cliente.
- Aplicaciones multilingues en Europa: el soporte de espanol, frances, aleman, italiano, neerlandes, checo y portugues lo hace util para herramientas internas que atienden a usuarios de varios paises.
- Evaluacion de cuantizaciones: el repositorio documenta cinco variantes (oQ3e, oQ3.5e, oQ4e, oQ5e, oQ6e) con metricas de drift e intercambio de palabras, lo que sirve como referencia para investigar el compromiso entre tamano y fidelidad en MLX.
- Generacion de codigo y tareas de texto general: el modelo hereda las capacidades del base Granite 4.2 3B, aunque la informacion disponible no detalla rendimiento en codigo ni en matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas propias de fidelidad a la cuantizacion:

| Metrica | oQ5e | Original |
|---|---|---|
| Descarga | 2,63 GB | 7,32 GB |
| Coincidencia de siguiente token (de 100) | 96,6 | 100 |
| Drift (menor es mejor) | 25,5 | 0 |
| Bits por parametro (media) | 5,75 | 16 |
| Contexto (tokens) | 131.072 | 131.072 |

## Requisitos de hardware

- El repositorio indica que el modelo se ejecuta en un Mac con chip Apple M1 o superior. No se especifica un minimo de memoria unificada, aunque el archivo de pesos ocupa 2,63 GB.
- Compatible con GPU NVIDIA: no. El formato MLX esta pensado para Apple Silicon; para NVIDIA existe la variante vLLM INT4 del mismo autor.
- Opciones de despliegue: mlx-lm (mlx_lm.chat y mlx_lm.server) y LM Studio. El autor indica que no requiere dependencias adicionales.
- Version de runtime documentada: mlx-lm 0.32.3.dev0+bd0c171; versiones anteriores pueden no reconocer el modelo.
- Latencia y throughput: no disponible.
- Para equipos con NVIDIA, AMD, Intel o sin GPU, el autor remite a la variante GGUF (llama.cpp, Ollama, LM Studio); para servido en NVIDIA RTX 30 o superior, a las variantes vLLM INT4 (W4A16 y W4A16-L).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables. La unica comparacion documentada es la del propio autor frente al modelo original y frente a 14 archivos MLX publicados, de los cuales afirma que 11 quedan por detras de oQ5e en fidelidad al original (no se listan sus nombres).

| Version DoomQuant | Descarga | Palabras cambiadas (de 100) | Drift |
|---|---|---|---|
| oQ3e | 1,60 GB | 13,3 | 206,2 |
| oQ3.5e | 1,94 GB | 7,9 | 90,3 |
| oQ4e | 2,29 GB | 5,0 | 44,7 |
| oQ5e | 2,63 GB | 3,4 | 25,5 |
| oQ6e | 2,97 GB | 2,3 | 15,4 |
| Original | 7,32 GB | 0 | 0 |

## Limitaciones y advertencias

- Plataforma: el formato MLX solo funciona en equipos Apple con chip M1 o superior; no es utilizable en Linux ni Windows con GPU NVIDIA, AMD o Intel.
- Version de runtime: el autor advierte de que versiones de mlx-lm anteriores a 0.32.3.dev0+bd0c171 pueden no cargar el modelo.
- Fidelidad: la cuantizacion introduce un 3,4% de cambios en la eleccion de siguiente token respecto al original; aunque el drift es bajo, no es una copia exacta.
- Arquitectura y datos de entrenamiento del modelo base no documentados en la informacion disponible, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Contexto: aunque la ventana es de 131.072 tokens, no se documenta el rendimiento real en ese rango tras la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos originales de ibm-granite/granite-4.2-3b.
- Tarea limitada a generacion de texto: no se documentan capacidades de tool calling, vision, audio ni modo de razonamiento.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no existe adopcion ni validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ5e
- Modelo base: ibm-granite/granite-4.2-3b
- Variante oQ3e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ6e
- GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- vLLM INT4: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- vLLM INT4 grande: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
