# WaveCut/Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all

## Resumen

Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all es un adaptador LoRA en formato GGUF de 0,37 MB desarrollado por WaveCut para el motor de inferencia NInfer-all. Su funcion es aplicar un ajuste de tipo "direction GGUF" sobre el modelo base WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, un derivado cuantizado del modelo Inkling 2 Mini, con el objetivo de redirigir el comportamiento del modelo para reducir sus mecanismos de rechazo o censura en las respuestas generadas.

La relevancia practica del adaptador reside en su diseno como pieza desacoplada: permite activar o desactivar el ajuste por peticion individual sin recargar el modelo en memoria, y no requiere reconversion al cambiar de cuantizacion o de fine-tune compatible, siempre que la geometria de capas y proyecciones coincida. El adaptador actua sobre la salida de atencion de las capas 4 a 23, con fuerza 2,5 en el nucleo de bucle (capas 6 a 17) y 4 en el resto del rango.

El modelo no sirve por si solo: exige NInfer-all 2026-12-21.6 o superior, no es compatible con cargadores PEFT ni con llama.cpp genericos, y el autor advierte de que el efecto puede variar segun el fine-tune sobre el que se aplique y que los fine-tunes individuales no han sido evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de tipo direction GGUF (rango 2) sobre modelo base; arquitectura del base no disponible |
| Parametros totales | No disponible (tamano del adaptador: 0,37 MB; alcance del recuento de parametros sin verificar) |
| Parametros activos | No aplica (el adaptador actua sobre el modelo base; no es un MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de configuracion del modelo base |
| Tipos de cuantizacion | El adaptador almacena columnas base en FP32 y factores de fuerza; el base referenciado usa cuantizacion IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (direction GGUF especifico de NInfer-all) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 exportado en un formato propietario de NInfer-all ("direction GGUF"). Para una salida y del writer, cada columna b contribuye una substraccion de `scale × strength × b × (b^T y)` calculada con la y original. El GGUF almacena columnas base en FP32 y factores de fuerza, y no contiene pesos base. Se aplica sobre la salida de atencion de las capas almacenadas 4 a 23, con fuerza 2,5 en cada visita al nucleo de bucle (capas 6 a 17) y fuerza 4 en el resto de ese rango. Los expertos y el drafter del modelo base conservan sus propios pesos, lo que sugiere que el base emplea una arquitectura Mixture-of-Experts con decodificacion especulativa mediante drafter, si bien la model card no detalla el numero de expertos, el total de parametros ni la naturaleza exacta del nucleo de bucle.

El adaptador proviene de `edit.pt` publicado por OpenUncensored en el repositorio OpenUncensored/Inkling-2-Mini-Uncensored (revision 4e5f06d7), convertido mediante la herramienta `tools/convert/openuncensored_lora.py` del repositorio de NInfer-all. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. El mecanismo de edicion es puramente post-hoc sobre los pesos, no un re-entrenamiento.

## Capacidades

- Aplicacion de una edicion de direccion LoRA sobre el modelo base Inkling 2 Mini, con activacion y desactivacion por peticion.
- Escalado de fuerza por peticion (`scale` de 0 a 1 sobre las fuerzas originales) o desactivacion completa via `"lora": []`.
- Listado en tiempo de ejecucion de adaptadores cargados y escalas de arranque mediante el endpoint `GET /lora-adapters`.
- Informe del estado del adaptador en el encabezado HTTP `X-NInfer-LoRA`, incluso en respuestas en streaming.
- Compatibilidad con distintos fine-tunes y cuantizaciones del modelo base siempre que compartan geometria de capas y proyecciones con Inkling 2 Mini; el motor aplica la proyeccion sobre la salida del modelo actual.
- Capacidades de generacion de texto, razonamiento, codigo, matematica o multilingue: dependen enteramente del modelo base y no se detallan en la model card.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura en modelos abiertos: el adaptador permite estudiar el efecto de una edicion de direccion sobre las tasas de rechazo de forma reproducible, activandola y desactivandola con `"lora": []` frente a la aplicacion por defecto sin tener que recargar el modelo.
- Evaluacion comparativa A/B de comportamiento: con `"lora": [{"id": 0, "scale": 0.5}]` se puede barrer la intensidad del ajuste entre 0 y 1 en la misma sesion de servidor y observar el impacto sobre las respuestas.
- Servicios de inferencia con politica de contenido variable por cliente: el encabezado `X-NInfer-LoRA` y la API por peticion permiten que cada cliente o endpoint aplique o desactive la edicion segun su politica, sin mantener dos instancias del modelo en GPU.
- Despliegue de una unica instancia GGUF para varios fine-tunes: el motor aplica la proyeccion sobre la salida del modelo cargado, de modo que un mismo fichero de adaptador sirve para distintos fine-tunes compatibles de Inkling 2 Mini, siempre que compartan geometria de capas.
- Pruebas de robustez y auditoria: al no requerir reconversion por cuantizacion, se puede auditar la interaccion de la edicion con versiones IQ4_XS y otras cuantizaciones en pipelines de evaluacion automatizada.
- Experimentos academicos de redireccion de estilo: la edicion actua en las capas 4 a 23 con fuerzas diferenciadas entre el nucleo de bucle y el resto, lo que permite estudiar como distintas regiones de la red condicionan el comportamiento del modelo.
- Integracion en despliegues con Docker: el adaptador se puede cargar en la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal y Volta) y controlar por peticion desde el cliente, util para entornos de investigacion compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los fine-tunes individuales no han sido evaluados y que el efecto de la edicion puede variar segun el modelo sobre el que se aplique.

