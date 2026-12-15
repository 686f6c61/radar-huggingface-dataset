# WaveCut/Flint-UD-Q4_K_XL-NInfer-v3

## Resumen

Flint-UD-Q4_K_XL-NInfer-v3 es un artefacto de inferencia en formato propietario `.ninfer` (version 3) creado por WaveCut a partir del modelo Flint de RecursiveSI, un modelo de mezcla de expertos (MoE) de 39.800 millones de parametros con aproximadamente 2.500 millones activos por token, disenado para agentes de programacion. El artefacto se deriva del GGUF UD-Q4_K_XL publicado por Unsloth y conserva los bloques ggml byte a byte, sin recuantizar.

El modelo base Flint esta orientado a tareas de codigo, razonamiento, uso de herramientas (tool calling) y flujos de agentes. Este artefacto concreto solo funciona con NInfer-all, un fork del motor NInfer mantenido por el propio autor, y no es compatible con NInfer estandar ni con otros motores de inferencia como llama.cpp o vLLM. El archivo ocupa 23,4 GiB y contiene 589 objetos en distintas cuantizaciones (FP32, Q8_0, Q5_K, IQ4_XS, Q4_K, Q6_K, IQ3_S).

La relevancia de esta ficha radica en que documenta un caso de empaquetado especializado: el modelo no se distribuye en safetensors ni GGUF estandar, sino en un formato de motor concreto con requisitos de version estrictos (commits especificos de NInfer-all), lo que condiciona por completo su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 49 bloques (35 de ventana deslizante de 513 posiciones con RoPE y 14 de atencion completa sin codificacion posicional) |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones (2,5B) por token |
| Longitud de contexto | No disponible de forma explicita; la ventana deslizante es de 513 posiciones en 35 de los 49 bloques |
| Tipos de cuantizacion | Mezcla por bloque: Q8_0, Q5_K, IQ4_XS, Q4_K, Q6_K, IQ3_S y FP32 para routers, normas y sinks |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (formato propietario de NInfer-all), derivado de GGUF UD-Q4_K_XL |

## Arquitectura y entrenamiento

Flint es un modelo MoE con 49 bloques transformer. Los bloques 0 y 1 contienen un MLP denso SwiGLU de 6144 dimensiones; los 47 bloques restantes son bloques MoE con 256 expertos enrutados, de los cuales se activan 6 por token mediante puntuaciones sigmoideas renormalizadas, mas un experto compartido de 1024 dimensiones. La atencion es hibrida: 35 bloques usan ventana deslizante de 513 posiciones con RoPE y 14 bloques usan atencion completa sin codificacion posicional. El modelo tiene una tabla de tokens de 150.144 entradas y cabeza de salida no atada (untied head).

El artefacto NInfer-v3 no recuantiza: cada matriz conserva los bloques ggml del GGUF original (Q8_0, Q5_K, IQ4_XS, Q4_K, Q6_K, IQ3_S) y el motor multiplica los bloques en su sitio. Los routers, normas, normas QK por cabeza y attention sinks se almacenan en FP32 (las filas BF16 del router se ensanchan de forma exacta). El tokenizador, la plantilla de chat y la configuracion de generacion provienen de `RecursiveSI/flint` en la revision `2a247be0`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con el razonamiento del modelo en un canal propio.
- Programacion y tareas de codigo, segun la orientacion declarada del modelo base.
- Tool calling: las llamadas a herramientas en formato GLM-4.7 se devuelven como llamadas OpenAI.
- Soporte de agentes y razonamiento multi-paso, con decisiones tipadas (typed decisions).
- Salida estructurada.
- Decodificacion especulativa por busqueda en contexto (context lookup).
- Reutilizacion de prefijo de prompt para entre 1 y 8 peticiones concurrentes.
- Los expertos enrutados pueden residir en GPU, en memoria host fijada (pinned) o leerse desde el propio archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta disenado para flujos de agente con tool calling y razonamiento multi-paso, y el motor devuelve las llamadas a herramientas como llamadas OpenAI, lo que facilita integrarlo en frameworks de agentes existentes.
- Asistentes de codigo integrados en IDE o CLI: con 2,5B parametros activos por token, la latencia por token es menor que la de un modelo denso de 39,8B, lo que lo hace adecuado para autocompletado y edicion asistida en tiempo interactivo.
- Pipelines de CI/CD con decisiones tipadas: la salida estructurada y las decisiones tipadas permiten que el modelo emita resultados parseables para automatizar revisiones o clasificaciones dentro de un pipeline.
- Servicio de inferencia multi-cliente: el soporte de 1 a 8 peticiones concurrentes con reutilizacion de prefijo de prompt encaja en un servidor que atiende varias sesiones de agente compartiendo contexto inicial.
- Despliegue con memoria limitada en GPU: al poder colocar los expertos enrutados en memoria host fijada o leerlos del archivo, el modelo puede ejecutarse en GPU con menos VRAM que la requerida para alojar los 39,8B completos.
- Generacion con salida estructurada para extraccion de datos: la combinacion de salida estructurada y razonamiento en canal separado permite tareas de extraccion y clasificacion con formato garantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El archivo `.ninfer` ocupa 23,4 GiB (25.109.604.096 bytes); esa es la referencia minima de almacenamiento.
- VRAM estimada para inferencia: no disponible de forma explicita. El diseno permite mantener los expertos enrutados en GPU, en memoria host fijada o leerlos del archivo, por lo que la VRAM necesaria depende de esa eleccion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base tiene 39,8B parametros totales, lo que sugiere que no cabe completo en GPU de consumo, aunque el reparto de expertos en host podria reducir el requisito.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estandar rechaza el archivo; se requiere un build desde el commit `e1f2d961` en adelante (los anteriores decodifican algunos prompts como basura). La familia Flint y los formatos `gguf_*` solo existen en esa linea, con Flint desde el commit `25fda583`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias

- Dependencia total de un motor no estandar: el artefacto solo funciona con NInfer-all, un fork mantenido por el autor del artefacto; NInfer estandar lo rechaza y no hay soporte en llama.cpp, vLLM, TGI ni Ollama.
- Requisito de version estricta: builds de NInfer-all anteriores al commit `e1f2d961` decodifican algunos prompts como basura.
- Sostenibilidad del proyecto: el autor declara que paga las GPU de NInfer-all de su bolsillo y busca patrocinadores a largo plazo, lo que supone un riesgo de continuidad para uso en produccion.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; no hay evaluaciones publicadas en la informacion proporcionada.
- Contexto: no se documenta una longitud de contexto global; solo la ventana deslizante de 513 posiciones en 35 de los 49 bloques.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del motor y de sus versiones concretas es una restriccion practica relevante.
- El artefacto se genero con una revision anterior de la receta de conversion; el autor indica que el conversor en `25fda583` produce una salida distinta.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-v3
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- GGUF de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
