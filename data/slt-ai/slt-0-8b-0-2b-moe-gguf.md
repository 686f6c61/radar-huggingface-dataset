# SLT-AI/SLT-0.8B-0.2B-MOE-GGUF

## Resumen

SLT-0.8B-A0.2B-MOE es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) bilingue ruso/ingles desarrollado por SLT-AI. Se construye sobre la arquitectura `PhimoeForCausalLM` (derivada de Phi-3.5) y cuenta con 802,6 millones de parametros totales, de los cuales aproximadamente 0,2B estan activos por token. Se distribuye en formato GGUF con 32 variantes de cuantizacion, desde F32 (2,99 GB) hasta IQ1_S (274,1 MB).

El modelo ha sido entrenado mediante Continued Pre-Training (CPT) seguido de Full Fine-Tuning (FFT), sin uso de LoRA ni PEFT, con aproximadamente 126M tokens de CPT y unas 175.000 filas de datos de FFT empaquetadas en bloques de 1536 tokens. Es un checkpoint intermedio de investigacion: el propio autor advierte de que no es adecuado para produccion y que esta prevista una etapa adicional de FFT.

Su relevancia actual radica en ser un ejemplo de MoE de muy bajo coste computacional (0,2B parametros activos) orientado a inferencia local rapida en hardware modesto, con una velocidad reportada de aproximadamente 109 tok/s en una GPU L4. La licencia MIT facilita su uso experimental y su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts basada en Phi-3.5 (`PhimoeForCausalLM`) |
| Parametros totales | 802,6M |
| Parametros activos | Aproximadamente 0,2B por token |
| Longitud de contexto | 1536 tokens (longitud maxima de secuencia en entrenamiento); ejemplos de uso con `-c 2048` |
| Tipos de cuantizacion | F32, BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_1, Q5_K_S, Q5_0, Q4_K_M, Q4_1, Q4_K_S, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, IQ2_M, TQ2_0, IQ2_S, IQ2_XS, IQ2_XXS, TQ1_0, IQ1_M, IQ1_S |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo base en safetensors: SLT-AI/SLT-0.8B-0.2B-MOE-safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts derivada de Phi-3.5 (`PhimoeForCausalLM`), con 802,6M parametros totales y aproximadamente 0,2B activos por token. El entrenamiento se realizo en dos fases: Continued Pre-Training (CPT) con aproximadamente 126M tokens (checkpoint `slt_08b_a02b_cpt_a100_max/best`) y posteriormente Full Fine-Tuning (FFT) completo, sin LoRA ni PEFT, sobre unas 175.000 filas empaquetadas en bloques de 1536 tokens con mezcla de ruso, ingles, codigo y razonamiento.

Los hiperparametros de la fase FFT incluyen 4000 pasos (`checkpoint-4000`), batch efectivo de 20 (4 x 5 de acumulacion de gradiente), learning rate de 2,5e-5 con schedule coseno, longitud maxima de secuencia de 1536 tokens y una loss de entrenamiento de aproximadamente 3,2 (en plateau). Las cuantizaciones GGUF se generaron con `llama-imatrix` donde fue aplicable. El token `eos_token_id` es 32000 y el fin de turno es `<|end|>` (id 32007), por lo que este ultimo debe configurarse siempre como stop string.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con cambio de idioma segun el prompt.
- Salida con formato Markdown (encabezados, listas, texto en negrita).
- Inferencia rapida: aproximadamente 109 tok/s en una GPU L4.
- Capacidad de ejecucion local en hardware modesto gracias a sus 0,2B parametros activos.
- Compatibilidad con endpoints OpenAI a traves de `llama-server` y con Ollama, LM Studio y llama.cpp.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente multi-paso documentadas.
- El razonamiento semantico, matematicas, logica, codigo Python y hechos factuales son debiles segun las pruebas del autor.

## Casos de uso

