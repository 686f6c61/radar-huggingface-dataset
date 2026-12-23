# peonist-ai/halogen-qwen3.8-27b-ht4

## Resumen

halogen-qwen3.8-27b-ht4 es una cuantizacion de 4 bits de Qwen3.8-27B, un modelo de lenguaje de 27.000 millones de parametros con torre de vision, publicada por peonist-ai. No es un checkpoint generico: los pesos estan en el formato propietario `.hgn` del motor de inferencia halogen, disenado especificamente para APUs AMD Strix Halo (arquitectura gfx1151, ROCm) bajo la marca Ryzen AI. El objetivo es ejecutar un modelo de 27B en local sobre una maquina Strix Halo con memoria unificada, aprovechando que la cuantizacion reduce el peso de 52 GiB en BF16 a 12,84 GiB.

El repositorio contiene dos ficheros: el checkpoint del modelo de lenguaje en 4 bits (`qwen38-27b-ht4.hgn`, 12,84 GiB) y una torre de vision opcional sin cuantizar (`qwen38-27b-vision.hgn`, 0,86 GiB). El tokenizador es el del modelo base, sin cambios. La relevancia actual es de nicho pero clara: es una de las pocas vias para servir un modelo de 27B con vision en hardware AMD de consumo/estacion de trabajo sin GPU discreta de gran VRAM.

