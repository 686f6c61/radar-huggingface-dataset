# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit es una cuantizacion de 5 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE, 35B de parametros totales y 3B activos) con el adaptador pi de Harness Hub ya fusionado en los pesos. Lo publica NetProjects, empresa de cuantizacion, el 23 de diciembre de 2026, y esta pensado para ejecutarse en Apple Silicon mediante el runtime de oMLX. El adaptador pi ajusta el modelo base para operar como motor del agente de programacion pi en todos los niveles de esfuerzo de razonamiento (low, high y xhigh).

La relevancia de este build es que permite llevar un modelo MoE de 35B a un Mac con memoria unificada gracias a la receta LayerFit: las rutas siempre activas (atencion, atencion lineal, expertos compartidos, hyper-connections) se mantienen en 8 bits y los expertos enrutados en 5 bits, con una tabla n-gram de 12,8 GB en 4 bits que puede mapearse en memoria. Los pesos ocupan 41,9 GB y no requieren adaptador separado. El pipeline declarado es image-text-to-text, por lo que admite entrada de texto e imagen, tool calling y la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, expertos compartidos y hyper-connections |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits en expertos enrutados; 8 bits en rutas siempre activas; 4 bits en tabla n-gram de 12,8 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, libreria mlx (MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con atencion lineal, expertos compartidos y hyper-connections. Sobre el se aplico el adaptador pi de Harness Hub (revision `a611deb0`), que entrena las 40 proyecciones de atencion y se fusiono sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con pesos MTP actualizados) mediante W + (alpha/r)·B·A en float32. Despues, NetProjects aplico su receta LayerFit de cuantizacion selectiva por sensibilidad, con los mismos ajustes que su build Qwen4 LayerFit MLX 5-bit. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Segun Harness Hub, el adaptador pi mantiene la precision del modelo base dentro del margen de ruido en cada nivel de esfuerzo, con entre un 9 y un 11% menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33% menos en SWE-bench Pro, ademas de menos llamadas a herramientas por intento resuelto. La fidelidad del build cuantizado respecto al BF16 fusionado se midio con los mismos token ids: 92,4% de acuerdo top-1 y KL media de 0,027 en texto y codigo (24 ventanas, 7.488 posiciones), y 93,8% de acuerdo top-1 y KL media de 0,043 en respuestas de chat (12 prompts, 451 posiciones).

## Capacidades

- Generacion de texto y codigo con modo de razonamiento configurable en tres niveles: low, high y xhigh.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling, con uso de resultados de herramientas verificado en el paquete publicado.
- Operacion como agente de programacion multi-paso dentro del agente pi, con menor consumo de tokens y de llamadas a herramientas.
- Salida estructurada mediante xgrammar (dependencia incluida en el entorno de ejecucion).
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en local en un Mac: el modelo ejecuta el bucle de pi (lectura de archivos, edicion, ejecucion de comandos) con tool calling y modo de razonamiento ajustable, sin depender de API externa.
- Asistencia sobre capturas de pantalla: al aceptar imagen y texto, puede responder preguntas sobre interfaces, diagramas o errores de terminal mostrados en una captura.
- Generacion de codigo con salida estructurada: xgrammar permite forzar JSON o esquemas concretos en pipelines donde la salida debe parsearse sin ambiguedad.
- Revisión de codigo en flujos locales: con el adaptador pi afinado para SWE-bench Pro y Terminal-Bench, es adecuado para tareas de parcheo y resolucion de issues en repositorios medianos.
- Automatizacion de tareas de terminal: el modelo puede planificar y ejecutar secuencias de comandos mediante tool calling, con el nivel xhigh para pasos que requieren razonamiento largo.
- Prototipado de agentes en Apple Silicon: sirve como banco de pruebas para desarrolladores que quieran evaluar comportamiento agentico en MLX antes de pasar a despliegues en servidor.
- Extraccion de informacion de documentos con imagen: combinando entrada visual y salida estructurada para convertir formularios o tablas escaneadas en JSON.

## Benchmarks y rendimiento

Los datos publicados por Harness Hub corresponden al modelo sin cuantizar bajo pi; NetProjects indica que no ha evaluado el build cuantizado en esos benchmarks.

| Benchmark | Resultado del adaptador pi (BF16) | Nota |
|---|---|---|
| Terminal-Bench 2.1 | Misma precision que el base dentro del ruido; 9-11% menos tokens de salida | Datos de Harness Hub |
| SWE-bench Pro | Misma precision que el base dentro del ruido; 19-33% menos tokens de salida | Datos de Harness Hub |
| Fidelidad frente a BF16 fusionado (texto y codigo) | 92,4% acuerdo top-1; KL media 0,027 | 24 ventanas, 7.488 posiciones |
| Fidelidad frente a BF16 fusionado (chat) | 93,8% acuerdo top-1; KL media 0,043 | 12 prompts, 451 posiciones |

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible.

## Requisitos de hardware

- Pesos de 41,9 GB en disco; el repositorio completo ocupa 81,4 GB. La tabla n-gram de 12,8 GB en 4 bits puede mapearse en memoria, lo que reduce la presion de RAM.
- Plataforma objetivo: Apple Silicon con runtime MLX. No hay builds para CUDA en este repositorio (existe una variante GGUF para llama.cpp).
- Memoria unificada estimada: al menos 48 GB para cargar los pesos sin offload; en Macs mas pequenos el autor indica que funcionan las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX.
- Despliegue: oMLX 0.8.5 (Homebrew, tap `jundot/omlx/omlx`) o el runner offline `run_qwen4.py` incluido en el repositorio, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (pi-adapted LayerFit MLX 5-bit) | 35B totales / 3B activos | no disponible | 5 bits (8 bits rutas activas) | apache-2.0 | MLX, Apple Silicon |
| netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | 4 bits | apache-2.0 | MLX, Apple Silicon |
| netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit | 35B / 3B | no disponible | 8 bits | apache-2.0 | MLX, Apple Silicon |
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | 35B / 3B | no disponible | GGUF (no especificada) | apache-2.0 | llama.cpp |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B / 3B | no disponible | BF16 | apache-2.0 | General |

Las variantes 2.5-bit, 3-bit, 4-bit, 6-bit y 8-bit del mismo modelo permiten ajustar el equilibrio entre memoria y fidelidad; el autor recomienda el 5-bit como punto medio con 41,9 GB. No se dispone de datos de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La fidelidad del cuantizado respecto al BF16 es del 92-94% de acuerdo top-1, por lo que un 6-8% de las predicciones difieren del modelo original; en tareas sensibles conviene validar con el BF16 o el 8-bit.
- Los benchmarks de Terminal-Bench 2.1 y SWE-bench Pro son del adaptador sin cuantizar; no hay medicion del build de 5 bits en esas tareas.
- El recuento de parametros (35B/3B) procede del nombre del modelo y no ha sido verificado por Hugging Face.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni a Earendil; "LayerFit" es marca registrada de NetProjects.
- El despliegue requiere el runtime de oMLX y versiones concretas de dependencias; no es un formato portable a vLLM o TGI en esta variante.
- El modelo esta afinado para el agente pi; su comportamiento fuera de ese bucle de herramientas puede diferir del Qwen4 base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build sin adaptador (LayerFit MLX 5-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variante 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Variante 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Adaptador OpenCode (LayerFit MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Adaptador OpenCode (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Adaptador Hermes (LayerFit MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Adaptador Hermes (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Sitio de NetProjects: https://netprojects.com
