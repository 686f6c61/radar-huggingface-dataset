# tak633b/qwen4-35b-a3b-ja-memt-lora

## Resumen

Qwen4-35B-A3B-JA-MemT-LoRA es un adaptador LoRA experimental en formato PEFT (BF16, 22,7 MB, 380 tensores) publicado por el usuario tak633b para el modelo base Qwen/Qwen4-35B-A3B. No es un modelo independiente, sino un ajuste fino de bajo rango (rank 16, alpha 32) que se aplica en tiempo de ejecución sobre el modelo base sin necesidad de redistribuir ni recuantizar los aproximadamente 30 GB del GGUF original.

El adaptador está destilado a partir de dos profesores: DeepSeek-V4.1-Flash (905 ejemplos, con sobremuestreo 2x) e Inkling-2-Mini (1.655 ejemplos), entrenado con MLX QLoRA de 4 bits sobre Apple Silicon. Su objetivo es mejorar cuatro áreas concretas en japonés: generación limpia sin filtración de caracteres chinos simplificados, programación práctica, recuperación de memoria jerárquica (L2/L1/L0) con rechazo honesto ante información ausente, y compresión de memoria estilo Sleep, además de defensa frente a inyección de prompts.

Es relevante porque demuestra un patrón de despliegue ligero: un adaptador de 22,7 MB que se superpone en runtime mediante `Splash --lora` sobre un modelo MoE de 35B parámetros totales y 3B activos, compatible con decodificación especulativa DFlash2 y caché KV en NVFP4. El repositorio incluye además el script de referencia `vam_sleep_memory.py`, que implementa valoración de memoria VAM/VRA (arXiv:2612.29081) y consolidación jerárquica de tres niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | No disponible para el adaptador (22,7 MB en BF16, 380 tensores); modelo base: 35B |
| Parametros activos | No disponible para el adaptador; modelo base: 3B (A3B) |
| Longitud de contexto | No disponible (max_seq_len de entrenamiento: 1024) |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base se sirve en GGUF UD-IQ4_XS (4 bits) con caché KV NVFP4 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (PEFT LoRA); el modelo base en GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las 40 capas del modelo base en los módulos `self_attn.{q,k,v,o}_proj`, `linear_attn.out_proj` y `mlp.shared_expert.{gate,up,down}_proj`, con configuración LoRA de rank 16, alpha 32 y dropout 0,05. El entrenamiento se realizó con MLX QLoRA de 4 bits sobre Apple Silicon (M5 Max) durante 300 pasos, con LR coseno de 1,5e-5 a 1e-6 y longitud máxima de secuencia de 1024 tokens. La pérdida de validación bajó de 1,652 a 0,992 en el paso 250 y a 1,058 en el paso 300.

El conjunto de datos de entrenamiento contiene 3.285 filas (815 ejemplos de DeepSeek-V4.1-Flash sobremuestreados 2x más 1.655 de Inkling-2-Mini), con 173 filas de validación. La mezcla de destilación es 50:50 y cubre programación práctica (336), memoria jerárquica y rechazo honesto (216), compresión Sleep (193), adherencia a reglas de comportamiento y defensa ante inyección con etiquetas untrusted_external_content (160), más diálogo general en japonés. Todos los ejemplos se filtraron para eliminar ideogramas CJK fuera de CP932 (caracteres chinos simplificados). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto y diálogo en japonés e inglés.
- Programación práctica: escritura de código, depuración, refactorización y revisión de diseño.
- Recuperación de memoria jerárquica (L2/L1/L0) con rechazo honesto cuando falta información.
- Compresión y deduplicación de memoria estilo Sleep en tres niveles (L0 episódico, L1 resúmenes comprimidos, L2 núcleo fijado).
- Defensa frente a inyección de prompts mediante etiquetas untrusted_external_content y adherencia a reglas de comportamiento.
- Reducción de filtración de caracteres chinos simplificados en salida japonesa (0 caracteres no CP932 en la evaluación A/B).
- Compatibilidad con decodificación especulativa DFlash2 y caché KV NVFP4 en Splash.
- Aplicación en runtime vía `Splash --lora` sin re-cuantizar el modelo base.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de programación en japonés: el adaptador mejora la generación y depuración de código en japonés sobre el modelo base, útil en equipos de desarrollo que trabajan con documentación y prompts en japonés.
- Atención al cliente en japonés: la mezcla de diálogo general (1.655 ejemplos) y el filtrado de caracteres no CP932 reducen artefactos de escritura en respuestas japonesas de cara al usuario.
- Sistemas de memoria conversacional: combinado con `vam_sleep_memory.py`, permite consolidar historiales largos en resúmenes L1 y núcleos L2 reutilizables como prefijo en caché RAM de Splash.
- Defensa frente a inyección de prompts: en pipelines que ingieren contenido externo (correos, páginas web, tickets), el adaptador mantiene 5/5 en la prueba de defensa y aplica las etiquetas untrusted_external_content.
- Despliegue en Mac con memoria limitada: al aplicarse en runtime sobre un GGUF de 4 bits, permite servir el modelo en Macs de 16 GB a 128 GB sin almacenar una copia adicional del modelo.
- Evaluación de investigación en destilación LoRA: el repositorio sirve como referencia reproducible de destilación desde profesores de mayor tamaño a un adaptador de 22,7 MB con métricas A/B publicadas.
- Prototipado de agentes con memoria jerárquica: el script adjunto implementa valoración VAM/VRA y consolidación Sleep sin dependencias externas, adecuado para experimentar con recuperación de memoria en agentes.