Advertencia importante: estos pesos no cargan en transformers, vLLM ni llama.cpp. Solo funcionan con el servidor halogen 0.21.0 o superior (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.24.0`), que expone una API compatible con OpenAI y Anthropic en el puerto 8731.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (formato `.hgn` propietario de halogen); torre de vision en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (derivada; sujeta a los terminos del modelo base Qwen3.8-27B) |
| Formato de pesos | `.hgn` (formato propietario de halogen); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Qwen3.8-27B en la documentacion disponible: no se detalla si es un transformer denso o MoE, ni el numero de capas, cabezas de atencion o dimensiones. Tampoco hay datos sobre el entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico que se indica es que el checkpoint incluye una "draft head" para decodificacion especulativa, lo que sugiere que el motor halogen implementa decodificacion especulativa nativa para acelerar la generacion.

La innovacion tecnica destacable de esta ficha no esta en el modelo sino en el formato y el motor: la cuantizacion a 4 bits reduce el peso de 52 GiB (BF16) a 12,84 GiB, lo que permite mantener el modelo residente en la memoria unificada de un Strix Halo y dejar espacio para el contexto. La torre de vision se mantiene en BF16 bit a bit respecto al modelo base y se carga como fichero separado solo si se activa `HALOGEN_VISION_TOWER=1`, de modo que un servidor sin ella es un motor puramente de texto. Todos los valores cuantizados fueron producidos por el autor desde los originales BF16, sin importar cuantizaciones de terceros.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo y matematicas, heredados del modelo base Qwen3.8-27B (no se detallan capacidades especificas en la informacion disponible).
- Vision: lectura de imagenes mediante la torre de vision opcional (`qwen38-27b-vision.hgn`), que se activa con la variable de entorno `HALOGEN_VISION_TOWER=1`.
- Decodificacion especulativa mediante la draft head incluida en el checkpoint.
- Soporte de adaptadores LoRA PEFT: hasta 8 adaptadores en una carpeta `adapters` junto al checkpoint, invocables como `halogen-qwen3.8-27b:<nombre>`.
- API compatible con OpenAI y Anthropic en el puerto 8731, con id de modelo `halogen-qwen3.8-27b`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local de un modelo de 27B en un Strix Halo: el caso principal. Un investigador o desarrollador con un Ryzen AI Max (Strix Halo) puede servir el modelo en local con el contenedor halogen, sin GPU discreta, gracias a que el checkpoint de 12,84 GiB cabe en memoria unificada.
- Asistente de codigo en estacion de trabajo: con la API compatible con OpenAI, se puede apuntar un cliente tipo VS Code o un CLI de codigo al endpoint local en el puerto 8731 y usar el modelo como copiloto sin salida a la nube.
- Analisis de imagenes en local: activando la torre de vision, el modelo puede procesar capturas, diagramas o documentos escaneados en un flujo que no sale de la maquina, util en entornos con requisitos de privacidad.
- Personalizacion por dominio con LoRA: cargando hasta 8 adaptadores PEFT en la carpeta `adapters`, se pueden servir variantes especializadas (por ejemplo, estilo de codigo interno o terminologia de un sector) desde el mismo checkpoint base, invocandolas por nombre en el id de modelo.
- Prototipado de agentes con API dual: al ser compatible con OpenAI y Anthropic, se pueden probar frameworks de agentes que esperan cualquiera de esas APIs contra un backend local, sin coste por token.
- Despliegue en contenedor reproducible: la imagen `ghcr.io/peonist-ai/halogen-flash-server:0.24.0` con `HALOGEN_DOWNLOAD` descarga el repositorio en el primer arranque, lo que facilita montar un entorno reproducible en Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`.
- Evaluacion comparativa de cuantizacion: al ser una cuantizacion 4-bit propia del autor, sirve para medir la perdida de calidad frente al BF16 original en tareas concretas del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 12,84 GiB y la torre de vision 0,86 GiB adicionales; el total en disco del repositorio es de 15,6 GB. Al ejecutarse sobre memoria unificada de Strix Halo, el modelo y el contexto comparten la misma memoria del sistema.
- GPU recomendadas: exclusivamente APUs AMD Strix Halo (gfx1151), es decir, Ryzen AI Max / Ryzen AI Max+ con graficos Radeon integrados. No hay soporte documentado para A100, H100 ni RTX 4090.
- GPU de consumo: si, en el sentido de que Strix Halo es hardware de consumo/estacion de trabajo; no cabe en GPUs NVIDIA de consumo porque el motor y el formato son especificos de AMD ROCm gfx1151.
- Opciones de despliegue: solo el servidor halogen (`ghcr.io/peonist-ai/halogen-flash-server:0.24.0` o superior), en Podman o Docker con `--device /dev/kfd --device /dev/dri`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de compatibilidad: la version anterior del producto, `halogen-server` (`halogen:0.1.4`), usa un checkpoint distinto (`peonist-ai/halogen-qwen3.8-27b`) y no carga estos ficheros; halogen 0.21.0 tampoco carga el checkpoint antiguo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| halogen-qwen3.8-27b-ht4 | 27B | no disponible | `.hgn` (4-bit) | apache-2.0 (derivada) | AMD Strix Halo (gfx1151) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors (BF16) | apache-2.0 | GPU generica con ~52 GiB en BF16 |
| peonist-ai/halogen-qwen3.8-27b | 27B | no disponible | `.hgn` (version anterior) | apache-2.0 (derivada) | AMD Strix Halo, halogen-server 0.1.4 |

La comparativa con alternativas de terceros (por ejemplo, cuantizaciones GGUF de Qwen3.8-27B para llama.cpp) no esta disponible en la informacion proporcionada, mas alla de que este checkpoint no es compatible con esas herramientas.

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp. El widget de Hugging Face esta desactivado deliberadamente porque nada en el Hub puede cargarlos.
- Dependencia de un motor cerrado: el motor halogen es de codigo cerrado y se distribuye bajo sus propios terminos; la licencia Apache 2.0 cubre los pesos derivados, no el motor.
- Hardware muy especifico: solo funciona en AMD Strix Halo (gfx1151) con ROCm configurado; no hay soporte para NVIDIA ni para otras arquitecturas AMD documentado.
- Licencia derivada: al ser una obra derivada de Qwen3.8-27B, los terminos aplicables son los del modelo base; hay que verificarlos antes de uso comercial. Nada en este repositorio concede derechos que la licencia upstream no otorgue.
- Cuantizacion 4-bit: implica perdida de precision frente al BF16 original; no se han publicado mediciones de esa perdida.
- Sesgos y alucinacion: no hay informacion especifica en la documentacion disponible; se heredan los del modelo base.
- Contexto e idiomas: no se especifican longitud de contexto ni idiomas soportados.
- Marca: "halogen" es una marca registrada de Peonist, LLC (solicitud en tramite en EE. UU.); el uso permitido se detalla en `TRADEMARKS.md` del repositorio del servidor.
- Versionado fragil: existen dos checkpoints distintos para el mismo modelo base (el antiguo `halogen-qwen3.8-27b` y este `ht4`), y las versiones del servidor no son intercambiables; hay que emparejar correctamente servidor y checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b-ht4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint anterior: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b
- Tokenizador (copia plana): https://huggingface.co/peonist-ai/halogen-qwen3.8-27b/tree/main/tokenizer
- Servidor halogen (repositorio): https://github.com/peonist-ai/halogen-flash-server
- Servidor anterior: https://github.com/peonist-ai/halogen-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.24.0