- Prototipado de investigacion sobre arquitecturas MoE de bajo coste: el modelo permite experimentar con un MoE de 0,2B parametros activos en una sola GPU consumer, evaluando tecnicas de CPT y FFT sin grandes presupuestos de computo.
- Pruebas de inferencia local con llama.cpp u Ollama: sirve como banco de pruebas para validar pipelines de cuantizacion GGUF (de F32 a IQ1_S) y medir el impacto de la cuantizacion en un MoE pequeno.
- Experimentos de cambio de idioma ruso/ingles: el modelo alterna entre ambos idiomas segun el prompt, lo que permite estudiar el comportamiento bilingue en modelos pequenos.
- Generacion de texto con formato Markdown en entornos de prueba: puede producir encabezados, listas y negritas, util para validar plantillas de chat Phi-3.5 en herramientas como LM Studio o llama-server.
- Benchmarking de velocidad de inferencia: con 109 tok/s en L4 y variantes desde 274 MB, es adecuado para comparar throughput entre cuantizaciones y configuraciones de servidor.
- Educacion y divulgacion: como ejemplo didactico de un MoE completo con codigo y pesos abiertos bajo licencia MIT, util para explicar el funcionamiento de expertos enrutados y el proceso CPT + FFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta observaciones cualitativas de pruebas manuales (checkpoint-4000, sin system prompt): cambio correcto de idioma, salida en Markdown y aproximadamente 109 tok/s en L4; debilidad en semantica, hechos, aritmetica, logica, codigo Python e instrucciones estrictas, con posibilidad de bucles en ceros o fragmentos de barra.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,3 GB con IQ1_S (274,1 MB) hasta aproximadamente 3 GB con F32 (2,99 GB); Q4_K_M ocupa 516,4 MB y Q8_0 814,4 MB.
- GPU recomendadas: el autor reporta aproximadamente 109 tok/s en una NVIDIA L4; por el tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1-2 GB de VRAM libre para cuantizaciones Q4 o superiores.
- Opciones de despliegue: llama.cpp (CLI y `llama-server` con API compatible con OpenAI), Ollama (via Modelfile), LM Studio (plantilla Phi-3 y stop string `<|end|>`).
- Latencia y throughput estimados: aproximadamente 109 tok/s en L4 segun el autor; no hay datos para otras GPU.
- Nota del autor: con solo 0,2B parametros activos, se espera degradacion clara por debajo de Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SLT-0.8B-A0.2B-MOE | 802,6M totales / ~0,2B activos | 1536 tokens | MIT | GGUF (32 variantes) y safetensors | Experimental, debil en semantica y codigo |
| Phi-3.5-mini | 3,8B | 128k tokens | MIT | Safetensors, GGUF | Base arquitectonica del modelo; mucho mayor y mas capaz |
| Qwen2.5-0.5B | 0,5B denso | 32k tokens | Apache 2.0 | Safetensors, GGUF | Denso, sin MoE; comparativa de tamano similar |
| SmolLM2-360M | 0,36B denso | 8k tokens | Apache 2.0 | Safetensors, GGUF | Alternativa densa muy pequena para inferencia local |

No se dispone de datos de benchmarks para comparar el rendimiento numerico con estos modelos.

## Limitaciones y advertencias

- Checkpoint experimental: el autor indica explicitamente que no es adecuado para produccion.
- Debilidad semantica: no comprende de forma fiable el significado de las preguntas; falla en hechos, aritmetica, logica, codigo Python e instrucciones estrictas.
- Riesgo de bucles: puede repetir ceros o fragmentos de barra.
- Tokens de parada: es obligatorio configurar `<|end|>` (id 32007) como stop string; `eos_token_id` es 32000.
- Contexto limitado a 1536 tokens de entrenamiento; los ejemplos usan `-c 2048`, pero no hay garantia de calidad mas alla de 1536.
- Solo ruso e ingles; no hay soporte documentado de otros idiomas.
- Degradacion esperada por debajo de Q4 debido a los 0,2B parametros activos.
- Nota sobre RoPE: el autor menciona que `short_mscale` y `long_mscale` fueron eliminados (informacion truncada en la model card).
- Licencia MIT: permite uso comercial, pero el estado experimental desaconseja su uso en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
- Pesos completos en safetensors: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
