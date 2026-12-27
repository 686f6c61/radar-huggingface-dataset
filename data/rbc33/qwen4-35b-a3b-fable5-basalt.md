# rbc33/qwen4-35b-a3b-Fable5-basalt

## Resumen

`rbc33/qwen4-35b-a3b-Fable5-basalt` es un paquete de inferencia en formato nativo Basalt (`.basalt`) que empaqueta una version afinada para programacion del modelo MoE `Qwen/Qwen4-35B-A3B`. Lo publica el usuario rbc33 sobre el motor Basalt v0.11.0, y esta orientado especificamente a GPU NVIDIA Blackwell (`sm_120` / `sm_121`) con pesos en NVFP4.

El modelo parte de `Qwen/Qwen4-35B-A3B` en BF16 y le fusiona el adaptador LoRA `adapter_bf16.safetensors` procedente de `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF`, con 250 pares LoRA emparejados fusionados en FP32 con escala 1.0 y guardados de nuevo en BF16. La conversion posterior emplea el convertidor nativo de Qwen4-MoE de Basalt sin `--sections-from`, de modo que se conservan las anchuras originales de `config.json`.

Su interes practico esta en que permite ejecutar un MoE de 35B parametros con cuantizacion NVFP4 y streaming de la tabla PLE/n-gram desde SSD, de modo que el autor documenta un arranque en una maquina con 16 GB de VRAM y 32 GB de RAM (RTX 5060 Ti 16 GB). Es un paquete de nicho, publicado el 24 de diciembre de 2026, con 447 descargas y 45,4 GB de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-MoE), empaquetado en formato Basalt |
| Parametros totales | 35B (segun el identificador del modelo base `Qwen/Qwen4-35B-A3B`; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens (valor `--max-context` usado en los ejemplos de despliegue de la model card) |
| Tipos de cuantizacion | NVFP4 (pesos para Blackwell); KV cache en `int8` segun los ejemplos de arranque |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete nativo de Basalt); adaptador original en `safetensors` (BF16) |
| Biblioteca | basalt |
| Motor objetivo | Basalt v0.11.0 (14a54d7236) |
| Hardware objetivo | NVIDIA Blackwell (`sm_120` / `sm_121`), CUDA 13.1 en el ejemplo de `llama-swap` |
| Tamano del repositorio | 45,4 GB |
| Modelo base | `Qwen/Qwen4-35B-A3B` (BF16) |
| Adaptador fusionado | `adapter_bf16.safetensors` de `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF` |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de la familia Qwen4, con 35B parametros totales segun la nomenclatura del modelo base. El paquete se construye convirtiendo el checkpoint BF16 de `Qwen/Qwen4-35B-A3B` mediante el convertidor nativo Qwen4-MoE de Basalt (`tools/convert/convert.py`), ejecutado sin `--sections-from` para preservar las anchuras de `config.json`. Los pesos resultantes se cuantizan a NVFP4, un formato de punto flotante de 4 bits orientado a los tensor cores de Blackwell.

Sobre el modelo base se fusiona un adaptador LoRA de ajuste fino para programacion: 250 pares LoRA emparejados se fusionan en FP32 con escala 1.0 y se guardan en BF16 antes de la conversion. La model card advierte de que los expertos enrutados se convierten sin datos de calibracion `--expert-stats` personalizados, lo que implica que la cuantizacion NVFP4 de esas capas usa los valores por defecto del convertidor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste.

## Capacidades

