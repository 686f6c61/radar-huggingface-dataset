# WaveCut/DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all

## Resumen

Adaptador LoRA de 2,55 MB publicado por WaveCut para los modelos DeepSeek-V4.1-Flash-1214 cuantizados a GGUF en formato propietario NInfer-all. Su funcion es aplicar una edicion de comportamiento "uncensored" (eliminacion o atenuacion de rechazos en la generacion) sobre el modelo base, con la particularidad de que puede activarse o desactivarse por peticion mediante la API HTTP del motor NInfer-all, sin recargar los pesos.

El adaptador no es un modelo autonimo: requiere un modelo base compatible con la geometria de capas y proyecciones de DeepSeek-V4.1-Flash-1214 (por ejemplo, las variantes IQ2_XXS o IQ1_M del autor) y una tabla Engram separada, ambos descargados aparte. La edicion 1214 opera con dos direcciones con intensidades independientes sobre la salida de atencion de los bloques 0 a 31 y sobre la salida del experto compartido de los bloques 10 a 39, dejando intactos los expertos enrutados.

Su relevancia es de nicho: sirve para experimentar con control de comportamiento a nivel de peticion en un motor de inferencia concreto, pero la dependencia de NInfer-all, la ausencia de evaluaciones publicadas y el hecho de tratarse de un adaptador de evolucion reciente (creado el 21 de diciembre de 2026) lo convierten en una pieza de investigacion mas que en una opcion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (GGUF) sobre un modelo base tipo transformer con expertos enrutados y expertos compartidos (MoE) |
| Parametros totales | No disponible para el adaptador; el modelo base no declara el dato en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el adaptador; el ejemplo de la model card emplea 65.536 tokens con el modelo base |
| Tipos de cuantizacion | No disponible para el adaptador (pesa 2,55 MB). Los bases compatibles citados usan IQ2_XXS e IQ1_M; la tabla Engram, IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos del adaptador); el modelo base usa el formato propietario `.ninfer` |

## Arquitectura y entrenamiento

El adaptador es un LoRA convertido a GGUF mediante el conversor de NInfer-all a partir del archivo `edit.safetensors` publicado por OpenUncensored en `DeepSeek-V4.1-Flash-1214-Uncensored`. La edicion 1214 se define con dos direcciones de edicion con intensidades independientes aplicadas a la salida de atencion de los bloques 0 a 31 y a la salida del experto compartido de los bloques 10 a 39; los expertos enrutados no se modifican. El motor NInfer-all aplica la proyeccion sobre las salidas del modelo en tiempo de inferencia, de modo que el mismo archivo puede usarse sobre distintas cuantizaciones o fine-tunes con la misma geometria de capas y proyecciones, sin reconversion.

No se detalla en la informacion proporcionada el proceso de entrenamiento, el dataset empleado, el numero de tokens ni si hubo etapas de RLHF, DPO u otra optimizacion de preferencias. La model card tampoco incluye evaluaciones del efecto de la edicion sobre el comportamiento del modelo, y advierte explicitamente de que el efecto puede variar entre fine-tunes y de que no se han evaluado individualmente. Se recomienda partir de un modelo base sin una edicion previa para evitar aplicar la edicion dos veces, y usar el checkpoint 1214 con su tabla Engram correspondiente (la version anterior 1017 emplea una edicion distinta).

## Capacidades

- Modificacion del comportamiento de generacion del modelo base: aplica o atenua la edicion "uncensored" sobre las capas y expertos compartidos indicados.
- Control por peticion: la API del motor permite omitir el campo `lora` (aplica las intensidades de origen), enviar `"lora": []` (desactiva todos los adaptadores externos en esa peticion) o `"lora": [{"id": 0, "scale": 0.5}]` (aplica la mitad de la intensidad), y la siguiente peticion sin el campo recupera la edicion completa.
- Introspeccion y trazabilidad: `GET /lora-adapters` lista los adaptadores cargados y sus escalas de arranque; la cabecera HTTP `X-NInfer-LoRA` devuelve la lista activa, tambien en streaming.
- Reutilizacion entre cuantizaciones y fine-tunes con la misma geometria de capas y proyecciones.
- Todas las demas capacidades (generacion de texto, codigo, razonamiento, tool calling, agentes, capacidades multilingues) dependen del modelo base y no estan confirmadas en la informacion proporcionada.

