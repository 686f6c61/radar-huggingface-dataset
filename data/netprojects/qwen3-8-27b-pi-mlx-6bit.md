# netprojects/Qwen3.8-27B-pi-MLX-6bit

## Resumen

Qwen3.8-27B-pi-MLX-6bit es una cuantizacion en 6 bits (afina, grupo 64) para Apple Silicon, en formato MLX, del adaptador LoRA harness-hub/Qwen3.8-27B-pi-adapted fusionado sobre el modelo base Qwen/Qwen3.8-27B. Lo publica el usuario netprojects y esta pensado para ejecutarse en Macs con Apple Silicon mediante mlx-lm, mlx-vlm y LM Studio. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programacion pi (earendil-works/pi) en tareas de ingenieria de software y terminal.

La relevancia de esta variante concreta es que traslada ese ajuste a hardware de consumo: el checkpoint ocupa 23,1 GB y conserva el 99,0 % de los siguientes tokens identicos respecto a bf16, con una divergencia KL de 0,0015. La build incluye el codificador de vision y la capa MTP de Qwen, por lo que soporta entradas image-text-to-text, y la cuantizacion se aplica solo a las capas lineales.

El modelo se publica bajo licencia Apache 2.0, con un tamanio de repositorio de 23,1 GB y 127 descargas registradas en el momento de redactar esta ficha. La informacion disponible no detalla el numero exacto de parametros ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8) con capa MTP y codificador de vision; pesos convertidos a MLX |
| Parametros totales | No disponibles (el nombre del modelo indica 27B, dato no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit afina con grupo de 64 (build publicada); el autor ofrece tambien 2.5-bit, 3-bit, 4-bit, 8-bit y bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx); existe tambien una variante GGUF del mismo proyecto |

## Arquitectura y entrenamiento

El modelo es una conversion a MLX, realizada con mlx-vlm, de Qwen/Qwen3.8-27B (revision 3756181) con el adaptador harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84) fusionado. La conversion conserva el codificador de vision y la capa MTP (multi-token prediction) de Qwen. En esta build las capas lineales se cuantizan a 6 bits con cuantizacion afina y grupo de 64, lo que reduce el peso total a 23,1 GB. El tokenizador y la plantilla de chat son los archivos de harness-hub sin modificar.

El adaptador se entreno con aprendizaje por refuerzo mediante AsyncGRPO en TRL, orientado a tareas de ingenieria de software y de terminal dentro del agente pi. Los resultados publicados por harness-hub, con el modo thinking desactivado, son: Terminal-Bench 2.1 pasa de 39,5 % a 55,8 % y SWE-bench Pro (hard 51) de 29,4 % a 62,7 % respecto al modelo base, con una reduccion del 55-64 % en el numero de llamadas a herramientas por tarea. El autor indica que el adaptador se entreno y evaluo con la API Chat Completions y con thinking desactivado.

## Capacidades

- Generacion de texto conversacional y razonamiento en tareas de programacion e ingenieria de software.
- Resolucion de tareas de terminal y depuracion de codigo en entornos automatizados (ajustado especificamente para el agente pi).
- Llamada a herramientas y encadenamiento multi-paso: el entrenamiento con RL redujo las llamadas a herramientas necesarias por tarea entre un 55 % y un 64 %.
- Entrada de imagen y texto (pipeline image-text-to-text), con pregunta sobre capturas o imagenes, por ejemplo errores mostrados en una terminal.
- Ejecucion en Apple Silicon mediante mlx-lm (texto), mlx-vlm (vision) y LM Studio en modo MLX.
- Modo thinking disponible en el modelo base, pero el autor recomienda desactivarlo para este adaptador porque asi se entreno y evaluo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en Mac: el modelo se sirve con `mlx_lm.server` y se conecta a pi como proveedor local con API `openai-completions`, de modo que el desarrollador puede lanzar tareas como localizar y corregir tests fallidos sin enviar codigo a servicios externos.
- Correccion y depuracion de tests en CI local: gracias al ajuste en Terminal-Bench y SWE-bench Pro, el modelo puede leer la salida de unittest o pytest, localizar la causa y proponer un parche en un flujo iterativo.
- Automatizacion de tareas de terminal: ejecutar comandos, interpretar errores de shell y decidir el siguiente paso en scripts de mantenimiento o despliegue local.
- Analisis de capturas de terminal o pantallas: con mlx-vlm se puede pasar una imagen de un error y preguntar que fallo y como resolverlo.
- Asistente de codigo en LM Studio: para equipos que requieren inferencia 100 % offline en portatiles o sobremesas Mac, con contexto de privacidad sobre el codigo.
- Generacion de funciones o scripts a partir de una descripcion: por ejemplo, escribir una funcion en Python que convierta cadenas como "1.5M" a bytes, como se muestra en la model card.
- Evaluacion de adaptadores LoRA para agentes: util como checkpoint de referencia cuantizado para comparar el efecto del ajuste RL frente al base Qwen3.8-27B en tareas de agente.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (thinking off), comparando adaptador frente a Qwen3.8-27B base:

