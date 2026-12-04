# Xylolabs/Raon-1-mini-Tenstorrent-Tensix

## Resumen

Raon-1-mini-Tenstorrent-Tensix es una distribucion cuantizada del modelo base KRAFTON/Raon-1-mini, publicada por Xylolabs y optimizada especificamente para el hardware Tensix de Tenstorrent. El repositorio no contiene un modelo nuevo entrenado desde cero, sino pesos en safetensors BF16 cuyas matrices lineales cuantizadas se alinean de forma bit-exacta a la rejilla de block-floating-point de TT-NN (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`), de modo que el runtime de Tenstorrent los empaqueta sin perdida adicional de cuantizacion.

La relevancia de esta ficha es fundamentalmente de despliegue: permite ejecutar el modelo Raon-1-mini sobre aceleradores Tenstorrent (arquitectura Tensix) empleando el stack tt-metal y TT-NN, evitando la conversion en caliente y el error de redondeo que introduciria un empaquetado generico. La calibracion combina estimacion OBS basada en Hessiana con descenso por coordenadas para minimizar la divergencia respecto a los pesos BF16 originales.

El modelo base es de tipo text-generation y la distribucion hereda la licencia Apache 2.0. El tamano del repositorio es de 32,7 GB, con la carpeta `bfp4m/` ocupando 27,392 GB empaquetados. No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block-floating-point 4 bits), bfloat8_b (block-floating-point 8 bits), bf16 para normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas sobre rejilla TT-NN block-floating-point) |
| Tamano empaquetado | 27,392 GB (carpeta `bfp4m/`) |
| Repositorio total | 32,7 GB |
| Commit del modelo base | `0e4f53b9` |
| Hardware objetivo | Tenstorrent Tensix (tt-metal / TT-NN) |

## Arquitectura y entrenamiento

La distribucion no documenta la arquitectura interna del modelo base; la model card solo indica que se trata de KRAFTON/Raon-1-mini y que la relacion es de cuantizacion. La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion post-entrenamiento, no en el entrenamiento del modelo.

El esquema de precision es mixto y selectivo por capas: las matrices gate/up de la MLP y de los expertos en capas intermedias se cuantizan a `bfloat4_b`; las proyecciones `down_proj`, los expertos compartidos, la atencion y las primeras y ultimas cuatro capas se mantienen en `bfloat8_b`; y las normas y los embeddings permanecen en `bf16`. La calibracion emplea estimacion OBS con informacion de Hessiana combinada con descenso por coordenadas. El resultado reportado es una divergencia media KL frente a BF16 de 0,063145 y un Top-1 del 89,52% en la carpeta `bfp4m/`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, por lo que hereda las capacidades generativas del modelo base KRAFTON/Raon-1-mini.
- Inferencia en hardware Tenstorrent: los pesos se cargan directamente con TT-NN usando los tipos `ttnn.bfloat4_b` y `ttnn.bfloat8_b` sin recuantizacion adicional.
- Compatibilidad con transformers: la model card indica que las carpetas pueden cargarse tambien con la libreria `transformers`.
- Cuantizacion selectiva por capas: permite mantener capas sensibles (primeras y ultimas, atencion, normas) en mayor precision para preservar calidad.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4m/` con TT-NN para servir el modelo sobre hardware Tensix sin pasar por una conversion de cuantizacion en tiempo de carga, aprovechando que las matrices ya estan alineadas a la rejilla nativa.
- Evaluacion de calidad de cuantizacion: usar el par (modelo BF16 original, pesos `bfp4m/`) para medir el impacto de BFP4/BFP8 sobre tareas concretas partiendo de la KL media de 0,063 y el Top-1 del 89,52% como referencia.
- Servicio de generacion de texto en entornos con aceleradores Tenstorrent: integrar el modelo en un backend de text-generation para cargas de trabajo donde el hardware disponible es Tensix en lugar de GPU convencional.
- Investigacion en cuantizacion post-entrenamiento: reproducir el pipeline de tensix-bfp-gptq (OBS con Hessiana y descenso por coordenadas) sobre otros modelos para estudiar el compromiso precision-tamano.
- Prototipado con transformers: cargar los safetensors con `transformers` para validar prompts y comportamiento antes de pasar al runtime TT-NN en produccion.
- Benchmarking de hardware: comparar throughput y latencia de la misma carpeta `bfp4m/` entre TT-NN y una ejecucion de referencia en BF16 para cuantificar la ganancia del empaquetado nativo.
- Distribucion de modelos en infraestructura propia: al ser Apache 2.0, permite empaquetar y redistribuir los pesos cuantizados dentro de productos y servicios internos.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de la cuantizacion respecto a BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,063145 |
| Top-1 | 89,52% |
| Tamano empaquetado (`bfp4m/`) | 27,392 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; el destino es memoria del acelerador Tenstorrent. El peso empaquetado de la carpeta `bfp4m/` es de 27,392 GB.
- GPU recomendadas: no disponible; el hardware objetivo es Tenstorrent Tensix (tt-metal / TT-NN), no GPU CUDA.
- GPU de consumo: no disponible para el formato cuantizado; la carga con `transformers` requeriria memoria suficiente para los safetensors BF16, cuyo tamano total no se detalla.
- Opciones de despliegue: TT-NN (tipos `ttnn.bfloat4_b` / `ttnn.bfloat8_b`) mediante tensix-bfp-gptq y tensix-runner; `transformers` para carga directa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: la KL media de 0,063145 y el Top-1 del 89,52% implican una divergencia no nula respecto al modelo BF16 original.
- La distribucion esta pensada para hardware Tenstorrent; fuera de TT-NN el beneficio del formato block-floating-point se pierde y la carga con `transformers` puede requerir conversion.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible; deben consultarse en la model card de KRAFTON/Raon-1-mini.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base por si existieran terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Los pesos dependen del commit `0e4f53b9` del modelo base; cambios en el modelo original pueden invalidar la correspondencia bit-exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
