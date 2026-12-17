# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef for Tenstorrent Tensix es una version cuantizada del modelo Cloudflare/clef, empaquetada en tiles Tensix en formato block-floating-point (BFP) para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su objetivo es permitir que un modelo de clasificacion/decision de Cloudflare corra de forma nativa sobre hardware Tensix con cuantizacion agresiva a 4 y 8 bits por bloque.

El modelo base, Cloudflare/clef, es un modelo de clasificacion de texto (pipeline text-classification) orientado a tareas de decision y seleccion entre opciones, con soporte para ingles y coreano. La version de Xylolabs conserva esa funcion pero redistribuye los pesos en `bfp4-packed/`, con capas MLP en `bfloat4_b`, atencion y DeltaNet en `bfloat8_b` y el resto en `bf16`. El repositorio ocupa 23,4 GB y se distribuye bajo licencia Apache 2.0, igual que el modelo base.

Su relevancia actual es doble: por un lado ofrece una implementacion de inferencia en NPUs Tensix con metricas publicadas de rendimiento y consumo energetico (18,86 tok/s sostenidos y 4,116 J/tok en un chip Blackhole); por otro, documenta una metodologia de cuantizacion BFP con una divergencia media KL de 0,00939 frente a BF16, lo que resulta util como referencia para quien quiera portar modelos a hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base usa atencion y capas DeltaNet (arquitectura hibrida segun la nomenclatura de carpetas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16.384 tokens en las pruebas publicadas (rango evaluado de 152 a 16.384 tokens) |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP) y `bfloat8_b` (atencion y DeltaNet); resto en `bf16` |
| Idiomas soportados | Ingles y coreano (en, ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); safetensors como formato del repo; desempaquetable a BF16 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Cloudflare/clef ni sus datos de entrenamiento. Lo que si se deduce de la model card es que el modelo contiene capas de atencion y capas DeltaNet, lo que apunta a una arquitectura hibrida de atencion lineal/DeltaNet combinada con atencion estandar, y una MLP separada que es la parte cuantizada a 4 bits.

