# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un ajuste fino: los pesos conservan la funcionalidad del modelo original de Qwen, pero se han convertido a formatos de bloque en coma flotante (block floating point, BFP) que el hardware Tensix procesa de forma nativa a traves de la pila de software tt-metal, ttnn y tt-forge.

El modelo base Qwen3.5-4B-Base pertenece a la familia Qwen3.5 del equipo Qwen, presentada en febrero de 2026 bajo el lema "Towards Native Multimodal Agents". Segun los metadatos del repositorio, el checkpoint cuantizado contiene 5.295.564.288 parametros reales en safetensors y la pipeline declarada es image-text-to-text, lo que sugiere que el modelo base incorpora capacidades multimodales ademas de generacion de texto. La model card describe explicitamente la presencia de capas DeltaNet junto a atencion y MLP, lo que apunta a una arquitectura hibrida.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~4B parametros en aceleradores Tenstorrent con dos niveles de compresion (BFP4 y BFP8) y una degradacion de calidad medida y documentada mediante divergencia KL frente a BF16. Es un artefacto de despliegue para quien ya trabaja con hardware Tenstorrent, no una alternativa generalista a los pesos originales en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion, DeltaNet y MLP (segun la model card) |
| Parametros totales | 5.295.564.288 (~5,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en formato block floating point para Tensix; referencia Q4_K_M en llama.cpp |
| Idiomas soportados | no disponible (el conjunto de evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json) y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen3.5-4B-Base, cuya arquitectura, segun la propia model card del cuantizador, combina bloques de atencion, bloques DeltaNet y capas MLP. DeltaNet es una variante de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas; su presencia junto a atencion clasica indica un diseno hibrido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esta ficha solo cubre el proceso de cuantizacion.

El trabajo de Xylolabs consiste en una cuantizacion post-entrenamiento de tipo GPTQ adaptada a block floating point (repositorio tensix-bfp-gptq). Los pesos se agrupan en bloques con exponente compartido, que es el formato que las NPU Tensix manejan de forma nativa. En la variante bfp4 se cuantizan atencion, MLP y DeltaNet a bfloat4_b salvo las matrices a/b de DeltaNet, que quedan en bfloat8_b; el resto se mantiene en bf16/float32. En bfp8 se cuantizan atencion, DeltaNet y MLP a bfloat8_b. La calidad se valida con divergencia KL sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto autoregresiva: es un modelo base (pretrained), por lo que continua texto y no esta ajustado para seguir instrucciones.
- Capacidades multimodales heredadas del modelo base: la pipeline declarada es image-text-to-text, aunque la model card no detalla el alcance exacto de vision.
- Razonamiento y conocimiento general: heredados de Qwen3.5-4B-Base; no se documentan modos de pensamiento ni etiquetas think en este checkpoint.
- Tool calling / function calling: no disponible en la informacion proporcionada para el modelo base ni para el cuantizado.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Multilinguismo: el conjunto de validacion KL incluye ingles y coreano; el inventario completo de idiomas no esta disponible.
- Ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante ttnn, con round-trip verificado entre pesos empaquetados y tensores del dispositivo.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp8 en una NPU Wormhole o Blackhole para servir generacion de texto con pesos que el acelerador procesa de forma nativa, evitando conversiones en tiempo de ejecucion.
- Prototipado de pipelines multimodales en entornos de bajo consumo: usar el checkpoint como base para experimentos image-text-to-text sobre aceleradores Tensix, aprovechando la pipeline declarada del modelo base.
- Investigacion en cuantizacion BFP: comparar la degradacion de calidad entre bfp4 (KL media 0,03398) y bfp8 (KL media 0,00072) frente a BF16 y Q4_K_M para estudiar el impacto del block floating point en capas DeltaNet.
- Generacion de texto en lote para tareas de continuacion: al ser un modelo base, encaja en tareas de completado, generacion de resumenes extractivos o aumentacion de datos donde no se requiere seguir instrucciones.
- Evaluacion de infraestructura tt-metal/tt-forge: servir como carga de trabajo de referencia para medir throughput y latencia de la pila de software de Tenstorrent con un modelo de ~5,3 mil millones de parametros.
- Base para ajuste fino posterior: partir de los pesos cuantizados o del BF16 original para adaptar el modelo a dominios concretos antes de volver a empaquetar en BFP.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL frente a BF16, medida sobre 8.188 posiciones de ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 3,283 | 0,03398 |
| bfp8 | 5,065 | 0,00072 |
| BF16 (base) | 8,41 | 0 |
| Q4_K_M (llama.cpp) | 2,783 | 0,02929 |

El limite de aceptacion declarado es una KL media no superior a 1,5 veces la de Q4_K_M. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: el repo completo ocupa 17,7 GB, pero cada carpeta se descarga por separado; bfp8 pesa 5,065 GB y bfp4 3,283 GB empaquetados.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, a traves de ttnn con layout TILE_LAYOUT y DRAM_MEMORY_CONFIG.
- GPU consumer: el checkpoint esta pensado para Tensix; en GPU solo tendria sentido cargando los tensores como bfloat16 con transformers, lo que exigiria del orden de 10-11 GB de memoria para pesos mas activaciones, viable en tarjetas de 16 GB o mas.
- Opciones de despliegue: ttnn/tt-metal para Tensix; transformers con dtype bfloat16 para inspeccion o ejecucion en GPU; llama.cpp solo como referencia de cuantizacion Q4_K_M, no como formato del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 | ~5,3 mil millones | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Cuantizacion especifica para NPU Tenstorrent |
| Qwen/Qwen3.5-4B-Base (BF16) | ~5,3 mil millones | no disponible | safetensors BF16 | Apache 2.0 | Modelo original, sin cuantizar, 8,41 GB |
| Qwen3.5-4B-Base en Q4_K_M (llama.cpp) | ~5,3 mil millones | no disponible | GGUF Q4_K_M | Apache 2.0 | Referencia de cuantizacion de 4 bits, 2,783 GB, KL media 0,02929 |

No se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe esperarse que siga ordenes ni mantenga un formato conversacional fiable.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03398, superior a la de Q4_K_M (0,02929); para tareas sensibles a la precision conviene usar bfp8 (0,00072).
- La validacion de calidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- El checkpoint esta optimizado para hardware Tensix; ejecutarlo en GPU requiere cargarlo como bfloat16 y pierde la ventaja de compresion.
- No se documentan sesgos, riesgos de alucinacion especificos ni evaluaciones de seguridad para este cuantizado.
- Licencia Apache 2.0 heredada del modelo base, con cambios listados en NOTICE; los scripts pack_tensix.py y verify_grid.py son de Xylolabs bajo la misma licencia.
- El repositorio unifico BFP4 y BFP8 el 2026-11-27; versiones anteriores estaban en repos separados, lo que puede afectar a enlaces antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
