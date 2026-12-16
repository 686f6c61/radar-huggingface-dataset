# wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF

## Resumen

Qwen4-35B-A3B-omp-v3-mtp-GGUF es una cabeza de borrador (draft head) de predicción multi-token (MTP) derivada de Qwen/Qwen4-35B-A3B y publicada por el usuario wolfiesch. No es un modelo completo, sino un componente auxiliar de decodificación especulativa pensado para acelerar la inferencia del modelo base Qwen4-35B-A3B (arquitectura MoE de 35B parámetros totales y 3B activos) en llama.cpp y servidores GPU.

El componente está ajustado contra la LoRA wolfiesch/Qwen4-35B-A3B-omp-v3-lora, que a su vez se entrenó para tareas de coding agéntico con el harness oh-my-pi. La relevancia práctica es que mejora la aceptación de tokens especulados en la decodificación MTP: según el autor, la aceptación en vivo pasa de 0,5114 a 0,7528 y el throughput de decodificación aumenta un 24,4 % (de 41,37 a 51,47 tok/s) manteniendo salidas idénticas en modo greedy (60/60).

Se distribuye en GGUF (cuantizaciones Q4_K_M, Q8_0 y BF16) y en safetensors BF16 con los pesos mtp.*, bajo licencia Apache-2.0. El repo ocupa 8,8 GB y acumula 2.392 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de predicción multi-token (MTP) para modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 51,5 M parámetros MTP no-expertos (cabeza de borrador); modelo base 35B totales |
| Parametros activos | 3B en el modelo base (MoE); no aplica a la cabeza MTP |
| Longitud de contexto | No disponible para la cabeza; el ejemplo de despliegue usa -c 98304 en el modelo base |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (GGUF); safetensors BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (mtp-v3t-mask.safetensors) |

## Arquitectura y entrenamiento

La pieza publicada es una cabeza MTP de 51,5 millones de parámetros no-expertos que se acopla al modelo base Qwen4-35B-A3B (MoE con 35B parámetros totales y 3B activos) para decodificación especulativa en llama.cpp mediante el tipo de especulación draft-mtp (requiere llama.cpp >= b12973). Los GGUFs replican el layout del repositorio ggml-org: 32/32 tensores con tipos hc_* en BF16 verificados por mtp/export.py verify. También se ofrece un safetensors BF16 con 31 tensores mtp.* para cuantizaciones propias o servidores GPU.

El entrenamiento se realizó sobre 470 trayectorias OMP (248 de entrenamiento, 74 de validación y 148 de test, 696.545 tokens generados), depuradas de datos privados (0 coincidencias en mtp/scan_seqs.py). La receta fue un ajuste de la cabeza MTP contra los estados del tronco fusionado v3t-mask, con lr 2e-5 y kl 0,5, durante 1,58 horas con un coste de 9,15 USD en una H200. La evaluación offline se hizo sobre 148 secuencias reservadas y la evaluación en vivo en un Apple M5 Pro con llama.cpp b12973, Q4_K_M y lora-v3t-mask, en 60 turnos en orden A-B-A.

## Capacidades

- Generación de texto asistida por decodificación especulativa MTP: la cabeza predice varios tokens por paso para reducir la latencia del modelo base.
- Aceleración de coding agéntico: ajustada específicamente para el harness oh-my-pi y para la LoRA omp-v3 de tareas de programación.
- Compatibilidad con llama.cpp en Linux (CUDA, ROCm, Vulkan, CPU), Windows y macOS Metal.
- Compatibilidad con servidores GPU mediante los pesos bf16 mtp.* en safetensors.
- Salida matemáticamente equivalente a la del modelo base en modo greedy (60/60 completaciones idénticas en la evaluación del autor).
- Soporte de tool calling, agentes y razonamiento multi-paso heredado del modelo base Qwen4-35B-A3B, no de la cabeza MTP en sí.
- No es un modelo autónomo: no genera texto por sí sola sin el modelo base y la LoRA correspondiente.

## Casos de uso

- Aceleración de inferencia en llama.cpp: sustituir la cabeza MTP por defecto del modelo base por esta versión ajustada para elevar la aceptación de tokens especulados de 0,5114 a 0,7528 en servidores de desarrollo con --spec-type draft-mtp.
- Despliegue de coding agéntico con oh-my-pi: usar el conjunto modelo base + LoRA omp-v3 + cabeza MTP para reducir el número de tokens generados (3,5x menos según el autor) manteniendo la tasa de resolución de SWE-bench Verified.
- Estaciones de trabajo con Apple Silicon: ejecutar llama-server con Q4_K_M y -ngld 99 en macOS Metal, donde el autor midió 51,47 tok/s de decodificación con la cabeza ajustada.
- Servidores GPU con cuantización personalizada: partir de mtp-v3t-mask.safetensors (BF16, 31 tensores) para generar cuantizaciones propias o integrar la cabeza en un pipeline vLLM.
- Evaluación de pipelines de decodificación especulativa: usar las métricas de acuerdo por paso (0,853 / 0,809 / 0,754) como referencia para comparar configuraciones de speculative decoding en producción.
- Reproducción de experimentos de ajuste de cabezas MTP: el repositorio wolfiesch/omp-lora incluye el pipeline de exportación y el detalle del entrenamiento para replicar el ajuste sobre otros modelos base o harnesses.
- Integración en asistentes de código con contexto largo: el ejemplo de despliegue usa una ventana de 98.304 tokens (-c 98304), adecuada para repositorios grandes con el modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación offline sobre 148 secuencias reservadas y evaluación en vivo en Apple M5 Pro con llama.cpp b12973, Q4_K_M y lora-v3t-mask, 60 turnos en orden A-B-A):

