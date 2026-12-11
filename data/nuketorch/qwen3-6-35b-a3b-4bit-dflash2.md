# NukeTorch/Qwen3.6-35B-A3B-4bit-DFlash2

## Resumen

Qwen3.6-35B-A3B-4bit-DFlash2 es un paquete de descarga publicado por NukeTorch que reúne, en un único repositorio, dos artefactos: una cuantización de 4 bits del modelo Qwen3.6-35B-A3B (procedente de mlx-community) y su modelo borrador DFlash2 para decodificación especulativa (procedente de incoai). El autor no modifica ningún peso: se limita a fijar las revisiones concretas con las que se midió NukeTorch 1.0.5, de modo que una sola orden de descarga obtiene una pareja compatible de modelo principal y draft.

El modelo base, Qwen3.6-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, según indica su nomenclatura. La cuantización a 4 bits reduce el peso en disco a un tamaño manejable para equipos con memoria unificada, y el modelo borrador DFlash2 acelera la generación mediante decodificación especulativa.

La relevancia de este paquete es operativa: elimina el riesgo de desajuste entre versiones de modelo y draft, un problema habitual al combinar artefactos de repositorios distintos. Está orientado explícitamente a Apple Silicon (chips M4 Max y M5 Max) y al runtime propietario NukeTorch, con servidor compatible con la API de chat completions de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; el paquete incluye además un modelo borrador para decodificación especulativa |
| Parametros totales | 35 000 millones (según nomenclatura del modelo base) |
| Parametros activos | aproximadamente 3000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantización MLX del modelo base); el modelo borrador DFlash2 se distribuye en el mismo paquete |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio etiquetado como safetensors; cuantización MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 35 000 millones de parámetros totales y unos 3000 millones activos por token, lo que permite un coste de cómputo por token muy inferior al de un modelo denso del mismo tamaño. La versión incluida aquí es una cuantización de 4 bits en formato MLX, publicada originalmente por mlx-community en la revisión `38740b847e4cb78f352aba30aa41c76e08e6eb46`.

El segundo componente es DFlash2, un modelo borrador de incoai (revisión `51ef7b6923ad6c14cb1bb41c37a9041446496ab6`) diseñado para decodificación especulativa: propone varios tokens candidatos que el modelo principal verifica en paralelo, reduciendo el número de pasos de decodificación. NukeTorch no aporta información sobre los datos de entrenamiento del modelo base ni del draft, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones de atención o de arquitectura más allá de la propia MoE y de la decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.6-35B-A3B.
- Generación de código: el informe de benchmarks de NukeTorch incluye conjuntos de prompts de programación (5 coding prompts y coding-15), lo que indica uso previsto en tareas de código.
- Decodificación especulativa con el modelo borrador DFlash2, que acelera la inferencia respecto a la decodificación autorregresiva estándar.
- Servicio mediante API compatible con OpenAI chat completions en el puerto 8080 a través de `nuketorch-serve`.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el paquete incluye prompts de evaluación específicos de código y un servidor compatible con la API de OpenAI, por lo que puede conectarse a editores o plugins que hablen dicho protocolo y ejecutarse íntegramente en un Mac con M5 Max o M4 Max.
- Prototipado de aplicaciones de chat sobre Apple Silicon: `nuketorch-serve http` expone chat completions en el puerto 8080, lo que permite apuntar clientes existentes al endpoint local sin cambiar el código de integración.
- Evaluación de decodificación especulativa: al incluir modelo principal y draft en revisiones fijas, sirve para reproducir las cifras de rendimiento publicadas (entre 482,7 y 597,5 tok/s según el prompt) y compararlas con las de otros motores de inferencia.
- Despliegue en estaciones de trabajo con memoria unificada: con 48 GB en un M5 Max, el paquete de 21,5 GB deja margen para el contexto y el draft, lo que permite trabajar sin GPU dedicada.
- Servicio multiusuario ligero: el informe mide 2, 4 y 8 usuarios concurrentes con un total de 533,6, 679,3 y 821,8 tok/s respectivamente, útil para pequeños equipos internos.
- Reproducibilidad de experimentos: las revisiones exactas de ambos artefactos quedan registradas en el repositorio, lo que facilita repetir mediciones y auditar resultados en publicaciones o informes técnicos.
- Evaluación de NukeTorch Enterprise: el paquete sirve como carga de trabajo de referencia para probar el despliegue con paralelismo de pipeline entre varias máquinas mediante licencia de evaluación.

