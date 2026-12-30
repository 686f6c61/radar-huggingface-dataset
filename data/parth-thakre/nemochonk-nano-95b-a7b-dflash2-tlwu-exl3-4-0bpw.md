# parth-thakre/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-EXL3-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2 en cuantizacion EXL3 de 4,0 bits por peso es una version comprimida del modelo borrador (draft model) de decodificacion especulativa publicado por el usuario tlwu, derivado de NemoChonk-Nano-95B-A7B-Preview de Mistral. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo NemoChonk verifica, acelerando la inferencia en ExLlamaV3 y TabbyAPI. El peso total declarado en los metadatos del Hub es de 241.613.056 parametros y el repositorio ocupa 0,5 GB, frente a los 1,12 GB del original en BF16.

El modelo relevante por su uso practico: permite desplegar el objetivo NemoChonk-Nano-95B-A7B-Preview con un esquema MoE de 95B totales y 7B activos en GPUs de consumo, concretamente en una AMD RX 9070 XT de 16 GB con 32 GB de RAM de sistema, segun el autor de la cuantizacion (proyecto RDNA4 Lab). La cuantizacion incluye un cambio de configuracion para adaptar los puntos de lectura (taps) del borrador a la numeracion de bloques que emplea ExLlamaV3.

La ficha corresponde a un artefacto muy reciente (creado el 30 de diciembre de 2026) con cero descargas y cero valoraciones en el momento de la consulta, por lo que buena parte de los datos de entrenamiento y evaluacion no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para decodificacion especulativa (draft model de tipo DFlash2), disenado como borrador del modelo objetivo NemoChonk; metadatos del Hub lo etiquetan como qwen3 |
| Parametros totales | 241.613.056 (segun metadatos de pesos completos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el borrador se ejecuta con `draft_num_tokens: 15` en la configuracion de TabbyAPI y comparte contexto con el modelo objetivo) |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (4-bit), con escalas (`--out_scales always`) |
| Idiomas soportados | no disponible (el modelo objetivo es multilingue; el borrador hereda el idioma del target) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other", copia en LICENSE.md) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador del tipo DFlash2 que se acopla a NemoChonk-Nano-95B-A7B-Preview. En operacion, el borrador propone tokens y el modelo objetivo los verifica, de modo que el modelo no puede ejecutarse de forma independiente. La cuantizacion se genero con el conversor de ExLlamaV3 (version 1.5.1) aplicando `convert.py -b 4.0 --out_scales always -cb mul1 -d 0` sobre una copia del original con la configuracion modificada. El archivo `model.safetensors` ocupa 483.248.686 bytes.

La adaptacion de configuracion cambia el modo de lectura de caracteristicas: el original nombra sus entradas como salidas normalizadas del mezclador (mixer) de las capas objetivo 5, 21, 39, 57 y la lectura final 72 (`tap_mode: readout`). Como ExLlamaV3 cuenta los 40 bloques de NemoChonk en lugar de las capas del objetivo, la configuracion pasa a `tap_mode: block_readout` con `target_layer_ids` 2, 11, 21, 31 y 39, derivados del patron de capas del objetivo. El autor advierte que este mapeo no se ha verificado para paridad numerica con el codigo de entrenamiento original. No se dispone de datos sobre volumen de tokens, composicion del dataset ni metodos de ajuste (RLHF, DPO u otros).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en ExLlamaV3 y TabbyAPI.
- Aceleracion de la inferencia del modelo objetivo NemoChonk-Nano-95B-A7B-Preview, con velocidad de decodificacion medida en el rango de 104 a 138 tokens por segundo en el hardware del autor.
- Soporte de prompts de contexto muy largo, hasta 512k tokens en las pruebas publicadas (con el modelo objetivo).
- Configuracion de borrador dinamico (`dynamic_draft`, `draft_confidence: 0.35`, `draft_max_rows: 16`), que ajusta cuantos tokens se proponen segun la confianza.
- No dispone de generacion autonoma, tool calling, vision, audio ni modo de razonamiento propio; todas esas capacidades dependen del modelo objetivo.

## Casos de uso

- Servido local de un MoE de 95B en GPU de consumo: el borrador reduce el coste de decodificacion del objetivo en un equipo con 16 GB de VRAM y 32 GB de RAM (configuracion RDNA4 Lab con una RX 9070 XT), donde sin decodificacion especulativa el rendimiento seria mucho menor.
- Asistencia de codigo de baja latencia en local: las mediciones publicadas alcanzan 107,7 tok/s en modo "coding, low effort" y 138,0 tok/s en "coding, direct answer" con contexto de 512k sobre la RX 9070 XT.
- Procesamiento de prompts cercanos a la ventana maxima: el autor reporta 497.028 tokens procesados a 3.554 tok/s con 512k de contexto y 250.907 tokens a 3.827 tok/s con 256k, util para cargas de resumen o analisis de documentos extensos.
- Servidores multi-ranura con cache cuantizada: la configuracion de TabbyAPI usa `draft_cache_mode: Q4` con dos ranuras que comparten contexto y 400 de los 512 expertos por capa en RAM del sistema, escenario tipico de un endpoint compartido de desarrollo.
- Evaluacion de esquemas de decodificacion especulativa: permite comparar borradores DFlash2 frente a alternativas cuantizadas al mismo bits por peso en pipelines de investigacion sobre aceleracion de inferencia.
- Despliegue en estaciones de trabajo AMD: el proyecto RDNA4 Lab esta orientado a GPU RDNA4 con ROCm, un nicho donde las opciones de cuantizacion 4-bit y los borradores especulativos para ExLlamaV3 son escasos.
- Prototipado de agentes de codigo en entorno aislado: la combinacion de contexto largo y alto throughput permite mantener trazas de repo extensas sin salir del equipo local.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K). Solo se han publicado mediciones de velocidad de decodificacion y de procesamiento de prompts con el modelo objetivo NemoChonk (2,60 bpw, cuantizacion de turboderp) sobre una RX 9070 XT y un Ryzen 7 9700X, cache Q4, dos ranuras, 400 de 512 expertos en RAM, con una ejecucion por configuracion, decodificacion voraz y solo texto:

