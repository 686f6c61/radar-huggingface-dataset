# sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac

## Resumen

`sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac` es una cuantizacion a 4 bits en formato MLX del modelo MoE Qwen4-35B-A3B de Qwen, preparada por el desarrollador independiente sciencemj para su motor de inferencia `dotori`. Su particularidad es que los expertos no se almacenan dentro de los ficheros safetensors: el motor los deja en el SSD y los carga bajo demanda en un pool en memoria, de modo que un modelo de 35.000 millones de parametros (3.000 millones activos) pueda ejecutarse en un Mac con Apple Silicon y 16 GB de RAM junto al resto de aplicaciones del sistema.

El repositorio ocupa 34,3 GB y la model card cifra el modelo completo en 31 GB en disco, de los cuales 18 GB corresponden a sus 10.240 expertos (40 capas x 256 expertos). El motor mantiene un pool de 2.543 expertos en memoria (4,5 GB) y, segun el autor, necesita unos 7,2 GB de RAM para preguntas cortas y hasta 8,5 GB con contextos de 64.000 tokens, con un rendimiento de 40 a 50 tokens por segundo en modo turbo medido sobre un MacBook Pro con chip M5 y 16 GB.

Es relevante porque demuestra una via practica para servir modelos MoE de gran tamano en hardware de consumo con memoria unificada limitada, a costa de acoplarse a un motor propietario (`dotori`) y de no ser compatible con `mlx-lm`, `mlx-vlm`, LM Studio, Ollama ni `transformers`. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas con 256 expertos por capa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones); 8 expertos activos por token y por capa |
| Longitud de contexto | Hasta 128.000 tokens en el agente `pi` (hasta 9,4 GB de memoria); servidor con limite de 64.000 tokens |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX con expertos externos al safetensors (lectura bajo demanda desde SSD via dotori) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40 capas y 256 expertos por capa. Cada token activa 8 expertos en cada capa, ademas de un experto compartido que se ejecuta siempre. Sobre los 10.240 expertos totales, el motor mantiene en memoria un pool de 2.543 (4,5 GB), aprovechando la localidad temporal de la seleccion de expertos entre tokens consecutivos. Esta cuantizacion concreta no documenta el proceso de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se describe el metodo de cuantizacion a 4 bits mas alla de la etiqueta `4-bit`.

La innovacion tecnica de esta distribucion reside en el motor `dotori`: el SSD empieza a leer los expertos ausentes del pool mientras la GPU ejecuta el experto compartido y especula con los expertos que elegira la capa siguiente, solapando E/S y computo. El "modo turbo", activado por defecto desde dotori 0.5.2, ofrece tres niveles: `off` (8 expertos por palabra, pensado para bateria), `on` (8 expertos, 1,7 a 1,8 veces mas rapido que `off`) y `extreme` (5 expertos por palabra, 1,9 a 2,5 veces mas rapido, recomendado para respuestas cortas sin modo razonamiento). Segun la model card, `extreme` hace que el modelo tarde mas en cerrar su razonamiento, por lo que con modo pensamiento una respuesta puede alargarse.

## Capacidades

- Generacion de texto conversacional en terminal mediante `dotori`.
- Razonamiento en modo pensamiento (la model card menciona "thinking" y las etiquetas think del modelo base, sin detallar su formato).
- Integracion con el agente de programacion `pi`, que lee, escribe y ejecuta codigo en el directorio de trabajo.
- Conversaciones largas: hasta 128.000 tokens con el agente `pi` y 64.000 tokens en modo servidor.
- Seleccion dinamica de expertos con expertos compartidos, propia de la arquitectura MoE.
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.
- Multilingue: no documentado.

## Casos de uso