## Requisitos de hardware

- VRAM estimada para el adaptador: 0,37 MB de pesos en FP32 para las columnas base y factores de fuerza. Irrisoria en relacion con el modelo base; el coste real en memoria y computo lo determina Inkling 2 Mini.
- VRAM del modelo base: no disponible. El repositorio del adaptador no incluye pesos base y el modelo base se distribuye en cuantizacion IQ4_XS, pero no se publican cifras de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponibles para el base. El motor NInfer-all publica imagenes Docker con CUDA 13.4 y compilaciones especificas para Pascal y Volta (CUDA 12.9).
- Ajuste en GPU de consumo: no disponible. No se puede inferir el tamano del modelo base a partir del recuento de parametros de la plataforma, que la propia Hugging Face indica como sin verificar.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-21.6 o superior, con `ninfer-serve`, el parametro `--lora` o la linea `lora = ...` en el INI. No es compatible con cargadores PEFT genericos ni con llama.cpp, vLLM, Ollama ni TGI. Se recomienda cargar el modelo base sin edicion previa para evitar aplicar el ajuste dos veces; en el INI, `lora-init-without-apply` debe permanecer desactivado.
- Latencia y throughput: no disponibles. El ejemplo del autor anade que, en la configuracion por defecto con borrador, una peticion a la vez produce texto identico al de la decodificacion plana.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all | Adaptador LoRA direction GGUF | 0,37 MB (adaptador); base no disponible | 65.536 tokens en la configuracion de ejemplo del base | Apache-2.0 | Hugging Face, requiere NInfer-all |
| OpenUncensored/Inkling-2-Mini-Uncensored (`edit.pt`) | Adaptador original en PyTorch | No disponible | No disponible | No disponible | Hugging Face |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | Modelo base cuantizado IQ4_XS | No disponible | 65.536 tokens en el ejemplo | No disponible | Hugging Face |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados que permitan comparar rendimiento (MMLU, HumanEval, GSM8K u otros) entre estas variantes ni frente a modelos de terceros; el autor no ha evaluado los fine-tunes individuales.

## Limitaciones y advertencias

- Dificil de reproducir con exactitud frente a un merge previo a la cuantizacion: el motor aplica el adaptador en tiempo de inferencia sobre la salida original, por lo que el redondeo puede diferir del que se obtendria fusionando la edicion antes de cuantizar.
- El adaptador no almacena pesos base y no funciona de forma autonoma; requiere el modelo base y NInfer-all 2026-12-21.6 o posterior.
- No es compatible con cargadores PEFT genericos ni con llama.cpp: ambos esperan pares de tensores distintos a los que usa el direction GGUF.
- Riesgo de aplicacion duplicada si se usa un modelo base que ya incorpora una edicion; el autor recomienda partir de un base sin edicion previa.
- El efecto no es determinista entre fine-tunes: puede variar segun el modelo al que se aplique y no hay evaluaciones publicadas de esos casos.
- No se declaran idiomas soportados; el comportamiento multilingue depende del modelo base.
- Riesgo de alucinacion: no medida ni documentada en la informacion disponible.
- Sesgos conocidos: no documentados. El uso de un ajuste de tipo "uncensored" puede modificar el equilibrio de seguridad de las respuestas, pero no se ofrece ninguna evaluacion cuantitativa al respecto.
- Licencia Apache-2.0 en el adaptador, pero sin datos sobre la licencia del modelo base ni del `edit.pt` original, lo que puede condicionar el uso comercial combinado.
- Estado del proyecto: el autor solicita patrocinadores para mantener los alquileres de GPU de NInfer-all, por lo que la continuidad del soporte no esta garantizada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Inkling-2-Mini-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Repositorio de OpenUncensored con `edit.pt`: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored/blob/4e5f06d72b5a70c9dcd5e8046aea576eb3ee8487/edit.pt
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release recomendada 2026-12-21.6: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-21.6
- Conversor `openuncensored_lora.py`: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Guia de adaptadores y direction GGUF: https://iamwavecut.github.io/ninfer-all/docs/adapters.html#openuncensored-direction-ad
- Contacto del autor: https://selit.ski/#contact