- Generacion de texto y codigo: el ajuste fino procede de un adaptador de destilacion orientada a programacion (`Fable-5-Coding-Distilled`), por lo que la especialidad declarada es la generacion y asistencia de codigo.
- Razonamiento multi-paso: no documentado explicitamente en la model card.
- Tool calling / function calling: no disponible.
- Uso como agente: no disponible en la model card; el despliegue se expone mediante servidor HTTP estilo OpenAI (`/v1/models`) a traves de `basalt serve`.
- Capacidades multilingues: no disponibles.
- Contexto largo: los ejemplos de despliegue fijan `--max-context 65536`, con KV cache cuantizada en `int8`.
- Streaming de la tabla PLE/n-gram: opciones `--ple-io direct` (streaming desde SSD) y `--ple-io ram` (tabla fijada en memoria).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo hereda el ajuste fino de programacion del adaptador Fable-5 y puede servirse en local con `basalt serve` exponiendo un endpoint compatible con clientes tipo OpenAI, sin salida a la nube.
- Revision y refactorizacion de codigo en repositorios medianos: con 65 536 tokens de contexto configurados, cabe un archivo o conjunto de archivos grande en una sola pasada, lo que permite pedir refactorizaciones que respeten el contexto completo del modulo.
- Asistente de programacion en estaciones de trabajo con GPU consumer: gracias a NVFP4 y al streaming de la tabla PLE (`--ple-io direct`), el autor documenta ejecucion en 16 GB de VRAM con 32 GB de RAM, un perfil habitual en equipos de desarrollo con RTX 5060 Ti 16 GB.
- Integracion en un router de modelos local como `llama-swap`: la model card incluye una entrada YAML lista para usar con `checkEndpoint: /v1/models` y `ttl: 300`, util para alternar entre varios modelos segun la tarea.
- Generacion de tests y documentacion tecnica: tareas de codigo de un solo turno con contexto de entrada amplio, donde un MoE con pocos parametros activos mantiene un coste de decodificacion menor que un denso de tamano equivalente.
- Evaluacion de cuantizacion NVFP4 en Blackwell: el paquete permite comparar calidad frente al checkpoint BF16 original y frente al adaptador sin cuantizar en tareas de programacion.
- Pipelines de CI para revision estatica asistida: el servidor local con contexto de 65 536 tokens puede procesar diffs grandes y devolver comentarios por linea, siempre que el entorno disponga de GPU Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor documenta un arranque funcional en 16 GB de VRAM con 32 GB de RAM (ejemplo sobre RTX 5060 Ti 16 GB) usando `--kv int8`, `--max-context 65536` y `--ple-io direct`. No se publican cifras de VRAM para otros niveles de cuantizacion.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` o `sm_121`, unica familia soportada por los pesos NVFP4 del paquete. El ejemplo de configuracion apunta a CUDA 13.1.
- GPU consumer: si cabe en RTX 5060 Ti 16 GB segun la model card; no hay datos de otras consumer GPU y las generaciones anteriores a Blackwell no son compatibles con NVFP4.
- Opciones de despliegue: `basalt serve` (motor propietario del paquete, v0.11.0), con integracion en `llama-swap`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Memoria del sistema: `--ple-io direct` reduce la presion sobre RAM haciendo streaming de la tabla n-gram/PLE desde SSD; `--ple-io ram` la fija en memoria cuando hay RAM disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `rbc33/qwen4-35b-a3b-Fable5-basalt` | 35B (MoE) | 65 536 tokens (configurado en los ejemplos) | `.basalt`, NVFP4 | Apache 2.0 | Requiere Basalt v0.11.0 y GPU Blackwell |
| `Qwen/Qwen4-35B-A3B` | 35B (MoE) | no disponible | BF16 | no disponible en la informacion | Modelo base oficial, sin ajuste de programacion |
| `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF` | 35B (MoE) | no disponible | GGUF | no disponible en la informacion | Fuente del adaptador LoRA; formato ejecutable con llama.cpp |

## Limitaciones y advertencias

- Dependencia de hardware: los pesos en NVFP4 solo funcionan en NVIDIA Blackwell (`sm_120` / `sm_121`); no hay ruta de ejecucion documentada en Ampere, Ada ni CPU.
- Formato no estandar: el paquete `.basalt` solo lo consume el motor Basalt v0.11.0, lo que limita el ecosistema de herramientas y obliga a fijar version del binario.
- Cuantizacion sin calibracion de expertos: los expertos enrutados se convierten sin datos `--expert-stats`, por lo que puede haber degradacion de calidad respecto al BF16 que no se ha medido ni publicado.
- Ausencia de benchmarks: no hay evaluaciones de MMLU, HumanEval ni similares que respalden el rendimiento del paquete fusionado y cuantizado.
- Riesgo de alucinacion: no se documenta ningun mecanismo especifico de mitigacion; el modelo es un ajuste fino de codigo y puede generar APIs o firmas inexistentes.
- Idiomas: no hay informacion sobre cobertura linguistica del ajuste fino; se desconoce su calidad fuera del ingles tecnico habitual en codigo.
- Licencia: Apache 2.0 segun las etiquetas del repositorio, pero no se detalla en la model card el regimen del adaptador de origen ni del modelo base; conviene verificar ambas fuentes antes de uso comercial.
- Estado de mantenimiento: publicacion de diciembre de 2026 con 447 descargas y sin likes; no hay garantia de soporte ni de actualizaciones.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/rbc33/qwen4-35b-a3b-Fable5-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de origen: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Motor de inferencia y convertidor: https://github.com/jesdga95/basalt
- Paper, blog y demo: no disponibles en la informacion proporcionada
