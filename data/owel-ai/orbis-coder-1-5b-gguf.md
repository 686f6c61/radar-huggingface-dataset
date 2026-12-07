# owel-ai/orbis-coder-1.5b-GGUF

## Resumen

Orbis Coder 1.5B (GGUF) es la distribucion cuantizada en formato GGUF del modelo owel-ai/orbis-coder-1.5b, un ajuste fino (fine-tuning) de Qwen2.5-Coder-1.5B-Instruct desarrollado por el laboratorio swayam.lab y publicado bajo el identificador owel-ai. El modelo esta orientado a generacion de codigo de corto alcance, funciones auxiliares en Python y conversacion sencilla, y se distribuye con el objetivo explicito de poder ejecutarse en local con un solo comando mediante Ollama.

Se trata de un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), heredado de la arquitectura Qwen2.5, con una ventana de contexto declarada de 32.000 tokens en el fichero cuantizado. Su relevancia practica reside en que ofrece un artefacto de menos de 1 GB (986 MB en Q4_K_M) que cabe en cualquier equipo de consumo, sin GPU dedicada, y que segun el autor supera ligeramente a su modelo base en tareas de codigo de nivel de funcion.

El modelo se publica bajo licencia Apache-2.0, tanto por herencia de Qwen2.5-Coder-1.5B-Instruct (Alibaba Cloud, Apache-2.0) como por decision del autor del ajuste. La model card es transparente sobre el alcance de sus mediciones: los resultados de benchmarks fueron obtenidos por el propio autor, una sola vez, sobre los pesos sin cuantizar y sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (segun model card del GGUF) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | ingles (unico idioma declarado; el resto no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm y sesgos QKV, sin mezcla de expertos ni mecanismos de atencion lineal o hibridos. El ajuste fino realizado por swayam.lab parte de los pesos instruct de Qwen2.5-Coder y se orienta a codigo Python de nivel de funcion y a conversacion breve, segun declara el autor.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencia explicita durante el ajuste. La model card remite a la tarjeta del repositorio principal (owel-ai/orbis-coder-1.5b) para los creditos de los datos de entrenamiento, pero esos detalles no estan incluidos en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de codigo Python de corto alcance: funciones auxiliares, helpers y fragmentos de nivel de funcion.
- Generacion de texto y conversacion basica multi-turno.
- Razonamiento de codigo limitado a tareas simples y autocontenidas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue limitada: el autor declara explicitamente que el modelo es solo en ingles.
- No se documentan capacidades de vision, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Asistencia de codigo en local sin GPU: el fichero Q4_K_M de 986 MB se ejecuta en CPU mediante Ollama con un unico comando, lo que permite autocompletar y generar helpers de Python en equipos sin acelerador dedicado.
- Prototipado rapido de funciones Python: para generar funciones pequenas y autocontenidas (parseo, transformaciones de datos, utilidades de cadena) donde el contexto necesario es corto y el modelo rinde mejor.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, permite procesar fragmentos de codigo propietario sin enviarlos a una API externa.
- Educacion y aprendizaje: util para explicar fragmentos de codigo o proponer ejercicios sencillos en ingles, dado su caracter conversacional.
- Pruebas de integracion de pipelines de inferencia: su tamano reducido lo hace util para validar flujos con Ollama, llama.cpp u otros runners GGUF antes de escalar a modelos mayores.
- Generacion de borradores en entornos con recursos muy limitados: servidores compartidos o contenedores con poca memoria, donde un modelo de 1,5B cuantizado a 4 bits es el maximo asumible.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor, medidos sobre los pesos sin cuantizar, con decodificacion greedy, mismos prompts y sin verificacion independiente:

| Benchmark | Orbis Coder 1.5B | Qwen2.5-Coder-1.5B-Instruct (base) |
|---|---|---|
| HumanEval | 57,3 % | 50,6 % |
| MBPP | 55,3 % | 48,7 % |

El autor advierte que el fichero Q4_K_M publicado sera algo mas debil que estas cifras, y que no se han medido tareas multi-fichero ni lenguajes distintos de Python. No hay resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (fichero de 986 MB); con overhead de contexto y runtime, del orden de 1,5-2 GB de memoria total.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU de consumo con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.) puede alojarlo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en equipos integrados.
- Opciones de despliegue: Ollama (verificado por el autor con Ollama 0.40.19 en CPU), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI requeririan conversion a otro formato.
- Latencia y throughput estimados: el autor reporta una respuesta a un prompt de codigo en aproximadamente 11 segundos sobre una CPU de servidor compartida. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orbis Coder 1.5B (GGUF) | 1,54 B | 32k | 57,3 % (autor, sin cuantizar) | Apache-2.0 | GGUF en HF, Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32k | 50,6 % (referencia del autor) | Apache-2.0 | safetensors y GGUF en HF |
| Otros modelos de ~1,5B para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base por falta de datos verificables de terceros en la informacion proporcionada. Cualquier comparacion con alternativas de tamano similar (por ejemplo, variantes de 1-2B orientadas a codigo) no puede sustentarse con cifras disponibles.

## Limitaciones y advertencias

- Los benchmarks proceden de una unica ejecucion del autor, sin verificacion independiente, y sobre pesos sin cuantizar; el fichero Q4_K_M es previsiblemente algo inferior.
- Rendimiento debil en tareas largas o multi-fichero y en lenguajes distintos de Python, segun reconoce el propio autor; no medido.
- Modelo solo en ingles: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de generar codigo incorrecto o inseguro; el autor recomienda revision antes de su uso.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en explicaciones y APIs poco frecuentes.
- La licencia Apache-2.0 permite uso comercial, pero persisten las obligaciones de atribucion razonable y la ausencia de garantias.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al ser un ajuste fino sobre Qwen2.5-Coder, hereda los sesgos del corpus original, no caracterizados en la informacion disponible.
- Para produccion, conviene validar el modelo contra el modelo base sin cuantizar y medir latencia real en el hardware objetivo antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/owel-ai/orbis-coder-1.5b-GGUF
- Modelo base del ajuste: https://huggingface.co/owel-ai/orbis-coder-1.5b
- Modelo original de Qwen: Qwen2.5-Coder-1.5B-Instruct (Alibaba Cloud, Apache-2.0)
- Sitio del autor (swayam.lab): https://orbis-coder.pages.dev
- Ejecucion con Ollama: `ollama run hf.co/owel-ai/orbis-coder-1.5b-GGUF:Q4_K_M`
