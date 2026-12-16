# unigilby/Inkling-2-Mini-SiOQ-L0-sm70

## Resumen

Inkling-2-Mini-SiOQ-L0-sm70 es un paquete de cuantizacion en formato SiOQ (v0.9.3, contenedor canonico universal `SIOQ_ABI_CANONICAL = 16`) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario unigilby dentro de la organizacion OpenSiOQ. El repositorio no contiene pesos en formatos convencionales como safetensors o GGUF, sino un artefacto empaquetado para el runtime TensorFold (rama `sioq`), orientado a ejecucion con un ABI de hardware unificado que evita duplicar variantes por backend.

El modelo esta marcado como "moved": todo el contenido se ha consolidado en el repositorio OpenSiOQ/Inkling-2-Mini, en la subcarpeta `L0/`. La relevancia de este paquete es logistica mas que algorítmica: sirve como punto de entrada para descargar y ejecutar la variante L0 del modelo Inkling-2-Mini bajo el ecosistema SiOQ/TensorFold, con licencia Apache 2.0 y un tamano de repositorio de 20,2 GB.

La informacion publicada no detalla arquitectura, numero de parametros, contexto ni datos de entrenamiento del modelo base, por lo que esta ficha refleja exclusivamente los datos disponibles y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ v0.9.3 (contenedor canonico universal, `SIOQ_ABI_CANONICAL = 16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (runtime TensorFold, rama `sioq`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se han publicado datos sobre la arquitectura del modelo base thinkingmachines/Inkling-2-Mini en la informacion disponible. El paquete SiOQ es un contenedor de cuantizacion que envuelve los pesos del modelo base en un formato canonico universal, disenado para que un unico artefacto pueda ejecutarse sobre distintos backends de hardware sin duplicar el ABI. La variante concreta de este repositorio es `L0-sm70`, cuya nomenclatura sugiere un nivel de cuantizacion L0 con un parametro `sm70`, pero no se documenta su significado exacto.

Tampoco hay informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El runtime asociado es TensorFold, disponible en la rama `sioq` del repositorio gilby/TensorFold en GitHub.

## Capacidades

- Generacion de texto: el pipeline declarado en Hugging Face es `text-generation`.
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision o audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue ni lista de idiomas.
- No se documenta modo de razonamiento ni etiquetas think.
- La unica capacidad verificable es la ejecucion mediante el runtime TensorFold con el contenedor SiOQ.

## Casos de uso

- Evaluacion de formatos de cuantizacion: el paquete permite probar el contenedor SiOQ v0.9.3 sobre el modelo Inkling-2-Mini y medir el impacto de la cuantizacion L0 en calidad y latencia frente a los pesos originales.
- Integracion en pipelines con TensorFold: equipos que ya usan el runtime TensorFold pueden cargar el subconjunto `L0/*` del repositorio OpenSiOQ/Inkling-2-Mini y ejecutar generacion de texto sin convertir pesos a GGUF o safetensors.
- Despliegue con ABI unificado: al usar `SIOQ_ABI_CANONICAL = 16`, un mismo artefacto puede servirse en entornos con distintos backends de hardware, lo que simplifica la gestion de artefactos en infraestructura heterogenea.
- Prototipado de generacion de texto: con el pipeline `text-generation` declarado, el modelo puede usarse para tareas basicas de continuacion de texto en entornos de desarrollo, siempre que el runtime TensorFold este instalado.
- Archivado y trazabilidad de releases: el repositorio documenta la migracion a OpenSiOQ, por lo que sirve como referencia para auditar que version del pack SiOQ corresponde a cada release del modelo.
- Pruebas de compatibilidad de runtime: desarrolladores del propio TensorFold pueden usar este paquete como caso de prueba para validar la rama `sioq` frente a un modelo real de 20,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 20,2 GB, lo que da una cota inferior aproximada del espacio en disco necesario; la VRAM dependera de la cuantizacion efectiva de la variante `L0-sm70`, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime TensorFold (rama `sioq`), disponible en https://github.com/gilby/TensorFold/tree/sioq. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Comando de descarga documentado: `hf download OpenSiOQ/Inkling-2-Mini --include "L0/*" "*.json" "*.jinja" "*.txt" "*.model" "*.py" "LICENSE"`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- El repositorio esta marcado como "moved": su contenido se ha consolidado en OpenSiOQ/Inkling-2-Mini (subcarpeta `L0/`). Descargar desde este repositorio puede devolver artefactos obsoletos o redirecciones.
- El formato SiOQ no es estandar en el ecosistema: requiere el runtime TensorFold (rama `sioq`) y no es compatible directamente con vLLM, llama.cpp, Ollama, TGI ni transformers.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini podria tener condiciones adicionales que no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de un uso en produccion.
- El repositorio tiene 36 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- La nomenclatura `L0-sm70` no esta documentada, por lo que no se puede garantizar la calidad de la cuantizacion ni su equivalencia con los pesos originales.
- El campo de libreria (`tensorfold`) y el pipeline (`text-generation`) son los unicos metadatos funcionales; no hay model card tecnica con hiperparametros, tokenizer ni plantilla de chat.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unigilby/Inkling-2-Mini-SiOQ-L0-sm70
- Repositorio consolidado: https://huggingface.co/OpenSiOQ/Inkling-2-Mini
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
- Modelo base: thinkingmachines/Inkling-2-Mini (sin URL directa en la informacion proporcionada)
