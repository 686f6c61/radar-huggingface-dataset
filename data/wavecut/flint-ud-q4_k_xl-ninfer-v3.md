# WaveCut/Flint-UD-Q4_K_XL-NInfer-v3

## Resumen

Flint-UD-Q4_K_XL-NInfer-v3 es un artefacto de inferencia del modelo Flint de Recursive, un Mixture-of-Experts (MoE) de 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token, orientado a agentes de programacion. Lo publica WaveCut en formato propietario `.ninfer` v3, derivado del GGUF UD-Q4_K_XL de Unsloth, para el motor NInfer-all (rama `master` de iamwavecut/ninfer-all). No se re-cuantiza nada: cada matriz conserva los bloques ggml del GGUF original y el motor los multiplica in situ.

El modelo base, RecursiveSI/flint, es un transformer con 49 bloques (35 de ventana deslizante de 513 posiciones con RoPE y 14 de atencion completa sin codificacion posicional), 47 bloques MoE con 256 expertos enrutados (6 por token, puntuaciones sigmoideas renormalizadas) y un experto compartido de 1024 dimensiones por bloque. Los dos primeros bloques usan MLP denso SwiGLU de 6144. La tabla de tokens y la cabeza no atada suman 150.144 entradas.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de codigo con soporte de tool calling y razonamiento; por otro, ilustra un ecosistema de inferencia alternativo (NInfer) que requiere compilaciones especificas desde el commit `e1f2d961` en adelante. El archivo pesa 25.109.604.096 bytes (23,4 GiB) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 35 bloques de ventana deslizante (513 posiciones, RoPE) y 14 de atencion completa sin codificacion posicional; MLP denso SwiGLU en bloques 0 y 1 |
| Parametros totales | 39.800 millones |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | Hasta 65.536 tokens en servidor NInfer (ventana deslizante de 513 posiciones en 35 bloques) |
| Tipos de cuantizacion | Mezcla por bloque: Q8_0, Q5_K, Q4_K, IQ4_XS, IQ3_S, Q6_K y FP32 (router, normas, QK norms, attention sinks) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (un unico archivo de 23,4 GiB); origen GGUF UD-Q4_K_XL de Unsloth |

## Arquitectura y entrenamiento

El modelo base Flint emplea una arquitectura MoE con enrutamiento por experto: 256 expertos enrutados por bloque, de los que se activan 6 por token, con puntuaciones sigmoidales renormalizadas y un experto compartido adicional de 1024 dimensiones en cada bloque MoE. La atencion es hibrida: 35 de los 49 bloques usan ventana deslizante de 513 posiciones con RoPE, mientras que los 14 restantes aplican atencion completa sin codificacion posicional, lo que permite contexto largo con coste reducido en la mayoria de capas. Los bloques 0 y 1 son densos (SwiGLU de 6144), y la cabeza de salida no esta atada a la tabla de tokens (150.144 entradas).

El artefacto publicado por WaveCut no entrena nada: es una conversion del GGUF de Unsloth al formato `.ninfer` v3 mediante la receta `flint_gguf` del conversor de NInfer. Cada matriz conserva los bloques ggml byte a byte; el motor los multiplica en su formato original. La conversion tarda unos 35 segundos en un contenedor de 64 CPUs. El archivo contiene 589 objetos: 293 FP32, 159 Q8_0, 85 Q5_K, 43 IQ4_XS, 3 Q4_K, 1 Q6_K y 1 IQ3_S. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable del artefacto es la decodificacion especulativa por busqueda en contexto (`--lookup-ngram`), ya que Recursive no publica modelo draft. El motor tambien soporta reutilizacion de prefijo de prompt, canal de razonamiento separado, salida estructurada y residencia de expertos configurable (GPU, memoria host fijada o lectura desde el propio archivo).

## Capacidades

