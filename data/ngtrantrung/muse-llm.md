# ngtrantrung/muse-llm

## Resumen

`ngtrantrung/muse-llm` es un repositorio de Hugging Face cuyo contenido real no es un modelo de lenguaje en el sentido habitual, sino el proyecto de una aplicación Android minima lista para ejecutar LLM locales sobre un dispositivo Lenovo Y700 (y, según la model card, también sobre un Turbo 3 con SoC SM8635). El autor publica en el README las notas de versión de la app (versión 1.4.13, versionCode 27), centradas en la integración de llama.cpp con el backend Hexagon NPU de Qualcomm, la gestión de memoria IOVA y la codificación de imágenes mediante el codificador ViT de `mtmd`.

El repositorio ocupa 0,8 GB, lo que sugiere que contiene artefactos binarios o pesos empaquetados para la app, pero la model card no describe ningún modelo concreto: no indica arquitectura, número de parámetros, longitud de contexto, idiomas ni formato de pesos. Las menciones técnicas del README (modelos "4B" y "9B", "modelo lai GDN", "mmproj", cuantizaciones Q4_K y Q6_K) corresponden a los modelos de terceros que la aplicación carga en tiempo de ejecución, no a un modelo propio del autor.

Por tanto, esta ficha documenta el repositorio tal como aparece en la información disponible y marca explícitamente como "no disponible" todos los datos que la model card no proporciona. No debe interpretarse como una ficha de un modelo de propósito general listo para usar en servidores o pipelines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el README menciona modelos de terceros con arquitectura híbrida GDN/SSM ejecutados por la app, sin especificar el modelo del repo) |
| Parametros totales | No disponible (el README cita modelos de 4B y 9B cargados por la app, no parámetros del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el README menciona prompts de 2514 tokens en pruebas de la app) |
| Tipos de cuantizacion | No disponible como spec del repo; el README menciona Q4_K y Q6_K para los modelos que carga la app |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (el README menciona ficheros `mmproj` y pesos GGUF consumidos por llama.cpp) |

## Arquitectura y entrenamiento

No se han publicado datos de arquitectura ni de entrenamiento en la información disponible. La model card no describe un modelo entrenado por el autor: describe una aplicación Android que ejecuta modelos GGUF de terceros mediante llama.cpp con backend Hexagon (Qualcomm HTP) y un codificador multimodal `mtmd` (mmproj) para entrada de imágenes.

Las notas de versión documentan trabajo de ingeniería de inferencia, no de entrenamiento: configuración de kernels Hexagon por arquitectura (v68, v73, v75), selección de rutas HVX frente a HMX, gestión de sesiones HTP y del espacio IOVA de 3200 MiB, y mantenimiento del contexto `mtmd` en memoria entre turnos de imagen (mmproj resident). Se mencionan métricas de rendimiento en dispositivo (por ejemplo, decode de 9,4 tok/s en NPU v73, prefill de 664 tok/s en texto, encode ViT de 10.810 ms en HTP0:2), pero no hay información sobre datasets, número de tokens de entrenamiento ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Ejecución local de LLM en Android sobre NPU Hexagon (Qualcomm) y CPU, según la arquitectura del SoC.
- Entrada multimodal de imagen mediante el codificador ViT de `mtmd` (fichero mmproj), con límite de tokens de imagen configurable (512 en arquitecturas anteriores a v75, 768 en v75).
- Chat de texto multi-turno con contexto persistente en la app.
- Selección automática de backend: NPU en arquitecturas v75 o superiores; CPU en arquitecturas anteriores a v75 por problemas de precisión con FP16/HMX.
- Perfilado de operadores del backend Hexagon mediante la variable de entorno `GGML_HEXAGON_PROFILE`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni multilingüismo del modelo en sí.

## Casos de uso

- Ejecución de LLM local en un Lenovo Y700: la app carga modelos GGUF de 4B o 9B y ofrece una única pantalla de chat, pensada para uso personal sin conexión.
- Experimentación con el backend Hexagon de llama.cpp: el repositorio documenta configuraciones de variables de entorno (`OPLOWER`, `FA_SELECT`, `GDN/SSM_SELECT`, `MM_SELECT`, `MM_FWHT`) útiles para quien quiera reproducir la puesta a punto de kernels en SoCs Qualcomm.
- Diagnóstico de memoria IOVA en NPU: las notas describen guardas de headroom (3200 MiB menos 256 MiB) y el cálculo de buffers por sesión, aplicable a quien depure fallos SIGABRT por saturación de sesiones HTP.
- Inferencia multimodal en dispositivo: el manejo de mmproj resident reduce la latencia por turno de imagen (unos 6,7 s de carga evitados a partir del segundo turno), relevante para aplicaciones de descripción de imágenes offline.
- Referencia para portar llama.cpp a Android: las notas de versión detallan parches al scheduler `mtmd` y la exclusión de backends duplicados, útiles como base para integraciones propias.
- Evaluación de cuantizaciones Q4_K y Q6_K en hardware móvil: el README reporta tok/s por configuración, lo que sirve para comparar compromisos de calidad y velocidad en NPU frente a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README incluye métricas de inferencia en dispositivo (tok/s de decode y prefill, milisegundos de encode ViT) obtenidas en pruebas concretas, pero no tablas comparativas de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM: no disponible como requisito del repo. El README menciona modelos de 4B y 9B cargados por la app y un límite de sesión HTP de 3200 MiB de IOVA.
- GPU/NPU recomendadas: NPU Hexagon de Qualcomm en arquitecturas v75 o superiores (por ejemplo, el Lenovo Y700); en arquitecturas v73 (Turbo 3, SM8635) la app fuerza CPU por problemas de precisión.
- Compatibilidad con GPU de consumo: no aplica; el proyecto está orientado a SoCs móviles Android.
- Opciones de despliegue: aplicación Android propia basada en llama.cpp con backend Hexagon; no se documenta soporte para vLLM, TGI, Ollama ni llama.cpp de escritorio.
- Latencia y throughput: el README reporta valores medidos en dispositivo, como decode de 9,4 tok/s en NPU v73, decode de 5,8 tok/s en Y700 con modelo de 9B, prefill de texto de 664 tok/s y encode ViT de 10.810 ms en HTP0:2. Estas cifras dependen del modelo cargado y de la configuración, no del repositorio en sí.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo propio comparable con otros LLM; su contenido es una aplicación de inferencia local. No se dispone de información suficiente para establecer comparativas de parámetros, contexto, rendimiento o licencia frente a alternativas.

## Limitaciones y advertencias

- La model card está redactada en vietnamita y describe una app Android, no un modelo; cualquier uso del repositorio como modelo de Hugging Face requiere verificar antes qué artefactos contiene.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo.
- La licencia es "other" sin texto de licencia en la información disponible; deben consultarse los términos del repositorio antes de cualquier uso comercial.
- El README indica explícitamente que varias versiones no han sido probadas en dispositivo real ("Chưa test trên máy thật"), por lo que el comportamiento descrito puede no estar verificado.
- En arquitecturas Hexagon anteriores a v75 la app fuerza CPU por salidas incorrectas en NPU, con una penalización de rendimiento severa (el README cita aproximadamente 17 s por token en CPU en un caso).
- El proyecto depende de hardware Qualcomm concreto y de parches propios a llama.cpp; la portabilidad a otras plataformas no está documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ngtrantrung/muse-llm
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
