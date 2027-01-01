# PollikLabs/PollikAI-1.3-Flash-0101-GGUF

## Resumen

PollikAI 1.3 Flash 0101 GGUF es la distribucion cuantizada en formato GGUF del modelo de chat en ingles PollikAI-1.3-Flash-0101, desarrollado por PollikLabs. Se trata de un modelo experimental de generacion de texto conversacional con 97.536.768 parametros (unos 97,5 millones) y una ventana de contexto de 1.024 tokens, orientado a ejecucion local en CPU y a escenarios de chat ligeros.

El modelo emplea una arquitectura derivada de transformer con modificaciones propias: MLP GELU de dos proyecciones, RoPE de mitades divididas y un pre-tokenizador personalizado. Estas variaciones implican que no sea compatible de forma garantizada con llama.cpp estandar, Ollama o LM Studio, y que requiera un build parcheado de llama.cpp denominado Pollik que acompana a la publicacion.

Es relevante para desarrolladores interesados en inferencia en dispositivos sin GPU, en modelos de bolsillo para prototipado conversacional y en el analisis de arquitecturas experimentales con cuantizacion GGUF. Su huella reducida (entre 63,3 MB y 195,7 MB segun la cuantizacion) permite distribuirlo y ejecutarlo en equipos x64 con AVX2, FMA y F16C. No obstante, su alcance es limitado: contexto corto, solo ingles, decodificacion greedy en el runner incluido y ausencia de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLP GELU de dos proyecciones, RoPE de mitades divididas y pre-tokenizador propio (denominada Pollik) |
| Parametros totales | 97.536.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16, Q8_0 (por defecto), Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (base en safetensors: PollikLabs/PollikAI-1.3-Flash-0101) |

## Arquitectura y entrenamiento

PollikAI 1.3 Flash 0101 es un modelo de ~97,5 millones de parametros basado en transformer, con un MLP GELU de dos proyecciones en lugar del MLP estandar, RoPE con particion en mitades y un pre-tokenizador especifico del proyecto. El modelo base se publica en PollikLabs/PollikAI-1.3-Flash-0101 y esta ficha GGUF es una conversion cuantizada del mismo, con ficheros independientes para cada formato.

No se han publicado en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La model card indica que el proceso de conversion se verifico comparando el token de mayor puntuacion frente al checkpoint FP32 original en cuatro posiciones de ocho prompts cortos, con entre 30 y 32 coincidencias sobre 32 segun el formato; este test de conversion no mide calidad de respuestas. La model card advierte ademas que el modelo base es experimental y que puede repetirse, inventar hechos u olvidar detalles.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Razonamiento basico y respuesta a preguntas cortas; la model card incluye el ejemplo "What is the capital of Poland?".
- Ejecucion local en CPU x64 sin Python, mediante el runner `pollik-gguf.exe` y `start.bat` incluidos.
- Soporte de chat interactivo con comandos `/reset` y `/exit` en el runner.
- Decodificacion greedy y limite de 128 tokens generados por respuesta en el runner incluido.
- Cuantizacion GGUF en cinco formatos (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) para ajustar huella de memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio, matematica avanzada ni multilingueismo fuera del ingles.

## Casos de uso

- Chat local en Windows sin GPU: el runner `pollik-gguf.exe` con el fichero Q8_0 (104,3 MB) permite conversaciones interactivas en equipos x64 con AVX2, FMA y F16C, sin instalacion de Python ni dependencias externas.
- Prototipado de interfaces conversacionales: con contexto de 1.024 tokens y respuestas limitadas a 128 tokens, encaja en demos y pruebas de concepto de asistentes de un solo tema.
- Evaluacion de cuantizaciones GGUF: la tabla comparativa del autor (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) y su verificacion frente a FP32 sirven para estudiar el impacto de la cuantizacion en modelos pequenos.
- Distribucion embebida y de bajo peso: los ficheros de 63,3 MB (Q4_K_M) a 195,7 MB (F16) permiten incluirlos en instaladores o paquetes ligeros.
- Educacion y experimentacion en arquitecturas: las modificaciones del MLP GELU de dos proyecciones, RoPE dividido y pre-tokenizador propio, junto con el parche `pollik.patch` para llama.cpp, permiten estudiar variantes arquitectonicas sobre una base de codigo conocida.
- Pruebas de pipelines en CPU: para entornos sin GPU donde se requiere un modelo de generacion de texto muy pequeno para validar flujos de inferencia, carga de GGUF y gestion de contexto corto.
- Benchmark de compatibilidad de herramientas: por su incompatibilidad garantizada con llama.cpp estandar, Ollama y LM Studio, puede usarse para comparar la portabilidad de arquitecturas personalizadas frente a modelos GGUF convencionales.
- Chat de reintento y pruebas de robustez: las advertencias explicitas del autor sobre invencion de hechos, repeticiones y olvido de detalles lo convierten en un caso de prueba para detectar estos fallos en sistemas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la verificacion de conversion frente al checkpoint FP32: coincidencias del token de mayor puntuacion sobre 32 comparaciones en cuatro posiciones de ocho prompts cortos:

