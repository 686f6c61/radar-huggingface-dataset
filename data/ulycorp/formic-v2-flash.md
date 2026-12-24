# Ulycorp/Formic-V2-Flash

## Resumen

Formic V2 Flash (paquete F14) es una cuantizacion del modelo Qwen/Qwen4-35B-A3B (revision BF16 `849378c8db0d4537b7c6731738147378729d8920`) publicada por Ulycorp el 16 de diciembre de 2026. Utiliza el metodo LUMEN, que combina cuantizacion sobre la red reticular E8 con compensacion de error LDLQ, y no requiere entrenamiento adicional: parte directamente de los pesos BF16 y genera una version comprimida sin fine-tuning.

El resultado es un nucleo de 14,00 GB (incluido el bloque MTP), un tamano que, segun el autor, cabe completo en una GPU NVIDIA de 24 GB o mas, lo que permite ejecutar un modelo MoE de 35B parametros en hardware de consumo. Es relevante porque el modelo se distribuye en un formato propietario (`.fe8`, un archivo comprimido por matriz) que solo carga el motor Formic Nest de Ulycorp, tambien Apache-2.0, y no es compatible con Transformers, llama.cpp, vLLM ni MLX.

La propuesta se centra en la fidelidad a la hora de cuantizar: el autor publica datos de divergencia KL frente al original BF16 y resultados de benchmarks (GPQA Diamond, MMMU-Pro, HumanEval+, MBPP+ y BFCL) que, segun su model card, son iguales o ligeramente superiores a los del modelo original en la mayoria de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B); cuantizacion sobre red reticular E8 con compensacion LDLQ (metodo LUMEN) |
| Parametros totales | 35B (segun el identificador del modelo base Qwen4-35B-A3B; el numero exacto de parametros activos del base no se detalla en la informacion disponible) |
| Parametros activos | no disponible (archivo MoE; el identificador indica 3B activos, pero la model card no lo confirma explicitamente) |
| Longitud de contexto | Depende del motor y de la VRAM: hasta 378.000 tokens en RTX 5090 (32 GB), 155.000 en RTX 3090 (24 GB), 131.000 en RTX 3060 (12 GB) y 66.000 en RTX 3060 Ti (8 GB) |
| Tipos de cuantizacion | LUMEN (E8 + LDLQ) empaquetado en archivos `.fe8`, un archivo comprimido por matriz; no es GGUF ni safetensors |
| Idiomas soportados | no disponibles (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.fe8` (formato propietario del motor Formic Nest); no compatible con Transformers, llama.cpp, vLLM ni MLX |

## Arquitectura y entrenamiento

Formic V2 Flash no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento del MoE Qwen/Qwen4-35B-A3B en su revision BF16. El metodo LUMEN cuantiza cada matriz de pesos sobre la red reticular E8 (el reticulado de dimension 8 con mejor empaquetado de esferas) y aplica compensacion de error LDLQ para reducir la deriva acumulada respecto al modelo original. No hay entrenamiento, destilado ni ajuste posterior: el proceso es puramente matricial y determinista a partir de los pesos BF16.

El bloque MTP (multi-token prediction) empleado es el que Qwen republico el 7 de diciembre de 2026, actualizado el 10 de diciembre. La cuantizacion del bloque MTP, medida con Transformers y decodificacion voraz, alcanza un 85,3 % (dato parcial en la informacion disponible). El motor Formic Nest utiliza ese bloque para decodificacion especulativa con borradores MTP activados, lo que explica las velocidades de generacion reportadas. El nucleo cuantizado ocupa 14,00 GB, incluido el bloque MTP. El paquete completo en el repositorio de Hugging Face ocupa 24,6 GB.

## Capacidades

- Generacion de texto y razonamiento, con modos de razonamiento (`xhigh`) heredados del modelo base Qwen.
- Generacion de codigo (evaluada con HumanEval+ y MBPP+).
- Capacidades multimodales: MMMU-Pro aparece entre los benchmarks, lo que indica soporte de vision heredado del Qwen4-35B-A3B original.
- Function calling y uso de herramientas: BFCL y una evaluacion adicional de 246 tareas de tool calls con un 59,8 % de llamadas validas (frente al 56,9 % del BF16 original).
- Razonamiento cientifico (GPQA Diamond).
- Sesiones agenticas multi-paso y de contexto largo, hasta 378.000 tokens segun la GPU.
- Decodificacion especulativa mediante bloque MTP integrado en el motor Formic Nest.
- API compatible con OpenAI servida en `http://127.0.0.1:8000/v1` por `formic serve`.
- Lista completa de idiomas: no disponible.

## Casos de uso

- Agentes de codigo en entorno local: con 378.000 tokens de contexto en una RTX 5090 y soporte de function calling (78,3 % en BFCL con tool call esperado), el modelo puede mantener sesiones largas sobre repositorios completos sin salir de la maquina del desarrollador.
- Automatizacion de flujos de trabajo con herramientas: el 59,8 % de llamadas validas en 246 tareas lo hace utilizable en pipelines internos donde se toleran reintentos, aunque por debajo del umbral tipico para produccion critica sin validacion adicional.
- Analisis cientifico asistido: GPQA Diamond al 86,9 %, el mismo valor que el original BF16, permite usarlo como asistente de preguntas tecnicas de nivel universitario y de investigacion en una estacion de trabajo con una sola GPU.
- Generacion de codigo en integracion continua: HumanEval+ al 89,0 % y MBPP+ al 71,4 % lo hacen viable para tareas de autocompletado y generacion de pruebas en pipelines internos, siempre con revision humana.
- Procesamiento multimodal en local: MMMU-Pro al 77,0 % sugiere uso para descripcion y extraccion de informacion de imagenes dentro de un flujo privado, sin enviar datos a servicios externos.
- Sustitucion de cuantizaciones GGUF de 14 GB: frente a Unsloth UD-IQ2_S (14,02 GB) tiene una KL divergencia global un 22 % menor, por lo que es una alternativa razonable si ya se dispone de GPU NVIDIA y el formato propietario no es un impedimento.
- Despliegue de un MoE de 35B en hardware de consumo: el nucleo de 14,00 GB cabe completo en una RTX 3090 (24 GB) o una RTX 4090, lo que permite inferencia local a 107 tokens/s en la RTX 3090.

## Benchmarks y rendimiento

| Benchmark | Formic V2 Flash (14 GB) | Qwen4-35B-A3B (original BF16) |
|---|---:|---:|
| GPQA Diamond (ciencia) | 86,9 % | 86,9 % |
| MMMU-Pro (multimodal) | 77,0 % | 76 % |
| HumanEval+ (generacion de codigo) | 89,0 % | 86,6 % |
| MBPP+ (programacion en Python) | 71,4 % | 72,5 % |
| BFCL (function calling) | 77,8 % | 73,8 % |
| BFCL, tool call esperado | 78,3 % | 72,9 % |

Notas del autor sobre metodologia: GPQA Diamond con 198 preguntas, 2 pasadas y razonamiento `xhigh`, comparado con la puntuacion de Artificial Analysis para el original. MMMU-Pro con 10 opciones, 500 preguntas aleatorias (+-3,7), razonamiento `xhigh`, frente a las 1.730 preguntas de Artificial Analysis.

Fidelidad (divergencia KL frente al BF16 de referencia, 304 ventanas y 871.143 posiciones evaluadas):

| Modelo | Nucleo (GB) | KL global [IC 95 %] | KL prosa | KL codigo | KL agentica [IC 95 %] | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth UD-IQ3_XXS (GGUF) | 17,21 | 0,177 [0,170; 0,186] | 0,065 | 0,047 | 0,761 [0,722; 0,797] | 82,3 % |
| Formic V2 Flash | 14,00 | 0,199 [0,191; 0,209] | 0,085 | 0,064 | 0,802 [0,762; 0,841] | 81,7 % |
| Unsloth UD-IQ2_S (GGUF) | 14,02 | 0,256 [0,246; 0,267] | 0,116 | 0,091 | 0,972 [0,930; 1,013] | 78,5 % |
| IsValorum APEX MiniPlus V3 (GGUF) | 15,21 (sin MTP) | 0,264 [0,253; 0,276] | 0,121 | 0,098 | 0,985 [0,941; 1,027] | 78,5 % |
| bartowski IQ2_S (GGUF) | 13,03 | 0,417 [0,401; 0,435] | 0,258 | 0,205 | 1,246 [1,196; 1,294] | 74,2 % |

Velocidad de inferencia medida con Formic Nest (muestreo, borradores MTP activados, una peticion a la vez, contexto maximo de cada tarjeta):

| Tarjeta grafica | Generacion | Contexto maximo |
|---|---:|---:|
| RTX 5090, 32 GB | 185 tokens/s | 378.000 tokens |
| RTX 3090, 24 GB | 107 tokens/s (lectura de prompt: 2.100 tokens/s) | 155.000 tokens |
| RTX 3060, 12 GB | 41 tokens/s | 131.000 tokens |
| RTX 3060 Ti, 8 GB | 36 tokens/s | 66.000 tokens |

## Requisitos de hardware

- VRAM estimada: 14,00 GB para el nucleo completo (incluye el bloque MTP). El autor recomienda una GPU NVIDIA de 24 GB o mas para mantener todo el modelo en memoria; por debajo de eso, parte de los expertos reside en memoria de host y la velocidad cae varias veces.
- GPU recomendadas: RTX 5090 (32 GB) para el mejor rendimiento y contexto maximo; RTX 3090 o RTX 4090 (24 GB) como objetivo principal; RTX 3060 (12 GB) y RTX 3060 Ti (8 GB) funcionan con offload parcial.
- Consumo GPU: si cabe en GPU de consumo, en concreto la RTX 3090 (24 GB) y la RTX 3060 (12 GB) segun los datos proporcionados.
- Sistema operativo: Linux x86-64 o Windows con WSL 2. Se requiere GPU NVIDIA y disk de aproximadamente 100 GB (paquete mas cache del motor), preferiblemente 32 GB de memoria del sistema.
- Despliegue: exclusivamente mediante el motor Formic Nest (`Ulycorp/Formic-Nest`, Apache-2.0), instalado desde GitHub; se sirve con `formic serve` una API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers. La primera ejecucion descarga el repositorio, verifica los archivos contra `SHA256SUMS.txt` y prepara el modelo entre 10 y 40 minutos.
- Latencia y throughput: 185 tokens/s en RTX 5090, 107 tokens/s en RTX 3090 (2.100 tokens/s de lectura de prompt), 41 tokens/s en RTX 3060 y 36 tokens/s en RTX 3060 Ti, con MTP activado y una sola peticion simultanea.

## Comparativa con modelos similares

| Modelo | Nucleo (GB) | Formato | MTP | KL global | Top-1 | Licencia |
|---|---:|---|---|---:|---:|---|
| Formic V2 Flash | 14,00 | `.fe8` (Formic Nest) | Si | 0,199 | 81,7 % | Apache-2.0 |
| Unsloth UD-IQ2_S | 14,02 | GGUF | No indicado | 0,256 | 78,5 % | Apache-2.0 (del base) |
| Unsloth UD-IQ3_XXS | 17,21 | GGUF | No indicado | 0,177 | 82,3 % | Apache-2.0 (del base) |
| IsValorum APEX MiniPlus V3 | 15,21 | GGUF | Sin MTP | 0,264 | 78,5 % | Apache-2.0 (del base) |
| bartowski IQ2_S | 13,03 | GGUF | No indicado | 0,417 | 74,2 % | Apache-2.0 (del base) |

Comparativa clave: frente al GGUF del mismo tamano (Unsloth UD-IQ2_S, 14,02 GB), Formic V2 Flash reduce la KL global un 22 % y la KL agentica un 17 %. Frente a cuantizaciones mayores (UD-IQ3_XXS con 17,21 GB e IsValorum APEX MiniPlus V3 con 15,21 GB) la fidelidad es comparable o superior en el caso de IsValorum. La principal desventaja es el formato propietario, que obliga a usar Formic Nest. No se dispone de comparativa con modelos de parametros distintos en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos en `.fe8` solo los carga el motor Formic Nest. Transformers, llama.cpp, vLLM, Ollama, TGI y MLX no pueden cargarlos. Esto impide integrar el modelo en ecosistemas estandar y supone una dependencia de un unico mantenedor (Ulycorp).
- Rendimiento inferior con menos de 24 GB de VRAM: el autor advierte que con tarjetas por debajo de 24 GB parte de los expertos pasa a memoria de host y la velocidad cae varias veces.
- Tool calls: 59,8 % de llamadas validas en 246 tareas, por debajo del umbral que se suele exigir para agentes en produccion sin validacion intermedia.
- Riesgo de alucinacion inherente al modelo base, sin evaluacion especifica publicada tras la cuantizacion.
- Sesgos: no se ha publicado analisis de sesgos para este paquete; hereda los del modelo base Qwen4-35B-A3B, no documentados en la informacion proporcionada.
- Idiomas: la model card no enumera los idiomas soportados ni la cobertura multilingue, lo que impide garantizar calidad fuera del ingles sin evaluacion propia.
- Benchmark de MMMU-Pro: el valor de comparacion del original proviene de Artificial Analysis sobre 1.730 preguntas, mientras que el de Formic se midio sobre 500 preguntas con margen de +-3,7; la comparacion no es exactamente homogenea.
- El bloque MTP cuantizado reporta un 85,3 % de coincidencia medido con Transformers y decodificacion voraz, lo que puede degradar la eficacia de la decodificacion especulativa respecto al bloque BF16 original.
- Sin resultados de pipeline en Hugging Face y con 0 descargas en el momento de la redaccion; el modelo es muy reciente (creado el 16 de diciembre de 2026, actualizado el 17 de diciembre de 2026) y carece de validacion independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ulycorp/Formic-V2-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio web del proyecto: https://formic.ulycorp.com
- Motor Formic Nest: https://github.com/Ulycorp/Formic-Nest
- README del motor: https://github.com/Ulycorp/Formic-Nest#readme
