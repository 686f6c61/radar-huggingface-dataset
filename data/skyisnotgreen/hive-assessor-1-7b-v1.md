# SkyIsNotGreen/hive-assessor-1.7b-v1

## Resumen

Hive Assessor 1.7B v1 es un adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por el usuario SkyIsNotGreen como parte de la familia Hive, un plano de control local para orquestación de modelos. El modelo cubre cuatro roles especializados de evaluación y enrutamiento: judge (selección de opción correcta), router (enrutamiento a tier o rol), face (respuesta concisa) y risk (clasificación de comandos o peticiones).

Es relevante porque demuestra un patrón de especialización por rol sobre un modelo de 1.7B parámetros, con datos validados por checkers deterministas y evaluación en suites held-out propias. Se distribuye como adaptador PEFT y como GGUF en BF16 y Q8_0, pensado para servirse junto a Hive Warden 1.7B, que cubre los ocho roles de "seat" del sistema.

No es un modelo de chat general ni un reemplazo de Warden: su alcance son los contratos de rol de Hive, con prompts de sistema específicos por rol y respuestas de una letra o frases muy concisas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B-Base) con adaptador LoRA |
| Parametros totales | 1.7B (clase del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF); Q4_K_M medido pero no subido |
| Idiomas soportados | no disponibles |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (adaptador PEFT en `adapter/`), GGUF (BF16 y Q8_0 en `gguf/`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y se especializa mediante un adaptador LoRA con rango r=16, alpha=32 y dropout 0.05. El entrenamiento se realizó con TRL SFT sobre 1.380 filas validadas por checker: 520 de judge, 500 de router, 200 de risk y 160 de face, excluyendo los prompts de las suites held-out. Se usó la plantilla de chat de LFM3 con `enable_thinking=false` y pérdida solo sobre tokens del asistente.

El schedule fue de 2 épocas, 348 pasos, batch 4 con acumulación de gradiente 4, learning rate 1e-4 y longitud máxima 512. El entrenamiento se ejecutó en una única GPU AMD de 20 GB con ROCm 7.2 en bf16, con un pico de VRAM de aproximadamente 14 GiB y una sola semilla. Los pesos fusionados no se distribuyen: los artefactos principales de servicio son los GGUF BF16 y Q8_0.

## Capacidades

- Judge: selección de opción o letra correcta en tareas de código, comandos, grounding, seguridad y capacidad.
- Router: enrutamiento de una petición a un tier o rol, respondiendo con una sola letra.
- Face: devolución de una respuesta, término o restricción de forma concisa.
- Risk: clasificación de comandos o peticiones con una sola letra.
- Salida restringida y determinista por contrato de rol, adecuada para checkers deterministas.
- Soporte de plantilla de chat LFM3 con etiquetas think desactivadas (`enable_thinking=false`).
- No incluye tool calling, visión, audio ni razonamiento multi-paso general.

## Casos de uso

- Enrutamiento de peticiones en un plano de control local: el rol router decide a qué tier o rol enviar cada solicitud con una sola letra, lo que permite integrarlo en un dispatcher con checkers deterministas y baja latencia.
- Clasificación de riesgo de comandos: el rol risk etiqueta comandos o peticiones antes de ejecutarlos, actuando como primera barrera en pipelines de automatización local.
- Selección de opción en evaluaciones automáticas: el rol judge elige la letra correcta en preguntas de código, grounding o seguridad, útil como componente de scoring en harnesses de evaluación.
- Respuestas de fachada en asistentes locales: el rol face genera respuestas breves y directas (términos, restricciones, confirmaciones) para la capa de entrada de un asistente.
- Componente de un sistema multi-rol: servido junto a Hive Warden 1.7B, cubre las cuatro funciones de evaluación y front-door mientras Warden cubre los ocho roles de seat.
- Despliegue en hardware modesto: con GGUF Q8_0 cabe en el tier de 8 GB y con BF16 en GPUs de mayor capacidad, permitiendo inferencia local con llama.cpp y `--reasoning off`.
- Evaluación reproducible de contratos de rol: las tareas held-out, checkers y evaluador de endpoint están en el repositorio Hive, lo que permite reproducir la evaluación de los cuatro roles.

## Benchmarks y rendimiento

Evaluación en suites held-out de roles de Hive con decodificación greedy, en BF16 y GGUF Q8_0:

| Rol | Precision | n |
|---|---:|---:|
| judge | 0.905 | 21 |
| router | 1.000 | 10 |
| face | 1.000 | 2 |
| risk | 1.000 | 2 |
| Total | 0.943 | 35 |

BF16 y Q8_0 obtienen resultados idénticos. Q4_K_M se midió en 31/35 (0.886) pero no se subió; pierde dos tareas de router. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó un pico de ~14 GiB en una GPU AMD de 20 GB.
- GPU recomendadas: no disponibles en la model card; el ejemplo de servicio usa llama-server con `-ngl 999`.
- Cabe en GPU de consumo: el autor indica usar GGUF Q8_0 para el tier de 8 GB; el BF16 se sirve con llama-server.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning off`), PEFT + transformers con el adaptador, y `hive serve` para descargar el GGUF y arrancarlo como tier de rol.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hive Assessor 1.7B v1 | 1.7B (clase) | no disponible | 0.943 en 35 tareas de rol | lfm1.0 | Hugging Face, GGUF BF16/Q8_0 |
| Hive Warden 1.7B | 1.7B (clase) | no disponible | no disponible | lfm1.0 (familia Hive) | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1.7B | no disponible | no disponible | lfm1.0 | Hugging Face |

No hay datos de benchmarks comparativos con modelos de propósito general en la información disponible.

## Limitaciones y advertencias

- Suites de evaluación muy pequeñas: judge 21, router 10, face 2 y risk 2; es una primera señal, no un benchmark.
- Entrenamiento con una sola semilla y datos sintéticos.
- Q4_K_M pierde dos tareas de router (31/35, 0.886) y no se distribuye.
- Los cuatro roles son un adaptador separado; los ocho seats corresponden a Hive Warden.
- El modelo está entrenado para los contratos de rol de Hive; otros prompts quedan fuera de alcance.
- No es un modelo de chat general; en producción se recomienda usar el checker determinista.
- Licencia lfm1.0 con restricciones para uso comercial; consultar el enlace de licencia del modelo base.
- Idiomas soportados no disponibles.
- No se distribuyen pesos fusionados; el adaptador requiere el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/hive-assessor-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Repositorio Hive: https://github.com/sky-is-green/hive
- Harness de roles: https://github.com/sky-is-green/hive/tree/main/experiments/roles
- Guía de instalación de Hive: https://github.com/sky-is-green/hive#install
- Hive Warden 1.7B: https://huggingface.co/SkyIsNotGreen/hive-warden-1.7b-v1
- Hive Conductor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-conductor-1.7b-v1
- Hive Reader 1.7B: https://huggingface.co/SkyIsNotGreen/hive-reader-1.7b-v1
- Hive Auditor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-auditor-1.7b-v1
- Hive Dispatcher 1.7B: https://huggingface.co/SkyIsNotGreen/hive-dispatcher-1.7b-v1
- Hive Tool Manager 1.7B: https://huggingface.co/SkyIsNotGreen/hive-tool-manager-1.7b-v1