| Metrica | Cabeza original | Cabeza ajustada (v3t-mask) | Mejora |
|---|---|---|---|
| Acuerdo offline paso 1 | 0,853 | 0,853 | +0,1 pts |
| Acuerdo offline paso 2 | 0,538 | 0,809 | +27,1 pts |
| Acuerdo offline paso 3 | 0,299 | 0,754 | +45,5 pts |
| Aceptación offline | 0,4731 | 0,6539 | +18,07 pts |
| Tokens por ronda offline | 2,419 | 2,962 | +22,4 % |
| Aceptación en vivo (n_max=3) | 0,5114 (4.075/7.969) | 0,7528 (4.669/6.202) | +24,15 pts [+22,1; +26,3] |
| Throughput de decodificación en vivo | 46,05 / 36,68 tok/s (media 41,37) | 51,47 tok/s | +24,4 % (-22,2 % tokens borrador) |
| Salidas greedy idénticas | — | 60/60 | — |

El autor indica además una tasa de resolución en SWE-bench Verified igual a la del modelo base con 3,5x menos tokens de salida (375/500 en 250 peticiones) para la LoRA asociada. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para esta cabeza MTP en la información disponible.

## Requisitos de hardware

- VRAM estimada para la cabeza MTP: 1,3 GB en Q4_K_M, 1,9 GB en Q8_0 y 3,6 GB en BF16, según los tamaños de fichero publicados.
- VRAM total necesaria: la del modelo base Qwen4-35B-A3B en la cuantización elegida más la de la cabeza MTP y la LoRA (Qwen4-35B-A3B-omp-v3-lora-f16.gguf).
- GPU recomendadas: H200 para el entrenamiento (1,58 h, 9,15 USD según el autor); para inferencia, GPUs de estación de trabajo con suficiente VRAM para el modelo base en Q4_K_M o Q8_0 (el autor menciona "workstation GPUs" para Q8_0).
- Consumer GPU: no disponible de forma explícita; el ejemplo de despliegue usa -ngl 99 y -ngld 99, lo que requiere descargar todas las capas a GPU.
- Apple Silicon: evaluado en vivo en Apple M5 Pro con Metal, con 51,47 tok/s de decodificación.
- Opciones de despliegue: llama.cpp >= b12973 (requerido para qwen4_moe y draft-mtp), llama-server con --spec-type draft-mtp --spec-draft-n-max 3 --jinja; vLLM aparece en los tags del repositorio; safetensors BF16 para servidores GPU.
- Latencia y throughput: 51,47 tok/s de decodificación en vivo en Apple M5 Pro con n_max=3 (media de 41,37 tok/s con la cabeza original).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF | 51,5 M (cabeza MTP); base 35B/3B activos | No disponible (ejemplo con 98.304) | Aceptación en vivo 0,7528; 51,47 tok/s en M5 Pro | Apache-2.0 | GGUF y safetensors en Hugging Face |
| Cabeza MTP original de Qwen/Qwen4-35B-A3B | No disponible | No disponible | Aceptación en vivo 0,5114; media 41,37 tok/s en M5 Pro | Apache-2.0 | Incluida en el modelo base |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora | LoRA sobre el modelo base | No disponible | Igual tasa de resolución en SWE-bench Verified con 3,5x menos tokens | Apache-2.0 | GGUF f16 en Hugging Face |

No se dispone de datos de otras cabezas MTP de terceros para comparar en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen4-35B-A3B y, para el rendimiento declarado, la LoRA omp-v3; sin ellos no produce texto.
- Los benchmarks publicados son del autor y se centran en acuerdo de borrador y throughput; no hay evaluación independiente de calidad de salida más allá de la equivalencia greedy 60/60.
- El ajuste está especializado en trayectorias del harness oh-my-pi y en coding agéntico; la ganancia en otros dominios o harnesses no está verificada.
- Solo se declara inglés como idioma soportado.
- Requiere llama.cpp >= b12973; versiones anteriores no soportan qwen4_moe ni draft-mtp.
- Las métricas en vivo proceden de un único entorno (Apple M5 Pro, Q4_K_M, n_max=3); el rendimiento en otras GPUs o cuantizaciones no está medido en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base.
- El tamaño del recuento de parámetros no está verificado y no debe usarse para inferir VRAM del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA asociada: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Repositorio con pipeline y writeup: https://github.com/wolfiesch/omp-lora
- Harness oh-my-pi: https://github.com/can1357/oh-my-pi
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
