# staccs/qwencoin-super

## Resumen

Qwencoin Super es un "bundle" o ficha agregada publicada por el usuario staccs que recopila en un solo lugar una pila de artefactos derivados de la familia Qwen: un Qwen3.8-27B ternario cuantizado y "abliterated", un Qwen3.8-27B canónico con la pila Qwencoin, un checkpoint Qwen3.5-0.8B fusionado, un adaptador LoRA de rango 16 sobre capas de atención lineal y un kernel denominado Leanify/1, junto con un router y un registro de "expert pools". No es un modelo entrenado desde cero: es un índice que documenta cómo se encadenan esas piezas (Qwencoinification, Leanify, cuantización ternaria GGUF y pools de expertos).

El problema que aborda es la distribución y el versionado reproducible de derivados de pesos (circuitos, parches de loader, recetas de inyección deterministas) sobre modelos de la familia Qwen, con verificación mediante hashes SHA-256 y pruebas UAT declaradas por el autor. Su relevancia es limitada y experimental: el propio autor indica que los repositorios son "open bake" y que las pruebas de conformidad `forward-reads-circuit` aún fallan, de modo que los tensores de circuito son sidecars ignorados por el loader en el GGUF inyectado.

Los datos disponibles son escasos: no se publican parámetros activos, idiomas soportados, benchmarks ni detalles del dataset de entrenamiento. La licencia declarada es Apache 2.0. Creado el 16 de diciembre de 2026 y actualizado el 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (Qwen3.8-27B y Qwen3.5-0.8B como modelos base); se mencionan capas de atención lineal en el adaptador LoRA |
| Parametros totales | 27B (artefactos Qwen3.8-27B) y 0,8B (artefacto Qwen3.5-0.8B); el bundle en sí no tiene parámetros propios |
| Parametros activos | No disponible (no se declara configuración MoE; se mencionan "expert-pools" como red de enrutado de adaptadores, no como MoE del modelo base) |
| Longitud de contexto | 262K tokens declarados para el artefacto Loyal-6GB-Qwencoin-GGUF; no disponible para el resto |
| Tipos de cuantizacion | Ternaria cuantizada en GGUF (PTQ1_0 en el artefacto abliterated); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (artefactos cuantizados), safetensors presumiblemente para los checkpoints Qwen3.8-27B-Qwencoin y Qwen3.5-0.8B-qwencoin (no confirmado), LoRA en safetensors (1,2 MB) |

## Arquitectura y entrenamiento

El bundle no describe un entrenamiento propio. Los artefactos principales son derivados de Qwen3.8-27B: uno canónico con la pila Qwencoin (fuente de los shards de circuito `140d1f59…` y de Leanify `56f531b0…`) y otro "abliterated" construido sobre la cuantización ternaria PTQ1_0 de huihui-ai, con intervención en las capas 22 a 52. El término "abliterated" indica que se ha aplicado una técnica de eliminación de direcciones de rechazo en los pesos, aunque el bundle no documenta el método exacto ni el conjunto de datos utilizado.

La pila Qwencoin se compone de "circuitos" de 252 tensores y de Leanify de 242 tensores, más un GGUF con circuitos inyectados que incluye 164 hashes SHA-256 y 72 elementos QWork junto con un parche de loader. El adaptador LoRA es una SVD exacta de rango 16 sobre 18 tensores modificados `linear_attn.in_proj_a/b` del Qwen3.5-0.8B, con un tamaño de 1,2 MB; el propio autor advierte que es solo de atención y que las diferencias en MLP son cero en esta build. Leanify/1 se describe como un "warrant-shard kernel", no como una prueba de que el modelo no pudiera ya proponer la salida.

No hay información sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal más allá de la mención a capas `linear_attn` en el LoRA.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B (no verificados en esta ficha; no hay benchmarks publicados).
- Eliminación parcial de rechazos ("abliterated") en el artefacto Qwen3.8-27B-Ablit-Qwencoin-GGUF, orientada a reducir negativas del modelo.
- Cuantización ternaria en GGUF para reducir el peso en disco y en memoria (el artefacto Loyal se etiqueta como "6GB").
- Inyección de circuitos y parches de loader mediante receta determinista con verificación SHA-256.
- Adaptador LoRA de atención lineal (rango 16) para el Qwen3.5-0.8B, aplicable como experto convertido.
- Enrutado de expertos y reparto de confianza mediante el espacio Expert Pools Router (demo en Hugging Face Spaces).
- Registro de expertos con Merkle root y escaneo nativo de LoRA en el dataset `expert-pools-registry`.
- Soporte de tool calling, agentes, visión, audio o modo "thinking": no disponible / no declarado.

## Casos de uso

