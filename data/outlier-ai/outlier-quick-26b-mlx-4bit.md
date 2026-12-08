# Outlier-Ai/Outlier-Quick-26B-MLX-4bit

## Resumen

Outlier Quick 26B (MLX 4-bit) es una conversión a 4 bits en formato MLX del modelo google/gemma-4-26b-a4b-it, publicada por Outlier-Ai. No se trata de un fine-tune ni de una fusión de pesos: el autor declara explícitamente que únicamente transforma los pesos originales a cuantización de 4 bits para su ejecución nativa en Apple Silicon mediante Metal y la librería mlx-lm. El modelo base es un transformer de tipo mixture-of-experts con aproximadamente 25.800 millones de parámetros totales y unos 4.000 millones activos por token, lo que permite un rendimiento de decodificación alto en hardware de consumo.

La relevancia de esta ficha está en su orientación a inferencia local y privada en macOS: el repositorio ocupa 15,6 GB y requiere un mínimo de 16 GB de memoria unificada, lo que lo sitúa en el rango de un MacBook Pro o Mac Studio de gama media. El modelo está pensado para el tier "Quick" de la aplicación Outlier para Mac, que descarga exactamente estos archivos, y cubre generación de texto, razonamiento con modo thinking, tool calling y conversación multilingüe en 15 idiomas.

La licencia es Apache 2.0, heredada del modelo base. El autor advierte que las cifras publicadas corresponden a una compilación de la aplicación anterior a la versión actualmente distribuida, y que las muestras de evaluación son pequeñas, por lo que los resultados deben tomarse como orientativos y no como una validación robusta del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo base Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 (aprox. 25,8 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); no se indican otras variantes en el repositorio |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo es una cuantización a 4 bits de google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos en el que cada token activa alrededor de 4.000 millones de parámetros de un total de 25.800 millones. Esta relación entre parámetros totales y activos es la que hace viable su ejecución en equipos con memoria unificada de 16 GB, ya que el coste computacional por token se aproxima al de un modelo denso de 4B mientras la capacidad representacional se acerca a la de un modelo de 26B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros) del modelo base, más allá de lo que declare la documentación de Google para Gemma 4. La conversión realizada por Outlier-Ai no introduce cambios en los pesos más allá de la cuantización: no hay fine-tune, no hay merge y no se documentan modificaciones en el tokenizador ni en la configuración de atención. La innovación técnica relevante en este repositorio es, por tanto, la propia cuantización MLX optimizada para Metal y la integración con mlx-lm, que permite cargar los pesos con una sola línea de comando.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a chat e instrucciones.
- Razonamiento explícito con modo thinking (el modelo base expone etiquetas think para separar el razonamiento de la respuesta final).
- Tool calling y function calling, según los tags del repositorio y las capacidades declaradas del modelo base.
- Soporte de agentes y razonamiento multi-paso, aunque con resultados medidos muy limitados en tareas agénticas de ingeniería de software (ver sección de benchmarks).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon, sin dependencia de servicios en la nube.
- No se declaran capacidades de visión, audio ni otras modalidades en este repositorio.

## Casos de uso

- Asistente de chat privado en macOS: el modelo puede gestionar conversaciones multi-turno en local sin enviar datos a ningún servidor, lo que encaja en escenarios de privacidad estricta (documentación legal, datos clínicos, código propietario) gracias a su ejecución íntegra en memoria unificada del Mac.
- Autocompletado y generación de código en el editor: con 4B parámetros activos y 43,6 tok/s de decodificación en M1 Ultra, es adecuado para sugerencias inline de baja latencia integradas en VS Code o Xcode mediante un servidor local compatible con la API de OpenAI o mlx-lm.
- Automatización de tareas con tool calling: el modelo puede invocar funciones locales (scripts de shell, APIs internas, consultas a bases de datos) en flujos de agente sencillos, siempre que se validen las llamadas antes de ejecutarlas.
- Procesamiento por lotes de documentos en un Mac Studio: clasificación, resumen y extracción de entidades sobre corpus multilingües, aprovechando el soporte de 15 idiomas y la ausencia de coste por token.
- Prototipado rápido de aplicaciones LLM: desarrolladores que necesitan iterar sobre prompts y flujos agénticos sin incurrir en costes de API ni en latencia de red, usando mlx-lm como backend de pruebas.
- Educación e investigación reproducible: ejecución de experimentos de razonamiento y evaluación de prompts en hardware de consumo, con la ventaja de que los pesos y la versión quedan fijados en el repositorio.
- Asistencia en idiomas minoritarios dentro del conjunto soportado (neerlandés, tailandés, vietnamita), donde los modelos locales pequeños suelen tener cobertura limitada.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y están declarados como no verificados de forma independiente. Las muestras son pequeñas y el propio autor advierte que un MMLU con n=200 puede desviarse hasta 7 puntos en cualquier dirección.