| Benchmark | Base | Adaptador pi | Variacion |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | Referencia | -55 % a -64 % | Reduccion |

El autor no publica resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

Fidelidad de cuantizacion frente a bf16 (publicada por el cuantizador):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX 8-bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX 6-bit (esta build) | 23,1 GB | 99,0 % | 0,0015 |
| MLX 4-bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX 3-bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX 2.5-bit | 11,8 GB | 85,5 % | 0,2363 |
| MLX bf16 | 55,6 GB | referencia | referencia |

## Requisitos de hardware

- Memoria recomendada: Mac de 48 GB para esta build de 6 bits (23,1 GB de pesos); el autor indica que la descarga debe ser como maximo el 60 % de la memoria total para dejar margen a macOS y a prompts largos.
- Mac de 32 GB: build de 4 bits (16,3-16,5 GB).
- Mac de 24 GB: build de 3 bits (13,8 GB); la de 2,5 bits (11,8 GB) esta pensada para Macs de 24 GB y como opcion limite en 16 GB.
- Mac de 64 GB o mas: build de 8 bits (30,0 GB). Mac de 128 GB: build bf16 (55,6 GB).
- GPU: exclusivamente Apple Silicon (MLX); no hay builds para CUDA en esta informacion, aunque el proyecto ofrece variantes GGUF para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: mlx-lm >= 0.32.2 con `mlx_lm.server` (servidor compatible con OpenAI), mlx-vlm >= 0.7.11 para vision, LM Studio en modo MLX y la libreria Python mlx-lm/mlx-vlm directamente.
- Ajuste opcional de memoria GPU: `sudo sysctl iogpu.wired_limit_mb=12800` para Macs de 16 GB (hasta reinicio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de modelos alternativos en la informacion disponible. La comparativa mas directa posible es entre builds del propio proyecto:

| Build | Tamano | Fidelidad (mismo token) | Uso objetivo |
|---|---|---|---|
| 6-bit (esta) | 23,1 GB | 99,0 % | Mac de 48 GB, equilibrio recomendado |
| 8-bit | 30,0 GB | 99,1 % | Mac de 64 GB o mas |
| 4-bit | 16,3 GB | 95,6 % | Mac de 32 GB |
| 3-bit | 13,8 GB | 91,4 % | Mac de 24 GB |
| Adapter LoRA | 638 MB | sobre bf16 | mlx-lm sobre cualquier build Qwen3.8-27B |

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el modo thinking desactivado; activarlo puede degradar el comportamiento para el que fue ajustado.
- Se espera que se use con la API Chat Completions (`"api": "openai-completions"` en pi), no con la API Responses.
- La cuantizacion a 6 bits introduce una pequena divergencia respecto a bf16 (KL 0,0015, 99,0 % de coincidencia en el siguiente token); para tareas sensibles a precision exacta, el autor recomienda 8-bit o bf16.
- Solo funciona en Apple Silicon mediante MLX; para CUDA, Linux u Ollama hay que recurrir a las builds GGUF del mismo proyecto.
- No hay datos publicados sobre sesgos, idiomas soportados, alucinacion ni longitud de contexto en la informacion disponible; conviene verificar esos aspectos en la model card del modelo base Qwen3.8-27B.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las condiciones del modelo base y del adaptador original.
- El recuento de descargas (127) y likes (0) sugiere que la build no ha sido ampliamente validada por la comunidad; evaluar en propio entorno antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-6bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adapter LoRA: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Otros modelos del autor: https://huggingface.co/netprojects
- Agente pi: https://github.com/earendil-works/pi