## Casos de uso

- Analisis de robustez y seguridad: activar y desactivar la edicion por peticion permite comparar respuestas con y sin el adaptador sobre el mismo modelo, util en pruebas de red teaming y evaluacion de politicas de contenido.
- Investigacion sobre edicion de comportamiento en modelos MoE: con escalas parciales (`scale: 0.5`) se puede medir la respuesta del modelo a intensidades intermedias de la edicion sin recargar pesos.
- Despliegue de un unico GGUF con perfil conmutable: el motor puede servir un modelo bloqueado por defecto y aplicar la edicion solo en peticiones marcadas, evitando duplicar el almacenamiento de pesos.
- Pruebas A/B de comportamiento en entornos aislados: mediante dos peticiones consecutivas con y sin adaptador se obtiene una comparativa directa en la misma instancia.
- Compatibilidad con distintos fine-tunes: al no requerir reconversion, el adaptador se puede aplicar sobre variantes del mismo base para estudiar si el efecto se conserva entre cuantizaciones (IQ2_XXS, IQ1_M).
- Integracion en pipelines internos con NInfer-all: la cabecera `X-NInfer-LoRA` permite registrar en logs que adaptador y escala estuvieron activos en cada generacion, tanto en peticiones normales como en streaming.
- Experimentacion con el documento Engram: servir el base con su tabla Engram separada en almacenamiento rapido y alternar la edicion segun el tipo de consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 2,55 MB en disco; no determina por si mismo los requisitos de VRAM.
- Los requisitos reales los fija el modelo base DeepSeek-V4.1-Flash-1214 en formato `.ninfer` (variantes IQ2_XXS e IQ1_M), cuyo peso exacto no esta en la informacion proporcionada. El recuento de parametros no viene verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El motor lee los expertos desde disco: la model card recomienda mantener tanto el modelo como la tabla Engram separada en almacenamiento local rapido.
- El motor de inferencia es NInfer-all 2026-12-21.6 o posterior, con builds para Linux y Windows, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta).
- No se indica compatibilidad con vLLM, llama.cpp u Ollama: el ejemplo de la model card usa 65.536 tokens de contexto con el borrador (drafting) desactivado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones cuantitativas de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Tipo | Tamano en disco | Contexto | Licencia | Motor | Evaluaciones publicadas |
|---|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all | Adaptador LoRA GGUF | 2,55 MB (solo adaptador) | No disponible (ejemplo con base: 65.536) | MIT | NInfer-all | No disponible |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | Modelo base cuantizado IQ2_XXS | No disponible | No disponible | MIT (segun el adaptador) | NInfer-all | No disponible |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | Modelo base cuantizado IQ1_M | No disponible | No disponible | No disponible | NInfer-all | No disponible |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all 2026-12-21.6 o superior; no se documenta uso con otros motores de inferencia.
- El adaptador no es autonomo: requiere el modelo base y la tabla Engram separada, y la model card recomienda usar el checkpoint 1214 con su Engram propio.
- El efecto de la edicion es variable entre fine-tunes y no ha sido evaluado individualmente; partir de un base ya editado puede aplicar la edicion dos veces.
- No hay benchmarks ni evaluacion cuantitativa del impacto de la edicion sobre calidad, seguridad o tasa de rechazos.
- El modelo base declara una ventana de contexto de 65.536 tokens en el ejemplo, pero el adaptador no documenta su propio comportamiento mas alla de esa referencia.
- Riesgo de alucinacion y sesgos del modelo base: no se han publicado analisis en la informacion disponible.
- La licencia declarada es MIT, pero el uso comercial del modelo base y de la edicion "uncensored" debe revisarse por separado, ya que pueden existir condiciones adicionales no reflejadas en la model card.
- El alcance del recuento de parametros del modelo base no esta verificado; no se deben inferir tamanos de pesos ni necesidades de VRAM a partir de el.
- El proyecto NInfer-all depende de financiacion personal segun la model card; la disponibilidad de builds y cupos de GPU a largo plazo no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all
- Modelo base IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Edicion original (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/blob/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409/edit.safetensors
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-21.6: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-21.6
- Conversor de NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openunc
- Contacto del autor: https://selit.ski/#contact