- Generacion de texto y razonamiento con canal de pensamiento separado (etiquetas think gestionadas por el motor).
- Programacion y agentes de codigo: el modelo esta disenado especificamente para tareas de coding agent.
- Tool calling en formato GLM-4.7, devuelto como tool calls compatibles con OpenAI.
- Salida estructurada y decisiones tipadas.
- Soporte de agentes y razonamiento multi-paso.
- Servidor compatible con APIs de OpenAI y Anthropic, con hasta 8 peticiones concurrentes y reutilizacion de prefijo.
- Decodificacion especulativa por busqueda en contexto (ngram lookup).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar y refactorizar codigo en conversaciones multi-turno con contexto de hasta 65.536 tokens, suficiente para incluir varios archivos y el historial de cambios. Su naturaleza MoE con 2.500 millones de parametros activos reduce el coste por token frente a un denso del mismo tamano.
- Agente autonomo de resolucion de incidencias: con tool calling compatible con OpenAI y razonamiento multi-paso, puede encadenar lectura de logs, consulta a APIs y aplicacion de parches dentro de un pipeline de CI/CD.
- Automatizacion de revision de codigo: la salida estructurada y las decisiones tipadas permiten integrar el modelo en un bot que clasifique hallazgos y devuelva comentarios en formato JSON validable.
- Backend de atencion a desarrolladores: el servidor NInfer expone APIs compatibles con OpenAI y Anthropic, con concurrencia de 4 peticiones sobre contextos de 64K, adecuado para un portal interno de soporte tecnico.
- Generacion de tests y documentacion: el contexto largo y el canal de razonamiento permiten analizar un modulo completo y producir casos de prueba o documentacion derivada del codigo.
- Despliegue en estaciones de trabajo con GPU de consumo: con `--expert-residency host`, el artefacto cabe en tarjetas de 16 o 24 GB manteniendo 1,9 GiB de pesos y dos bancos de capa de 624 MiB en GPU, lo que habilita prototipado local de agentes de codigo.
- Evaluacion comparativa de motores de inferencia: al conservar los bloques ggml sin recuantizar, sirve para medir el rendimiento de NInfer frente a llama.cpp u otros motores sobre el mismo GGUF de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM con todos los expertos en GPU: 23,4 GiB de pesos mas 0,7 GiB de espacio de trabajo; por secuencia, 28 KiB de claves y valores F16 por token (bloques de atencion completa) y 53 MiB de anillos de ventana deslizante. Aproximadamente 25,5 GiB para una secuencia de 32K tokens.
- GPU recomendadas con residencia completa: tarjetas de 32 o 48 GB (por ejemplo, A100 40/80 GB, H100, RTX A6000 48 GB).
- Modo `--expert-residency host`: mantiene 1,9 GiB de pesos, dos bancos de capa de 624 MiB y una cache de expertos frecuentes en GPU; apto para tarjetas de 16 o 24 GB (RTX 4090, RTX 4080, RTX A5000).
- Cabe en GPU de consumo: si, en configuracion con expertos en memoria host fijada.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`), con compilaciones desde el commit `e1f2d961` en adelante; las compilaciones estandar de NInfer rechazan este archivo y las anteriores a `e1f2d961` decodifican algunos prompts de forma incorrecta. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Flint-UD-Q4_K_XL-NInfer-v3 | 39,8B | ~2,5B | 65.536 tokens | Apache 2.0 | `.ninfer` v3 / NInfer-all |
| RecursiveSI/flint (base) | 39,8B | ~2,5B | No disponible | Apache 2.0 | Safetensors / transformers |
| unsloth/flint-GGUF (UD-Q4_K_XL) | 39,8B | ~2,5B | No disponible | Apache 2.0 | GGUF / llama.cpp y derivados |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria. La comparativa se limita a parametros, contexto, licencia y disponibilidad de formato.

## Limitaciones y advertencias

- Dependencia estricta del motor: solo funciona con NInfer-all desde el commit `e1f2d961`; las compilaciones estandar de NInfer rechazan el archivo y las anteriores producen decodificaciones erroneas en algunos prompts.
- Sin datos de benchmarks ni de idiomas soportados: no es posible evaluar su calidad objetiva ni su cobertura multilingue con la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- La ventana deslizante de 513 posiciones en 35 de los 49 bloques limita la atencion efectiva a largo plazo, aunque los 14 bloques de atencion completa mitigan parcialmente el efecto.
- La decodificacion especulativa por ngram lookup no sustituye a un modelo draft real; su ganancia depende del solapamiento entre prompt y salida.
- El autor del artefacto solicita patrocinio para costear las GPU de NInfer-all, lo que introduce un riesgo de mantenimiento a largo plazo del motor.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad practica depende de compilar y mantener NInfer-all.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/RecursiveSI/flint
- GGUF de origen: https://huggingface.co/unsloth/flint-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Guia de compilacion en Linux: https://github.com/iamwavecut/ninfer-all/blob/master/docs/build-linux.md
- Guia de compilacion en Windows: https://github.com/iamwavecut/ninfer-all/blob/master/docs/build-windows.md
- Contacto del autor para patrocinio: https://selit.ski/#contact
