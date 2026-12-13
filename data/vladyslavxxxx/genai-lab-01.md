# vladyslavxxxx/genai-lab-01

## Resumen

`vladyslavxxxx/genai-lab-01` no es un modelo de lenguaje entrenado, sino un repositorio de entrega de una practica academica de la asignatura "Modelos y metodos de inteligencia artificial generativa". Lo publica el usuario vladyslavxxxx (Polous Vladyslav, grupo A-56/KN) y contiene los cuadernos y artefactos de la primera practica de laboratorio: despliegue de un entorno de IA generativa en Google Colab y Kaggle sobre GPU Tesla T4.

El repositorio no incluye pesos de ningun modelo. El tamano del repo es de 0,0 GB y la model card solo documenta resultados de inferencia con modelos de terceros: seis generaciones de texto con Qwen2.5-0.5B-Instruct (en ucraniano e ingles, con distintas combinaciones de temperature y top_p) y generacion de imagenes 512x512 con Stable Diffusion v1.5 y SD-Turbo en estilos naive art y cinematic photo. Tambien se descargaron 1000 ejemplos del dataset SQuAD.

Su relevancia es exclusivamente docente: sirve como ejemplo de comparacion de tiempos de inferencia entre entornos (Colab frente a Kaggle) y entre configuraciones de muestreo, no como artefacto reutilizable para produccion. Cualquier evaluacion tecnica del "modelo" debe remitirse a los modelos base que el autor uso, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; los experimentos usan Qwen2.5-0.5B-Instruct, Stable Diffusion v1.5 y SD-Turbo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) e ingles (en), segun las etiquetas de la model card |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene cuadernos, JSON y PNG; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propios que describir. El repositorio es un contenedor de resultados: cuadernos de Colab y Kaggle, ficheros `environment.json`, `llm_results.json`, `diffusion_results.json`, un README y cuatro imagenes PNG en `assets/`. El trabajo realizado consiste en ejecutar modelos preentrenados de terceros en GPU Tesla T4 con CUDA disponible.

Los experimentos documentados son: seis generaciones con Qwen2.5-0.5B-Instruct en ucraniano e ingles usando las parejas temperature/top_p de 0,7/0,9, 1,1/0,9 y 0,7/0,5; generacion de imagenes 512x512 con Stable Diffusion v1.5 a 30 y 10 pasos y con SD-Turbo a un paso, con semilla fija 42; y la descarga de 1000 ejemplos de SQuAD. No se menciona ningun ajuste fino, RLHF ni DPO.

## Capacidades

- El repositorio en si no expone ninguna capacidad de inferencia: no contiene pesos ni pipeline declarado.
- Los cuadernos documentan generacion de texto multilingue (ucraniano e ingles) mediante Qwen2.5-0.5B-Instruct.
- Los cuadernos documentan text-to-image con Stable Diffusion v1.5 y SD-Turbo, con control de pasos de muestreo y estilo.
- Comparacion de latencias de generacion de imagen entre dos entornos de ejecucion (Colab y Kaggle) sobre la misma GPU.
- No hay soporte de tool calling, agentes, vision, audio ni modo de razonamiento documentado en este repositorio.

## Casos de uso

- Docencia de IA generativa: el repositorio sirve como plantilla para que estudiantes reproduzcan un entorno de inferencia en Colab y Kaggle con GPU T4 y comparen resultados entre plataformas.
- Comparacion de entornos de ejecucion: los datos de la tabla de tiempos permiten ilustrar como varia la latencia de difusion entre dos proveedores de GPU con el mismo hardware declarado.
- Estudio del efecto del muestreo: las seis configuraciones de temperature y top_p sobre Qwen2.5-0.5B-Instruct permiten analizar la variabilidad de las respuestas en ucraniano frente a ingles.
- Analisis de coste computacional en difusion: la comparacion entre 30 pasos, 10 pasos y un paso (SD-Turbo) cuantifica el ahorro de tiempo a costa de cambiar de modelo.
- Evaluacion cualitativa de errores: las conclusiones del autor sobre deformaciones en personas y equipos en las imagenes generadas sirven como material de analisis de fallos de SD v1.5.
- Reproducibilidad de experimentos: la semilla fija 42 y los ficheros JSON de resultados permiten verificar la repetibilidad de las ejecuciones documentadas.

## Benchmarks y rendimiento

La model card solo publica tiempos de generacion de imagen, no metricas de calidad. Se reproducen a continuacion tal cual, sin incluir el tiempo de carga de modelos:

| Modelo y estilo | Pasos | Colab, s | Kaggle, s |
|---|---:|---:|---:|
| SD v1.5 / naive art | 30 | 9,30 | 7,24 |
| SD v1.5 / cinematic photo | 30 | 8,33 | 6,41 |
| SD v1.5 / cinematic photo | 10 | 3,29 | 2,46 |
| SD-Turbo / cinematic photo | 1 | 0,76 | 0,46 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, FID u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware documentado en los experimentos: GPU Tesla T4 con CUDA disponible, tanto en Colab como en Kaggle.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor solo documenta T4.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los cuadernos se ejecutan en Colab y Kaggle; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unicamente los tiempos de generacion de imagen de la tabla anterior; no hay datos de throughput de texto.

## Comparativa con modelos similares

No procede una comparativa de modelos, ya que este repositorio no es un modelo. A modo de referencia, los modelos base efectivamente usados en los experimentos son:

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso en el repo |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct | LLM decoder-only | 0,5 B | no disponible en la informacion | no disponible en la informacion | Generacion de texto uk/en |
| Stable Diffusion v1.5 | Difusion text-to-image | no disponible | no aplica | no disponible en la informacion | Imagenes 512x512 a 30 y 10 pasos |
| SD-Turbo | Difusion text-to-image destilada | no disponible | no aplica | no disponible en la informacion | Imagenes 512x512 a 1 paso |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni pipeline: no es desplegable ni reutilizable como modelo.
- No se declara licencia, lo que impide determinar condiciones de uso comercial del contenido del repo.
- Los resultados son de una unica practica academica, con una sola GPU (T4) y sin repeticiones estadisticas; no son extrapolables a produccion.
- El propio autor senala errores linguisticos y de contenido en las respuestas en ucraniano de Qwen2.5-0.5B-Instruct, frente a respuestas mas concretas en ingles.
- Se observan deformaciones de personas y equipos en las imagenes generadas con SD v1.5, segun las conclusiones de la model card.
- La comparacion SD-Turbo frente a SD v1.5 mezcla modelos distintos, por lo que la diferencia de tiempo no aisla solo el efecto del numero de pasos.
- Las fechas de creacion y actualizacion del repositorio (noviembre de 2026) son posteriores a la fecha actual, lo que conviene verificar antes de citarlo.
- No hay informacion sobre sesgos, alucinacion o comportamiento en dominios sensibles mas alla de las observaciones cualitativas del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vladyslavxxxx/genai-lab-01
- Cuaderno de Colab: https://colab.research.google.com/drive/1BABGqqLRmVIMhmEuydVLpnksuUAfic6P
- Cuaderno de Kaggle: https://www.kaggle.com/code/vladikxxxx/polous-genai-lab-01-final
