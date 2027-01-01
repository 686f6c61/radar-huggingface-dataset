# Ulycorp/Formic-Muse-1.5

## Resumen

Formic Muse 1.5 es una cuantizacion del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (BF16) realizada por Ulycorp mediante su propio metodo LDLQ, sin ningun tipo de entrenamiento adicional. El modelo resultante lee texto e imagenes y ocupa 12,85 GB de memoria de graficos para los pesos de texto, con una media de 3,88 bits por peso, lo que permite ejecutar un modelo de 30.000 millones de parametros en tarjetas graficas de consumo.

Su relevancia radica en la relacion entre tamano y fidelidad: segun las mediciones del autor, alcanza una divergencia KL de 0,019 frente al original BF16, mejor que cuantizaciones GGUF mas grandes como Unsloth UD-Q4_K_XL (0,043 con 14,91 GB) y que Unsloth UD-IQ3_XXS (0,034 con 12,35 GB). Incluye ademas un drafter DFlash2 comprimido que acelera la decodificacion especulativa.

La principal advertencia es de disponibilidad: los pesos estan en un formato propio almacenado en archivos `.safetensors` que Transformers, llama.cpp, vLLM y MLX no pueden cargar. Solo el motor Formic Nest (a partir de una version posterior a la 0.5.8, todavia no publicada en el momento de redactar esta ficha) es capaz de leerlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (39 con ventana de 2.048 tokens y 13 globales), con codificador de vision; arquitectura sin cambios respecto al modelo original |
| Parametros totales | 30B (modelo base `Muse-Glimmer-1.5-30B`); desglose exacto de parametros no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de ejecucion con `--ctx 131072`) |
| Tipos de cuantizacion | LDLQ propietario, ~3,88 bits por peso de media en los pesos de texto; tabla de embeddings y codificador de vision a 4,875 bits por peso; drafter a 2,75 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` en formato propietario de Formic Nest (no compatible con Transformers, llama.cpp, vLLM ni MLX) |

## Arquitectura y entrenamiento

La arquitectura es identica a la del modelo base: un transformer denso de 52 capas, de las cuales 39 emplean una ventana de atencion local de 2.048 tokens y 13 son capas de atencion global, acompanado de un codificador de vision para entradas de imagen. No hay cambios estructurales ni destilacion: la cuantizacion se aplica directamente sobre los pesos BF16 originales mediante el metodo LDLQ desarrollado por Ulycorp.

El repositorio se desglosa en cuatro componentes con tamanos de memoria diferenciados: pesos de texto (12,85 GB a 3,88 bits por peso), tabla de embeddings (0,82 GB a 4,875 bits), codificador de vision (1,17 GB a 4,875 bits) y un drafter DFlash2 de 1,13 GB a 2,75 bits derivado de `Muse-Glimmer-1.5-30B-assistant`, que habilita decodificacion especulativa para acelerar la generacion. No se realizo ningun entrenamiento, ajuste fino ni calibracion con datos de tareas, y no hay informacion sobre el dataset ni sobre fases de RLHF o DPO, ya que el proceso no incluye entrenamiento.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Razonamiento, codigo, matematicas y conversacion multilingue segun la evaluacion por dominios del autor (agente, razonamiento, codigo, matematicas, conversacion, multilingue, enciclopedico y textos largos).
- Contexto largo: hasta 131.072 tokens, con ventanas locales de 2.048 tokens en 39 capas y atencion global en 13.
- Escritura acelerada mediante decodificacion especulativa con un drafter DFlash2 integrado.
- Lectura y procesamiento de imagenes a traves del codificador de vision.
- Servidor con API compatible con OpenAI (`http://127.0.0.1:8000/v1/chat/completions`).
- Modo conversacional en terminal mediante `formic chat`.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada (la model card solo evalua la fidelidad en dominios de agente y herramientas).

## Casos de uso

- Asistencia en terminal y desarrollo local: `formic chat -m formic-muse-1.5` ofrece una conversacion interactiva con la API compatible con OpenAI, apta para depuracion y generacion de codigo en una maquina con RTX 3060 o posterior.
- Analisis de documentos e imagenes con contexto largo: el modelo admite prompts de hasta 131.072 tokens y entradas visuales, lo que permite procesar informes extensos con figuras y tablas en un unico pase.
- Servicio de API interna: el motor expone un endpoint compatible con OpenAI, de modo que aplicaciones existentes pueden cambiar de proveedor apuntando a `127.0.0.1:8000/v1` sin reescribir el cliente.
- Generacion de codigo en local para equipos con hardware modesto: con 12,85 GB de pesos cabe en tarjetas de 16 GB o mas, y la decodificacion especulativa acelera pasajes de codigo (el autor observa mayor velocidad en codigo y texto repetido).
- Prototipado de agentes con herramientas en equipos de desarrollo: el endpoint expone el modelo como un servidor local de baja latencia (758 tokens/s de lectura de prompt de 11.500 tokens en RTX 3060) adecuado para iterar sobre flujos de tool calling sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: con KL de 0,019 y 95,7 % de acuerdo top-1 frente al BF16, permite investigar el impacto de la cuantizacion LDLQ a ~3,88 bits por peso en tareas reales.
- Despliegue en estaciones de trabajo Windows o Linux x86-64: el motor Formic Nest soporta ambos sistemas y comprueba tarjeta, driver, memoria y disco mediante `formic doctor`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks sobre esta version cuantizada y que los del modelo original deben consultarse en la model card de `Muse-Glimmer-1.5-30B`.

Las unicas metricas publicadas miden la fidelidad frente al original BF16 mediante divergencia KL y acuerdo top-1 (medidas de distancia al modelo original, no puntuaciones de capacidad):

