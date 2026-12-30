# t8star/Nanolize-Comfy

## Resumen

Nanolize-Comfy es una distribucion de pesos de Qwen/Qwen3-1.7B cuantizados en formato GGUF (Q8_0) publicado por el usuario t8star. No se trata de un modelo entrenado desde cero: la model card declara explicitamente que los pesos son una copia sin modificar del fichero oficial Qwen3-1.7B-Q8_0.gguf de Qwen, redistribuido bajo licencia Apache 2.0 y verificado mediante SHA-256.

Su proposito es servir como modelo local opcional de "direccion" (director) para el ecosistema Nano-Code2video T8: un nodo de ComfyUI y una aplicacion Studio que convierten instrucciones en texto en sugerencias de movimiento de camara, iluminacion y ritmo, mientras Blender se encarga del render. El modelo se ejecuta con llama.cpp (version verificada b13721) y puede colocarse en `ComfyUI/models/nano-code2video/` o en la ruta anterior `ComfyUI/models/nanolize/`.

Es relevante porque permite un flujo de generacion de video asistido por texto completamente offline con un modelo de 1.700 millones de parametros, sin necesidad de llamar a APIs externas ni de descargar modelos adicionales. La ficha se actualiza el 30 de diciembre de 2026 y el repositorio ocupa 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (heredada de Qwen3-1.7B; detalles internos no disponibles en la model card) |
| Parametros totales | 1.720.574.976 (aprox. 1,72 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (unico fichero publicado: Qwen3-1.7B-Q8_0.gguf, 1.834.426.016 bytes) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura y el entrenamiento corresponden integramente a Qwen/Qwen3-1.7B, el modelo base declarado en los metadatos del Hub con relacion `quantized`. La model card no proporciona detalles sobre capas, cabezas de atencion, numero de tokens de entrenamiento, composicion del dataset ni sobre si hubo etapas de RLHF, DPO u otra alineacion.

La innovacion tecnica atribuible a esta publicacion no esta en el entrenamiento sino en el empaquetado: se redistribuye un unico fichero GGUF Q8_0 con SHA-256 documentado (`061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a`), verificado contra el fichero oficial del repositorio Qwen/Qwen3-1.7B-GGUF en el commit `90862c4b9d2787eaed51d12237eafdfe7c5f6077`. Los pesos, nombres de fichero y sumas de verificacion no cambiaron tras el renombrado del repositorio, segun indica la propia model card.

## Capacidades

- Generacion de texto conversacional en chino e ingles (etiqueta `conversational`).
- Sugerencia de planos: conversion de instrucciones textuales en recomendaciones de movimiento de camara, iluminacion y ritmo para el flujo Nano-Code2video.
- Integracion como modelo de "director" en nodos de ComfyUI (pack 1.3.1 o superior) y en la aplicacion Studio.
- Ejecucion offline mediante `llama-completion` de llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento o modo "thinking": no confirmadas en la informacion disponible para esta distribucion (existen etiquetas think en la familia Qwen3, pero la model card de este repositorio no las menciona).
- Tool calling, function calling, capacidades de agente multi-paso, vision, audio y soporte multilingue adicional: no disponibles o no documentadas en la informacion proporcionada.

## Casos de uso

- Previsualizacion de planos en ComfyUI sin conexion: el modelo recibe una descripcion textual y devuelve propuestas de camara y luz; el nodo Director selecciona `gguf` tras reiniciar ComfyUI y el render lo ejecuta Blender, lo que permite iterar guiones de forma local.
- Generacion de storyboards con el workflow 09 (`09_Local_GGUF_Director.json`): el flujo combina el modelo GGUF con una llamada a Blender para producir tomas de tablero de storyboard a partir de indicaciones en texto.
- Uso en Studio desde "智能编导 → 本地 GGUF": el usuario selecciona el fichero en Configuracion → Modelos y recursos, guarda y refresca, y obtiene sugerencias de direccion dentro del editor sin salir de la aplicacion.
- Prototipado de pipelines de video generativo en entornos sin GPU de gran VRAM: al ser un modelo de 1,72 mil millones de parametros en Q8_0, puede ejecutarse en equipos de consumo y reduce el coste de experimentacion frente a modelos de decenas de miles de millones.
- Automatizacion de documentacion de rodaje: a partir de notas de guion, el modelo puede generar descripciones estructuradas de encuadre, esquemas de luz y ritmo de montaje que se exportan junto con los renders de Blender.
- Evaluacion de cuantizacion Q8_0 en llama.cpp: el fichero verificado con SHA-256 sirve como referencia reproducible para comparar latencia y calidad de salida frente a otras cuantizaciones del mismo Qwen3-1.7B.
- Entrenamiento o ajuste posterior de flujos propios: al estar bajo Apache 2.0 y en GGUF, permite distribuir copias junto con pipelines internos o notebooks de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el fichero Q8_0 ocupa 1,83 GB en disco, por lo que la memoria necesaria para cargar los pesos en GPU es del orden de ~1,9 GB mas la cache KV y los buffers de llama.cpp.
- GPU recomendadas: no especificadas en la model card. Por tamano, el modelo cabe en cualquier GPU consumer moderna con mas de ~4 GB de VRAM.
- Cabe en GPU consumer: si, segun el tamano del fichero (1,83 GB); no hay lista oficial de modelos validados.
- Opciones de despliegue: llama.cpp con `llama-completion` (version verificada b13721), nodo de ComfyUI (pack 1.3.1 o superior) y aplicacion Studio (Configuracion → Modelos y recursos). No se mencionan vLLM, TGI, Ollama ni otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanolize-Comfy (Qwen3-1.7B Q8_0) | 1,72 mil millones | No disponible | GGUF Q8_0 | Apache 2.0 | Hugging Face (108 descargas) |
| Qwen/Qwen3-1.7B | 1,72 mil millones | No disponible | Safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-GGUF | 1,72 mil millones | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face |

La diferencia principal frente a los dos anteriores es el empaquetado y el contexto de uso: Nanolize-Comfy es un espejo de un unico fichero Q8_0 orientado al nodo Director de ComfyUI y a Studio, mientras que el repositorio oficial GGUF ofrece varias cuantizaciones y el repositorio principal ofrece pesos en safetensors. No se dispone de comparativa de rendimiento entre ellos.

## Limitaciones y advertencias

- Es un espejo sin modificar: cualquier sesgo o limitacion de Qwen3-1.7B se hereda integramente; la model card no documenta sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al usar el modelo como generador de sugerencias de planos, conviene revisar las salidas antes de renderizar.
- Contexto: la longitud de contexto no se indica en la model card, por lo que no puede garantizarse el manejo de guiones largos.
- Idiomas: solo chino e ingles; no hay soporte declarado de castellano.
- Alcance funcional: la model card lo describe como modelo opcional de sugerencias de direccion, no como generador de video; el render lo realiza Blender.
- Licencia: Apache 2.0 permite uso comercial, pero la redistribucion debe conservar el aviso de licencia y la procedencia; el autor incluye enlaces con parametros de referido (`aff=5f4w`, `inviteCode=rh-v1121`) que no afectan al modelo.
- Procedencia y verificacion: se recomienda comprobar el SHA-256 `061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a` tras la descarga; la model card indica que los ficheros no cambiaron al renombrar el repositorio.
- Compatibilidad de rutas: versiones antiguas usan `ComfyUI/models/nanolize/`; las nuevas usan `ComfyUI/models/nano-code2video/`. Ambas siguen funcionando segun la model card, pero conviene fijar una para evitar duplicidades.
- Poca traccion: 108 descargas y 0 likes en la fecha de consulta, por lo que no hay evidencia comunitaria de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Nanolize-Comfy
- Fichero GGUF (Q8_0): https://huggingface.co/t8star/Nano-Code2video-Comfy/resolve/main/Qwen3-1.7B-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/t8star/Nano-Code2video-Comfy/blob/main/LICENSE
- Repositorio GitHub del proyecto: https://github.com/T8mars/Comfyui-Nano-Code2video-T8
- Guia en ingles: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/blob/main/README.en.md
- Workflows de ejemplo: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/tree/main/example_workflows
- Workflow 09 (GGUF Director): https://github.com/T8mars/Comfyui-Nano-Code2video-T8/blob/main/example_workflows/09_Local_GGUF_Director.json
- Documentacion de rutas: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/blob/main/docs/Paths.md
- Releases de Studio: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/releases/latest
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- llama.cpp b13721: https://github.com/ggml-org/llama.cpp/releases/tag/b13721
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF oficial de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
- API del autor (enlace con referido): https://api.seedance.nz/sign-up?aff=5f4w
- Galeria del autor: https://www.openzhenzhen.com
- Aplicaciones online del autor (enlace con codigo de invitacion): https://www.runninghub.ai/zh-cn/user-center/1907375370302308353/userPost?inviteCode=rh-v1121
- Paquete de integracion ComfyUI: https://pan.quark.cn/s/264edb7e36bd
