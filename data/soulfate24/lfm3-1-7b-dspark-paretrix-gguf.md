# Soulfate24/LFM3-1.7B-DSpark-Paretrix-GGUF

## Resumen

LFM3-1.7B-DSpark-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo LiquidAI/LFM3-1.7B, un transformer hibrido de 1.728.801.600 parametros desarrollado por Liquid AI para despliegue en el borde (edge). La publica el usuario Soulfate24 bajo la suite Paretrix, un metodo de cuantizacion empirico y activation-aware que planifica cada nivel de compresion mediante programacion entera (knapsack) a partir de mediciones por clase de tensor contra los logits en BF16. El repositorio incluye ademas un borrador de decodificacion especulativa (DSpark Lite) entrenado sobre las propias respuestas del modelo.

La relevancia de esta ficha no esta en el modelo base, sino en el trabajo de cuantizacion: ofrece trece niveles de compromiso entre tamano (738-1761 MiB) y fidelidad (KLD de 0,0037 a 0,3199), cada uno con metricas publicadas de perplejidad, divergencia KL y acuerdo top-p. El nivel Precision-42pc (1395 MiB) se marca como recomendado y, combinado con el borrador DSpark, alcanza 204,6-211,5 tokens por segundo en una RTX 4060 de 8 GB, con aceleraciones de hasta x2,02 frente a la inferencia sin especulacion.

