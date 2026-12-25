# WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all

## Resumen

Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all es un adaptador LoRA de 7,79 MB publicado por WaveCut que permite activar o desactivar la edicion "OpenUncensored" sobre el modelo base Muse-Glimmer-1.5-30B-NVFP4-NInfer-all por peticion, sin recargar los pesos del modelo en memoria. El adaptador se distribuye como un unico fichero GGUF que contiene unicamente la proyeccion LoRA, no los pesos completos del modelo.

Su relevancia practica reside en el mecanismo de aplicacion: NInfer-all proyecta en tiempo de ejecucion la salida de los pesos ajustados sobre las direcciones almacenadas en el adaptador, de modo que el mismo fichero sirve para cualquier fine-tune de Muse Glimmer 1.5 30B que NInfer-all cargue con las mismas dimensiones de capa y proyeccion y sin ablacion embebida. Esto evita reconvertir el adaptador por cada fine-tune o cuantizacion y permite alternar entre comportamiento con edicion y sin edicion mediante el campo `lora` del cuerpo de la peticion.

El repositorio es de solo adaptador (tamano de repo 0.0 GB), requiere NInfer-all 2026-12-21.5 o posterior y se publica bajo licencia Apache 2.0. En el momento de la consulta acumula 297 descargas y 0 likes, con actualizacion el 2026-12-24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre el modelo base Muse-Glimmer-1.5-30B-NVFP4-NInfer-all; NInfer-all aplica una proyeccion en tiempo de ejecucion) |
| Parametros totales | no disponible (el adaptador pesa 7,79 MB; el recuento de parametros del modelo base no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (segun la configuracion de ejemplo suministrada para el modelo base en 24 GB de VRAM) |
| Tipos de cuantizacion | el adaptador se distribuye como GGUF; el modelo base de referencia es NVFP4. La card indica que el adaptador se probo en las versiones NVFP4 e INT4 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Muse-Glimmer-1.5-30B-OpenUncensored.gguf`, 7,79 MB) mas fichero de configuracion `muse-glimmer-openuncensored.ini` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que reproduce la edicion de "abliteration" publicada por OpenUncensored como `abliteration_edit.safetensors`. WaveCut lo convirtio al formato GGUF mediante el conversor de NInfer-all. No se han publicado en la informacion disponible datos sobre la arquitectura del modelo base Muse Glimmer 1.5 30B, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO o tecnicas equivalentes.

La innovacion tecnica relevante no esta en el entrenamiento del adaptador, sino en su forma de aplicacion: NInfer-all proyecta la salida de los pesos del fine-tune sobre las direcciones almacenadas en el adaptador en tiempo de ejecucion. Segun la card, el mismo fichero es compatible con cualquier fine-tune de Muse Glimmer 1.5 30B que comparta dimensiones de capa y proyeccion y que no lleve una ablacion embebida. La intensidad de la edicion puede ajustarse por peticion con un valor `scale` entre 0 y 1, o desactivarse con una lista vacia `"lora": []`. La card advierte de que el efecto final puede variar segun el fine-tune y que solo se probo en las versiones NVFP4 e INT4 del modelo base, no en fine-tunes concretos.

## Capacidades

- Edicion de comportamiento por peticion: activacion o desactivacion de la edicion OpenUncensored sin recargar el modelo, mediante el campo `lora` del cuerpo de la peticion.
- Escalado de la edicion: aplicacion a fuerza completa (omitiendo el campo), nula (`"lora": []`) o intermedia (`scale` de 0 a 1).
- Multiples adaptadores simultaneos: con varios adaptadores cargados, una lista vacia desactiva todos para esa peticion.
- Inspeccion de adaptadores activos: listado mediante la cabecera HTTP `X-NInfer-LoRA` en respuesta (incluida en streaming antes del primer evento) y consulta de IDs y escalas de arranque con `GET /lora-adapters`.
- Compatibilidad con fine-tunes: un unico GGUF sirve para distintos fine-tunes de Muse Glimmer 1.5 30B con las mismas dimensiones, sin reconversion.
- LoRA de arranque: puede cargarse al iniciar el servidor (`lora = ruta` en la configuracion INI o `--lora` en linea de comandos).
- Generation de texto, razonamiento, codigo, matematicas, tool calling, agentes o capacidades multimedia: no disponible en la informacion proporcionada (la configuracion de ejemplo menciona vision activada en 24 GB de VRAM junto con 128K de contexto, pero no se detallan capacidades del adaptador).

## Casos de uso

- Alternancia de tono por peticion en un mismo servidor: el adaptador permite servir desde una unica instancia de NInfer-all respuestas con o sin edicion segun el parametro `lora` de cada peticion, sin duplicar la carga del modelo de 30B en VRAM.
- A/B testing de comportamiento editorial: enviando las mismas peticiones con y sin edicion (o con `scale` intermedio) se puede medir el impacto en calidad, seguridad y estilo antes de fijar la configuracion de produccion.
- Entornos con requisitos de filtrado distintos por cliente: una API multi-tenant puede desactivar la edicion para los clientes que exijan el comportamiento base del modelo, usando `"lora": []` solo en esas peticiones.
- Reutilizacion en fine-tunes propios: si se ajusta Muse Glimmer 1.5 30B para un dominio concreto, el mismo fichero de 7,79 MB puede aplicarse sin reconvertir el adaptador, siempre que se mantengan dimensiones de capa y proyeccion y no exista ablacion embebida.
- Inferencia en GPU de consumo de 24 GB: la configuracion suministrada cubre 128K de contexto y vision en una GPU de 24 GB, por lo que el adaptador es una via de bajo coste adicional (7,79 MB) para modificar el comportamiento sin ampliar la huella de VRAM.
- Integracion en pipelines propios de NInfer-all: la cabecera `X-NInfer-LoRA` y el endpoint `GET /lora-adapters` permiten registrar y auditar que adaptadores han intervenido en cada peticion, util en entornos con trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica numerica; unicamente indica que el adaptador se probo en las versiones NVFP4 e INT4 del modelo base sin detallar resultados.

## Requisitos de hardware

- VRAM estimada para el adaptador: 7,79 MB adicionales sobre la huella del modelo base.
- VRAM del modelo base: la card especifica una configuracion con contexto de 128K y vision en una GPU de 24 GB (para el modelo base NVFP4 de referencia). No se detalla el presupuesto exacto de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. Las imagenes Docker de NInfer-all cubren CUDA 13.4 y, para Pascal y Volta, CUDA 12.9, lo que determina el rango de generaciones soportadas.
- Compatible con GPU de consumo: si, segun la configuracion de ejemplo en 24 GB.
- Opciones de despliegue: exclusivamente NInfer-all, version 2026-12-21.5 o posterior, con binarios para Linux y Windows, imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) y servidor mediante `ninfer-serve --config`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all | Adaptador LoRA (GGUF) | 7,79 MB | 128K (modelo base, config. de ejemplo) | Apache 2.0 | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Modelo con edicion embebida, incluye `abliteration_edit.safetensors` | no disponible | no disponible | no disponible | Hugging Face |
| WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all | Modelo base en NVFP4 para NInfer-all | no disponible (recuento no verificado) | 128K (config. de ejemplo) | no disponible | Hugging Face |

La diferencia principal frente al modelo "Uncensored" completo es que este ultimo lleva la edicion embebida y, segun la card, rechaza adaptadores externos, mientras que la version LoRA permite activarla o desactivarla por peticion. No se han publicado datos de rendimiento para ninguno de los tres en la informacion disponible.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all 2026-12-21.5 o posterior: el modelo no es utilizable en llama.cpp, Ollama, vLLM ni otros motores, segun la informacion disponible.
- Efecto no garantizado fuera del entorno probado: la card indica que el efecto puede variar con el fine-tune y que solo se probo en las versiones NVFP4 e INT4; los fine-tunes individuales no se han evaluado.
- Requisito de compatibilidad dimensional: el adaptador solo funciona en modelos con las mismas dimensiones de capa y proyeccion y sin ablacion embebida.
- Incompatibilidad con el modelo completo "Uncensored": el modelo completo ya contiene la edicion y rechaza el adaptador externo.
- Riesgo de contenido inadecuado: la edicion esta orientada a eliminar las restricciones de comportamiento del modelo base; en produccion debe acompanarse de filtros propios y de una revision de politica de contenido, especialmente en aplicaciones hacia usuarios finales.
- Riesgo de alucinacion y sesgos: no disponible; la informacion no documenta evaluaciones de sesgo ni de fidelidad factual y la naturaleza de la edicion implica que el comportamiento del modelo difiere del ajuste original de seguridad.
- Idiomas soportados: no disponible.
- Uso comercial: la licencia Apache 2.0 no impone restriccion de uso, pero no se documentan terminos adicionales del modelo base con respecto a contenidos generados; debe verificarse antes de desplegar.
- Alcance del recuento de parametros sin verificar en la ficha de Hugging Face: no debe inferirse tamano de pesos ni VRAM a partir de ese dato.
- La model card incluye un aviso de busqueda de patrocinadores para el desarrollo de NInfer-all, lo que implica que el mantenimiento del framework no esta garantizado a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Edicion original (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/blob/main/abliteration_edit.safetensors
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-21.5: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-21.5
- Pull request de informes de adaptadores activos: https://github.com/iamwavecut/ninfer-all/pull/1180
- Contacto del autor (patrocinio): https://selit.ski/#contact
