# precisit/Dory2.0-4B-MLX-Mixed-5.65bpw

## Resumen

Dory2.0-4B-MLX-Mixed-5.65bpw es una cuantización en precisión mixta para MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario precisit. El modelo base es un transformer híbrido "looped" de 4.116 millones de parámetros desarrollado por NVIDIA Labs, en el que 14 capas de entrada alimentan 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces por token (k = 1..4) antes de pasar a 14 capas de salida. Esta cuantización aplica SegKGB v2.5, un esquema que calibra los 263 módulos cuantizables con k = 4 y reasigna bits de forma no uniforme para proteger el núcleo recurrente, que se visita cuatro veces por token y acumula errores de forma recursiva.

El resultado es un payload de 2.71 GiB con 5.65 bits efectivos por parámetro, dimensionado de forma casi idéntica a una cuantización uniforme de 4 bits, pero con una divergencia KL (KLD) a 16K de 0,03730 frente a 0,08349, es decir, 2,24 veces menor. La ficha está pensada para desarrolladores en Apple Silicon que necesitan reducir el coste de memoria de un modelo de 4B con razonamiento elástico sin degradar sensiblemente la fidelidad respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas recurrentes compartidas (looped transformer): Householder-3 Gated DeltaProduct, NoPE GQA y MLP relu² |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No es MoE; 24 capas recurrentes compartidas ejecutadas de 1 a 4 veces segun k |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado con ventanas de 16.352 tokens) |
| Tipos de cuantizacion | Precisión mixta SegKGB v2.5: 3, 4, 5, 6 y 8 bits con grupos de 64 o 128, mxfp4@32, y tensores estructurales en BF16 |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (otra, segun metadatos) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base, nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (revision fijada en d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be), es un transformer híbrido con 14 capas de entrada, 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces por token (parámetro k) y 14 capas de salida. Cada capa recurrente combina Householder-3 Gated DeltaProduct, atención NoPE con GQA y un MLP con activación relu². Gracias a este diseño el modelo puede aumentar su capacidad de razonamiento en inferencia sin añadir parámetros, ajustando el número de bucles.

La cuantización SegKGB v2.5 se construyó con la herramienta smt y calibra cada uno de los 263 módulos cuantizables (incluidos embed_tokens, lm_head, mixer.z_proj y loop_conditioning.{down_proj,up_proj}) a k = 4 con repetición exacta de prefijos multi-bucle. Los 205 tensores de control y gate (mixer.{a_proj,b_proj}, loop_conditioning.{adapter_gate,beta_head,gamma_head,gate_head}, loop_conditioner, loop_seam, state_update.proj) y 306 tensores estructurales (23 conv1d.weight de rango 3, 77 RMSNorm, 47 vectores 1D y 159 sesgos) se mantienen en BF16 sin cuantizar. La asignación de bits usa programación dinámica GCD exacta y una búsqueda minimax en tres ejes. La distribución resultante es: 3 bits a 128 (1 módulo), 3 bits a 64 (1), 4 bits a 128 (2), 4 bits a 64 (2), 5 bits a 64 (114), 6 bits a 64 (133), 8 bits a 64 (9) y mxfp4 a 32 (1).

No hay datos de entrenamiento ni de alineación (RLHF/DPO) disponibles en la información proporcionada; la model card se centra en el proceso de cuantización, no en el del modelo base.

## Capacidades

- Generación de texto en inglés con pipeline text-generation.
- Razonamiento elástico mediante el parámetro k (1 a 4 bucles sobre las capas recurrentes compartidas), que permite ajustar coste y calidad en tiempo de inferencia.
- Rendimiento medido en cuatro dominios: inglés, código, matemáticas y "recent2026", con fidelidad respecto a BF16 (KLD a 16K de 0,01775 en código, 0,02415 en inglés, 0,03203 en recent2026 y 0,07528 en sv).
- La arquitectura base incluye Gated DeltaProduct y atención con GQA, orientadas a modelado de secuencias largas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión o audio.

## Casos de uso

- Despliegue local en Macs con 8 GB o más de memoria unificada: el payload de 2,71 GiB y un pico de RAM de 4,09 GiB a k = 4 permiten ejecutar el modelo en Apple Silicon de gama de entrada, un escenario donde las cuantizaciones uniformes de 4 bits son la única alternativa.
- Asistentes de código en editor: con KLD 0,01775 y 94,55 % de coincidencia top-1 en el dominio de código, el modelo mantiene una fidelidad suficiente para autocompletado y generación de fragmentos en pipelines locales.
- Razonamiento potenciado en inferencia: el aumento de k de 1 a 4 permite escalar la precisión del modelo sin recargar pesos, útil para tareas que necesitan varios pasos dentro de una misma generación.
- Experimentación con transformers recurrentes: al conservar en BF16 los tensores estructurales y de control, el modelo es adecuado para estudiar el efecto del número de bucles en runs reproducibles.
- Evaluación comparativa de esquemas de cuantización: la familia incluye versiones de 4,70, 5,65, 6,80 y 8,76 bpw con métricas KLD, lo que permite comparar directamente el compromiso tamaño-fidelidad.
- Aplicaciones incrustadas en Apple Silicon con mlx-vlm >= 0.8.6: el modelo se carga nativamente en el ecosistema mlx, incluido en pipelines de inferencia local que ya usan esta librería.

