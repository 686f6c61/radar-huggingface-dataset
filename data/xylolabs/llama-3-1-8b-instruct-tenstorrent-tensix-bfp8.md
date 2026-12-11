# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantización del modelo meta-llama/Llama-3.1-8B-Instruct realizada por Xylolabs, específicamente optimizada para su ejecución en aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura y los pesos del Llama 3.1 8B Instruct original, pero los almacena en formatos de coma flotante por bloques (block-floating-point, BFP) propios del hardware Tensix: bfloat8_b y bfloat4_b. El objetivo es reducir la huella de memoria y aprovechar las unidades de cómputo matricial de las NPUs de Tenstorrent, que trabajan nativamente con estos formatos en lugar de los tipos estándar de PyTorch.

El modelo resuelve el problema de desplegar un LLM de 8.000 millones de parámetros en hardware no-GPU con memoria limitada, manteniendo una fidelidad numérica cercana al modelo en BF16. Xylolabs publica dos variantes de precisión: BFP8 (atención y MLP en bfloat8_b, resto en bf16) y BFP4 (gate/up del MLP en bfloat4_b, atención, down del MLP y LM head en bfloat8_b, resto en bf16), con métricas de divergencia KL frente al modelo BF16 de referencia.

Es relevante ahora porque Tenstorrent está desplegando aceleradores Tensix en estaciones de trabajo y servidores, y este tipo de cuantizaciones nativas permiten ejecutar Llama 3.1 8B Instruct en esos dispositivos sin recurrir a GPU. La licencia es la Llama 3.1 de Meta, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en formatos block-floating-point para Tensix |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16) y BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atencion/down/LM head, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/, bfp4-packed/, bfp8-packed/ con tiles Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only con atención por cabezas agrupadas (GQA), normalización RMSNorm y activación SwiGLU. El modelo base fue entrenado por Meta sobre un corpus multilingüe y posteriormente alineado con instrucciones; no se detalla en la información disponible el número exacto de tokens ni la composición del dataset de entrenamiento original.

La contribución de Xylolabs no es un reentrenamiento, sino una cuantización post-entrenamiento con formato BFP específico para Tensix. Se ofrecen cuatro carpetas: `bfp4/` y `bfp8/` en formato de rejilla estándar, y `bfp4-packed/` y `bfp8-packed/` con los mismos valores almacenados como tiles Tensix, cargables con tensix-runner. Los tamaños empaquetados son 7,146 GB (BFP4) y 9,517 GB (BFP8). La fidelidad se mide con divergencia KL frente al modelo BF16 sobre 16.056 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat: 0,02282 para BFP4 y 0,00085 para BFP8, con un límite de referencia de 1,5 veces el Q4_K_M. La ejecución en Tensix requiere tt-metal v0.81.1 y la opción `--use_hf_rope` en tt-transformers.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Llama 3.1 8B Instruct.
- Generación de código y resolución de problemas matemáticos propios del modelo base.
- Soporte de tool calling y function calling según las capacidades del modelo base (no se detalla en la información proporcionada).
- Capacidades multilingües en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución en NPUs Tenstorrent Tensix mediante ttnn/tt-metal y tt-forge.
- Carga estándar en transformers con `dtype="bfloat16"` y `device_map="auto"` para inspección o ejecución en GPU/CPU.
- Formatos empaquetados para carga directa en tensix-runner.

## Casos de uso

- Despliegue de un LLM de 8B en aceleradores Tenstorrent Tensix: el modelo está cuantizado en bfloat8_b y bfloat4_b, formatos nativos de las unidades matriciales Tensix, lo que permite ejecutarlo en NPUs sin GPU y con huellas de 7,1 GB (BFP4) o 9,5 GB (BFP8).
- Inferencia de bajo consumo en estaciones de trabajo con Tensix: al almacenar pesos en BFP, se reduce el ancho de banda de memoria frente a BF16, adecuado para escenarios donde la energía y la memoria son limitadas.
- Evaluación de fidelidad de cuantización: los valores de divergencia KL (0,00085 en BFP8, 0,02282 en BFP4) permiten comparar el impacto de la precisión en tareas de generación antes de desplegar en producción.
- Chat multilingüe: el modelo cubre ocho idiomas, útil para asistentes conversacionales en inglés, español, francés, alemán, italiano, portugués, hindi y tailandés.
- Prototipado en transformers: la carpeta `bfp8/` se puede cargar con `AutoModelForCausalLM` en bfloat16 para validar prompts y plantillas de chat antes de pasar al hardware Tensix.
- Integración en pipelines tt-forge/tt-metal: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar matrices por capa, útil para flujos de compilación y validación en CI de despliegues Tensix.
- Investigación en formatos block-floating-point: sirve como referencia para estudiar el compromiso entre precisión (BFP4 vs BFP8) y tamaño de pesos en hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 7,146 | 0,02282 |
| BFP4 packed (`bfp4-packed/`) | 7,163 | 0,02282 |
| BFP8 (`bfp8/`) | 9,517 | 0,00085 |
| BFP8 packed (`bfp8-packed/`) | 9,535 | 0,00085 |

La KL se calcula sobre 16.056 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de referencia de 1,5 veces el Q4_K_M.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 7,1 GB para BFP4 y 9,5 GB para BFP8 en pesos empaquetados; la carga en transformers en bfloat16 requiere aproximadamente 16 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal v0.81.1 y tt-transformers (opción `--use_hf_rope`).
- GPU: no se especifican GPU recomendadas; la carga en transformers con `device_map="auto"` permite GPU o CPU para inspección, pero el rendimiento optimizado es en Tensix.
- GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: ttnn/tt-metal, tt-forge, tensix-runner (para carpetas packed), transformers (carga en bfloat16).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 | 8,03B | no disponible | BFP4/BFP8 para Tensix | llama3.1 | Hugging Face (288 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K (modelo base) | BF16 | llama3.1 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8,03B | 128K | Q4_K_M | llama3.1 | Amplia disponibilidad |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia llama3.1 de Meta: impone restricciones para uso comercial y requiere cumplir los términos de la licencia Llama 3.1.
- Sesgos y alucinaciones: heredados del modelo base; no se documentan evaluaciones específicas de sesgo en la información disponible.
- Idiomas: la model card lista ocho idiomas, pero no se detalla la calidad por idioma; el coreano aparece en la evaluación KL pero no en la lista de idiomas soportados.
- Contexto: no se especifica la longitud de contexto en esta ficha; se asume la del modelo base, pero no está confirmada.
- Hardware: el rendimiento optimizado depende de NPUs Tensix y de versiones concretas de tt-metal (v0.81.1); no es un modelo pensado para GPU convencional.
- Formato: las carpetas packed requieren tensix-runner 1cd8d64 o posterior; existe una diferencia menor en el signo del cero (-0.0 se carga como +0.0).
- Producción: no hay benchmarks de tareas ni datos de latencia/throughput publicados, lo que limita la evaluación previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal: https://github.com/tenstorrent/tt-metal
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
