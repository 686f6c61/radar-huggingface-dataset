# staccs/Qwen3.5-0.8B-MoE-A0.6B-int4-mlx

## Resumen

Qwen3.5-0.8B-MoE-A0.6B-int4-mlx es una cuantizacion afin de 4 bits en formato MLX del modelo MoE `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, publicada por el usuario `staccs`. El modelo base es una variante de arquitectura Mixture-of-Experts de la familia Qwen3.5, con 24 capas (18 Gated DeltaNet y 6 de atencion completa), 28 expertos con top-14 y un vocabulario de 248.320 tokens con LM-head atada. El checkpoint cuantizado ocupa 450 MB en disco (423,5 MB de pesos) frente a los 1,41 GB del original en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de menos de 1.000 millones de parametros en Apple Silicon con velocidades de decodificacion muy superiores al BF16 (302,2 tok/s frente a 149,9 tok/s a 2048 tokens de contexto en un M5 Pro), a cambio de una perdida de calidad visible y documentada por el propio autor. El autor advierte explicitamente de que se trata de un modo "speed-first" y recomienda la variante int8 cuando la exactitud importa.

El modelo esta pensado para generacion de texto conversacional en ingles, con licencia Apache-2.0 y despliegue mediante la libreria FreeToken-metal sobre Metal. No dispone de descargas ni likes en el momento de la consulta, y el autor no lo ha evaluado frente al Qwen3.5-0.8B denso original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 24 capas (18 Gated DeltaNet + 6 de atencion completa), 28 expertos con top-14 |
| Parametros totales | No disponible de forma verificada (el autor no publica el recuento; el nombre indica 0,8B totales y 0,6B activos, dato no confirmado) |
| Parametros activos | No disponible de forma verificada (el nombre sugiere A0.6B) |
| Longitud de contexto | No disponible en la model card; se mencionan mediciones a 2048, 8192 y 32768 tokens, y un experimento con cache KV int8 a 64K |
| Tipos de cuantizacion | MLX affine int4, group size 64, `mode="affine"`; routers, gates, norms, convs e in_proj_a/b en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion completa, lo que da lugar a una arquitectura hibrida con estado lineal. Sobre esa columna vertebral se aplica un bloque MoE con 28 expertos y enrutamiento top-14. El vocabulario es de 248.320 tokens con LM-head atada (tied). El checkpoint cuantizado mantiene en BF16 los componentes pequenos y sensibles (routers, gates, norms, convoluciones y proyecciones in_proj_a/b), mientras que cuantiza embeddings/LM-head, expertos enrutados, proyecciones de atencion y GDN, y las proyecciones gate/up del experto compartido.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o similar. El autor tampoco documenta innovaciones de entrenamiento propias; la innovacion relevante de esta publicacion es la cuantizacion: kernels afines fusionados para decodificacion MoE (`quant-moe-kernel`, PR #29 de FreeToken-metal) y un cuantizador (`tools/quantize_checkpoint.py`, PR #27). El SHA-256 del checkpoint int4 publicado es identico byte a byte al usado en todas las mediciones de rendimiento, lo que permite reproducir los numeros.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation`.
- Razonamiento y matematicas basicas, aunque con deriva observable en int4: el autor reporta errores aritmeticos como `17 × 23 = 399` (el propio BF16 responde 389).
- Codigo: no hay evaluacion publicada; la cuantizacion int4 degrada la exactitud, por lo que no es adecuada para tareas que requieran precision literal.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento extendido. El modelo base es de texto.

## Casos de uso

- Prototipado rapido en portatiles Apple Silicon: cargar el checkpoint en MLX con FreeToken-metal y obtener 300 tok/s a 2048 tokens de contexto en un M5 Pro permite iterar sobre prompts y flujos conversacionales sin GPU dedicada.
- Generacion de texto de baja latencia en local: con 386,5 tok/s a 2048 tokens usando el kernel fusionado de MoE, es adecuado para autocompletado o respuestas cortas en aplicaciones de escritorio donde la velocidad prima sobre la exactitud.
- Servicio de chat con concurrencia moderada: el barrido del autor muestra 453,1 tok/s agregados a concurrencia 32 con prompts de ~890 tokens, lo que permite servir varias sesiones simultaneas en una sola maquina.
- Experimentacion con arquitecturas hibridas Gated DeltaNet + MoE: el checkpoint sirve para estudiar el comportamiento de capas lineales con estado y enrutamiento top-14 en un modelo pequeno y ejecutable en local.
- Evaluacion de tecnicas de cuantizacion: al publicarse junto a la variante int8 y a metricas de KL y coincidencia top-1 frente a BF16, es util como banco de pruebas para comparar esquemas de cuantizacion.
- Contexto largo con cache KV cuantizada: el experimento a 64K con KV int8 alcanza 195,7 tok/s, adecuado para tareas de resumen o recuperacion sobre documentos largos donde se acepta cierta perdida de fidelidad.
- No es adecuado para calculo exacto, contabilidad, generacion de codigo en produccion ni tareas que requieran respuestas literales verificables.

## Benchmarks y rendimiento

Calidad frente al BF16 de origen (20 prompts de siguiente token y 5 continuaciones greedy de 48 tokens):

