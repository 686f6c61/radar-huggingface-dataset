# orcal-alarm/orcal-alarm-litertlm-qualcomm

## Resumen

Orcal Alarm es un conjunto de paquetes `.litertlm` precompilados para ejecutar modelos de lenguaje en la NPU Hexagon de Qualcomm, publicados por el autor orcal-alarm. No se trata de un modelo entrenado desde cero, sino de artefactos de despliegue generados mediante compilación anticipada (AOT) con el toolchain LiteRT-LM de Google, orientados a la aplicación Android Orcal Alarm y compatibles con la librería `litertlm-android:0.20.1` y QAIRT 2.52.0.

El repositorio incluye dos familias de modelos: por un lado, Qwen3-1.7B (modelo base de Qwen, licencia Apache-2.0) cuantizado en modo `a16w8` con calibración SRQ de 32 prompts en inglés y chino; por otro, Gemma 4 E2B IT, derivado del paquete `litert-community/gemma-4-E2B-it-litert-lm`. Cada variante se compila específicamente para cinco SoC de Qualcomm: SM8550 (Snapdragon 8 Gen 2), SM8635 (Snapdragon 8s Gen 3), SM8650 (Snapdragon 8 Gen 3), SM8750 (Snapdragon 8 Elite) y SM8850 (Snapdragon 8 Elite Gen 5), cubriendo las versiones de HTP v73, v75, v79 y v81.

La relevancia de este repositorio es práctica: elimina la necesidad de compilar los modelos para NPU en el dispositivo, algo que requiere toolchains específicos y es propenso a errores. Al ofrecer binarios AOT con pesos embebidos y hashes SHA-256 verificables, facilita el despliegue de inferencia local en Android con aceleración por NPU y retroceso automático a GPU o CPU si la NPU no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B y Gemma 4 E2B IT), empaquetado LiteRT-LM para NPU Hexagon |
| Parametros totales | 1,7 mil millones (Qwen3-1.7B); no disponible para Gemma 4 E2B IT |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `a16w8` (activaciones 16 bits, pesos 8 bits) con calibracion SRQ de 32 prompts para Qwen3-1.7B; no disponible para Gemma 4 E2B IT |
| Idiomas soportados | Calibracion en ingles y chino para Qwen3-1.7B; no disponible el resto |
| Licencia | Apache-2.0 (Qwen3-1.7B); Gemma Terms of Use para los artefactos derivados de Gemma 4 E2B IT |
| Formato de pesos | `.litertlm` (LiteRT-LM, pesos embebidos inline) |

## Arquitectura y entrenamiento

Los artefactos se basan en dos modelos preentrenados. Qwen3-1.7B es un transformer denso de 1,7 mil millones de parametros desarrollado por Qwen; en este repositorio se convierte mediante `litert-torch` y `tfl_converter`, se cuantiza a `a16w8` con calibracion SRQ (Static Range Quantization) sobre 32 prompts de dominio en ingles y chino, y se compila AOT por SoC con la estrategia `dsp_optimization_strategy: SUSTAINED_HIGH_PERFORMANCE`. Gemma 4 E2B IT procede del paquete no compilado `gemma-4-E2B-it_NPU_Uncompiled.litertlm` de litert-community y se recompila por SoC con pesos inline en 12 secciones y sin secciones externas `TFLiteWeights`, para garantizar compatibilidad con `litertlm-android:0.20.1`.

El toolchain empleado es `ai-edge-litert==2.1.2a2`, `ai-edge-litert-sdk-qualcomm==0.1.0` (QAIRT 2.52.0) y `litert_lm_builder==0.20.1`. No se documentan datos de entrenamiento adicionales, procesos de RLHF/DPO ni innovaciones de decodificacion propias; el valor tecnico reside en la compilacion AOT especifica por SoC y en la ejecucion sobre `Backend.NPU` con retroceso automatico a GPU o CPU dentro de la aplicacion Orcal Alarm.

## Capacidades

