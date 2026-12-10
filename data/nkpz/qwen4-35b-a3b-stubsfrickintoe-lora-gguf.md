# nkpz/Qwen4-35B-A3B-StubsFrickinToe-LoRA-GGUF

## Resumen

El repositorio `nkpz/Qwen4-35B-A3B-StubsFrickinToe-LoRA-GGUF` no contiene un modelo completo, sino un adaptador LoRA en formato GGUF entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario nkpz como primera contribucion derivada de su propia herramienta: un entrenador QLoRA integrado en un fork de llama.cpp que opera directamente sobre ficheros GGUF, evitando descargar los pesos completos. El adaptador se ha entrenado en una GPU RTX 3090 con VRAM sobrante, segun indica el autor.

El proposito del adaptador es estilistico y deliberadamente absurdo: segun la model card, el modelo "se golpeara el dedo del pie repetidamente, para siempre, pase lo que pase". No se trata, por tanto, de una mejora de capacidades, sino de un ejemplo de ajuste fino altamente especifico (un "personaje" o comportamiento fijado via LoRA). La relevancia tecnica esta en el metodo: demuestra que es posible entrenar un QLoRA sobre GGUF sin manipular los pesos completos en safetensors.

El modelo base declarado es Qwen4-35B-A3B, una arquitectura Mixta de Expertos (MoE) con 40 capas y una dimension de embedding (`n_embd`) de 2048, identificada internamente como `qwen4exp`. El adaptador tiene rango r16 y se aplica sobre la capa 39, segun el nombre del fichero (`qwen4-stubbed-toe-qlora-r16-L16-39.gguf`). No se dispone de informacion sobre el dataset de entrenamiento, hiperparametros, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen4-35B-A3B, arquitectura MoE `qwen4exp` de 40 capas y `n_embd = 2048` |
| Parametros totales | 8.570.880 (del adaptador LoRA, dato real en safetensors); los del modelo base no se detallan en la informacion disponible |
| Parametros activos | no disponible (corresponde al modelo base, no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se almacena en F16 sin cuantizar y se aplica en precision flotante junto al matmul del peso base. Compatible con todos los niveles GGUF del modelo base: Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 y F16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (adaptador LoRA); el modelo base debe cargarse aparte en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre la capa 39 del modelo base Qwen4-35B-A3B. El modelo base es una arquitectura MoE identificada como `qwen4exp`, con 40 capas y una dimension de embedding de 2048. El adaptador se almacena en F16 sin cuantizar y se suma en precision flotante al producto matricial del peso base, lo que permite transferirlo entre distintos niveles de cuantizacion GGUF del mismo modelo base sin perdida adicional apreciable.

El entrenamiento se realizo con una herramienta propia del autor: un entrenador QLoRA integrado en un fork personalizado de llama.cpp que opera directamente sobre ficheros GGUF, de modo que no es necesario descargar los pesos completos en safetensors. Segun la model card, el entrenamiento cupo en una RTX 3090 con VRAM sobrante. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card menciona un fichero de notas del agente (`2026-12-10-native-gguf-qlora-qwen4-deltanet.md`) con detalles adicionales, pero su contenido no se incluye en la informacion disponible.

## Capacidades

- Aplicacion de un comportamiento estilistico fijado: el modelo base, con el adaptador aplicado, reproduce de forma persistente la conducta de "golpearse el dedo del pie" descrita por el autor.
- Compatibilidad con todos los niveles de cuantizacion GGUF del modelo base, incluyendo Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 y F16.
- Compatibilidad con derivados del modelo base que compartan la arquitectura de 40 capas: versiones abliterated, merges y finetunes.
- Escalado del adaptador ajustable por peticion entre 0.85 y 1.1 para modular la intensidad del estilo.
- Carga en caliente y activacion por peticion mediante el campo `lora` en `/v1/chat/completions` de `llama-server`.
- Fusion permanente del adaptador en un GGUF independiente mediante `llama-export-lora`, tras lo cual funciona en cualquier motor de inferencia GGUF.
- Las capacidades heredadas del modelo base (generacion, razonamiento, codigo, tool calling, multilingue) no se documentan en la informacion disponible y dependen del propio Qwen4-35B-A3B.

## Casos de uso

- Demostracion de entrenamiento QLoRA sobre GGUF: sirve como ejemplo reproducible de como ajustar un adaptador sin descargar los pesos completos en safetensors, usando el fork de llama.cpp del autor sobre una unica GPU de consumo.
- Prueba de transferencia entre cuantizaciones: permite verificar que un adaptador almacenado en F16 se aplica limpiamente sobre Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 sin reentrenar, util para validar pipelines de despliegue.
- Personaje o estilo fijo en aplicaciones creativas: el adaptador fija un comportamiento concreto y persistente, adecuado para bots de entretenimiento o demos donde se busca un tono reconocible y repetible.
- Evaluacion de escalado de adaptadores: con `--lora-scaled` entre 0.85 y 1.1 se puede medir como varia la salida con la intensidad del adaptador, util para estudiar la robustez de LoRA frente al factor de escala.
- Integracion en `llama-server` con activacion por peticion: cargando el adaptador inactivo con `--lora-init-without-apply` y activandolo via API, se puede comparar el comportamiento con y sin adaptador en el mismo servidor.
- Empaquetado en un GGUF autonomo: mediante `llama-export-lora` se genera un unico fichero que puede distribuirse y ejecutarse en cualquier motor GGUF, simplificando el despliegue de variantes estilizadas del modelo base.
- Referencia para pipelines de CI: el flujo de entrenamiento sobre GGUF descrito puede servir como plantilla para pruebas automatizadas de adaptadores sobre modelos grandes sin almacenar pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del modelo base Qwen4-35B-A3B y de su cuantizacion; el adaptador en F16 ocupa un espacio reducido (8.570.880 parametros, aproximadamente 17 MB en F16).
- GPU recomendadas: no disponible para el modelo base. El autor indica que el entrenamiento del adaptador cupo en una RTX 3090 con VRAM sobrante.
- Cabe en GPU de consumo: el adaptador en si es minimo; la viabilidad depende del modelo base. No se especifica si el base de 35B en cuantizaciones bajas cabe en GPU de consumo.
- Opciones de despliegue: `llama-server`, `llama-cli` y `llama-export-lora` de llama.cpp estandar (sin fork ni parches personalizados). Tras fusionar con `llama-export-lora`, cualquier motor de inferencia GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nkpz/Qwen4-35B-A3B-StubsFrickinToe-LoRA-GGUF | 8.570.880 (adaptador); base no detallado | no disponible | no disponible | GGUF (LoRA) | Adaptador estilistico sobre Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible | no disponible | no disponible | no disponible | Base MoE `qwen4exp`, 40 capas, n_embd 2048 |
| Otros adaptadores LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas documentadas en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- El adaptador impone un comportamiento fijado y persistente ("golpearse el dedo del pie") que puede degradar la utilidad general del modelo base para tareas serias.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sin dataset publico no es posible auditar su procedencia ni sus posibles sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador no incluye salvaguardas adicionales.
- Compatibilidad limitada: solo funciona con modelos base de arquitectura `qwen4exp` de 40 capas y mismo tamano; no es compatible con otras variantes de Qwen4 (por ejemplo, 9B o 122B).
- En derivados muy ajustados del modelo base puede requerir reajustar la escala del adaptador entre 0.85 y 1.1.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere un artefacto de muy baja madurez o posiblemente incompleto.
- No se especifican idiomas soportados ni longitud de contexto; ambos dependen del modelo base.
- El autor menciona un fichero de notas (`2026-12-10-native-gguf-qlora-qwen4-deltanet.md`) cuyo contenido no se incluye; conviene revisarlo antes de reutilizar el flujo de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nkpz/Qwen4-35B-A3B-StubsFrickinToe-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de ejemplo citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/630455a90547362a22a9d213/NA1j2-Tapg1PrIxpW-AZ8.png
- llama.cpp (motor de inferencia y `llama-export-lora`): https://github.com/ggml-org/llama.cpp
- Documentacion de `llama-server` y `llama-cli`: https://github.com/ggml-org/llama.cpp/tree/master/examples/server
- Fichero de notas del autor (referenciado, no incluido en la informacion): `2026-12-10-native-gguf-qlora-qwen4-deltanet.md`
