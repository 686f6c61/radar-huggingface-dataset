# Z841973620/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario Z841973620 y diseñado para acelerar la inferencia del modelo base Z841973620/Qwen4-35B-A3B-NVFP4. No es un modelo generativo autonomo: se trata de un adaptador de tipo `DFlash2DraftModel` de 5 capas causales con atención GQA que propone bloques de tokens candidatos, que luego son verificados por el modelo principal. El repositorio ocupa 1,3 GB y contiene 81 tensores BF16 en un unico archivo Safetensors con 395.158.784 parametros.

La relevancia de este tipo de artefacto radica en que la decodificación especulativa permite reducir la latencia de generación de modelos grandes (aqui el nombre sugiere un MoE de 35.000 millones de parametros totales con 3.000 millones activos, aunque el dato no está confirmado en la informacion disponible) sin modificar los pesos del modelo objetivo. El modelo se distribuye bajo licencia Apache 2.0, con integración declarada para vLLM, y su contexto maximo está configurado en 1M de posiciones aunque el motor de evaluacion lo limita a 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas causales con GQA (modelo borrador para decodificacion especulativa) |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | No aplica (modelo borrador denso de 5 capas) |
| Longitud de contexto | Configurado hasta 1M de posiciones; limite del motor de evaluacion 128K; ventana deslizante de 2048 tokens por capa |
| Tipos de cuantizacion | No disponible (pesos en BF16; el modelo base referenciado usa NVFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo unico, BF16) |

Datos adicionales de arquitectura: dimension oculta 2048, vocabulario de 248.320 tokens, 16 cabezas de consulta y 2 cabezas KV de 128 dimensiones cada una, `block_size=8` (1 token conocido mas 7 tokens borrador), selector de candidatos de rango 256 que reordena entre los Top-16 candidatos por posicion, capas de caracteristicas del modelo principal `[19, 23, 27, 31, 35]` tomadas de `block_input` antes de la atencion, y cache KV del borrador en BF16 con 5120 bytes por token cacheado.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2, compuesto por 5 capas transformer causales con atención GQA de ventana deslizante (2048 tokens). En cada paso de generacion, el borrador recibe caracteristicas intermedias extraidas de cinco capas del modelo principal (19, 23, 27, 31 y 35) y propone un bloque de 8 posiciones: 1 token de entrada conocido mas 7 tokens generados como borrador. Un selector de candidatos de rango 256 reordena las propuestas entre los Top-16 candidatos de cada posicion antes de la verificacion por parte del modelo objetivo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta el procedimiento de destilacion o ajuste que produce el borrador a partir del modelo base. La innovacion tecnica destacable es el mecanismo de verificacion en bloque con `block_size=8` y el selector de candidatos de rango 256, que reduce el numero de pasos de verificacion necesarios y, por tanto, la latencia efectiva del modelo principal.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa sobre el modelo base Qwen4-35B-A3B-NVFP4.
- Generacion de bloques de 8 tokens candidatos por paso (1 conocido + 7 borrador) con verificacion posterior por el modelo principal.
- Reordenacion de candidatos mediante un selector de rango 256 sobre los Top-16 por posicion.
- Integracion declarada con vLLM como motor de inferencia.
- Ventana de atencion deslizante de 2048 tokens por capa, adecuada para borradores de contexto corto.
- Soporte de contexto extendido: configuracion hasta 1M de posiciones, con limite de 128K en el motor de evaluacion.
- No es un modelo de proposito general: no se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues propias.

## Casos de uso

- Aceleracion de servidores vLLM en produccion: el borrador se carga junto al modelo base NVFP4 y reduce la latencia por token generado al proponer bloques de 8 tokens que el modelo principal verifica en un solo paso.
- Reduccion de costes de GPU en despliegues de alta concurrencia: al disminuir el numero de pasos de decodificacion, se incrementa el throughput efectivo del modelo principal sin cambiar sus pesos.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir la tasa de aceptacion de borradores en tareas de generacion de texto.
- Investigacion sobre destilacion de borradores: su arquitectura de 5 capas y el uso de caracteristicas intermedias de capas concretas del modelo principal permiten estudiar que capas aportan mas informacion al borrador.
- Despliegue en entornos con presupuesto de memoria ajustado: el borrador ocupa 1,3 GB en BF16, una fraccion pequena frente al modelo base, por lo que puede anadirse a infraestructuras existentes con sobrecoste de memoria reducido.
- Integracion en pipelines de generacion de codigo o texto largo: cuando la latencia de decodificacion es el cuello de botella, el borrador acelera la generacion manteniendo la calidad del modelo principal, que es quien valida cada token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,8 GB en BF16 (395 millones de parametros), mas la cache KV del borrador (5120 bytes por token cacheado en BF16).
- VRAM total del sistema: debe sumarse la del modelo base Qwen4-35B-A3B-NVFP4, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. El borrador es lo suficientemente pequeno para caber en cualquier GPU consumer moderna (RTX 3060 12 GB o superior) junto al modelo base, siempre que este ultimo quepa.
- Cabe en GPU consumer: si, el borrador por si solo; el conjunto con el modelo base depende de la cuantizacion NVFP4 del modelo principal.
- Opciones de despliegue: vLLM (libreria declarada en la model card). No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La ganancia depende de la tasa de aceptacion del borrador, que no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2 | 395 M (borrador) | 1M configurado / 128K motor | Borrador de decodificacion especulativa | Apache 2.0 | Hugging Face, 83 descargas |
| Qwen4-35B-A3B-NVFP4 (modelo base) | No disponible | No disponible | Modelo generativo cuantizado NVFP4 | No disponible | Hugging Face |
| Otros borradores de decodificacion especulativa | No disponible | No disponible | Borradores tipo EAGLE/Medusa | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas (tasas de aceptacion, speedup, latencia). La unica comparacion documentada es con su propio modelo base, del que este artefacto es un adaptador.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Z841973620/Qwen4-35B-A3B-NVFP4 para funcionar; no genera texto por si solo.
- La calidad de la aceleracion depende de la tasa de aceptacion del borrador, que no se documenta; en tareas muy alejadas de la distribucion de entrenamiento la ganancia puede ser nula o negativa.
- No se documentan datos de entrenamiento, sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la verificacion del modelo principal determina la salida final; cualquier token rechazado se regenera.
- El contexto maximo real esta limitado a 128K por el motor de evaluacion, pese a la configuracion de 1M.
- La ventana deslizante de 2048 tokens por capa limita la informacion que el borrador puede considerar en cada paso.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de pesos ni la VRAM del modelo base.
- El repositorio tiene muy poca traccion (83 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