| Formato | Tamano (MB) | Coincidencias (de 32) |
|---|---:|---:|
| F16 | 195,7 | 32 |
| Q8_0 (por defecto) | 104,3 | 31 |
| Q6_K | 80,6 | 31 |
| Q5_K_M | 71,7 | 30 |
| Q4_K_M | 63,3 | 31 |

Este test de conversion es reducido y no mide la calidad global de las respuestas.

## Requisitos de hardware

- VRAM: no aplica para el runner principal, que es de CPU; el modelo pesa entre 63,3 MB (Q4_K_M) y 195,7 MB (F16) en disco y en memoria, mas el overhead del runtime.
- CPU: x64 con AVX2, FMA y F16C (requisito explicito del runner de Windows).
- GPU recomendadas: no disponibles; no se documenta ruta GPU.
- Compatibilidad con GPU de consumo: no documentada para este build; la model card advierte de que la compatibilidad con llama.cpp estandar, Ollama y LM Studio no esta garantizada.
- Despliegue: runner `pollik-gguf.exe` con `start.bat` en Windows x64, o compilacion propia con CMake 3.20+ y compilador C++17 aplicando `pollik.patch` sobre llama.cpp en el commit `0fd7adf8e96a15903f4d77e452b23c9eddfe1151`.
- Latencia y throughput: no disponibles; el runner decodifica de forma greedy y limita las respuestas a 128 tokens.
- Otros motores (vLLM, TGI): no documentados ni garantizados para esta arquitectura.

## Comparativa con modelos similares

No hay datos de benchmarks ni referencias a modelos comparables en la informacion proporcionada. Los unicos datos estructurales disponibles para armar una comparativa parametros/contexto/licencia son los de esta ficha:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---:|---|---|---|
| PollikAI-1.3-Flash-0101 (GGUF) | 97.536.768 | 1.024 | Ingles | MIT | GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara que es un modelo experimental; puede inventar hechos (alucinacion), repetirse y olvidar detalles.
- Contexto muy limitado: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte documentado para castellano ni para otros idiomas.
- Requiere un build parcheado de llama.cpp (Pollik); la compatibilidad con llama.cpp estandar, Ollama y LM Studio no esta garantizada.
- El runner incluido usa decodificacion greedy y un limite de 128 tokens por respuesta, lo que restringe la diversidad y la longitud de salida.
- El runner requiere JPEG no; requiere CPU x64 con AVX2, FMA y F16C; no se documenta soporte GPU.
- No hay benchmarks publicados que respalden calidad; la verificacion de conversion no es una medida de rendimiento.
- En la comparativa de cuantizaciones, Q5_K_M obtiene 30/32 frente a 31-32 de los demas formatos; en un modelo tan pequeno estas diferencias deben considerarse antes de elegir formato.
- Licencia MIT para los pesos y el codigo del proyecto, con avisos de terceros (licencia de llama.cpp y WordNet) que deben revisarse antes de redistribuir.
- El ejecutable se distribuye como binario; la model card recomienda revisar el codigo incluido o compilarlo uno mismo antes de ejecutarlo.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-0101-GGUF
- Modelo base: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-0101
- llama.cpp (commit base indicado por el autor): https://github.com/ggml-org/llama.cpp.git
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
