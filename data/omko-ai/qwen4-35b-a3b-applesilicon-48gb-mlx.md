# omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-48GB-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, un mixto de expertos (MoE) de 35.000 millones de parametros con 3.000 millones activos por token, desarrollado originalmente por Qwen y adaptado por omko-ai para su ejecucion en Macs con Apple silicon mediante el runtime oMLX. El objetivo del build es ofrecer el modelo completo (texto, imagen y contexto de 32.768 tokens) en equipos con 48 GB de memoria unificada o mas, manteniendo 26,6 GB de pesos en memoria y leyendo 8,3 GB desde el SSD mediante la tecnica de offload N-gram.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo Apple con una deriva de calidad medida (KLD medio de 0,060 frente al modelo original, la mejor de las seis builds publicas comparadas) y un rendimiento de 84 tokens por segundo en un Mac mini con Apple M5 Pro de 48 GB. El repositorio ocupa 34,9 GB y se distribuye bajo licencia OOML, con soporte de decodificacion especulativa MTP activada automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit (build de 34,9 GB); el repo incluye variantes de 24 GB, 36 GB y 48 GB |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | OOML (Other, con enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 34,9 GB |
| Runtime recomendado | oMLX 0.8.5 o superior, macOS 15 o superior, Apple silicon |
| Requisito de memoria | 48 GB o mas (26,6 GB en memoria + 8,3 GB desde SSD con SSD N-gram Offload) |
| Modalidad de entrada | Texto e imagen (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion tecnica destacable de este build es la combinacion de tres mecanismos: cuantizacion a 3 bits en formato MLX para Apple silicon, decodificacion especulativa mediante MTP (multi-token prediction), que se activa automaticamente, y la tecnica SSD N-gram Offload de oMLX, que mantiene 26,6 GB de pesos en memoria unificada y lee 8,3 GB desde el SSD. Segun la model card, la receta de cuantizacion es "Omko Fit v1" y el build logra un KLD medio de 0,060 respecto al modelo original, con un 93,0 % de coincidencia en el token top respecto al original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen junto con texto (pipeline image-text-to-text).
- Contexto de 32.768 tokens, adecuado para conversaciones largas y documentos extensos.
- Decodificacion especulativa MTP activada automaticamente para acelerar la generacion.
- Compatibilidad con API compatible con OpenAI servida por oMLX en `http://localhost:8000/v1`, lo que facilita la integracion con agentes y aplicaciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (la model card no especifica idiomas).
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo se ejecuta en un Mac con 48 GB de memoria unificada a 84 tokens por segundo, lo que permite usarlo como asistente de codigo y consultas tecnicas sin depender de la nube.
- Procesamiento de documentos con imagenes: al aceptar texto e imagen, puede extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo de trabajo local.
- Chat multi-turno con contexto largo: los 32.768 tokens de ventana permiten mantener conversaciones extensas o analizar documentos largos sin truncar el historial.
- Integracion con agentes mediante API compatible con OpenAI: oMLX expone un endpoint en `http://localhost:8000/v1`, de modo que frameworks de agentes existentes pueden apuntar al modelo local sin cambiar su codigo.
- Prototipado y evaluacion de MoE en Apple silicon: investigadores pueden comparar la calidad de este build (KLD 0,060) frente a otras builds publicas antes de decidir que cuantizacion desplegar.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse completamente en local, el modelo evita el envio de codigo o datos sensibles a servicios externos.
- Analisis de imagenes en flujos de accesibilidad o soporte: la combinacion texto-imagen permite describir o interpretar imagenes en aplicaciones de escritorio para macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye una comparativa de calidad de cuantizacion medida como KLD medio respecto al modelo original, junto con la tasa de coincidencia del token top y la velocidad de generacion:

| Build | Tamano (GB) | KLD medio | Coincidencia token top | Velocidad (tok/s) |
|---|---|---|---|---|
| Shiftedx Quality | 33,33 | 0,184 | 87,7 % | no disponible |
| Xylolabs MLX-4bit | 34,81 | 0,075 | 92,1 % | no disponible |
| Omko MLX 48GB (este build) | 34,90 | 0,060 | 93,0 % | 84 |
| Unsloth MLX-4bit | 34,90 | 0,067 | 92,8 % | no disponible |
| mlx-community oQ4e-mtp | 35,20 | 0,080 | 92,0 % | no disponible |
| VisualInference 4bit-36GB | 36,45 | 0,085 | 91,7 % | no disponible |

La velocidad de 84 tok/s se midio en un Mac mini con Apple M5 Pro de 48 GB ejecutando oMLX. En la tabla de builds por memoria del mismo autor, la variante de 36 GB alcanza 89 tok/s y la de 24 GB alcanza 75 tok/s en el mismo hardware.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48 GB o mas para este build; 26,6 GB de pesos permanecen en memoria y 8,3 GB se leen desde el SSD con SSD N-gram Offload activado.
- GPU recomendadas: Apple silicon con 48 GB o mas de memoria unificada (por ejemplo, Mac mini con M5 Pro de 48 GB, segun las mediciones del autor). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple silicon de gama alta con 48 GB o mas; el autor publica tambien builds para 24 GB y 36 GB.
- Opciones de despliegue: oMLX 0.8.5 o superior (aplicacion de escritorio o `omlx-cli serve`) sobre macOS 15 o superior; expone una API compatible con OpenAI en `http://localhost:8000/v1`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84 tokens por segundo en un Mac mini con Apple M5 Pro de 48 GB; 89 tok/s con el build de 36 GB y 75 tok/s con el de 24 GB en el mismo equipo.
- Requisitos adicionales: activar Trust Remote Code (el tokenizer es codigo Python) y SSD N-gram Offload en la configuracion del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX 48GB (este build) | 35B totales / 3B activos | 32.768 | 0,060 | OOML | Hugging Face, runtime oMLX |
| Xylolabs MLX-4bit | 35B / 3B activos | no disponible | 0,075 | no disponible | Hugging Face |
| Unsloth MLX-4bit | 35B / 3B activos | no disponible | 0,067 | no disponible | Hugging Face |
| mlx-community oQ4e-mtp | 35B / 3B activos | no disponible | 0,080 | no disponible | Hugging Face |
| Omko MLX 36GB | 35B / 3B activos | 32.768 | 0,080 | OOML | Hugging Face |
| Omko MLX 24GB | 35B / 3B activos | 32.768 | 0,241 | OOML | Hugging Face |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que comparten arquitectura y parametros; las diferencias estan en el tamano en disco, la deriva de calidad y el hardware objetivo. No se dispone de datos para comparar con modelos de otros autores o familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de Qwen4-35B-A3B, pero la model card no los detalla.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 3 bits introduce una deriva medible (KLD 0,060) que puede aumentar el riesgo de respuestas incorrectas frente al modelo original.
- Limitaciones de contexto e idioma: el contexto maximo es de 32.768 tokens; la lista de idiomas soportados no esta disponible en la model card.
- Restricciones de licencia: la licencia es OOML ("other"), con un enlace a LICENSE en el repositorio; no se detallan en la informacion proporcionada las condiciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en produccion.
- Caveats para produccion: requiere oMLX 0.8.5 o superior y macOS 15 o superior; el tokenizer es codigo Python y exige activar Trust Remote Code, lo que implica ejecutar codigo remoto; el rendimiento depende de SSD N-gram Offload, que asume lectura de 8,3 GB desde el SSD; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el modelo solo se ejecuta en Apple silicon con 48 GB o mas.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX (GitHub): https://github.com/jundot/omlx
- Descarga de oMLX 0.8.5 para macOS 26 o 27: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Descarga de oMLX 0.8.5 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Receta de cuantizacion Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Build de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Instalador de uv: https://astral.sh/uv/install.sh
