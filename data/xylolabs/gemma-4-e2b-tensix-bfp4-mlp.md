# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

gemma-4-E2B-Tensix-BFP4-MLP es una cuantización del modelo base google/gemma-4-E2B realizada por Xylolabs, orientada específicamente a la ejecución sobre NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y el comportamiento del Gemma 4 E2B original, pero sustituye los pesos de las capas MLP por formato block floating point de 4 bits (bfloat4_b) y los de atención por bfloat8_b, dejando el resto en bf16. El resultado es un checkpoint de aproximadamente 5.525 millones de parámetros totales con un peso en disco de 18,8 GB en el repositorio.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un artefacto empaquetado para el stack tt-metal/ttnn de Tenstorrent, con carpetas separadas para pesos desempaquetados y empaquetados en tiles Tensix. El autor publica métricas de divergencia KL frente al modelo en BF16, lo que permite evaluar la pérdida de calidad de forma cuantitativa antes de desplegar.

El modelo es de tipo any-to-any según el pipeline declarado y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Está pensado para investigadores y desarrolladores que quieran ejecutar inferencia de un modelo Gemma 4 en hardware Tensix con requisitos de memoria reducidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), pesos cuantizados en block floating point para Tensix |
| Parámetros totales | 5.525.831.235 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); variantes BFP4 y BFP8 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B, un transformer de la familia Gemma 4. La intervención de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento con su herramienta tensix-bfp-gptq, que convierte las matrices de las capas MLP a bfloat4_b y las de atención a bfloat8_b, manteniendo el resto de tensores en bf16. Los pesos se almacenan en dos variantes por formato: una en disposición estándar (grid) y otra empaquetada como tiles Tensix, con valores idénticos salvo el signo del cero (-0.0 se carga como +0.0).

La evaluación de calidad se realiza mediante divergencia KL sobre 8.176 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. Los valores reportados son 0,03708 para BFP4 y 0,00151 para BFP8. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO en su construcción.

## Capacidades

- Generación de texto y continuación de texto: el modelo es la versión preentrenada, sin plantilla de chat, por lo que su uso principal es la continuación y el modelado de lenguaje.
- Procesamiento multimodal any-to-any según el pipeline declarado, aunque la model card no detalla qué modalidades concretas cubre más allá de la etiqueta.
- Ejecución sobre NPUs Tensix mediante ttnn, con soporte de layouts TILE_LAYOUT y memoria DRAM.
- Cuantización selectiva por capa: permite elegir BFP4 para MLP y BFP8 para atención de forma independiente.
- Verificación de pesos: incluye scripts pack_tensix.py y verify_grid.py para empaquetar y comprobar la integridad de los tensores.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un Gemma 4 en NPUs Wormhole o Blackhole usando las carpetas bfp4-packed/ o bfp8-packed/, que cargan directamente como tiles Tensix y reducen el peso en memoria frente a bf16.
- Investigación en cuantización: comparar el impacto de BFP4 y BFP8 sobre la calidad mediante las métricas KL publicadas, usando el modelo como caso de estudio reproducible.
- Prototipado de pipelines any-to-any: aprovechar la etiqueta de pipeline para experimentar con entradas y salidas multimodales en entornos de investigación.
- Validación de tooling tt-metal/ttnn: usar los scripts de empaquetado y verificación para comprobar la correctitud de conversiones de tensores en el stack de Tenstorrent.
- Evaluación de degradación por cuantización: medir la divergencia KL en inglés y coreano antes de adoptar BFP4 en producción, comparando con la referencia Q4_K_M.
- Docencia y experimentación con modelos de 5.500 millones de parámetros: el tamaño contenido y la licencia Apache 2.0 facilitan su uso en laboratorios y entornos académicos sobre hardware Tensix.

## Benchmarks y rendimiento

| Variante | Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b, atención bfloat8_b, resto bf16 | 6,778 | 0,03708 |
| Xylolabs BFP4 packed | Igual, en tiles Tensix | 8,585 | 0,03708 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b, resto bf16 | 7,556 | 0,00151 |
| Xylolabs BFP8 packed | Igual, en tiles Tensix | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo está pensado para NPUs Tensix; el peso en disco de las variantes empaquetadas va de 8,585 GB (BFP4) a 9,364 GB (BFP8).
- GPU recomendadas: no disponibles; el artefacto está orientado a Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no documentada; el modelo se distribuye para ttnn, no para CUDA.
- Opciones de despliegue: ttnn (tt-metal) y tensix-runner 1cd8d64 o posterior para las carpetas empaquetadas; la carga con transformers se ilustra en la model card, pero el destino principal es Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| gemma-4-E2B-Tensix-BFP4-MLP | 5.525 M | no disponible | BFP4/BFP8 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| google/gemma-4-E2B | no disponible | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| gemma-4-E2B-Tenstorrent-Tensix (BFP8) | 5.525 M | no disponible | BFP8 | Apache 2.0 | Tensix |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no está ajustado para instrucciones ni para diálogo directo.
- La cuantización BFP4 introduce una divergencia KL media de 0,03708, superior a la de BFP8 (0,00151); puede degradar tareas sensibles a la precisión numérica.
- Los idiomas soportados no están documentados; la evaluación KL solo cubre inglés y coreano.
- El modelo está atado al ecosistema Tensix: fuera de ttnn o tensix-runner su utilidad práctica es limitada.
- Los pesos empaquetados solo cargan con tensix-runner 1cd8d64 o posterior.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a un modelo de lenguaje preentrenado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base google/gemma-4-E2B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base: https://arxiv.org/abs/2607.02770