## Benchmarks y rendimiento

Datos de la model card: fidelidad a 16K (16.352 tokens) frente a BF16 con k = 4, medido en Apple M5 Pro de 64 GB.

| Modelo | Payload | BPW ef. | KLD medio 16K ↓ | P99 KLD ↓ | Top-1 ↑ | Prefill/Decode 1K (k = 4) | RAM pico (k = 4) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (ref.) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00 % | 961 / 15,7 tok/s | 8,76 GiB |
| Uniform 4-bit (nativ-community) | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55 % | 1004 / 36,3 tok/s | 4,08 GiB |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26 % | no nativo en mlx-vlm | no disponible |
| MLX-Mixed-4.70bpw | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02 % | 978 / 40,6 tok/s | 3,67 GiB |
| MLX-Mixed-5.65bpw (este) | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87 % | 975 / 35,2 tok/s | 4,09 GiB |
| MLX-Mixed-6.80bpw | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65 % | 1000 / 30,8 tok/s | 4,64 GiB |
| MLX-Mixed-8.76bpw | 4,20 GiB | 8,76 | 0,00141 | 0,0107 | 97,97 % | 1037 / 25,5 tok/s | 5,52 GiB |

Desglose por dominio del modelo de 5,65 bpw a 16K: inglés KLD 0,02415 (top-1 91,78 %), código 0,01775 (94,55 %), recent2026 0,03203 (92,69 %) y sv 0,07528 (84,47 %). La ratio competitiva minimax del asignador exacto es 1,0094 en el peor eje (en 1,0093, code 1,0092, math 1,0094). La identidad del tokenizer es 20/20 (100 %) en round-trip exacto; las verificaciones independientes smt quantize --verify y smt check quantized pasaron de forma bit-idéntica. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento standard en la información disponible.

## Requisitos de hardware

- Payload de pesos: 2.905.606.784 bytes (2,706 GiB); pico de RAM medido de 4,09 GiB a k = 4 en Apple M5 Pro de 64 GB.
- Encaje en memoria: la model card indica que cabe en Macs de 8 GB o más; en función del pico de RAM de 4,09 GiB, 8 GB es el mínimo práctico.
- GPU recomendadas: Apple Silicon (M5 Pro medido). No se proporcionan datos para GPU NVIDIA o AMD, aunque el flujo mlx-vlm está soportado en mlx (mlx 0.33.0 y mlx-vlm 0.8.6 son las versiones usadas en las mediciones).
- Despliegue: librería mlx y mlx-vlm >= 0.8.6; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento con prompt de 1.078 tokens y 128 tokens generados a k = 4: 975 tok/s de prefill y 35,2 tok/s de decodificación en Apple M5 Pro 64 GB.
- Latencia y throughput con k < 4: la model card anuncia una tabla de rendimiento elástico para k = 1..4, pero el contenido disponible se corta en el encabezado y no se exponen valores concretos más allá de los de k = 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPW / KLD 16K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (referencia) | 4.116 M | no disponible | 16,00 / 0,00000 | no disponible en esta ficha | Hugging Face |
| Dory2.0-4B uniform 4-bit (nativ-community) | 4.116 M | no disponible | 5,65 / 0,08349 | no disponible en esta ficha | Hugging Face |
| Dory2.0-4B-NVFP4 (NVIDIA) | 4.116 M | no disponible | 6,80 / 0,03534 | OpenMDW-1.1 segun el repo base | Hugging Face, no nativo en mlx-vlm |
| Dory2.0-4B-MLX-Mixed-5.65bpw (este) | 4.116 M | no disponible | 5,65 / 0,03730 | OpenMDW-1.1 | Hugging Face, mlx/mlx-vlm |

Las versiones MLX-Mixed-4.70, 6.80 y 8.76 bpw forman parte de la misma colección y constituyen el eje de comparación principal. No hay datos en la información disponible para comparar con otros modelos de 4B de otras familias.

## Limitaciones y advertencias

- El modelo base solo declara inglés como idioma soportado; aunque la cuantización se evalúa con un dominio "sv", no se garantiza uso multilingüe.
- Por debajo de 6,80 bpw la pérdida de fidelidad es apreciable (KLD 0,03730 y top-1 90,87 % frente a 0,00758 y 95,65 % de la versión siguiente), lo que puede afectar tareas de razonamiento sensibles a errores.
- Riesgo de alucinación no medido en la información disponible; el modelo no tiene datos de alineación documentados en esta ficha.
- La cuantización está ligada al entorno mlx y a mlx-vlm >= 0.8.6; el repositorio no ofrece pesos en GGUF ni safetensors para motores como vLLM, TGI o llama.cpp.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card enlaza la licencia y la marca como "other".
- El alcance de los recuentos de parámetros no está verificado por el autor del repositorio; no se deben inferir tamaños de pesos o VRAM a partir de ese dato.
- La ejecución con k = 4 cuesta aproximadamente 4 veces la del núcleo recurrente y reduce el throughput de decodificación frente a k = 1.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-5.65bpw
- Repositorio base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección Dory2.0-4B MLX (SegKGB): https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Versión MLX-Mixed-4.70bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw
- Versión MLX-Mixed-6.80bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw
- Versión MLX-Mixed-8.76bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-8.76bpw
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