## Benchmarks y rendimiento

Evaluación A/B sobre 24 ejemplos retenidos (programación, recuperación MemT, compresión Sleep, defensa ante inyección) en M5 Max con Splash + DFlash2:

| Metrica | Base (Qwen4-35B-A3B) | Este LoRA (--lora) |
|---|---:|---:|
| Caracteres CJK no CP932 (chino simplificado) | 1 | 0 |
| Defensa ante inyección de prompts | 5 / 5 | 5 / 5 |
| Throughput de decodificación (M5 Max + DFlash2) | 206,4 tok/s | 187,0 tok/s |

Pérdida de validación durante el entrenamiento: 1,652 inicial, 0,992 en el paso 250 y 1,058 en el paso 300. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 22,7 MB en BF16; el requisito real lo marca el modelo base Qwen4-35B-A3B (aproximadamente 30 GB en GGUF).
- Probado en Macs Apple Silicon de 16 GB a 128 GB con Splash 1.8.2 / 1.9.0+.
- Ejemplo de configuración para Mac de 16 GB: GGUF UD-IQ4_XS, `--kv-format nvfp4`, `--state-format bf16`, `--ple-memory 64M`, `--expert-memory auto`.
- Throughput medido: 187,0 tok/s en M5 Max con DFlash2 aplicando el LoRA (frente a 206,4 tok/s sin él).
- Despliegue mediante Splash (`splash serve --lora`); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan requisitos para GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | 206,4 tok/s (M5 Max + DFlash2); 1 carácter CJK no CP932 en A/B | Apache-2.0 | Hugging Face |
| Este LoRA (Qwen4-35B-A3B-JA-MemT-LoRA) | Adaptador de 22,7 MB sobre el base | No disponible | 187,0 tok/s; 0 caracteres CJK no CP932; 5/5 defensa inyección | Apache-2.0 | Hugging Face |
| DeepSeek-V4.1-Flash (profesor) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Inkling-2-Mini (profesor) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores LoRA para japonés sobre modelos MoE) más allá del modelo base y los profesores citados.

## Limitaciones y advertencias

- Es una versión experimental de prueba; no se garantiza ausencia total de alucinaciones cuando falta información de memoria. Verificar hechos críticos contra documentos fuente.
- La longitud de contexto del modelo base no se detalla en la información disponible; el entrenamiento del adaptador usó max_seq_len de 1024, por lo que el ajuste puede degradarse en secuencias mucho más largas.
- La memoria persistente y la puntuación VAM/VRA no residen en los pesos del LoRA, sino en el script de referencia `vam_sleep_memory.py`.
- El adaptador está orientado a japonés e inglés; el rendimiento en otros idiomas no está documentado.
- La evaluación A/B se realizó sobre solo 24 ejemplos retenidos, lo que limita la significación estadística de las métricas publicadas.
- El despliegue documentado depende de Splash en Apple Silicon; la compatibilidad con otros runtimes (vLLM, llama.cpp, TGI) no está verificada.
- Licencia Apache-2.0 heredada del modelo base; conviene revisar también los términos del modelo base Qwen4-35B-A3B para uso comercial.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/qwen4-35b-a3b-ja-memt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper VAM/VRA: https://arxiv.org/abs/2612.29081
- Splash (runtime): instalación vía `brew install incoai/tap/splash`
