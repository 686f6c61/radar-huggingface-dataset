# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo base es un transformer decoder-only denso de 7.610 millones de parametros con 32.768 tokens de contexto, entrenado por Qwen y publicado bajo licencia Apache 2.0. Esta version no modifica la arquitectura ni el entrenamiento: solo cambia el formato numerico de los pesos para que puedan ejecutarse de forma eficiente en hardware Tensix mediante las pilas tt-metal, ttnn y tt-forge.

La relevancia de esta ficha es que demuestra un flujo de cuantizacion alternativo al de GPU: en lugar de usar INT4/INT8 con escalas por grupo, emplea block floating point (BFP) con formatos bfloat4_b y bfloat8_b, que son los tipos nativos de las tiles Tensix. El repositorio ofrece cuatro carpetas (bfp4, bfp4-packed, bfp8, bfp8-packed) con distintos compromisos entre tamano y fidelidad respecto a BF16, medidos con divergencia KL sobre 16.104 posiciones de texto en ingles y coreano.

El modelo es util para desarrolladores que quieran desplegar Qwen2.5-7B-Instruct en aceleradores Tenstorrent (por ejemplo, tarjetas Grayskull o Wormhole) sin reentrenar ni recalibrar, y como referencia de como se comporta una cuantizacion BFP de 4 y 8 bits frente al original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7.610 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) en bfp4; bfloat8_b en atencion y MLP en bfp8; resto en bf16 |
| Idiomas soportados | Ingles (etiqueta de la model card); el modelo base soporta mas idiomas, pero esta ficha solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp8) y tiles Tensix empaquetadas (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B-Instruct original: transformer decoder-only con atencion por grupos (GQA), RoPE, activacion SwiGLU en el MLP y normalizacion RMSNorm. El entrenamiento (pretraining, SFT y preferencia) es el de Qwen; Xylolabs no entrena ni ajusta el modelo, solo aplica cuantizacion post-entrenamiento con su herramienta tensix-bfp-gptq, que produce pesos en formatos block floating point compatibles con las tiles de 32x32 de Tensix.

La innovacion tecnica esta en el esquema de cuantizacion: BFP4 en las matrices del MLP y BFP8 en las proyecciones de atencion, dejando el resto de tensores en BF16. El repositorio reporta la fidelidad frente a BF16 mediante KL media sobre 16.104 posiciones de WikiText-2 y Wikipedia en coreano: 0,0470 para BFP4 y 0,00158 para BFP8. Las carpetas packed contienen los mismos valores que las grid, solo reorganizados como bytes de tile Tensix, y se cargan con tensix-runner (commit 1cd8d64 o posterior). El flujo de ejecucion en Tensix requiere tt-metal v0.81.1, tt-transformers con `--use_hf_rope`, pjrt-plugin-tt 1.4.0 y tt-forge.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia de Qwen2.5.
- Razonamiento y matematicas de nivel medio, heredado del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y comprension de lenguajes de programacion populares.
- Soporte de tool calling / function calling segun el formato del modelo base.
- Capacidad de seguir instrucciones y mantener contexto largo (hasta 32.768 tokens).
- Capacidades multilingues del modelo base (la model card solo declara ingles).
- Ejecucion en NPU Tensix mediante tt-metal, ttnn y tt-forge, ademas de inferencia estandar con transformers en GPU/CPU.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4-packed o bfp8-packed con tensix-runner para servir generacion de texto en tarjetas Grayskull o Wormhole, aprovechando el formato nativo de tile y evitando conversion en tiempo de ejecucion.
- Prototipado de cuantizacion BFP: usar las cuatro carpetas para comparar la degradacion de calidad (KL 0,0470 frente a 0,00158) y decidir el compromiso tamano/fidelidad antes de pasar a produccion.
- Asistente conversacional con contexto largo: con 32.768 tokens de ventana, el modelo puede gestionar conversaciones multi-turno o documentos extensos en ingles sin truncar.
- Generacion de codigo en pipelines internos: el modelo base soporta tool calling, por lo que puede integrarse en flujos de autocompletado o revision de codigo en entornos con NPU Tensix.
- Evaluacion comparativa de hardware: usar el mismo checkpoint en GPU (transformers) y en Tensix (tt-forge) para medir latencia y throughput entre plataformas con pesos identicos.
- Educacion e investigacion: estudiar como afecta bfloat4_b en MLP frente a bfloat8_b en atencion midiendo la KL por capa, con scripts pack_tensix.py y verify_grid.py incluidos.
- Inferencia en entornos con restricciones de memoria: la carpeta bfp4 ocupa 6,262 GB empaquetada frente a los aproximadamente 15 GB de BF16, lo que facilita caber en aceleradores con DRAM limitada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo reporta fidelidad de cuantizacion frente a BF16:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,0470 |
| bfp4-packed | Igual que bfp4, en tiles Tensix | 6,269 | 0,0470 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00158 |
| bfp8-packed | Igual que bfp8, en tiles Tensix | 9,121 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de WikiText-2 (test) y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 15 GB en BF16 para el modelo base; 6,3 GB con bfp4 y 9,1 GB con bfp8 en formato empaquetado.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para ejecutar la version bfp4 o bfp8 mediante transformers; el modelo base BF16 requiere al menos 16 GB.
- Consumer GPU: si, en RTX 4090, RTX 3090 y GPUs con 16 GB o mas para bfp4; bfp8 necesita unos 10 GB.
- Despliegue en Tensix: tt-metal v0.81.1, tt-transformers con `--use_hf_rope`, pjrt-plugin-tt 1.4.0 y tt-forge; tensix-runner 1cd8d64 o posterior para las carpetas packed.
- Despliegue en GPU/CPU: transformers con `device_map="auto"`, vLLM, llama.cpp u Ollama si se convierte a GGUF (no incluido en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7,6 B | 32.768 | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 149 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | BF16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct-GGUF (comunidad) | 7,6 B | 32.768 | Q4_K_M, Q5_K_M, Q8_0 | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen2.5-7B-Instruct-AWQ (comunidad) | 7,6 B | 32.768 | INT4 AWQ | Apache 2.0 | Hugging Face, vLLM |

La diferencia clave frente a las alternativas GGUF y AWQ es el formato: BFP es nativo de Tensix y no esta pensado para GPU, mientras que AWQ y GGUF estan optimizados para CUDA y CPU respectivamente. La fidelidad de bfp8 (KL 0,00158) es comparable a una cuantizacion de 8 bits, y bfp4 (KL 0,0470) es mas agresiva que un Q4_K_M tipico.

## Limitaciones y advertencias

- Solo declara soporte de ingles en la model card, aunque el modelo base es multilingue; el rendimiento en otros idiomas no esta verificado.
- La cuantizacion BFP4 introduce una degradacion medible (KL 0,0470) que puede afectar a tareas sensibles como matematicas o codigo; BFP8 es mucho mas fiel (KL 0,00158).
- El modelo hereda los sesgos y el riesgo de alucinacion de Qwen2.5-7B-Instruct; no se han publicado evaluaciones de seguridad especificas para esta version.
- Las carpetas packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no las cargan.
- El flujo en Tensix exige versiones concretas de tt-metal (v0.81.1) y pjrt-plugin-tt (1.4.0), lo que limita la portabilidad a otras pilas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-7B-Instruct por si hubiera condiciones adicionales.
- No se han publicado benchmarks de tareas ni datos de latencia/throughput, por lo que no es posible estimar el rendimiento en produccion a partir de la informacion disponible.
- El repositorio ocupa 40,4 GB en total; descargar solo la carpeta necesaria con `--include` para evitar transferencias innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper de referencia (Qwen2.5): https://arxiv.org/abs/2407.10671
