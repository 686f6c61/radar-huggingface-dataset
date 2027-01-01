# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA Labs con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token (modelo "looped"). Combina capas recurrentes Gated DeltaProduct con seis capas de atención, lo que le permite manejar contextos validados de hasta 256K tokens. El modelo piensa antes de responder por defecto y soporta llamadas a herramientas.

Esta ficha corresponde a una cuantización de terceros: `netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit`, publicada por NetProjects (Paris Michalas, sin afiliación con NVIDIA) para Apple Silicon mediante MLX. Aplica la receta LayerFit con cuantización trellis-coded (TCQ) a 3 bits sobre las matrices principales, manteniendo en 8 bits el mecanismo de bucle y ciertas proyecciones pequeñas. El resultado ocupa 1,75 GB de descarga y es más fiel al modelo original en BF16 que una cuantización a 3 bits convencional.

Su relevancia práctica reside en que permite ejecutar un modelo de 4B con razonamiento y tool calling en portátiles Mac con memoria unificada modesta (2,4 GB de pico), con un compromiso medido y documentado entre velocidad, precisión y huella de memoria, y con la posibilidad de ajustar el número de bucles en tiempo de ejecución sin cambiar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo transformer "looped": bloque compartido de 24 capas (recurrentes Gated DeltaProduct más 6 capas de atención) ejecutado de 1 a 4 veces por token |
| Parametros totales | 4B (modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA en el modelo base |
| Tipos de cuantizacion | 3 bits TCQ (trellis-coded) en matrices principales; 8 bits en mecanismo de bucle y dos proyecciones de compuerta recurrentes; embeddings y capa de salida a 3 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | Safetensors para MLX, con código personalizado incluido (`dory2_tcq.py`) |

## Arquitectura y entrenamiento

El modelo base de NVIDIA es un modelo de lenguaje "looped" de 4B parámetros: dispone de un bloque compartido de 24 capas que se aplica repetidamente (de uno a cuatro bucles por token), de modo que la profundidad efectiva varía sin duplicar pesos. El bloque mezcla capas recurrentes Gated DeltaProduct (una variante de atención lineal/SSM) con seis capas de atención completa, una combinación orientada a contextos largos. Según NVIDIA, aumentar el número de bucles mejora el razonamiento y reduce los tokens generados. No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

La cuantización de NetProjects aplica LayerFit con TCQ a 3 bits: codifica las matrices principales a lo largo de un trellis, pesando cada entrada según su importancia en texto de muestra. El decodificador `dory2_tcq.py`, incluido en el repositorio, descomprime los pesos en la GPU durante la multiplicación. En un modelo con bucles, las capas aprenden de cada pasada, de modo que cada peso se redondea teniendo en cuenta cómo lo usan los bucles (2 y 4 loops). Los tensores con formas incompatibles con el trellis y todo el mecanismo de bucle (condicionamiento, entrada y salida, actualización de estado y adaptadores por capa) se mantienen a 8 bits. La receta está en `layerfit-recipe.json`. Conviene señalar que la cuantización es más liviana que una de 3 bits convencional (0,17 GB menos) pero requiere el decodificador trellis, lo que penaliza la velocidad frente a la LayerFit sin TCQ (103 tok/s frente a 129 tok/s a 2 loops en M5 Max).

## Capacidades

- Generación de texto, razonamiento y matemáticas: NVIDIA reporta 94,6 en AIME25 con 4 loops; cada build de NetProjects respondió correctamente a una pregunta matemática en sus pruebas.
- Generación y edición de código: 65,5 en SWE-bench Verified con 4 loops según NVIDIA.
- Tool calling / function calling: el modelo soporta llamadas a herramientas y esta build las ejecuta correctamente (los builds publicados realizaron una llamada a herramienta correcta en las pruebas de NetProjects).
- Razonamiento multi-paso y modo "pensar antes de responder" activado por defecto (la model card base menciona etiquetas think).
- Control del número de bucles (1 a 4) en tiempo de ejecución mediante `DORY2_LOOPS` o `model.set_loops(n)`, lo que ajusta el equilibrio entre velocidad y precisión.
- Contexto largo: hasta 256K tokens validados por NVIDIA en el modelo base.
- Multilingüe: no disponible en la información proporcionada.
- Capacidades de audio o visión: no disponibles.

## Casos de uso

- Asistentes de razonamiento local en Mac: el modelo piensa antes de responder y puede subirse a 3 o 4 loops cuando la precisión importa, con solo 2,4 GB de pico de memoria en esta build; encaja en MacBook con memoria unificada de 16 GB o superior.
- Automatización con tool calling en local: para agentes que invocan APIs o scripts desde un Mac, la build mantiene el soporte de llamadas a herramientas y permite usar 1 loop en tareas rutinarias y 4 en tareas críticas.
- Resolución de problemas matemáticos y de lógica en el dispositivo: con 94,6 en AIME25 a 4 loops según NVIDIA, es adecuado para tutores locales o validación automática sin enviar datos a la nube.
- Copiloto de código offline integrado en el flujo de trabajo de desarrollo: el modelo base obtiene 65,5 en SWE-bench Verified a 4 loops; en MLX puede integrarse en herramientas de línea de comandos para autocompletado y edición asistida.
- Procesamiento de documentos extensos: los 256K tokens de contexto validados permiten resumir o extraer información de contratos, informes o codebases completos en local, aunque a 3 bits la fidelidad disminuye (KL 0,112 a 4 loops).
- Evaluación y prototipado de modelos "looped": útil para investigadores que quieran experimentar con el efecto del número de bucles sin descargar el peso completo en BF16 (repo de 1,75 GB frente a un BF16 de 8 GB aproximados, aunque el tamaño BF16 exacto no está en la información disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de terceros en la información disponible. Los datos reportados por NVIDIA para el modelo base son:

| Benchmark | Resultado | Condición |
|---|---|---|
| AIME25 | 94,6 | 4 loops, modelo base |
| SWE-bench Verified | 65,5 | 4 loops, modelo base |

Métricas de fidelidad frente al modelo BF16, medidas por NetProjects el 23 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB) sobre 8.192 posiciones de tokens de documentos y código no usados para construir los builds:

| Build | Tamano | Mismo siguiente token (2 loops) | Mismo siguiente token (4 loops) | KL (2 loops) | KL (4 loops) | Velocidad (2 loops) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit convencional | 2,42 GB | 86,9 % | 87,3 % | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ (esta build) | 1,75 GB | 85,2 % | 84,9 % | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit sin TCQ | 1,91 GB | 79,7 % | 79,6 % | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit convencional | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | no disponible | no disponible |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2 % | 75,7 % | 0,350 | 0,344 | 107 tok/s | 2,0 GB |
| 2-bit convencional | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | no disponible | no disponible |

Menor KL significa más cercano al modelo BF16. La velocidad corresponde a una petición generando 128 tokens en un M5 Max.

## Requisitos de hardware

- VRAM/memoria unificada: 2,4 GB de pico en inferencia a 2 loops con esta build de 3 bits TCQ (1,75 GB en disco); 2,6 GB en la variante de 3 bits LayerFit sin TCQ; 3,1 GB en 4 bits; 4,1 GB en 6 bits; 5,1 GB en 8 bits.
- Plataforma: exclusivamente Apple Silicon, mediante MLX (`mlx-lm==0.32.2` o superior, con `--trust-remote-code`) u oMLX (activando Trust Remote Code). Para llama.cpp existen GGUF publicados por el mismo autor.
- GPU compatibles: chips Apple M1 a M5 (mediciones en MacBook Pro M5 Max de 128 GB); no funciona en GPUs NVIDIA o AMD.
- ¿Cabe en GPU de consumo? No en el sentido habitual (GPU discreta); sí en cualquier Mac con memoria unificada de 8 GB o más, aunque el espacio libre debe cubrir la memoria pico más la caché KV para contextos largos.
- Despliegue: mlx-lm (línea de comandos, Python y servidores) y oMLX. No es compatible con vLLM, TGI, Ollama ni llama.cpp directamente para esta versión MLX.
- Rendimiento: 103 tok/s a 2 loops para 128 tokens en M5 Max; 129 tok/s en la variante sin TCQ; 116 tok/s en 4 bits; 88 tok/s en 6 bits; 77 tok/s en 8 bits. La latencia con contexto de 256K no está disponible.
- Número de bucles configurable: `DORY2_LOOPS=4` en línea de comandos/servidores, `model_config={"n_recurrent_loops": 4}` en Python o `model.set_loops(4)` entre peticiones (requiere nueva caché de prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma / formato | Fidelidad (mismo token a 2 loops) |
|---|---|---|---|---|---|
| Dory 2.0 4B 3-bit LayerFit TCQ (esta build) | 4B | 256K | OpenMDW 1.1 | Apple Silicon, MLX | 85,2 % |
| Dory 2.0 4B 6-bit (recomendado) | 4B | 256K | OpenMDW 1.1 | Apple Silicon, MLX | 96,3 % |
| Dory 2.0 4B 4-bit LayerFit | 4B | 256K | OpenMDW 1.1 | Apple Silicon, MLX | 90,1 % |
| Dory 2.0 4B GGUF (llama.cpp) | 4B | 256K | OpenMDW 1.1 | x86 y ARM, GGUF | no disponible |

No se dispone de datos de modelos comparables de otros fabricantes (mismo tamaño o misma tarea) en la información proporcionada. Dentro de la familia Dory de NetProjects, esta build de 3 bits TCQ es la opción más pequeña que mantiene una fidelidad superior al 85 %; el 6-bit es la recomendada por el autor si la memoria lo permite (3,41 GB).

## Limitaciones y advertencias

- Sesgos: la información disponible no documenta sesgos específicos; al ser una cuantización, los sesgos del modelo base pueden verse amplificados o alterados por el error de redondeo.
- Alucinación: el modelo base razona antes de responder, pero al estar a 3 bits el error de cuantización es apreciable (KL 0,112 a 4 loops, 85,2 % de coincidencia con el siguiente token del BF16), por lo que en tareas sensibles puede divergir del modelo original; para aplicaciones críticas se recomienda 6 bits o 8 bits.
- Idiomas: no se ha especificado en la información la lista de idiomas soportados; el soporte multilingüe no está confirmado.
- Licencia: OpenMDW 1.1 (licencia de pesos abiertos) más restricciones sobre el modelo base de NVIDIA, cuyo uso comercial no queda detallado en la información disponible; es imprescindible revisar los términos de OpenMDW 1.1 y la política de otra licencia `other` antes de usarlo en producción. La receta LayerFit y la marca LayerFit™ son de NetProjects.
- Código personalizado: requiere `--trust-remote-code` en mlx-lm u oMLX; el decodificador `dory2_tcq.py` se ejecuta al cargar el modelo, lo que implica confiar en el código del repositorio.
- Divida técnica: solo funciona en Apple Silicon con MLX; no se puede desplegar en servidores x86/NVIDIA con vLLM o TGI sin usar los GGUF alternativos.
- El recuento de parámetros del Hub está sin verificar; no se deben inferir tamaños de pesos o VRAM a partir de él.
- La cuantización TCQ penaliza la velocidad frente a LayerFit sin TCQ (103 tok/s frente a 129 tok/s) por el coste del decodificador trellis.
- Al aumentar el número de bucles, el contexto de atención se reutiliza más veces; conviene reiniciar la caché de prompt al cambiar los loops entre peticiones.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit recomendada (con enlaces al BF16 y a los GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit sin TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