El proceso de cuantizacion es el elemento tecnico destacable: Xylolabs aplica block-floating-point con GPTQ sobre los pesos del modelo base, empaqueta los resultados en tiles Tensix y publica la divergencia resultante. La media de KL entre las distribuciones de opciones permitidas es de 0,00939 sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens). Ademas, la verificacion de fidelidad indica que la decodificacion greedy de 32 tokens coincide con transformers (32/32) y que la correlacion de Pearson por capa (PCC) es >= 0,999994. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto y tareas de decision: seleccion entre opciones permitidas, segun la evaluacion de distribuciones de opciones de la model card.
- Generacion de texto autoregresiva: la model card muestra un ejemplo de prompt ("What is the capital of France?") ejecutado con `tensix-runner`.
- Razonamiento en contextos largos: evaluado hasta 16.384 tokens.
- Multilingue limitado: ingles y coreano.
- Inferencia en hardware Tensix (Wormhole y Blackhole) mediante `tt-metal`/`ttnn`.
- Desempaquetado a BF16 para ejecucion en GPU/CPU con el resto de herramientas del ecosistema.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de documentos en produccion sobre NPU: el modelo puede desplegarse en un TT-QuietBox 2 para clasificar textos de hasta 16.384 tokens con un consumo de 77,6 W por chip, lo que lo hace adecuado para entornos con restricciones energeticas.
- Filtrado y enrutado de contenido: como modelo de decision, puede seleccionar entre opciones candidatas (categorias, etiquetas o respuestas) en pipelines de moderacion o triaje, aprovechando la evaluacion de distribuciones de opciones permitidas.
- Evaluacion de hardware alternativo: sirve como banco de pruebas para medir el rendimiento real de Tensix en cargas de inferencia de transformer, con metricas publicadas de prefill (972,41 tok/s en pp512) y decode (18,39 tok/s en tg128).
- Investigacion en cuantizacion BFP: el paquete incluye la metodologia y las herramientas (`tensix-bfp-gptq`) para reproducir la cuantizacion y comparar la divergencia KL frente a BF16, util para estudiar cuantizacion a 4 bits por bloque.
- Despliegue en entornos edge o de bajo consumo: con 4,116 J/tok y un limite de placa de 180 W, encaja en escenarios donde el consumo por token es un criterio de seleccion.
- Integracion en pipelines de investigacion sobre arquitecturas hibridas: al incluir capas DeltaNet y atencion, permite estudiar el comportamiento de modelos hibridos cuantizados en hardware no convencional.
- Validacion de portabilidad de modelos: el flujo de desempaquetado a BF16 permite comparar la salida del NPU con la de transformers y verificar fidelidad antes de pasar a produccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado sin MTP, `tensix-runner` ce67aea, `tensix-kernels` 02d7470, TT-NN 0.83.0):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| Prefill pp512 | 972,41 tok/s |
| Decode tg128 | 18,39 tok/s |
| Decode d4096 | 18,03 tok/s |
| Decode sostenido (tg) | 18,86 tok/s |
| Potencia | 77,6 W |
| Energia | 4,116 J/tok |
| KL media frente a BF16 | 0,00939 (44 registros, 55 preguntas) |
| Fidelidad greedy-32 | 32/32 coincidencias con transformers; PCC por capa >= 0,999994 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona un archivo `BENCHMARKS.md` con detalles completos y rivales, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- Inferencia nativa en NPU Tenstorrent Tensix: Wormhole y Blackhole. Las metricas publicadas corresponden a un chip Blackhole p300c (TT-QuietBox 2) con limite de placa de 180 W.
- Tamano del paquete empaquetado: 23,371 GB en `bfp4-packed/`. El desempaquetado a BF16 ocupara considerablemente mas, aunque no se indica la cifra exacta.
- VRAM para GPU: no disponible. El modelo esta pensado para Tensix; para ejecutarlo en GPU habria que desempaquetar a BF16 y usar el runtime del modelo base.
- GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 para Tensix; `tensix-bfp-gptq` para desempaquetar a BF16 y ejecutar con transformers.
- Latencia y throughput: prefill 972,41 tok/s (pp512), decode 18,39 tok/s (tg128), 18,03 tok/s (d4096), 18,86 tok/s sostenido, con 77,6 W y 4,116 J/tok en el hardware citado.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria. La model card menciona que `BENCHMARKS.md` incluye "rivals", pero esos datos no estan en la informacion proporcionada. Como referencia del propio proyecto, el unico punto de comparacion documentado es el modelo base Cloudflare/clef en BF16, frente al cual la version cuantizada presenta una KL media de 0,00939 y una coincidencia de 32/32 tokens en decodificacion greedy.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | No disponible | Hasta 16.384 tokens (evaluado) | Apache 2.0 | Tiles Tensix empaquetados, safetensors | Hugging Face |
| Cloudflare/clef (base) | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se documentan dos idiomas (ingles y coreano); el rendimiento en castellano u otros idiomas no esta evaluado.
- El modelo esta empaquetado especificamente para Tensix; no es directamente ejecutable en GPU o CPU sin desempaquetar a BF16.
- La evaluacion de fidelidad se limita a 32 tokens en decodificacion greedy y a 44 registros de evaluacion; no hay evaluacion extensa de calidad en tareas abiertas.
- No hay datos publicados de benchmarks academicos ni de sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de decision, la salida se restringe a opciones permitidas en el caso de uso documentado.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` y los scripts auxiliares se rigen por `CODE_LICENSE`.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo base podria tener limitaciones propias no reflejadas en esta ficha; conviene consultar la model card de Cloudflare/clef.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card, no incluido en la informacion proporcionada): ./BENCHMARKS.md
