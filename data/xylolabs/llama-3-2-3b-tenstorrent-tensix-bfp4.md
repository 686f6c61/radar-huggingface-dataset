# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una version cuantizada en bloque de punto flotante (block floating point) de meta-llama/Llama-3.2-3B, empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc. El modelo conserva la arquitectura y el comportamiento del Llama-3.2-3B original, pero reorganiza los pesos en formatos nativos del hardware Tensix (`bfloat4_b` y `bfloat8_b`) para su ejecucion directa sobre tt-metal/ttnn.

La relevancia de esta ficha radica en que es un ejemplo de cuantizacion especifica para hardware (hardware-aware quantization): en lugar de apuntar a GPUs convencionales, optimiza el almacenamiento y el calculo para NPUs Tensix. La variante BFP4 ocupa 2,383 GB empaquetada, frente a los 3,792 GB de la variante BFP8, con una divergencia media de KL respecto a BF16 de 0,0440 (BFP4) y 0,0009 (BFP8).

El modelo esta pensado para inferencia de generacion de texto en ingles y coreano, con soporte de tool calling y agentes heredado del Llama-3.2-3B base. No es un modelo nuevo: es un artefacto de despliegue que permite ejecutar Llama-3.2-3B en hardware Tenstorrent con un consumo medido de 81 W y 0,503 J/token en la configuracion BFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos empaquetados en tiles Tensix |
| Parametros totales | 3B (modelo base meta-llama/Llama-3.2-3B; recuento sin verificar en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Llama-3.2-3B base) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); atencion y MLP cuantizados, resto en `bf16` |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es una cuantizacion post-entrenamiento (PTQ) del Llama-3.2-3B de Meta. La arquitectura subyacente es un transformer decoder-only con atencion multi-cabeza agrupada (GQA) y las capas habituales de Llama 3.2 (RMSNorm, SwiGLU, RoPE). Sobre esa base, Xylolabs aplica una cuantizacion en bloque de punto flotante (block floating point) implementada en su herramienta tensix-bfp-gptq, que convierte las matrices de atencion y MLP a formatos `bfloat4_b` o `bfloat8_b` compatibles con el motor Tensix, manteniendo el resto de tensores en `bf16`.

El proceso de calibracion y empaquetado produce dos carpetas independientes, una por precision. La ficha del autor reporta la divergencia media de KL frente a BF16 como metrica de calidad: 0,0440 para BFP4 y 0,0009 para BFP8. Ademas, se verifica que la decodificacion greedy de 32 tokens coincide con transformers (32/32) y que la correlacion de Pearson por capa es >= 0,999979, lo que indica que la cuantizacion no degrada la fidelidad numerica de forma apreciable en esa prueba.

No se documentan en la informacion disponible detalles sobre el dataset de calibracion, el numero de tokens empleados ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo base Llama-3.2-3B fue entrenado por Meta con RLHF y datos multilingues, pero esos detalles no se reproducen en esta ficha.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano, heredada del Llama-3.2-3B base.
- Razonamiento y respuesta a preguntas de proposito general, con el nivel de capacidad propio de un modelo de 3B parametros.
- Generacion de codigo y matematicas basicas, limitada por el tamano del modelo base.
- Soporte de tool calling / function calling y uso en agentes multi-paso, segun las capacidades del Llama-3.2-3B original.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko); no se garantiza un rendimiento equivalente en castellano.
- Ejecucion nativa en NPUs Tenstorrent (Wormhole, Blackhole) mediante tt-metal/ttnn y tensix-runner.
- Dos niveles de precision seleccionables (BFP4 y BFP8) para equilibrar huella de memoria y fidelidad numerica.
- Desempaquetado a BF16 para inspeccion o reutilizacion fuera del hardware Tensix.

## Casos de uso

- Inferencia en NPUs Tenstorrent: el modelo esta empaquetado en tiles Tensix y se ejecuta con tensix-runner sobre Wormhole o Blackhole, lo que permite desplegar Llama-3.2-3B sin GPU convencional y con un consumo medido de 81 W en BFP4.
- Servidores de bajo consumo energetico: con 0,503 J/token en BFP4 y 0,667 J/token en BFP8, es adecuado para entornos donde la eficiencia energetica es critica, como edge computing o centros de datos con restricciones de potencia.
- Prototipado de cuantizacion hardware-aware: sirve como referencia para evaluar el impacto de BFP4 frente a BFP8 en calidad (KL 0,0440 vs 0,0009) y rendimiento (136,73 vs 90,25 tok/s en decode tg128).
- Asistentes conversacionales en ingles y coreano: el modelo puede gestionar conversaciones multi-turno con las capacidades del Llama-3.2-3B base, aunque la longitud de contexto no se detalla en la informacion disponible.
- Generacion de codigo en pipelines internos: al heredar el soporte de tool calling del Llama-3.2-3B, puede integrarse en flujos de autocompletado o asistencia a desarrolladores en entornos con hardware Tenstorrent.
- Investigacion en formatos block floating point: el repositorio incluye herramientas de desempaquetado (tensix-bfp-gptq) que permiten estudiar la reconstruccion a BF16 y comparar fidelidad numerica.
- Evaluacion de despliegue en Blackhole p300c: con 4.354,96 tok/s en prefill pp512 y 136,73 tok/s en decode tg128 (BFP4, batch 1), es util para dimensionar cargas de inferencia en TT-QuietBox 2.