El modelo base cubre 16 idiomas y esta pensado para conversacion, generacion de texto y tareas de asistente en dispositivos con recursos limitados. La licencia es LFM1.0 (lfm1.0), no estandar, por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (modelo base LiquidAI/LFM3-1.7B; requiere custom_code) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el borrador DSpark se entrena sobre 32.768 tokens) |
| Tipos de cuantizacion | GGUF Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (libreria declarada: transformers; compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es LFM3-1.7B de Liquid AI, una arquitectura hibrida etiquetada con los tags "liquid", "lfm3" y "hybrid-quantization". La model card no detalla la composicion interna (proporcion de capas attention frente a capas de estado recurrente), el numero de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El modelo requiere codigo personalizado ("custom_code") para cargarse con transformers.

La innovacion principal de este repositorio es el esquema Paretrix. En lugar de aplicar una unica familia de bits a toda la red, se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y se mueve cada clase de tensor de forma aislada a cada tipo de cuantizacion, midiendo la desviacion contra los logits en BF16. Con esas celdas, un knapsack exacto planifica cada nivel y un duelo en el regimen de veredicto (contexto 4096, x8) decide si el plan sustituye al campeon. El repositorio incorpora tambien un borrador DSpark Lite de 142 MiB, entrenado por el autor con el script 16_dspark-generator.py a partir del borrador DSpark de rasyosef (Apache-2.0) sobre las respuestas del propio modelo a prompts de texto, con una readout sobre los 32.768 tokens mas frecuentes (d2t). Este borrador habilita decodificacion especulativa en llama.cpp mediante --spec-type draft-dspark.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat aplicada en todas las pruebas del autor.
- Razonamiento y respuesta a prompts de texto; el borrador DSpark se entrena especificamente sobre respuestas a prompts de texto.
- Decodificacion especulativa integrada: el borrador Lite acelera la inferencia del objetivo Precision-42pc hasta x2,02 con KV q5_1.
- Soporte multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Compatibilidad con llama.cpp (build 13024 con PR #31372 en las mediciones) y con el ecosistema GGUF.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional en dispositivo: con el nivel Femto-21pc (738 MiB) el modelo cabe en moviles y equipos de gama baja, permitiendo chat multi-turno local sin conexion.
- Autocompletado y generacion de texto en el navegador o en aplicaciones de escritorio: el nivel Pico-24pc (832 MiB) mantiene un KLD de 0,2013, aceptable para tareas de baja exigencia donde prima el tamano.
- Servicio de inferencia en una unica GPU de consumo: Precision-42pc (1395 MiB) mas el borrador DSpark ofrece 204,6-211,5 t/s en una RTX 4060 de 8 GB, suficiente para atender varias sesiones concurrentes en un servidor domestico.
- Despliegue en entornos con memoria muy restringida (Raspberry Pi, contenedores pequeños): Nano-27pc (927 MiB) logra un KLD de 0,1075, el mejor de los niveles por debajo de 1 GiB, a costa de un top-p del 84,1%.
- Prototipado rapido de aplicaciones multilingues: los 16 idiomas soportados permiten validar flujos de traduccion o atencion al cliente en espanol, arabe, hindi o tailandes con un unico checkpoint.
- Evaluacion de pipelines de cuantizacion: los trece niveles con metricas publicadas (PPL, KLD, RMS delta p, top-p) sirven como banco de pruebas para comparar estrategias de compresion en modelos hibridos pequeños.
- Inferencia especulativa en produccion: el borrador DSpark Lite permite integrar decodificacion especulativa con llama-server y medir ganancias reales de throughput en hardware de gama media.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (PPL, delta PPL, KLD, RMS delta p y acuerdo top-p frente a BF16):

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta p | Top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 21,4793 | +0,0329 | 0,0037 | 1,19% | 97,3% |
| Fidelity-48pc | 1591 | 21,5766 | +0,1302 | 0,0061 | 1,65% | 96,4% |
| Precision-42pc | 1395 | 21,3425 | -0,1038 | 0,0102 | 2,15% | 95,0% |
| Q6_K-imx (stock) | 1362 | 21,1512 | -0,2952 | 0,0124 | 2,41% | 94,9% |
| Quality-36pc | 1209 | 21,1617 | -0,2847 | 0,0261 | 3,48% | 92,4% |
| Q5_K_M-imx (stock) | 1200 | 20,6560 | -0,7904 | 0,0395 | 4,24% | 90,8% |
| Compact-33pc | 1115 | 21,2737 | -0,1727 | 0,0465 | 4,54% | 89,9% |
| Mini-30pc | 1020 | 21,9163 | +0,4699 | 0,0781 | 5,75% | 86,8% |
| IQ4_XS-imx (stock) | 957 | 22,6938 | +1,2475 | 0,1512 | 8,37% | 81,5% |
| Nano-27pc | 927 | 21,1201 | -0,3262 | 0,1075 | 6,97% | 84,1% |
| Pico-24pc | 832 | 24,0923 | +2,6459 | 0,2013 | 9,79% | 78,7% |
| IQ3_M-imx (stock) | 829 | 21,1740 | -0,2723 | 0,2820 | 11,40% | 75,6% |
| Femto-21pc | 738 | 24,5435 | +3,0972 | 0,3199 | 12,28% | 73,0% |

Rendimiento del borrador DSpark Lite contra Precision-42pc (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens con -c 16384, --spec-draft-n-max 5, media de dos barridos):

| Objetivo | Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Precision-42pc | draft-lite32K | 142 MiB | 204,6 t/s (x1,69) | 211,5 t/s (x2,02) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) de pesos, mas la cache KV. Con KV q8_0 y contexto de 16.384 tokens el autor opera en una GPU de 8 GB.
- GPU recomendadas: RTX 4060 8 GB (medicion oficial del borrador), cualquier GPU consumer con 4-8 GB de VRAM para los niveles Compact-33pc o superiores; A100 o H100 no son necesarias y estarian sobredimensionadas para 1,7B parametros.
- Cabe en GPU consumer: si, desde tarjetas de 4 GB con los niveles Mini-30pc o Nano-27pc; los niveles Femto y Pico pueden ejecutarse incluso en CPU o en equipos integrados.
- Opciones de despliegue: llama.cpp (llama-server, build 13024 con PR #31372 para el borrador DSpark); el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI. No se documenta soporte de vLLM ni TGI para estos GGUF.
- Latencia y throughput: 204,6 t/s con KV q8_0 y 211,5 t/s con KV q5_1 en RTX 4060 8 GB usando el borrador DSpark (x1,69 y x2,02 respectivamente frente al objetivo solo). Sin borrador no se publican cifras de throughput absoluto.
- Comando de referencia: llama-server -m model-Paretrix-Precision-42pc.gguf -md draft-lite32K/dspark-lite32K-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark-Paretrix (este) | 1,73B | no disponible | lfm1.0 | GGUF en HF, llama.cpp | 13 niveles Paretrix con metricas KLD; borrador especulativo incluido |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | lfm1.0 | Transformers, safetensors | Pesos completos en BF16; requiere custom_code |
| Q8_0 stock del mismo modelo | 1,73B | no disponible | lfm1.0 | GGUF en este repo | 1761 MiB, KLD 0,0037, sin planificacion por clase de tensor |
| IQ4_XS-imx stock del mismo modelo | 1,73B | no disponible | lfm1.0 | GGUF en este repo | 957 MiB, KLD 0,1512; superado por Nano-27pc (927 MiB, KLD 0,1075) |

No se dispone de datos de otros modelos de 1-2B comparables (Qwen, Llama, Gemma) en la informacion proporcionada; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La licencia lfm1.0 es "other": no es una licencia open source estandar y puede imponer restricciones al uso comercial. Es obligatorio revisar el archivo LICENSE antes de desplegar en produccion.
- El modelo base es de 1,7B parametros; su capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano. No se publican benchmarks de calidad que permitan cuantificarla.
- Riesgo de alucinacion inherente a los modelos generativos pequenos, agravado en los niveles de cuantizacion agresivos (Pico-24pc y Femto-21pc presentan KLD de 0,2013 y 0,3199 y acuerdos top-p del 78,7% y 73,0%).
- Los niveles Mini-30pc, Pico-24pc y Femto-21pc muestran un aumento de perplejidad respecto a BF16 (+0,4699, +2,6459 y +3,0972); no son adecuados para tareas sensibles a la fidelidad.
- El delta PPL negativo en varios niveles (por ejemplo Precision-42pc con -0,1038) debe interpretarse con cautela: una PPL menor no garantiza mejor calidad general, solo mejor ajuste al corpus de evaluacion.
- El borrador DSpark solo se ha medido contra Precision-42pc y en texto; su ganancia en otros niveles u otros dominios (codigo, idiomas distintos del ingles) no esta documentada.
- La longitud de contexto del modelo base no se especifica en la informacion disponible; el borrador se entrena sobre 32.768 tokens, pero eso no garantiza que el modelo base soporte esa ventana.
- El rendimiento medido (204-211 t/s) corresponde a una RTX 4060 8 GB con un prefijo de 16.000 tokens; en contextos mas largos o hardware distinto las cifras variaran.
- El repositorio ocupa 34,5 GB por incluir todos los niveles de cuantizacion; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-1.7B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script del generador DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (archivo 16_dspark-generator.py)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request del borrador DSpark en llama.cpp: PR #31372 (referenciado en la model card)
