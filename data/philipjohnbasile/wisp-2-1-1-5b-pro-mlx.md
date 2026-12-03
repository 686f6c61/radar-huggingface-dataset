# philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX

## Resumen

Wisp-2.1-1.5B-Pro-MLX es la variante cuantizada a 8 bits en formato MLX del modelo Wisp-2.1-1.5B-Pro, desarrollado por philipjohnbasile dentro de la serie "The Wisp Fieldbook" (entrega numero 003). Se trata de un modelo especializado en autocompletado de codigo mediante la tarea fill-in-the-middle (FIM), pensado para ejecutarse localmente en Apple Silicon con latencias de tecleo muy bajas. Su proposito no es la generacion conversacional generalista, sino actuar como motor de ghost text dentro de editores e IDEs sobre macOS.

El modelo parte de una base Qwen2 con 1.543.714.304 parametros totales y se distribuye cuantizado en 8 bits, ocupando aproximadamente 1.64 GB en disco. Incorpora decodificacion especulativa EAGLE-3 v2 (descrita por el autor como "lossless") para reducir la latencia por pulsacion, y esta etiquetado con el idioma "code", lo que refleja su enfoque exclusivo en lenguajes de programacion.

Su relevancia actual reside en la combinacion de tamano reducido, licencia Apache 2.0 y optimizacion para inferencia local en hardware de consumo Apple: el autor declara 30.41 ms de latencia p50 por pulsacion en un chip M5 Max y un 90% de pass@1 en su conjunto Tier-2A de tareas ejecutables. Es, por tanto, una propuesta de autocompletado de codigo de baja latencia y despliegue totalmente local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2) con decodificacion especulativa EAGLE-3 v2 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe version BF16 en el repo base |
| Idiomas soportados | code (lenguajes de programacion; no se declaran idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits); BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso basado en Qwen2, con 1.543 millones de parametros, adaptado a la tarea fill-in-the-middle para autocompletado de codigo. El autor indica que se trata de un modelo destilado de un modelo de 32B ("32B-distilled"), aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacada es la integracion de decodificacion especulativa EAGLE-3 v2, que el autor describe como "lossless" y que se apoya en un cabezal de borrador para acelerar la generacion de tokens por pulsacion. El modelo soporta los formatos de prompt PSM y SPM propios de FIM, y la model card menciona el uso de "etiquetas think" en el contexto de la familia Wisp. La cuantizacion a 8 bits en MLX esta orientada especificamente al backend MLX de Apple Silicon.

## Capacidades

- Autocompletado de codigo fill-in-the-middle (FIM) en formatos PSM y SPM.
- Generacion de codigo orientada a completar huecos en contexto de repositorio (repo-context FIM).
- Soporte de decodificacion especulativa EAGLE-3 v2 para baja latencia por pulsacion.
- Inferencia local en Apple Silicon mediante la libreria MLX.
- Capacidad conversacional y de generacion de texto declarada en el pipeline (text-generation), aunque el enfoque principal es el codigo.
- Cobertura multilingue de lenguajes de programacion: los benchmarks del autor cubren 11 lenguajes en Tier-1 y 8 lenguajes en Tier-2.
- No se declara soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Autocompletado en el editor (ghost text): integrado en un IDE sobre macOS, el modelo genera sugerencias inline con una latencia declarada de 30.41 ms p50 por pulsacion en M5 Max, lo que permite mostrar completaciones sin interrumpir el flujo de tecleo.
- Relleno de huecos en refactorizaciones: dado un contexto de repositorio, el modelo completa fragmentos delimitados por marcadores FIM, util para rellenar cuerpos de funciones o bloques repetitivos.
- Asistente de codigo offline en portatiles Apple: al ocupar 1.64 GB en 8 bits, puede ejecutarse en un MacBook sin conexion, lo que resulta adecuado en entornos con requisitos de privacidad o sin acceso a red.
- Generacion de tests y snippets en pipelines de desarrollo: el modelo puede producir fragmentos ejecutables que el desarrollador valida; el autor reporta un 90% de pass@1 en su conjunto Tier-2A de 80 tareas ejecutables en 8 lenguajes.
- Prototipado rapido en notebooks y scripts: su tamano reducido permite cargarlo en memoria junto con otras herramientas en una maquina de desarrollo, agilizando la experimentacion con completado asistido.
- Complemento de herramientas de documentacion de codigo: el modelo puede completar ejemplos de codigo dentro de docstrings o ficheros Markdown tecnicos, aprovechando su entrenamiento en contextos de repositorio.
- Evaluacion e investigacion de decodificacion especulativa: al incorporar EAGLE-3 v2 en MLX, sirve como banco de pruebas para medir latencia y calidad de borradores en hardware Apple.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (n=566, 30 repos, 11 lenguajes) | Exact Match (PSM/SPM mixto, MLX-8bit) | 37.99 |
| Wisp Blind Tier-1 Repo-Context FIM (n=566) | Exact Match (SPM warm-cache) | 40.64 |
| Tier-2A Executable (n=80, 8 lenguajes) | pass@1 | 90.0 |
| Tier-2B Real-Repo (n=240, 8 lenguajes) | pass@1 | 12.5 |
| Latencia warm keystroke p50 (M5 Max, EAGLE-3 v2) | milisegundos | 30.41 |

No se han publicado en la informacion disponible resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1.64 GB para los pesos en 8 bits, mas overhead de ejecucion; el modelo BF16 ocupa 3.09 GB.
- GPU recomendadas: hardware Apple Silicon; el autor reporta mediciones en un chip M5 Max.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se declara soporte para GPU NVIDIA en esta variante MLX.
- Opciones de despliegue: libreria MLX (formato nativo del repo); para otras plataformas seria necesario recurrir al modelo base BF16 y convertirlo.
- Latencia y throughput: latencia p50 por pulsacion de 30.41 ms en M5 Max con EAGLE-3 v2 segun el autor; no se declara throughput de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-MLX | 1.54B | no disponible | FIM / autocompletado, MLX 8 bits | Apache 2.0 | Hugging Face |
| Wisp-2.1-1.5B-Pro (BF16) | 1.54B | no disponible | FIM / autocompletado | Apache 2.0 | Hugging Face |
| Wisp-2-0.8B-MLX-8bit (entrega anterior de la serie) | 0.8B (aprox.) | no disponible | FIM / autocompletado, MLX 8 bits | no disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado en codigo: el campo de idiomas declara unicamente "code", por lo que su rendimiento en lenguaje natural no esta garantizado.
- Resultados de benchmarks no verificados: todas las metricas del model-index estan marcadas como no verificadas y proceden del propio autor.
- Diferencia notable entre conjuntos de evaluacion: el pass@1 cae del 90% en Tier-2A al 12.5% en Tier-2B sobre repositorios reales, lo que sugiere un rendimiento limitado en escenarios reales complejos.
- Riesgo de alucinacion y codigo incorrecto: como todo modelo generativo de codigo, puede producir APIs inexistentes o fragmentos no compilables; se recomienda validacion automatica en produccion.
- Dependencia de plataforma: esta variante esta empaquetada para MLX y Apple Silicon; no es directamente desplegable en CUDA sin conversion.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que dificulta planificar el tamano de contexto de repositorio en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de destilacion, no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Modelo base BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Entrega anterior de la serie (No. 002): https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Coleccion The Wisp Fieldbook: https://huggingface.co/collections/philipjohnbasile/the-wisp-fieldbook-6b046d3efc921b5ab45b42f5
- Demo / playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Sitio del proyecto: https://wisp.science