| Test | Resultado | Metodología |
|---|---|---|
| MMLU | 81,0 % (162/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | — |
| SWE-bench Verified (agéntico) | 0 % (0/50; los 50 parches vacíos) | Muestra aleatoria de 50 tareas (semilla 42), sin pistas de archivos ni parche de test, build 1.11.788 |
| Velocidad de decodificación | 43,6 tok/s (mediana de 20 ejecuciones) | M1 Ultra, app 1.11.804, 2026-08-24 |

El resultado de SWE-bench Verified (0/50) es especialmente relevante: indica que el modelo, en esta cuantización y sin andamiaje adicional, no es capaz de producir parches funcionales en tareas agénticas de reparación de código. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB, según declara el autor.
- Tamaño de descarga: 15,61 GB (repositorio de 15,6 GB).
- Hardware: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No hay soporte para GPU NVIDIA ni CPU x86 en este repositorio.
- Equipos objetivo: MacBook Air, MacBook Pro, Mac mini y Mac Studio con al menos 16 GB de memoria unificada; se recomienda 24 GB o más para dejar margen al sistema y al contexto.
- Despliegue: mlx-lm (`python -m mlx_lm.generate`), la aplicación Outlier para macOS (instalable vía `brew install --cask outlier-host/tap/outlier`) y cualquier frontend compatible con mlx-lm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato MLX y no en GGUF.
- Rendimiento medido: 43,6 tok/s de decodificación en M1 Ultra. No se dispone de cifras de throughput para otros chips ni de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Outlier Quick 26B MLX 4-bit | 25,8B | ~4B | no disponible | Apache 2.0 | safetensors MLX | Conversión 4-bit del Gemma 4 26B-A4B; solo Apple Silicon |
| google/gemma-4-26b-a4b-it | 25,8B | ~4B | no disponible | Apache 2.0 (según modelo base) | safetensors | Modelo original sin cuantizar; requiere más memoria y no está optimizado para Metal |
| Outlier Lite 9B MLX 4-bit | no disponible | no disponible | no disponible | Apache 2.0 | safetensors MLX | Tier inferior gratuito de la misma familia; menor capacidad, menor huella de memoria |
| Outlier Core 27B MLX 4-bit | no disponible | no disponible | no disponible | Apache 2.0 | safetensors MLX | Tier superior de pago de la misma familia; pensado para equipos con más memoria |

La comparación con alternativas de otros ecosistemas (por ejemplo, modelos densos de 7-9B cuantizados en GGUF para llama.cpp) no está disponible en la información proporcionada, y requeriría medir el mismo conjunto de tareas en el mismo hardware.

## Limitaciones y advertencias

- El resultado de 0/50 en SWE-bench Verified indica una capacidad agéntica de reparación de código prácticamente nula en esta configuración; no debe usarse como agente autónomo de parcheo sin validación humana y andamiaje adicional.
- El MMLU de 81,0 % procede de una muestra de 200 preguntas y está declarado como no verificado; el margen de error es de hasta 7 puntos, por lo que no es comparable con cifras de MMLU de conjunto completo.
- Las cifras de rendimiento se midieron en una compilación anterior de la aplicación; el autor reconoce que no se han vuelto a ejecutar sobre la versión distribuida.
- Riesgo de alucinación inherente a un modelo de 26B con 4B activos, especialmente en dominios especializados y en tareas de razonamiento largo.
- La cuantización a 4 bits puede degradar la precisión en matemáticas, código y tool calling respecto al modelo base en bf16; no se aportan mediciones comparativas.
- Dependencia exclusiva del ecosistema Apple Silicon y MLX: no hay pesos GGUF ni soporte para CUDA, lo que limita su despliegue en servidores tradicionales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo y remite a la licencia del modelo base de Google; conviene revisar los términos de Gemma 4 antes de un despliegue en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al ser una conversión directa, hereda los sesgos del modelo base.
- El modelo se distribuye como parte de una aplicación de pago (Pro, 39 dólares) para el tier Quick, aunque los pesos son descargables libremente desde Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Aplicación Outlier para Mac: https://outlier.host/
- Benchmarks por tier de Outlier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (Qwen3.5-397B-A17B): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (Qwen3.8-27B): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Librería mlx-lm: no se proporciona URL directa en la información disponible; se instala con `pip install mlx-lm`.