- Asistente de escritorio local en un Mac de 16 GB: `dotori` se integra con Argos (0.4.6 o posterior), un espacio de trabajo con calendario, tareas, notas y agentes, donde el modelo responde junto a otras aplicaciones sin agotar la memoria unificada.
- Programacion asistida en local con `pi`: el agente lee, escribe y ejecuta codigo en la carpeta del proyecto; con 128.000 tokens de contexto puede manejar repositorios medianos, a cambio de hasta 9,4 GB de memoria.
- Chat conversacional en terminal sin dependencias de nube: `uvx dotori` descarga el modelo y abre un chat, util para entornos con requisitos de privacidad o sin conexion.
- Experimentacion con mezcla de expertos en Apple Silicon: el motor expone el comportamiento de seleccion de expertos y especulacion de capas, util para investigar estrategias de offloading de MoE.
- Servidores locales de texto con limite de 64.000 tokens: segun la model card, el modo servidor consume 8,9 GB con un limite de 64.000 tokens (reducido a 8,5 GB desde dotori 0.5.2).
- Generacion de respuestas cortas de baja latencia con `turbo extreme`: 1,9 a 2,5 veces mas rapido que sin turbo, adecuado para autocompletado o respuestas breves sin razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como dato de rendimiento no estandarizado, el autor reporta 40 a 50 tokens por segundo con modo turbo activado en un MacBook Pro con M5 y 16 GB (dotori 0.5.2), y factores de aceleracion de 1,7-1,8x (`turbo on`) y 1,9-2,5x (`turbo extreme`) frente a `off`.

## Requisitos de hardware

- Mac con Apple Silicon y al menos 16 GB de memoria unificada.
- 35 GB de espacio libre en disco (el repositorio ocupa 34,3 GB; 31 GB de modelo, 18 GB de ellos expertos).
- Memoria en uso: unos 7,2 GB para preguntas cortas, 7,7 GB tras un prompt de 2.600 tokens, 7,9 GB tras uno de 16.000 tokens y hasta 8,5 GB con 64.000 tokens (dotori 0.5.2); 9,4 GB con 128.000 tokens en `pi`.
- No requiere GPU dedicada de NVIDIA: no hay datos de despliegue en CUDA, A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente `dotori` (CLI y servidor) y Argos; no funciona en llama.cpp, Ollama, vLLM, TGI, LM Studio, `mlx-lm`, `mlx-vlm` ni `transformers`. Para esas herramientas el autor remite a `mlx-community/Qwen4-35B-A3B-4bit`.
- Rendimiento depende de la velocidad del SSD y de la memoria: el autor advierte que un Mac con SSD o memoria mas lentos obtendra cifras inferiores a las reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac` | 35B totales / 3B activos, 4 bits | Hasta 128K en `pi`; 64K en servidor | MLX con expertos externos, solo `dotori` | Apache 2.0 | 235 descargas, 1 like |
| `mlx-community/Qwen4-35B-A3B-4bit` | 35B totales / 3B activos, 4 bits | No disponible | MLX estandar, compatible con `mlx-lm` y demas | No disponible (modelo base Apache 2.0) | Distribucion oficial de la comunidad MLX |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B totales / 3B activos | No disponible | Pesos originales | Apache 2.0 | Repositorio de Qwen |

No hay datos de benchmarks que permitan comparar el rendimiento de estas variantes entre si en la informacion disponible.

## Limitaciones y advertencias

- Acoplamiento total al motor `dotori`: los pesos no son legibles por `mlx-lm`, `mlx-vlm`, LM Studio, Ollama ni `transformers`, porque los expertos no estan en los safetensors.
- El modelo completo ocupa 31 GB en SSD; la inferencia depende de la lectura continua de expertos desde disco, por lo que un SSD lento degrada el rendimiento.
- Con `turbo extreme` el modelo reduce a 5 los expertos activos por palabra, lo que puede afectar a la calidad, y retrasa el cierre del razonamiento en modo pensamiento.
- La memoria crece con la longitud del contexto: hasta 9,4 GB con 128.000 tokens, lo que reduce el margen disponible para otras aplicaciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se recomienda validar salidas antes de uso en produccion.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingue.
- Licencia Apache 2.0, sin restricciones comerciales conocidas mas alla de las obligaciones del propio licenciamiento; el enlace a la licencia apunta al repositorio de Qwen.
- Proyecto de autor independiente con baja adopcion (235 descargas, 1 like) y sin benchmarks publicados; la madurez y el soporte a largo plazo no estan garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sciencemj/Qwen4-35B-A3B-4bit-dotori-16GB-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor dotori: https://github.com/sciencemj/dotori
- README de dotori (agente `pi`): https://github.com/sciencemj/dotori#the-coding-agent-pi
- Aplicacion Argos: https://github.com/sciencemj/argos
- Variante MLX estandar: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Agente de programacion pi: https://pi.dev
- uv: https://docs.astral.sh/uv/
