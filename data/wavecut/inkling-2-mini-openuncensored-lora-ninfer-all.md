# WaveCut/Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all

## Resumen

Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all es un adaptador LoRA de direccion (direction adapter) de 0,37 MB publicado por WaveCut para el modelo Inkling-2-Mini, en concreto sobre la variante cuantizada WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all. Su funcion es aplicar un "edit" de desbloqueo de contenido (uncensored) sobre las salidas de atencion del modelo base sin necesidad de recargar los pesos ni de fusionar el adaptador en el modelo.

El adaptador se distribuye en formato GGUF y esta pensado para el motor de inferencia NInfer-all (libreria `ninfer`), que expone soporte de `ninfer.direction` y carga el adaptador mediante `--lora`. La innovacion principal es que un unico GGUF sirve para distintos fine-tunes y cuantizaciones del mismo modelo, ya que el motor aplica la proyeccion sobre las salidas del modelo en tiempo de ejecucion, y permite activar o desactivar el edit por peticion mediante el campo `lora` del cuerpo de la peticion.

Es relevante porque ofrece un mecanismo de control granular (escala por peticion, sin recarga) para modificar el comportamiento del modelo en produccion, algo poco habitual en adaptadores LoRA convencionales. El repositorio tiene 49 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB (el adaptador pesa 0,37 MB). No se dispone de datos sobre arquitectura, parametros, contexto o idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de direccion (rank-two) sobre atencion; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador de 0,37 MB; tamano del modelo base no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; el ejemplo de la model card usa 2.048 tokens |
| Tipos de cuantizacion | GGUF (el adaptador); el modelo base referenciado es UD-IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (columnas de base en FP32 y factores de fuerza) |

## Arquitectura y entrenamiento

El adaptador es un edit de rango dos que actua sobre la salida de atencion de las capas 4 a 23 del modelo base. Su fuerza es de 2,5 en cada visita al nucleo del bucle (capas 6 a 17) y de 4 en el resto de ese rango. Los expertos y el drafter conservan sus propios pesos, lo que sugiere que el modelo base emplea una arquitectura con componentes tipo MoE y decodificacion especulativa (drafter), aunque no se detalla la arquitectura completa.

El adaptador fue convertido por WaveCut a partir de `edit.pt` de OpenUncensored/Inkling-2-Mini-Uncensored mediante el conversor `openuncensored_lora.py` de NInfer-all. El GGUF de direccion almacena columnas de base en FP32 y factores de fuerza: para una salida `y` del writer, cada columna `b` contribuye con una resta de `scale × strength × b × (bᵀ y)` usando la `y` original. El GGUF no contiene pesos base y requiere el cargador `--lora` de NInfer-all; los cargadores genericos PEFT y llama.cpp esperan pares de tensores distintos. El redondeo puede diferir respecto a fusionar el edit antes de cuantizar. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Aplicacion de un edit de desbloqueo de contenido (uncensored) sobre el modelo base Inkling-2-Mini.
- Activacion y desactivacion del edit por peticion mediante el campo `lora` del cuerpo de la peticion: omitir el campo aplica las fuerzas de origen, `"lora": []` desactiva todos los adaptadores externos y `"lora": [{"id": 0, "scale": 0.5}]` aplica la mitad de las fuerzas.
- Escala configurable por peticion sin recargar el modelo.
- Compatibilidad con distintas cuantizaciones y fine-tunes del mismo modelo base con la misma geometria de capas y proyecciones.
- Listado de adaptadores cargados mediante `GET /lora-adapters` y cabecera HTTP `X-NInfer-LoRA` con la lista activa, incluida en respuestas en streaming.
- Capacidades del modelo base (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia con control de contenido por peticion: el adaptador permite activar o desactivar el edit en cada llamada mediante el campo `lora`, de modo que un mismo despliegue puede atender peticiones con y sin el edit sin recargar el modelo.
- Evaluacion comparativa de comportamiento con y sin edit: al poder fijar `scale` a 0, 0,5 o 1,0 por peticion, se pueden medir diferencias de salida entre el modelo base y el editado en un mismo proceso de inferencia.
- Despliegue de un unico GGUF para varios fine-tunes: segun la model card, el adaptador no necesita conversion para una cuantizacion o fine-tune distinto con la misma geometria, lo que simplifica servir varias variantes del modelo desde un mismo artefacto.
- Integracion en pipelines con NInfer-all: el adaptador se carga con `--lora` o la linea `lora = ...` en el INI, y se expone el estado activo mediante la cabecera `X-NInfer-LoRA`, util para trazabilidad en produccion.
- Experimentacion con escalado parcial del edit: usar `scale` intermedio (por ejemplo 0,5) para ajustar la intensidad del edit en casos donde la version completa produce artefactos.
- Ajuste fino de comportamiento sin reentrenar: al actuar solo sobre las salidas de atencion de las capas 4 a 23, el adaptador permite modificar el estilo de respuesta manteniendo intactos los expertos y el drafter del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: 0,37 MB; la VRAM total depende del modelo base, cuyo tamano no esta disponible en la informacion proporcionada.
- El ejemplo de la model card usa el modelo base con contexto de 2.048 tokens y drafting desactivado, manteniendo el modelo en GPU.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: NInfer-all (`ninfer-serve --config ...` o `--lora`), con soporte de `ninfer.direction` para Inkling 2 Mini. Los cargadores genericos PEFT y llama.cpp no son compatibles con este GGUF de direccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all | Adaptador de 0,37 MB (base no disponible) | No disponible (ejemplo con 2.048 tokens) | No disponible | Apache 2.0 | Hugging Face, formato GGUF para NInfer-all |
| WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| OpenUncensored/Inkling-2-Mini-Uncensored (origen del edit) | No disponible | No disponible | No disponible | No disponible | Hugging Face (`edit.pt`) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- El efecto del adaptador puede variar segun el fine-tune o la cuantizacion sobre la que se aplique; los fine-tunes individuales no han sido evaluados, segun la model card.
- Conviene partir de un modelo base sin un edit existente para evitar aplicar el edit dos veces.
- El redondeo puede diferir respecto a fusionar el edit antes de cuantizar.
- El GGUF no contiene pesos base y solo funciona con el cargador `--lora` de NInfer-all; no es compatible con PEFT ni llama.cpp genericos.
- El adaptador es de tipo "uncensored": puede aumentar la probabilidad de generar contenido que el modelo base rechazaria, con los riesgos asociados de sesgo, contenido inapropiado y alucinacion.
- No hay datos sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia del adaptador es Apache 2.0; las restricciones de la licencia del modelo base no estan disponibles en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El repositorio tiene 49 descargas y 0 likes, sin evaluaciones de terceros publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Origen del edit (OpenUncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored/blob/4e5f06d72b5a70c9dcd5e8046aea576eb3ee8487/edit.pt
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Conversor `openuncensored_lora.py`: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Guia de adaptadores de NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/adapters.html#openuncensored-direction-adapters
- Licencia: https://huggingface.co/WaveCut/Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all/blob/main/LICENSE
