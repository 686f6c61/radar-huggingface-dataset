# qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4

## Resumen

Qwen4-35B-A3B-DFlash2-QWP_4 es un paquete de pesos de un modelo borrador (*drafter*) para decodificación especulativa por difusión de bloques, publicado por el usuario qwegnai. No es un modelo generativo autónomo: es un componente auxiliar de 395,2 millones de parámetros que acelera la inferencia de los paquetes objetivo Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos) dentro del motor de inferencia Qwegn, un runtime escrito en Swift 6.2 para Apple Silicon sobre Metal 4 y Metal 3.2.

El modelo deriva del borrador original incoai/Qwen4-35B-A3B-DFlash2, al que se le ha aplicado una cuantización propia denominada SHVQ4_G32 (cuantización vectorial esférica con transformada de Hadamard, grupo de 32), que deja el paquete en 401,73 MiB con 8,53 bits por parámetro. La propuesta es relevante porque combina una aceleración medible de la decodificación (hasta +56,2 % frente a decodificación serial en los objetivos QAT) con verificación matemáticamente sin pérdida respecto al modelo objetivo, algo que los esquemas de decodificación especulativa aproximada no garantizan.

El paquete está pensado exclusivamente para el ecosistema Qwegn en Macs con Apple Silicon (M1 a M5 y posteriores). No es un checkpoint en safetensors, GGUF ni MLX, por lo que no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de difusión de bloques DFlash-2 de 5 capas (hidden 2048, intermediate 6144 SiLU, 16 cabezas Q / 2 KV con GQA, head_dim 128, ventana deslizante 2048, rope_theta 10.000.000, block_size 8, mask_token_id 248077, target_layer_ids [19, 23, 27, 31, 35], conv_kernel_size 2, conv_group_size 16, selector_rank 256, selector_top_k 16, embeddings y lm_head compartidos con el objetivo) |
| Parametros totales | 395.158.784 (395,2 M) |
| Parametros activos | No aplica (el borrador no es MoE; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el borrador (el contexto efectivo lo determina el modelo objetivo) |
| Tipos de cuantizacion | SHVQ4_G32 (4 bits, grupo 32, cuantización vectorial esférica con Hadamard) en 36 proyecciones lineales; BF16 en 45 tensores (RMSNorm, convoluciones dinámicas de grupo 16 y codebooks del selector de candidatos). Media de 8,53 bits por parámetro |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario QWP1 (model.qwp, 81 tensores, 421.246.297 bytes); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El borrador emplea una arquitectura de difusión de bloques DFlash-2 de 5 capas que predice un bloque de 8 tokens de forma paralela y los propone al modelo objetivo para su verificación. Utiliza atención con GQA (16 cabezas de consulta y 2 de clave-valor), ventana deslizante de 2048 tokens, RoPE con theta de 10 millones y comparte los embeddings de entrada y la cabeza lm_head con el modelo objetivo. Incorpora además un selector de candidatos de rango 256 con top-16 y convoluciones dinámicas de grupo 16 con kernel 2, elementos que se mantienen en BF16 para preservar la alineación exacta con la decodificación greedy del objetivo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el borrador original. La model card tampoco detalla el proceso de entrenamiento del modelo base incoai/Qwen4-35B-A3B-DFlash2. La innovación destacable es la cuantización SHVQ4_G32, que reduce el paquete a 401,73 MiB manteniendo verificación sin pérdida, y la propia naturaleza del esquema: decodificación especulativa con verificación exacta por parte del objetivo, de modo que la salida final es idéntica a la de la decodificación serial.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa: predice bloques de 8 tokens que el modelo objetivo verifica, con una tasa de aceptación media (tau) de 2,62 a 2,77 tokens emitidos por ronda.
- Verificación matemáticamente sin pérdida: la salida final coincide exactamente con la decodificación greedy serial del objetivo, sin degradación de calidad.
- Aceleración de la inferencia de los paquetes objetivo Qwen4-35B-A3B-QAT-QWP_4, Qwen4-35B-A3B-QAT-QWP-Mixed y Qwen4-35B-A3B-QWP_4.
- Cero asignaciones en estado estacionario durante la decodificación, lo que reduce la presión sobre el asignador de memoria.
- Soporte multilingüe limitado a inglés y chino, heredado del modelo base.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido por sí mismo; esas capacidades dependen del modelo objetivo con el que se empareja.

## Casos de uso

- Aceleración de inferencia local en Mac con Apple Silicon: se carga junto a un paquete objetivo Qwen4-35B-A3B en el motor Qwegn y eleva el throughput de 110,9 a 168,6 tok/s en el objetivo QAT, lo que hace viable la generación interactiva en un equipo de sobremesa.
- Generación de código en estación de trabajo: con el objetivo QAT se alcanzan 172,4 tok/s en prompts de código, adecuado para autocompletado y refactorización en el editor sin depender de la nube.
- Razonamiento matemático interactivo: el borrador llega a 212,7 tok/s en prompts matemáticos con el objetivo QAT, lo que reduce la latencia percibida en cadenas de cálculo paso a paso.
- Despliegue de asistentes técnicos con contexto largo: la ventana deslizante de 2048 tokens del borrador y el contexto del objetivo permiten conversaciones multi-turno sobre documentación técnica manteniendo la velocidad.
- Evaluación comparativa de esquemas de decodificación especulativa: sirve como referencia para medir la tasa de aceptación y el speedup frente a MTP-3 variacional nativo en un mismo hardware.
- Prototipado de pipelines de inferencia de baja latencia en investigación: al ser un componente de 401,73 MiB con verificación exacta, permite experimentar con parámetros de borrador (d=3 frente a d=7) sin alterar la salida del modelo.
- Servicio de redacción técnica bilingüe inglés-chino: emparejado con el objetivo, acelera la generación de textos técnicos en ambos idiomas en entornos locales.

## Benchmarks y rendimiento

Mediciones sobre Apple M5 Max (Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, macOS 27.3, kv-mode q4, temperatura 0, sin modo thinking, prompts greedy de 384 tokens):

| Objetivo | Serial (d=0) | MTP-3 nativo | DFlash-2 d=3 | DFlash-2 d=7 | Speedup sin pérdida |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 | 110,9 tok/s | 164,0 tok/s (tau=1,95) | 168,5 tok/s (tau=2,50) | 168,6 tok/s (tau=2,77; matemáticas 212,7; código 172,4) | +52,0 % |
| Qwen4-35B-A3B-QAT-QWP-Mixed | 105,8 tok/s | 157,1 tok/s (tau=1,87) | 161,6 tok/s (tau=2,49) | 165,3 tok/s (tau=2,77; matemáticas 201,6; código 172,2) | +56,2 % |
| Qwen4-35B-A3B-QWP_4 (PTQ estándar) | 133,0 tok/s | 194,2 tok/s (tau=1,92) | 177,6 tok/s (tau=2,40) | 183,3 tok/s (tau=2,62; matemáticas 219,1; código 190,5) | +37,8 % |

Comparación interna de cuantizaciones sobre los mismos tres objetivos: la variante SHVQ4_G32 (401,73 MiB) supera a HQ4_G32_M5 (417 MiB) tanto en tamaño como en aceptación y throughput (168,6 frente a 160,0 tok/s en QAT-QWP_4; 183,3 frente a 169,1 tok/s en PTQ estándar). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el borrador no se evalúa como modelo generativo independiente.

## Requisitos de hardware

- VRAM o memoria unificada: el paquete ocupa 401,73 MiB, más el espacio del modelo objetivo Qwen4-35B-A3B (35B parámetros totales, 3B activos). En un Mac con 128 GB de memoria unificada la combinación es holgada; con 32 GB o 64 GB conviene revisar el tamaño del objetivo cuantizado.
- GPU compatibles: Apple Silicon M1 a M5 y posteriores, con Metal 4 (y Metal 3.2 en M1 a M4). No hay soporte para GPU NVIDIA, AMD ni Intel.
- No cabe en GPU de consumo tipo RTX 4090 porque el runtime no existe para CUDA; el hardware objetivo son los SoC de Apple.
- Opciones de despliegue: exclusivamente el motor Qwegn v0.48.0 o superior (v0.51.0 verificado), con el contenedor QWP1. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput medidos: 168,6 tok/s con el objetivo QAT y d=7 (hasta 212,7 tok/s en matemáticas), 165,3 tok/s con el objetivo QAT-Mixed y 183,3 tok/s con el objetivo PTQ estándar. Con d=3 el rendimiento es ligeramente inferior (168,5, 161,6 y 177,6 tok/s respectivamente).
- Cero asignaciones en estado estacionario durante la decodificación, lo que reduce el consumo de memoria dinámica a largo plazo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-QWP_4 (este) | 395,2 M | Ventana 2048 | Borrador especulativo DFlash-2 cuantizado SHVQ4_G32 | Apache 2.0 | Solo motor Qwegn en Apple Silicon |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | Borrador especulativo DFlash-2 original | No disponible en la información | Hugging Face |
| MTP-3 variacional nativo (en Qwegn) | No disponible | No disponible | Decodificación especulativa integrada en el motor | No disponible | Integrado en Qwegn |
| HQ4_G32_M5 (variante de cuantización) | No disponible | No disponible | Borrador DFlash-2 con cuantización alternativa (417 MiB) | No disponible | Solo motor Qwegn en Apple Silicon |

La comparativa con otros borradores de código abierto para otros runtimes (por ejemplo, borradores EAGLE o Medusa en safetensors) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un paquete objetivo Qwen4-35B-A3B compatible no genera texto por sí mismo.
- Dependencia total del motor Qwegn y del contenedor QWP1; no se puede convertir a safetensors, GGUF ni MLX con las herramientas habituales.
- Exclusivo de Apple Silicon con Metal 4 o Metal 3.2; sin soporte para CUDA, ROCm ni CPU genérica.
- Idiomas limitados a inglés y chino; el rendimiento en castellano u otras lenguas no está documentado y dependerá del objetivo.
- Riesgo de alucinación heredado del modelo objetivo; el borrador no añade verificación factual, solo verificación de tokens sin pérdida.
- Los benchmarks proceden de un único hardware (M5 Max, 18 núcleos de CPU, 40 de GPU, 128 GB) y de prompts greedy de 384 tokens; el rendimiento en otros Macs o con otras temperaturas de muestreo puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar también la licencia del modelo objetivo y del borrador original incoai.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente de los resultados declarados.
- No se han publicado evaluaciones de sesgo ni de robustez para este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Objetivo QAT: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Objetivo QAT mixto: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Objetivo PTQ estándar: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