## Benchmarks y rendimiento

Datos medidos por NukeTorch en un M5 Max con 48 GB, según su informe de benchmarks:

| Prueba | tok/s |
|---|---:|
| Prompt A (5 coding prompts) | 517,5 |
| Prompt B (contar hasta 100) | 597,5 |
| Prompt C (relato corto) | 482,7 |
| Prompt D (coding-15) | 520,4 |
| 2 usuarios simultáneos (total) | 533,6 |
| 4 usuarios simultáneos (total) | 679,3 |
| 8 usuarios simultáneos (total) | 821,8 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 21,5 GB; las mediciones se realizaron en un M5 Max con 48 GB, que deja margen para contexto y modelo borrador.
- GPU recomendadas: Apple Silicon M5 Max o M4 Max, únicos chips soportados explícitamente por NukeTorch 1.0.5.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el runtime está orientado a macOS 27.2 o superior sobre Apple Silicon.
- Despliegue: NukeTorch 1.0.5 (`nuketorch-serve http` con `--model` y `--draft-model`), servidor compatible con la API de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput: entre 482,7 y 597,5 tok/s en un solo usuario según el prompt, y hasta 821,8 tok/s agregados con 8 usuarios concurrentes en un M5 Max.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-4bit-DFlash2 (este paquete) | 35 000 M totales, ~3000 M activos | no disponible | Apache 2.0 | Hugging Face, runtime NukeTorch para Apple Silicon |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35 000 M totales, ~3000 M activos | no disponible | Apache 2.0 | Hugging Face, ecosistema MLX |
| incoai/Qwen3.6-35B-A3B-DFlash2 | modelo borrador (tamaño no disponible) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35 000 M totales, ~3000 M activos | no disponible | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: el informe de NukeTorch mide este paquete en un M5 Max, pero no se ofrecen cifras de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware y sistema operativo: requiere NukeTorch 1.0.5, macOS 27.2 o superior y un chip M5 Max o M4 Max; no hay soporte documentado para otras plataformas.
- Licencia del runtime: NukeTorch es gratuito para uso personal, centros educativos y empresas de menos de 10 millones de dólares de ingresos y 250 empleados, con hasta 250 máquinas; el resto debe evaluar 30 días y contratar licencia comercial. La licencia Apache 2.0 se aplica a los pesos, no al software de inferencia.
- Idiomas soportados: no documentados, lo que impide garantizar calidad multilingüe sin evaluación previa.
- Longitud de contexto: no disponible; conviene medirla antes de usarlo en tareas de contexto largo.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad para este paquete ni para el modelo base en la información disponible.
- Decodificación especulativa: el rendimiento depende del acierto del modelo borrador; las cifras publicadas corresponden a prompts concretos y pueden no trasladarse a otros dominios.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, y autor no verificado como organización; conviene auditar los pesos antes de usarlos en producción.
- El paquete no modifica los pesos, pero tampoco ofrece garantías propias más allá de las de los repositorios de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/Qwen3.6-35B-A3B-4bit-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización MLX de origen: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Modelo borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Vídeo de demostración: https://youtu.be/tj_VcOJ0VKk
- Informe de benchmarks: https://nuketorch.ai/reports/qwen36_35b_four_engines_M5.pdf
- Repositorio de NukeTorch: https://github.com/NukeTorch/nuketorch
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
