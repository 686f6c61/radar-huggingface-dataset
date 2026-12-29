# nerdy-rob/xprotect-assistant-qwen3-1.7b

## Resumen

XProtect Assistant Qwen3-1.7B es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-1.7B de Alibaba, desarrollado por el usuario nerdy-rob. Su proposito es traducir tareas administrativas de Milestone XProtect, escritas en lenguaje natural en ingles, a scripts de PowerShell usando la libreria MilestonePSTools. El modelo se integra como motor local de la aplicacion XProtect Assistant, que ejecuta automaticamente los scripts de solo lectura y solicita aprobacion explicita antes de ejecutar cualquier accion que modifique el sistema.

El ajuste se realizo sobre un conjunto de datos construido especificamente: un ejemplo escrito para cada uno de los 291 comandos de MilestonePSTools (pregunta, explicacion, script y flag de aprobacion), verificado contra la sintaxis de los comandos y parseado como PowerShell, junto con los ejemplos oficiales del repositorio MilestonePSTools. La salida del modelo es un objeto JSON con tres campos: `explanation`, `powershell_code` y `requires_approval`.

Su relevancia radica en que demuestra que un modelo de 1.7B parametros con un LoRA especializado puede superar a su modelo base en una tarea de dominio estrecha: en 29 preguntas retenidas, la validez del JSON pasa de 9/29 a 28/29 y el uso del comando solicitado de 4/29 a 19/29. Al publicarse bajo licencia Apache 2.0 y con los datos y codigo de entrenamiento abiertos, sirve como referencia reproducible para ajustes de dominio en tareas de administracion de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-regresivo (Qwen3) con adaptador LoRA fusionado en los pesos |
| Parametros totales | 1.7B (heredado del modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | Ingles (etiqueta `language: [en]`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Parte de Qwen/Qwen3-1.7B, un transformer denso de 1.7B parametros. Sobre el se entreno un adaptador LoRA que posteriormente se fusiono en los pesos finales, de modo que el repositorio distribuye un modelo unico listo para inferencia sin necesidad de cargar el adaptador por separado.

Los datos de entrenamiento consisten en un ejemplo escrito para cada uno de los 291 comandos de MilestonePSTools, con la pregunta, la explicacion, el script y la indicacion de si requiere aprobacion, verificado contra la sintaxis de los comandos y parseado como PowerShell, mas los ejemplos oficiales del proyecto MilestonePSTools (Apache 2.0). Cada ejemplo emplea el prompt exacto que envia la aplicacion y la respuesta esperada es un JSON con `explanation`, `powershell_code` y `requires_approval`. El codigo de entrenamiento y los datos estan publicados en el directorio `training/` del repositorio de GitHub. No se mencionan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y generacion de codigo en PowerShell especifico para MilestonePSTools.
- Salida estructurada en JSON con explicacion, codigo y flag de aprobacion.
- Traduccion de peticiones administrativas en ingles a scripts de PowerShell.
- Distincion entre operaciones de solo lectura y operaciones que modifican el sistema mediante el campo `requires_approval`.
- Capacidades heredadas del modelo base Qwen3-1.7B dentro de lo limitado por el ajuste.
- No soporta tool calling ni function calling de forma documentada en la informacion proporcionada.
- No soporta vision, audio ni capacidades multimodales.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Administracion de Milestone XProtect en lenguaje natural: un operador escribe en ingles una peticion como "listar las camaras sin conexion" y el modelo genera el script de PowerShell correspondiente. Es el caso principal para el que fue entrenado.
- Automatizacion de tareas de solo lectura: el modelo marca `requires_approval` como falso para scripts que no modifican el sistema, lo que permite que la aplicacion los ejecute sin intervencion manual.
- Revision humana de operaciones sensibles: para tareas como crear o eliminar usuarios o cambiar configuracion, el flag de aprobacion activa una parada obligatoria en la aplicacion, reduciendo el riesgo de cambios no intencionados.
- Documentacion y onboarding: el campo `explanation` genera una explicacion en ingles del script, util para formar a nuevos administradores de XProtect.
- Base para ajustes de dominio en otros productos: el pipeline de datos (un ejemplo por comando, verificado contra sintaxis y parseado como PowerShell) es reutilizable para crear asistentes equivalentes en otras APIs de PowerShell.
- Ejecucion local sin conexion: al ser un modelo de 1.7B con pesos safetensors, puede desplegarse en entornos sin acceso a internet, adecuado para instalaciones de videovigilancia con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados sobre 29 preguntas retenidas, sin VMS real y con comprobaciones unicamente sobre la respuesta (JSON valido, uso de comandos y parametros reales, uso del comando solicitado y flag de aprobacion correcto):

| Metrica | Qwen3-1.7B (base) | Este modelo |
|---|---|---|
| JSON valido | 9/29 | 28/29 |
| Comandos y parametros reales | 7/29 | 16/29 |
| Usa el comando solicitado | 4/29 | 19/29 |
| Flag de aprobacion correcto | 6/29 | 26/29 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 3.5 GB en safetensors.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el tamano del modelo base (1.7B parametros) sugiere que cabe en GPU de consumo con cuantizacion, pero no hay datos publicados del autor.
- Opciones de despliegue: no se documentan en la informacion proporcionada (ni vLLM, ni llama.cpp, ni Ollama, ni TGI, ni GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerdy-rob/xprotect-assistant-qwen3-1.7b | 1.7B | No disponible | JSON 28/29, comandos 16/29, uso 19/29, aprobacion 26/29 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | JSON 9/29, comandos 7/29, uso 4/29, aprobacion 6/29 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables especializados en MilestonePSTools o en generacion de PowerShell para XProtect.

## Limitaciones y advertencias

- El modelo aprende como funcionan los comandos, no el estado de un sistema concreto: los nombres de camaras y servidores provienen de consultas en vivo en la aplicacion, no del modelo.
- Es un modelo de 1.7B parametros y comete errores en los scripts generados; la aplicacion mantiene el paso de aprobacion y las comprobaciones de seguridad.
- Algunos nombres de propiedades en los ejemplos de entrenamiento no se han verificado contra un VMS real, segun la propia model card.
- Riesgo de alucinacion en comandos o parametros no presentes en el conjunto de entrenamiento.
- Solo soporta ingles; no hay soporte documentado de otros idiomas.
- El rendimiento se ha medido con comprobaciones sintacticas sobre 29 preguntas retenidas, no sobre ejecucion real contra un VMS.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe revisar las restricciones del proyecto MilestonePSTools del que provienen parte de los ejemplos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdy-rob/xprotect-assistant-qwen3-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio XProtect Assistant: https://github.com/nerdy-rob/xprotect-assistant
- Codigo y datos de entrenamiento: https://github.com/nerdy-rob/xprotect-assistant/tree/main/training
- Repositorio MilestonePSTools: https://github.com/milestonesys/MilestonePSTools