- Evaluación de cuantización ternaria en producción: el artefacto Loyal-6GB-Qwencoin-GGUF permite medir la pérdida de calidad de un Qwen3.8-27B ternario frente al modelo en precisión completa usando el fork de llama.cpp de PrismML-Eng. Es adecuado porque el autor publica una receta determinista de inyección y hashes verificables.
- Investigación sobre "abliteration": el artefacto Qwen3.8-27B-Ablit-Qwencoin-GGUF sirve para estudiar el efecto de eliminar direcciones de rechazo en las capas 22-52 sobre un modelo de 27B, comparando respuestas antes y después.
- Distribución reproducible de adaptadores: el LoRA de rango 16 (1,2 MB) sobre `linear_attn.in_proj_a/b` permite versionar y compartir un ajuste pequeño sin redistribuir el checkpoint completo de 0,8B.
- Enrutado de expertos en un entorno controlado: el Expert Pools Router (demo) puede usarse para probar el flujo "drift → bake/stack", la gestión de confianza y el reparto x402 entre expertos registrados.
- Auditoría de integridad de pesos: el manifiesto `super-manifest.json` y los 164 hashes SHA-256 del GGUF inyectado permiten verificar que un artefacto descargado coincide con la receta publicada.
- Prototipado con contexto largo: el artefacto Loyal declara 262K tokens de contexto, útil para experimentos de resumen de documentos extensos siempre que se valide que el contexto efectivo se mantiene tras la cuantización ternaria.
- Estudio de kernels de "warrant shard": Leanify-1-Kernel puede emplearse como material de investigación sobre verificación de shards, no como componente listo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente declara pruebas UAT internas: "UAT PASS AMD 7/7 + mac1 9/9" para Loyal-6GB-Qwencoin-GGUF y "UAT PASS 9/9" para el artefacto abliterated en el fork de llama.cpp de PrismML-Eng. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El artefacto Loyal se etiqueta como "6GB", lo que sugiere un peso en disco de unos 6 GB para el 27B ternario; la VRAM necesaria para inferencia con contexto largo (hasta 262K) sería muy superior por la caché KV, pero no se publica cifra.
- GPU recomendadas: no disponibles en la información proporcionada. El autor menciona validación en una máquina AMD (7/7) y en un Mac (9/9), sin especificar modelos de GPU.
- Cabe en GPU de consumo: presumiblemente sí para el 27B ternario de ~6 GB en GPUs con 8-12 GB de VRAM, siempre que se use el fork de llama.cpp de PrismML-Eng y se limite el contexto; no confirmado por el autor.
- Opciones de despliegue: fork de llama.cpp de PrismML-Eng (citado explícitamente), GGUF con parche de loader; vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/qwencoin-super | Bundle de artefactos sobre Qwen3.8-27B y Qwen3.5-0.8B | 262K (solo Loyal) | Apache 2.0 | HF, 0 descargas | Experimental, "open bake", sin benchmarks |
| Qwen3.8-27B (modelo base) | 27B | No disponible en esta ficha | Apache 2.0 (habitual en Qwen) | HF | Base sobre la que se construyen los derivados |
| huihui-ai PTQ1_0 ternario | 27B | No disponible | No disponible | HF | Origen de la cuantización usada por el artefacto abliterated |
| Qwen3.5-0.8B | 0,8B | No disponible | Apache 2.0 (habitual en Qwen) | HF | Base del LoRA de atención lineal |

La comparación cuantitativa de rendimiento no es posible porque no hay benchmarks publicados para el bundle ni cifras en la información disponible para los modelos base.

## Limitaciones y advertencias

- El autor declara explícitamente que los repositorios son "open bake" y que las tarjetas dicen "Not Qwencoin. Not Leanify." hasta que un forward estándar lea el circuito y pasen los JSON de conformidad; la prueba `forward-reads-circuit` aún falla.
- Los tensores de circuito son sidecars ignorados por el loader en el GGUF inyectado, por lo que el comportamiento efectivo del modelo puede no corresponder a la pila Qwencoin descrita.
- Leanify/1 es un "warrant shard", no una prueba de que el modelo no pudiera ya proponer la salida; no debe interpretarse como garantía de seguridad.
- El LoRA convertido es solo de atención: las diferencias en MLP son cero en esta build, por lo que el ajuste es parcial.
- No hay idiomas soportados declarados, ni benchmarks, ni información sobre sesgos o tasas de alucinación.
- Licencia Apache 2.0 declarada, pero el bundle agrega artefactos de terceros (huihui-ai, PrismML-Eng) cuyas condiciones no se detallan; conviene verificar cada artefacto por separado antes de uso comercial.
- Software experimental no auditado ("Not financial advice; experimental unaudited research software"), sin descargas ni validación comunitaria en el momento de la consulta.
- El contexto de 262K solo está declarado para un artefacto y no se ha verificado tras la cuantización ternaria.
- La eliminación de rechazos ("abliterated") puede aumentar la probabilidad de contenido sensible o no deseado en producción; requiere filtros adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/qwencoin-super
- Manifiesto: `super-manifest.json` en el repositorio del bundle
- Artifactos citados:
  - https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF
  - https://huggingface.co/staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF
  - https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
  - https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
  - https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora
  - https://huggingface.co/staccs/Leanify-1-Kernel
  - https://huggingface.co/spaces/staccs/expert-pools-router
  - https://huggingface.co/datasets/staccs/expert-pools-registry
- Código: https://github.com/staccDOTsol/expert-pools · https://github.com/staccDOTsol/qwencoin · https://github.com/staccDOTsol/TensorFold
- Sitio del autor: https://fullstacc.fun · reproductor: https://fullstacc.fun/embed · stream: https://fullstacc.fun/stream
- Paper o blog técnico: no disponible