## Benchmarks y rendimiento

Los datos de rendimiento disponibles corresponden a Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada simple (MTP desactivado), con tensix-runner `ce67aea`, tensix-kernels `02d7470` y TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| `bfp8-packed/` | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |

Metricas de calidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 2,383 | 0,0440 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 3,792 | 0,0009 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica verificacion de fidelidad reportada es que la decodificacion greedy de 32 tokens coincide con transformers (32/32) y que la correlacion de Pearson por capa es >= 0,999979.

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; el modelo esta disenado para NPUs Tenstorrent. El tamano empaquetado es de 2,383 GB (BFP4) y 3,792 GB (BFP8), lo que orienta la huella de memoria en el dispositivo.
- GPU recomendadas: no disponible; el artefacto no esta pensado para GPUs, sino para aceleradores Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU consumer: no disponible; el formato empaquetado en tiles Tensix no es directamente ejecutable en GPUs. Para GPUs habria que desempaquetar a BF16 con tensix-bfp-gptq, lo que requeriria aproximadamente el tamano del modelo base en BF16.
- Opciones de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con tensix-kernels y TT-NN 0.83.0 sobre tt-metal. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: en Blackhole p300c (limite de placa 180 W), batch 1, BFP4 alcanza 4.354,96 tok/s en prefill pp512 y 136,73 tok/s en decode tg128; BFP8 alcanza 3.437,27 tok/s en prefill y 90,25 tok/s en decode. El decode sostenido es de 161,29 tok/s (BFP4) y 112,12 tok/s (BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix-BFP4 (este) | 3B | No disponible | BFP4/BFP8 empaquetado Tensix | Llama 3.2 Community License | Hugging Face, 98 descargas |
| meta-llama/Llama-3.2-3B | 3B | No disponible en la informacion | BF16 | Llama 3.2 Community License | Hugging Face (oficial Meta) |
| Variante BFP8 del mismo repo | 3B | No disponible | BFP8 empaquetado Tensix | Llama 3.2 Community License | Hugging Face |
| Otros modelos de 3B (p. ej. Qwen2.5-3B) | 3B | No disponible en la informacion | BF16/GGUF/AWQ | Variable | Hugging Face |

La comparativa directa con modelos de 3B de otros fabricantes no esta documentada en la informacion proporcionada. La diferencia principal frente al Llama-3.2-3B original es el formato de pesos (tiles Tensix BFP4/BFP8 frente a BF16) y el hardware objetivo (NPU Tenstorrent frente a GPU). Frente a la variante BFP8 del mismo repositorio, la BFP4 reduce el tamano de 3,792 GB a 2,383 GB y aumenta el throughput (136,73 vs 90,25 tok/s en decode tg128), a costa de una mayor divergencia KL (0,0440 vs 0,0009).

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del Llama-3.2-3B base; no se documentan analisis de sesgo especificos para esta cuantizacion.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B parametros; la cuantizacion BFP4 introduce ademas una divergencia KL de 0,0440 frente a BF16, lo que puede amplificar errores en tareas sensibles.
- Limitaciones de contexto o idioma: solo se declaran ingles y coreano; no se garantiza rendimiento en castellano. La longitud de contexto no se detalla en la informacion disponible.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy; el uso comercial esta sujeto a los terminos de Meta, incluidos requisitos de atribucion ("Built with Llama") y restricciones de la politica de uso aceptable.
- Caveat de hardware: el modelo solo es ejecutable de forma nativa en NPUs Tenstorrent; fuera de ese hardware requiere desempaquetado a BF16, lo que anula la ventaja de compresion.
- Caveat de precision: BFP4 reduce el tamano pero aumenta la divergencia numerica; para aplicaciones que requieran alta fidelidad se recomienda BFP8 (KL 0,0009).
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Recuento de parametros sin verificar en el repositorio; no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- Baja adopcion: 98 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