| Modelo | Tamano (GB) | KL general [IC 95 %] | KL software | KL agente | Top-1 general |
|---|---:|---:|---:|---:|---:|
| Formic Muse 1.5 Mini | 8,91 | 0,079 [0,071, 0,087] | 0,011 | 0,041 | 91,2 % |
| ISTA IQ3_XXS (GGUF) | 9,92 | 0,099 [0,090, 0,108] | 0,019 | 0,048 | 90,2 % |
| ISTA IQ3_S (GGUF) | 10,73 | 0,063 [0,057, 0,069] | 0,010 | 0,033 | 92,2 % |
| Unsloth UD-IQ3_XXS (GGUF) | 12,35 | 0,034 [0,031, 0,037] | 0,004 | 0,020 | 94,1 % |
| Formic Muse 1.5 | 12,85 | 0,019 [0,017, 0,021] | 0,002 | 0,013 | 95,7 % |
| Unsloth UD-Q4_K_XL (GGUF) | 14,91 | 0,043 [0,039, 0,047] | 0,008 | 0,033 | 93,5 % |
| Unsloth UD-Q5_K_M (GGUF) | 18,07 | 0,005 [0,004, 0,005] | 0,001 | 0,004 | 97,9 % |

Metodologia: KL general sobre 289.381 posiciones puntuadas en dos conjuntos de 89 ventanas (el primero usado para ajuste y el segundo no), con ocho dominios; KL de software y agente sobre 140 ventanas adicionales (47.863 posiciones) de sesiones de correccion de errores y llamadas a herramientas.

Rendimiento medido en una RTX 3060 de 12 GB (Windows, PCIe 3.0, Ryzen 9 5900X), `--ctx 131072`, muestreo, drafter activado y una peticion a la vez:

| Escenario | Resultado |
|---|---|
| Escritura, conversacion corta | hasta 37 tokens/s |
| Escritura, ~90.000 tokens de contexto | 27 a 32 tokens/s |
| Lectura de prompt de 11.500 tokens | 758 tokens/s |
| Respuestas de 400 tokens (codigo, explicacion, relato, comparacion) | 18 a 26 tokens/s, 22 de media |

## Requisitos de hardware

- VRAM: 12,85 GB para pesos de texto; 0,82 GB adicionales de tabla de embeddings y 1,17 GB del codificador de vision (solo si se procesan imagenes); 1,13 GB para el drafter DFlash2.
- Tarjeta recomendada: 16 GB o mas para mantener todas las matrices en memoria. Con menos, parte de las matrices reside en la memoria del sistema y se copia a la tarjeta en cada pasada, con mayor lentitud.
- Tarjetas de consumo: medida en RTX 3060 de 12 GB; el autor indica que la variante Mini (8,91 GB) cabe por completo en una tarjeta de 12 GB. Se requiere NVIDIA RTX 20 o posterior.
- Sistemas: Linux x86-64 o Windows de 64 bits.
- Despliegue: unicamente a traves de Formic Nest, con `formic serve -m formic-muse-1.5`. No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Latencia y throughput: hasta 37 tokens/s de escritura en RTX 3060 con conversacion corta; 22 tokens/s de media en respuestas de 400 tokens; 758 tokens/s de prefill. No se han medido otras tarjetas.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad KL general | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Formic Muse 1.5 | 12,85 GB | 131.072 tokens | 0,019 | Apache-2.0 | Formic Nest (version posterior a 0.5.8) |
| Formic Muse 1.5 Mini | 8,91 GB | 131.072 tokens (no confirmado) | 0,079 | Apache-2.0 | Formic Nest (version posterior a 0.5.8) |
| Quantizaciones GGUF del original (Unsloth, ISTA) | 9,92 GB a 18,07 GB | no disponible | 0,005 a 0,099 | Apache-2.0 heredada del original | llama.cpp y afines |
| Modelo base Muse-Glimmer-1.5-30B (BF16) | ~60 GB estimados, no confirmado | no disponible | referencia (0) | Apache-2.0 | Transformers y otros |

## Limitaciones y advertencias

- Incompatibilidad de motor: el publico del motor Formic Nest (0.5.8) no lee todavia este modelo; la version necesaria esta escrita pero no publicada. Los pesos en `.safetensors` se cargan solo con Formic Nest.
- Dependencia de NVIDIA: requiere tarjeta RTX 20 o posterior; no hay soporte documentado de GPU AMD, Apple Silicon ni CPU.
- Sin benchmarks de tarea: no hay medicion del rendimiento real en tareas, y las de KL miden distancia al original, no capacidad.
- Riesgo de alucinacion: al no existir evaluaciones de tarea ni informacion sobre datos de entrenamiento, el riesgo de alucinacion no esta cuantificado; los sesgos conocidos no estan documentados.
- Idiomas: no se detalla que idiomas estan soportados, aunque el autor evalua un dominio multilingue en la medicion de KL.
- Restricciones de licencia: Apache-2.0 en el modelo; el uso comercial queda sujeto a los terminos del motor Formic Nest, no especificados en la informacion disponible.
- Rendimiento condicionado: con menos de 16 GB de VRAM las matrices se paginan desde la memoria del sistema y la velocidad cae; no hay mediciones fuera de una RTX 3060.
- Calidad de las comparativas: el archivo Unsloth UD-Q4_K_XL medido se hizo sin matriz de importancia, lo que puede penalizarlo en la comparativa de KL.
- Repositorio recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya verificado los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ulycorp/Formic-Muse-1.5
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante Mini: https://huggingface.co/Ulycorp/Formic-Muse-1.5-Mini
- Modelo asistente (origen del drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant (URL parcial en la model card)
- Motor Formic Nest: https://github.com/Ulycorp/Formic-Nest
- Web del proyecto: https://formic.ulycorp.com