| Contexto | Coding, low effort | Coding, direct answer | Prompt casi completo | Codigos recordados |
|---|---:|---:|---:|---:|
| 512k, tarjeta libre | 107,7 tok/s | 138,0 tok/s | 497.028 tokens a 3.554 tok/s | 3/3 |
| 256k, 2 GiB de VRAM ocupados por otro proceso | 104,2 tok/s | 117,2 tok/s | 250.907 tokens a 3.827 tok/s | 3/3 |

Sin el perfil de colocacion de expertos, las respuestas directas rondaban los 105 tok/s en ambas configuraciones. El codigo generado no fue evaluado. La RAM de sistema libre llego a bajar a unos 2 GiB durante las pruebas.

## Requisitos de hardware

- El borrador EXL3 de 4,0 bpw ocupa 0,5 GB en disco (483.248.686 bytes el archivo safetensors), por lo que cabe holgadamente en cualquier GPU con exllamav3: bastan unos cientos de MB de VRAM adicionales sobre el modelo objetivo.
- La VRAM dominante la consume NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos): el autor lo ejecuta en una AMD RX 9070 XT de 16 GB con 32 GB de RAM de sistema, dejando parte de los expertos en memoria del sistema (400 de 512 expertos por capa en RAM).
- GPU recomendadas: RX 9070 XT (unico hardware probado y documentado), con soporte de exllamav3; no hay datos publicados para A100, H100 ni RTX 4090 con este borrador concreto.
- Despliegue: ExLlamaV3 y TabbyAPI. Requiere la version parcheada de RDNA4 Lab de ExLlamaV3 (commit `43705b78`) y TabbyAPI `e0a192d`, segun el autor.
- Configuracion recomendada en TabbyAPI: `draft_mode: model`, `draft_cache_mode: Q4`, `draft_num_tokens: 15`, `dynamic_draft: true`, `draft_confidence: 0.35`, `draft_max_rows: 16`.
- Latencia y throughput: ver la tabla de benchmarks; la ganancia frente a la decodificacion sin borrador no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| parth-thakre/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-EXL3-4.0bpw (este) | 241.613.056 | no disponible | EXL3 4,0 bpw | safetensors (exllamav3) | Mistral 5 Ecosystem Open-Weight License | Hub, 0 descargas |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible (1,12 GB en BF16) | no disponible | BF16 | safetensors | igual que el objetivo | Hub (modelo base) |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 | no disponible (2,60 bpw del objetivo) | no disponible | EXL3 2,60 bpw | safetensors (exllamav3) | licencia del objetivo | Hub (modelo objetivo cuantizado utilizado en las pruebas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | BF16 y cuantizaciones | safetensors | Mistral 5 Ecosystem Open-Weight License | Hub (modelo objetivo) |

No se dispone de modelos borrador comparables (por ejemplo, borradores EAGLE o Medusa para NemoChonk) con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no funciona por si solo: solo sirve como borrador para NemoChonk-Nano-95B-A7B-Preview en ExLlamaV3/TabbyAPI.
- El mapeo de capas (`tap_mode: block_readout` con `target_layer_ids` 2, 11, 21, 31 y 39) se derivo del patron de capas del objetivo y no se ha comprobado paridad numerica con el codigo de entrenamiento original; puede reducir la tasa de aceptacion de tokens en funcion del modelo objetivo utilizado.
- Solo se ha probado con la version parcheada de ExLlamaV3 de RDNA4 Lab (`43705b78`) y TabbyAPI `e0a192d`; otras versiones pueden no funcionar o hacerlo con peor rendimiento.
- Las mediciones corresponden a una ejecucion por configuracion, decodificacion voraz y solo texto, y el codigo generado no fue evaluado; no hay datos de calidad frente a benchmarks.
- Requiere mucha RAM de sistema cuando hay que colocar expertos fuera de la GPU: en las pruebas la RAM libre bajo a unos 2 GiB, con riesgo de paginacion bajo carga concurrente.
- La licencia es la Mistral 5 Ecosystem Open-Weight License (categoria "other"), no una licencia pura de codigo abierto; conviene revisar sus clausulas antes de uso comercial.
- No hay informacion sobre sesgos, idiomas del borrador ni riesgo de alucinacion propio; el comportamiento hereda las limitaciones del modelo objetivo.
- Repositorio muy reciente (30 de diciembre de 2026) con cero descargas y cero valoraciones; no hay evidencia de uso extendido por terceros.

## Enlaces

- Modelo: https://huggingface.co/parth-thakre/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-EXL3-4.0bpw
- Modelo base: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion del objetivo usada en las pruebas: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- RDNA4 Lab: https://github.com/parth-thakre/rdna4-lab
