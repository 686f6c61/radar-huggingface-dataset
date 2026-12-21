# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos de meta-llama/Llama-3.1-8B realizada por Xylolabs, empaquetada en tiles de Tensix con precisión block-floating-point (BFP) para su ejecución en NPUs de Tenstorrent (Wormhole y Blackhole). El repositorio no contiene un modelo nuevo: es una conversión de los pesos del Llama 3.1 de 8B a formatos nativos de la pila tt-metal/ttnn/tt-forge, con el objetivo de aprovechar el hardware de Tenstorrent en inferencia de texto.

Se publican dos carpetas: `bfp4-packed/` (atención y gate/up del MLP en `bfloat4_b`, down del MLP en `bfloat8_b`, resto en `bf16`, 6,985 GB empaquetados) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,535 GB). La variante BFP4 reporta una KL media de 0,03860 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, frente a 0,00095 de la variante BFP8.

Su relevancia es práctica: permite ejecutar Llama 3.1 8B sobre aceleradores Tensix con un runner específico (`tensix-runner`), ofreciendo métricas de throughput y eficiencia energética (J/tok) medidas en Blackhole p300c, y ofrece una ruta de desempaquetado a BF16 mediante `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, modelo base meta-llama/Llama-3.1-8B), pesos cuantizados en block-floating-point empaquetados en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y gate/up del MLP, `bfloat8_b` en down del MLP, `bf16` en el resto) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); se pueden desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B de Meta, un transformer decoder-only con atención por grupos (GQA) y ventana de contexto de 128.000 tokens según la documentación pública de Meta, aunque la model card de este repositorio no detalla esos datos. Xylolabs no entrena el modelo: aplica una cuantización post-entrenamiento con block-floating-point (BFP) y empaqueta los pesos en tiles Tensix con una precisión por carpeta. La cuantización BFP4 usa `bfloat4_b` para atención y para las proyecciones gate/up del MLP, `bfloat8_b` para down del MLP y `bf16` para el resto; la BFP8 usa `bfloat8_b` en atención y MLP.

La model card reporta métricas de calidad de cuantización (KL media) sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,03860 para BFP4 y 0,00095 para BFP8. También se indica que las ejecuciones greedy de 32 tokens en 1 chip, 2 chips y BFP4 en 4 chips coinciden con transformers (32/32, con PCC mínimo por capa >= 0,999978). No se documenta en la información proporcionada si hubo RLHF, DPO u otro ajuste posterior; el modelo base Llama 3.1 8B sí incorpora ajuste por instrucciones y preferencias según su documentación original.

## Capacidades

- Generación de texto en los ocho idiomas declarados: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.1 8B.
- Generación de código y matemáticas como capacidades del modelo base.
- Soporte de tool calling y function calling propio de Llama 3.1.
- Capacidad de agentes y razonamiento multi-paso, heredada del modelo base.
- Ejecución en NPUs Tenstorrent (Wormhole y Blackhole) mediante la pila tt-metal/ttnn/tt-forge y el runner `tensix-runner`.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para su uso fuera del hardware Tensix.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en NPUs Tenstorrent: desplegar Llama 3.1 8B en Blackhole p300c con BFP4 o BFP8 para obtener decodificación a 54-118 tokens/s según número de chips, con consumo medido de 79,8-236,7 W y 1,1-2,1 J/tok. Es adecuado cuando el objetivo es eficiencia energética por token en lugar de rendimiento bruto.
- Servicio de chat y asistencia en tiempo real: el modelo base responde a instrucciones multi-turno; con 57,48 tg128 en 1 chip Blackhole y 124,96 en 4 chips, la variante BFP4 sirve para aplicaciones interactivas con latencia aceptable en hardware Tensix.
- Procesamiento por lotes de prefill: con pp512 de 2.767,92 en 1 chip y 8.649,45 en 4 chips (BFP4), es adecuado para indexar o resumir documentos cortos en pipelines offline.
- Generación de código asistida: el modelo base Llama 3.1 8B soporta tool calling y generación de código; la cuantización BFP8 conserva mejor la fidelidad (KL 0,00095) y resulta preferible en tareas sensibles a errores sintácticos.
- Evaluación y prototipado de cuantización BFP: el repositorio incluye métricas KL, comparativas de rendimiento y scripts de desempaquetado, útil para investigadores que quieran medir el impacto de BFP4 frente a BFP8 en tareas concretas.
- Integración en pipelines con `tensix-runner`: el comando de ejecución permite incorporar el modelo a servicios locales sobre TT-QuietBox 2, con control de kernels y número de chips.
- Investigación multilingüe en ocho idiomas: útil para experimentos de generación en español, hindi o tailandés sobre hardware Tensix, aunque la calidad por idioma no está documentada en la model card.

## Benchmarks y rendimiento

La model card incluye métricas de rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| `bfp4-packed/` | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Métricas de fidelidad de cuantización:

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 6,985 | 0,03860 |
| `bfp8-packed/` | 9,535 | 0,00095 |

La KL cubre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. Las ejecuciones greedy de 32 tokens en 1 chip, 2 chips y BFP4 en 4 chips coinciden con transformers (32/32, PCC mínimo por capa >= 0,999978). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole; las métricas se han medido en Blackhole p300c y TT-QuietBox 2.
- VRAM/espacio de pesos: 6,985 GB empaquetados para BFP4 y 9,535 GB para BFP8; el tamaño del repo completo es de 14,4 GB. La VRAM exacta necesaria para inferencia no está disponible en la información proporcionada.
- GPU convencionales: el repositorio está empaquetado para Tensix; para ejecutarlo en GPU es necesario desempaquetar a BF16 con `tensix-bfp-gptq`, lo que implica pesos de mayor tamaño (no se especifica el tamaño resultante).
- No cabe en GPU de consumo sin desempaquetar y cuantizar de nuevo; no se documentan opciones para RTX 4090, A100 o H100 en la información disponible.
- Despliegue: `tensix-runner` sobre tt-metal/ttnn/tt-forge; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de la tabla de Blackhole (pp512, tg128, d4096, steady, W y J/tok) son la única referencia disponible; no hay datos para Wormhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4 | No disponible en la informacion (base Llama 3.1 8B) | No disponible en la informacion | KL 0,03860 (BFP4); 57,48 tg128 en 1 chip Blackhole | Llama 3.1 Community License | Hugging Face, 49 descargas |
| meta-llama/Llama-3.1-8B | 8B (modelo base) | 128.000 tokens segun documentacion de Meta | Referencia BF16; coincide con las ejecuciones greedy del modelo cuantizado | Llama 3.1 Community License | Hugging Face |
| Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP8 | No disponible en la informacion (misma base) | No disponible en la informacion | KL 0,00095; 54,05 tg128 en 1 chip Blackhole | Llama 3.1 Community License | Misma familia de repositorios |

No se dispone de datos de otros modelos cuantizados para Tensix en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL media 0,03860 frente a 0,00095 en BFP8); puede afectar a tareas sensibles a precisión como matemáticas o código.
- El repositorio está empaquetado para Tensix; no es directamente utilizable en GPU o CPU sin desempaquetar a BF16, lo que cambia el tamaño y las necesidades de memoria.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribución; debe revisarse el Aceptable Use Policy antes de producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- No se documentan sesgos específicos, tasas de alucinación ni evaluación por idioma; los riesgos heredados del modelo base Llama 3.1 8B aplican.
- El contexto máximo efectivo no está documentado en la model card; las métricas d4096 sugieren al menos 4.096 tokens evaluados, pero no confirman el límite real.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación propio de un modelo de 8B: no se han publicado evaluaciones de fidelidad factual en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
