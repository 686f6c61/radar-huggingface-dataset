# Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 es una cuantizacion NVFP4 (4 bits en punto flotante con escala por bloque) del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Qwen, generada por Xylolabs mediante ModelOpt con el esquema W4A16 (pesos en 4 bits, activaciones en 16 bits). El objetivo es reducir el peso del checkpoint original a 2,184 GB en un unico shard, manteniendo los embeddings (`embed_tokens`/`lm_head` atados) y las layer norms en BF16 para preservar la precision numerica en las capas mas sensibles.

El modelo base es un transformer decoder-only de 3.000 millones de parametros especializado en generacion de codigo y conversacion tecnica, con una ventana de contexto de 32.768 tokens y soporte multilingue. Al ser una cuantizacion de un modelo ya existente, hereda todas las capacidades del original (generacion de codigo, razonamiento, tool calling, instrucciones) y anade la ventaja de un footprint de memoria mucho menor, orientado a despliegues en GPUs NVIDIA con soporte nativo para FP4.

Es relevante ahora porque NVFP4 es el formato de cuantizacion de 4 bits introducido por NVIDIA para las arquitecturas Blackwell (B200/GB200), y este checkpoint permite evaluar modelos de codigo de 3B en entornos con VRAM limitada o en pipelines de inferencia de alto throughput sin perder practicamente calidad respecto a BF16 (KL medio de 0,0177 en WikiText-2 y 93,22% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits), layer norms y embeddings en BF16 |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5-Coder soporta multiples idiomas) |
| Licencia | other (ver LICENSE y NOTICE del repo; hereda restricciones del modelo base) |
| Formato de pesos | safetensors, 1 shard, 2,184 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen2.5-Coder-3B-Instruct original (revision `488639f1ff808d1d3d0ba301aef8c11461451ec5`), no un modelo entrenado desde cero. La cuantizacion se realizo con ModelOpt bajo el esquema W4A16_NVFP4: los pesos de las lineales se almacenan en FP4 con escalas por bloque, mientras que las activaciones permanecen en 16 bits durante la inferencia. Los embeddings de entrada y la `lm_head` estan atados (tied) y se mantienen en BF16, al igual que las layer norms, para evitar degradacion en capas de normalizacion.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). Se remite a la model card upstream de Qwen/Qwen2.5-Coder-3B-Instruct para esos detalles. La innovacion tecnica destacable de este checkpoint es el uso de NVFP4, un formato de 4 bits con escalas de bloque disenado para las GPUs NVIDIA Blackwell, que permite reducir el checkpoint a 2,184 GB con una divergencia KL media de 0,0177 frente a BF16.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (heredada del modelo base Qwen2.5-Coder).
- Razonamiento y resolucion de problemas tecnicos.
- Generacion de texto conversacional e instrucciones.
- Soporte de tool calling / function calling (heredado del modelo base Instruct).
- Capacidades multilingues (heredadas; la model card no detalla la lista).
- Modo conversacional con formato chat de Qwen.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede completar y explicar fragmentos de codigo en tiempo real gracias a su ventana de 32.768 tokens, y su footprint de 2,184 GB permite ejecutarlo en GPUs de gama media o en entornos con VRAM compartida.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar tests, documentacion o parches, con la ventaja de un consumo de memoria reducido frente al BF16.
- Atencion al cliente tecnica: el modelo gestiona conversaciones multi-turno con contexto largo (32K tokens) sobre documentacion tecnica y preguntas de codigo.
- Despliegue en GPUs Blackwell con vLLM: al estar en formato NVFP4, es adecuado para servidores B200/GB200 donde el throughput por vatio es critico y el formato FP4 es nativo.
- Evaluacion de cuantizacion: util como referencia para medir la degradacion de NVFP4 frente a BF16 en tareas de codigo, con metricas KL y top-1 agreement ya publicadas.
- Prototipado de agentes de codigo: con tool calling y contexto largo, sirve para construir agentes que ejecutan pasos multi-paso sobre repositorios pequenos o medianos.
- Educacion y asistencia en aprendizaje de programacion: el modelo puede explicar conceptos y corregir ejercicios en un entorno local con requisitos de VRAM modestos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16 medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16):

| Metrica | Valor NVFP4 | Referencia BF16 |
|---|---|---|
| Tamano | 2,184 GB | No disponible |
| WikiText-2 KL | 0,017687 | 0 (referencia) |
| WikiText-2 top-1 | 93,22% | 100% (referencia) |
| Chat KL | 0,015892 | 0 (referencia) |
| Chat top-1 | 94,49% | 100% (referencia) |
| Held-out KL | 0,017772 | 0 (referencia) |
| Held-out top-1 | 93,25% | 100% (referencia) |
| Answer check | 26/33 | 26/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden la divergencia respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB para los pesos en NVFP4, mas overhead de activaciones y KV cache (dependiente de la longitud de contexto; a 32K tokens el KV cache puede anadir varios GB).
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) para aprovechar el formato NVFP4 de forma nativa; en GPUs Hopper (H100, H200) la model card indica que se midio en H200 con PyTorch y transformers.
- Cabe en GPU consumer: si, en GPUs NVIDIA con soporte para cuantizacion FP4 o mediante de-cuantizacion; el peso de 2,2 GB cabe en tarjetas con 8 GB o mas de VRAM, aunque el soporte nativo de NVFP4 en consumer depende del backend.
- Opciones de despliegue: vLLM (referenciado en la model card), transformers, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 | 3B | 32.768 | NVFP4 W4A16 | other | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct (BF16) | 3B | 32.768 | BF16 | Qwen license | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | BF16 | Qwen license | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | BF16 | Qwen license | Hugging Face |

La comparativa se limita a la familia Qwen2.5-Coder porque no se dispone de datos de otros modelos cuantizados en NVFP4 en la informacion proporcionada. El checkpoint NVFP4 reduce el tamano a ~2,2 GB frente a los ~6 GB del BF16 de 3B, con una divergencia KL media de ~0,017.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Qwen2.5-Coder-3B-Instruct; no se documentan en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier LLM de 3B; la cuantizacion anade una divergencia top-1 de ~6-7% respecto a BF16, lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens; la lista de idiomas no esta documentada en la model card.
- Restricciones de licencia: licencia `other`; es necesario revisar LICENSE y NOTICE del repo, ya que hereda las condiciones del modelo base Qwen, que no es de codigo abierto permisivo sin restricciones.
- Caveat para produccion: el soporte nativo de NVFP4 depende del backend y de la GPU (Blackwell); en otras GPUs puede requerir de-cuantizacion o no estar soportado por vLLM/transformers en todas las versiones. Verificar compatibilidad antes de desplegar.
- El checkpoint tiene pocas descargas (231) y 0 likes, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Run guide de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-coder-3b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
