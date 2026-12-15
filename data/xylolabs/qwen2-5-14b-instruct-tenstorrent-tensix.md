# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una conversión cuantizada y empaquetada en teselas (tiles) de Qwen/Qwen2.5-14B-Instruct, preparada específicamente para ejecutarse en aceleradores Tensix de Tenstorrent (Wormhole y Blackhole) mediante el runtime tensix-runner y las pilas tt-metal, ttNN y tt-forge. El modelo mantiene la arquitectura transformer densa del Qwen2.5-14B-Instruct original (14.000 millones de parámetros, ventana de contexto de 128.000 tokens según la especificación pública del modelo base) pero reorganiza los pesos en formatos de punto flotante por bloques (block floating point) propios del hardware Tensix: bfloat8_b y bfloat4_b.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un LLM de 14B en NPUs de Tenstorrent con cuantización selectiva por capas: el build BFP8 reduce el tamaño a 17,161 GB y el BFP4 a 13,764 GB, frente a los 27,8 GB del repositorio completo, con métricas de divergencia KL frente a BF16 de 0,00248 y 0,10044 respectivamente. El autor publica cifras de rendimiento reales en un chip Blackhole (TT-QuietBox 2): 2.624 tok/s de prefill y 18,0 tok/s de decodificación en batch 1.

Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., publicado bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B-Instruct), pesos empaquetados en teselas Tensix |
| Parametros totales | 14.000 millones (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (según especificación del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | Block floating point: bfloat8_b (BFP8) y bfloat4_b (BFP4), con capas residuales en bf16 |
| Idiomas soportados | Inglés (etiqueta oficial); el autor reporta evaluación KL también sobre texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (bfp8-packed/, bfp4-packed/); desempaquetables a safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ, del tipo GPTQ en punto flotante por bloques) del Qwen2.5-14B-Instruct. No se ha entrenado desde cero: se parte de los pesos BF16 del modelo base y se aplica una cuantización selectiva por módulos. En el build BFP4, las proyecciones gate y up del MLP usan bfloat4_b, mientras que la atención y la proyección down del MLP usan bfloat8_b, dejando el resto en bf16. En el build BFP8, atención y MLP completos usan bfloat8_b y el resto permanece en bf16. Los pesos se reorganizan en el formato de teselas nativo de Tensix para su ejecución directa en Wormhole y Blackhole.

La fidelidad de la cuantización se mide con divergencia KL frente a los pesos BF16 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00248 para BFP8 y 0,10044 para BFP4. El autor reporta además que 32 tokens generados con decodificación greedy en dispositivo coinciden con transformers sobre los mismos pesos (dentro de un paso de bfloat16) y que las capas 0, 24 y 47 coinciden con PCC >= 0,99995. No se documentan detalles de dataset de entrenamiento ni de RLHF/DPO porque no hubo entrenamiento adicional; esos datos pertenecen al modelo base Qwen2.5-14B-Instruct.

## Capacidades

- Generación de texto en inglés con el comportamiento instructivo heredado de Qwen2.5-14B-Instruct.
- Razonamiento, matemáticas y generación de código según las capacidades del modelo base (no verificadas específicamente en esta conversión).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad multilingüe del modelo base (Qwen2.5 cubre más de 29 idiomas), aunque la model card solo declara inglés y la evaluación KL incluye coreano.
- Ejecución en hardware Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempaquetado a rejilla BF16 safetensors para usar con Transformers o tt-transformers.
- No se documentan modo thinking, visión ni audio en esta ficha.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de un LLM de 14B en Wormhole o Blackhole usando tensix-runner, aprovechando el formato de teselas para evitar conversiones en tiempo de ejecución.
- Evaluación de cuantización BFP en hardware: comparar BFP8 y BFP4 frente a BF16 con las métricas KL publicadas para decidir el equilibrio entre tamaño (17,161 GB frente a 13,764 GB) y fidelidad (0,00248 frente a 0,10044).
- Servicio de generación de texto en inglés con contexto largo: el modelo base soporta hasta 128.000 tokens, útil para resúmenes de documentos extensos o análisis de repositorios.
- Prototipado de pipelines de agentes con tool calling: el modelo base Qwen2.5-14B-Instruct soporta function calling, por lo que puede integrarse en flujos multi-paso sobre el runtime Tensix.
- Investigación en eficiencia energética: el autor reporta 69,2 W de consumo en decodificación sobre un chip Blackhole, dato útil para estudios de coste por token en aceleradores no GPU.
- Conversión y validación de pesos: usar el flujo de desempaquetado (tensix_bfp.packed unpack) para inspeccionar los pesos en BF16 y validar la fidelidad frente al modelo original en Transformers.
- Benchmarking de prefill y decodificación: con 2.624 tok/s de prefill pp512 y 18,0 tok/s de decodificación tg128 en batch 1, sirve como referencia para comparar configuraciones de hardware Tensix.

## Benchmarks y rendimiento

| Metrica | BFP8 packed | BFP4 packed |
|---|---|---|
| Tamano (GB) | 17,161 | 13,764 |
| KL medio frente a BF16 | 0,00248 | 0,10044 |
| Prefill pp512 (tok/s) | 2.624 | no disponible |
| Primer token, prompt de 512 tokens (ms) | 195,1 | no disponible |
| Decode tg128 (tok/s) | 18,0 | no disponible |
| Decode a profundidad 4096 (tok/s) | 16,6 | no disponible |
| Consumo en decodificación (W) | 69,2 | no disponible |

Las cifras de rendimiento corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2), batch 1, decodificación simple sin MTP, decodificación trazada y relojes de fábrica; media de 3 ejecuciones con tensix-runner 5fd3503 sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). La evaluación KL cubre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: 17,161 GB para BFP8 packed y 13,764 GB para BFP4 packed, más overhead del runtime; el repositorio completo ocupa 27,8 GB.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPUs Tenstorrent Wormhole y Blackhole, no para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no, al menos no en el formato empaquetado Tensix; requeriría desempaquetado a BF16 (aproximadamente 28 GB) y una GPU con al menos 24-32 GB de VRAM para inferencia cuantizada adicional.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) sobre tt-metal, ttNN y tt-forge; desempaquetado a safetensors BF16 para Transformers o tt-transformers mediante tensix_bfp.packed unpack.
- Latencia y throughput: prefill pp512 de 2.624 tok/s, primer token en 195,1 ms con prompt de 512 tokens, decodificación de 18,0 tok/s en batch 1 y 16,6 tok/s a profundidad 4096, con 69,2 W de consumo, medidos en un chip Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (BFP8) | 14B | 128.000 | Tensix tiles, Wormhole/Blackhole | Apache 2.0 | Hugging Face, 105 descargas |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | 128.000 | safetensors, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (BFP4) | 14B | 128.000 | Tensix tiles, Wormhole/Blackhole | Apache 2.0 | Hugging Face |

La comparación relevante es entre el modelo base en BF16 y sus dos builds cuantizados para Tensix: el BFP8 reduce el peso a 17,161 GB con KL de 0,00248, mientras que el BFP4 baja a 13,764 GB con KL de 0,10044, un compromiso claro entre tamaño y fidelidad. No se dispone de datos de rendimiento de alternativas comparables en hardware Tensix en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para NPUs Tenstorrent Wormhole y Blackhole; no es ejecutable directamente en GPU o CPU sin desempaquetado previo.
- La cuantización BFP4 introduce una divergencia KL de 0,10044 frente a BF16, notablemente mayor que la del BFP8 (0,00248); puede degradar tareas sensibles a precisión.
- La model card solo declara inglés como idioma soportado, aunque la evaluación KL incluya coreano; el rendimiento multilingüe no está verificado.
- Riesgo de alucinación heredado del modelo base Qwen2.5-14B-Instruct, no cuantificado en esta ficha.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Requiere tensix-runner e4361257 o posterior y versiones concretas de tt-metal/ttNN (0.83.0 en las mediciones); la compatibilidad con versiones distintas no está garantizada.
- El número de descargas (105) y likes (0) indica una adopción muy limitada, con poca validación comunitaria.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