- Generacion de texto y razonamiento general, heredados de los modelos base Qwen3-1.7B y Gemma 4 E2B IT.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base (no verificadas en esta ficha).
- Etiquetas think en el caso de Qwen3, si el modelo base las conserva tras la conversion.
- Ejecucion local en Android sobre NPU Hexagon, con retroceso automatico a GPU o CPU.
- Compatibilidad con la libreria `litertlm-android:0.20.1` y el runtime LiteRT-LM.
- Soporte multilingue limitado a lo que ofrezca el modelo base; la calibracion SRQ cubre ingles y chino.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales offline en Android: el paquete `.litertlm` se carga directamente en la NPU Hexagon del dispositivo, permitiendo respuestas de texto sin conexion y con baja latencia en moviles con Snapdragon 8 Gen 2 o superior.
- Clasificacion y resumen de texto en local: Qwen3-1.7B cuantizado a `a16w8` ocupa unos 2 GB, lo que permite mantener el modelo residente en memoria y procesar notas o correos sin enviar datos a la nube.
- Privacidad por diseno en aplicaciones sensibles: al ejecutarse en la NPU del telefono, los datos no salen del dispositivo, lo que encaja en escenarios de salud, finanzas personales o documentos internos.
- Integracion en pipelines Android existentes: la compatibilidad con `com.google.ai.edge.litertlm:litertlm-android:0.20.1` permite incorporar el modelo como dependencia y usar `Backend.NPU` con retroceso automatico a GPU/CPU segun el hardware.
- Prototipado de funciones de IA generativa en apps moviles: los binarios AOT por SoC evitan tener que montar el toolchain de compilacion Qualcomm, acelerando la validacion en dispositivos reales.
- Distribucion verificable de modelos: los hashes SHA-256 publicados por artefacto permiten validar la integridad de los binarios antes de empaquetarlos en una aplicacion de produccion.
- Evaluacion comparativa de NPU frente a CPU/GPU: al incluir variantes por SoC y retroceso automatico, sirve para medir el rendimiento real de la NPU Hexagon en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el despliegue es en NPU Hexagon de Qualcomm dentro de Android. El tamano en disco de cada artefacto oscila entre 1976 MiB (Qwen3-1.7B) y 3593 MiB (Gemma 4 E2B IT en SM8550/SM8635).
- SoC compatibles: SM8550 (Snapdragon 8 Gen 2, HTP v73), SM8635 (Snapdragon 8s Gen 3, HTP v73), SM8650 (Snapdragon 8 Gen 3, HTP v75), SM8750 (Snapdragon 8 Elite, HTP v79) y SM8850 (Snapdragon 8 Elite Gen 5, HTP v81).
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090); el formato `.litertlm` y el backend NPU son especificos de Android/Qualcomm.
- Opciones de despliegue: runtime LiteRT-LM (`litertlm-android:0.20.1`) con QAIRT 2.52.0; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Orcal Alarm Qwen3-1.7B (`a16w8`) | 1,7 B | no disponible | `.litertlm` AOT por SoC | Apache-2.0 | NPU Hexagon Android |
| Orcal Alarm Gemma 4 E2B IT | no disponible | no disponible | `.litertlm` AOT por SoC | Gemma Terms of Use | NPU Hexagon Android |
| Qwen/Qwen3-1.7B (original) | 1,7 B | no disponible | safetensors | Apache-2.0 | GPU/CPU, vLLM, llama.cpp |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | `.litertlm` sin compilar | Gemma Terms of Use | LiteRT-LM |

La diferencia principal frente a los modelos base es el empaquetado AOT para NPU Qualcomm y la cuantizacion `a16w8`; frente al paquete de litert-community, la compilacion por SoC con pesos inline y compatibilidad con la version 0.20.1 del runtime.

## Limitaciones y advertencias

- No es un modelo nuevo: las capacidades reales dependen de Qwen3-1.7B y Gemma 4 E2B IT, con la perdida de precision que introduce la cuantizacion `a16w8`.
- La calibracion SRQ se realizo con solo 32 prompts en ingles y chino, lo que puede degradar la calidad en otros idiomas o dominios.
- Los artefactos estan compilados para SoC concretos; usar un binario en un SoC distinto puede provocar fallos o el retroceso a GPU/CPU.
- Riesgo de alucinacion inherente a modelos de 1,7 B de parametros, especialmente en tareas factuales o de razonamiento complejo.
- La licencia Apache-2.0 aplica al empaquetado de Qwen3-1.7B; los artefactos de Gemma 4 E2B IT quedan sujetos a los Gemma Terms of Use, que imponen restricciones de uso comercial y de redistribucion.
- No se documentan sesgos especificos, longitud de contexto ni comportamiento multilingue mas alla de la calibracion.
- El repositorio tiene 93 descargas y 0 likes, sin senales de validacion por parte de la comunidad; conviene verificar los hashes SHA-256 antes de su uso en produccion.
- La informacion de busqueda web sobre "Orcal" corresponde a una marca de motos y a una herramienta de prospeccion B2B sin relacion con este repositorio; no se ha usado como fuente tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orcal-alarm/orcal-alarm-litertlm-qualcomm
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma 4 E2B IT LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Repositorio del proyecto Orcal Alarm: https://github.com/orcal-alarm