| Metrica | int4 | int8 (referencia) |
|---|---:|---:|
| Coincidencia top-1 de siguiente token vs BF16 | 15 / 20 | 20 / 20 |
| Divergencia KL (bits) media / maxima | 0,2374 / 1,284 | 0,0114 / 0,066 |
| Continuaciones greedy de 48 tokens identicas | 0 / 5 | 2 / 5 |
| Prefijo comun medio | 6,6 / 48 tokens | 28,2 / 48 tokens |

Rendimiento de decodificacion (greedy, CommandGraph activado, MacBook Pro M5 Pro 24 GB con FreeToken-metal):

| Pesos | @2048 tok/s | @8192 tok/s | @32768 tok/s |
|---|---:|---:|---:|
| BF16 | 149,9 | 143,2 | 119,4 |
| int8 | 222,6 (+48,5 %) | 205,3 (+43,4 %) | 164,9 (+38,1 %) |
| int4 (este repo) | 302,2 (+101,6 %) | 267,3 (+86,7 %) | 202,8 (+69,8 %) |

Con el kernel fusionado de decodificacion MoE affine (`quant-moe-kernel`, PR #29): int4 alcanza 386,5 tok/s a 2048 y 337,7 tok/s a 8192 (+15,5 % y +13,4 % sobre la ruta previa). En un M3 Pro de 36 GB: 180,8 tok/s a 2048 y 162,6 tok/s a 8192 (BF16: 76,7 y 71,0).

Barrido de concurrencia en servidor acotado (M5 Pro, `--max-running-requests 32`, `--num-token 32768`, prompts de ~890 tokens): decodificacion agregada int4 de 209,9 / 273,9 / 328,5 / 397,8 / 426,6 / 453,1 tok/s a concurrencia 1/2/4/8/16/32. La ventaja frente a BF16 cae de 1,63x a concurrencia 1 hasta 1,02x a concurrencia 32. Un solo flujo por peticion: 341,2 tok/s en int4 frente a 169,5 en BF16.

Contexto largo con cache KV int8 a 64K (`feat/kv-quant`): int4 con KV int8 alcanza 195,7 tok/s (+28,5 % sobre la ruta automatica, 1,83x BF16), pero sigue siendo con perdida y no es la configuracion por defecto.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 423,5 MB de pesos cuantizados en un directorio de 450 MB; el BF16 de origen ocupa 1,41 GB.
- GPU recomendadas: Apple Silicon con Metal. El autor mide en M5 Pro de 24 GB y M3 Pro de 36 GB; no hay datos para GPUs NVIDIA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluso en configuraciones de 16 GB, dado el tamano del checkpoint.
- Opciones de despliegue: FreeToken-metal (`ftm serve --model-path ... --port 1934`), con la rama `quant-moe-kernel` que incluye los kernels afines. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; en M5 Pro, 302,2 tok/s a 2048 tokens con la ruta estandar y 386,5 tok/s con el kernel fusionado de MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MoE-A0.6B-int4-mlx (este) | 0,8B totales / 0,6B activos segun nombre, no verificado | No disponible (mediciones hasta 32768) | 302,2 tok/s @2048 en M5 Pro; calidad degradada (15/20 top-1) | Apache-2.0 | Hugging Face, libreria MLX |
| Qwen3.5-0.8B-MoE-A0.6B (BF16, base) | 0,8B / 0,6B segun nombre | No disponible | 149,9 tok/s @2048 en M5 Pro | Apache-2.0 | Hugging Face |
| Variante int8 del mismo checkpoint | 0,8B / 0,6B segun nombre | No disponible | 222,6 tok/s @2048; 20/20 top-1 | Apache-2.0 | Referenciada en la model card, no enlazada |
| Qwen3.5-0.8B denso original | No disponible | No disponible | No evaluado por el autor | No disponible | No disponible |

El autor indica explicitamente que no ha comparado el modelo con el Qwen3.5-0.8B denso original, por lo que no hay datos de rendimiento relativo frente a esa alternativa.

## Limitaciones y advertencias

- Perdida de calidad visible y documentada: solo 15 de 20 coincidencias top-1 frente a BF16, 0 de 5 continuaciones greedy identicas y un prefijo comun medio de 6,6 tokens sobre 48.
- El autor reporta errores concretos en pruebas de chat: aritmetica incorrecta (`17 × 23 = 399`), frases geograficas erroneas y colores primarios desordenados. No debe usarse donde la exactitud sea critica.
- Solo ingles; no hay soporte multilingue documentado.
- No hay evaluacion de sesgos, alucinacion ni seguridad. Al ser un modelo pequeno y cuantizado agresivamente, el riesgo de alucinacion es alto.
- La licencia Apache-2.0 permite uso comercial, pero el propio autor desaconseja int4 para produccion con requisitos de exactitud.
- Dependencia de una libreria especifica (FreeToken-metal) y de una rama concreta (`quant-moe-kernel`); no hay soporte documentado en otros runners.
- Las mediciones son de una sola maquina Apple Silicon y no se han validado en otras plataformas.
- El recuento de parametros no esta verificado; el nombre del modelo sugiere 0,8B totales y 0,6B activos, pero no se confirma en la model card.
- La cuantizacion int4 no es la opcion por defecto recomendada por el autor: para calidad casi sin perdida recomienda la variante int8.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-MoE-A0.6B-int4-mlx
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Repositorio FreeToken-metal: https://github.com/FlashML-org/FreeToken-metal
- Fork con la rama de cuantizacion: https://github.com/staccDOTsol/FreeToken-metal (rama `quant-moe-kernel`, PR #29; PR #27 anade el cuantizador)
