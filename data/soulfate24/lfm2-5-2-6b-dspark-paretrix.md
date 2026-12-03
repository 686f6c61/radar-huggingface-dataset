# Soulfate24/LFM2.5-2.6B-DSpark-Paretrix

## Resumen

LFM2.5-2.6B-DSpark-Paretrix es un conjunto de cuantizaciones GGUF del modelo base LiquidAI/LFM3-1.7B, publicado por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. No se trata de un modelo entrenado desde cero ni de un fine-tuning, sino de una redistribución optimizada del modelo original de LiquidAI, con un total real de 1.728.801.600 parámetros y una arquitectura de tipo "liquid" orientada a dispositivos edge. El repositorio tiene un tamaño de 33,9 GB porque incluye múltiples variantes de cuantización en lugar de un único conjunto de pesos.

La propuesta de valor del modelo no reside en el modelo en sí, sino en el método de cuantización. Paretrix aplica una estrategia de cuantización híbrida sensible a las activaciones, en la que cada clase de tensor se mueve individualmente a cada tipo de cuantización y se mide contra los logits en BF16, para después planificar cada nivel mediante un problema de mochila exacto. El resultado son variantes que, según la model card, dominan estrictamente a las cuantizaciones estándar de llama.cpp en la relación tamaño-calidad (PPL, KLD, RMS Δp y top-p).

Es relevante ahora porque demuestra que la cuantización selectiva por clase de tensor puede batir a los esquemas uniformes de llama.cpp en modelos pequeños y de contexto moderado, algo crítico para despliegues edge donde cada megabyte y cada décima de perplejidad cuentan. El modelo soporta 16 idiomas, incluido el español, y se distribuye con licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3), transformer híbrido con custom_code |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock); Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc (Paretrix) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, de la familia LFM3 de LiquidAI, etiquetado con los tags "liquid" y "edge". La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en el material proporcionado. El modelo requiere `custom_code` para cargarse en transformers, lo que indica que la arquitectura no es un transformer estándar de la librería.

La innovación técnica destacable no está en el modelo sino en la cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve aisladamente a cada tipo de cuantización, midiendo la desviación contra los logits en BF16. Con esas mediciones, un problema de mochila exacto planifica cada nivel ("rung") y un duelo al régimen de veredicto (contexto 4096 × 8, build 12420 de llama.cpp) decide si el plan sustituye al campeón. El autor afirma 25 dominaciones estrictas de Pareto sobre las cuantizaciones estándar.

## Capacidades

- Generación de texto conversacional, según el tag "conversational" y el pipeline text-generation.
- Soporte multilingüe en 16 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Despliegue en llama.cpp y compatibilidad con endpoints (tag "endpoints_compatible").
- Cuantización con imatrix (importancia de matrices) en las variantes stock y Paretrix.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Despliegue en dispositivos edge y móviles: las variantes Pico-24pc (832 MiB) y Femto-21pc (738 MiB) permiten ejecutar un modelo de 1,7 B parámetros en hardware con poca memoria, usando llama.cpp con cuantización IQ3/IQ2.
- Chat conversacional multilingüe en local: con soporte para 16 idiomas y pesos GGUF, se puede integrar en aplicaciones de escritorio que atiendan usuarios en español, inglés, francés o árabe sin conexión a la nube.
- Prototipado rápido en portátiles: la variante Precision-42pc (1395 MiB) ofrece un equilibrio entre tamaño y fidelidad (KLD 0,0102) adecuado para entornos de desarrollo con GPU consumer.
- Servicio de generación de texto en CPU: las variantes Compact-33pc (1115 MiB) y Mini-30pc (1020 MiB) permiten servir texto en servidores sin GPU, usando llama.cpp como backend.
- Evaluación de métodos de cuantización: investigadores pueden comparar las variantes Paretrix contra las stock de llama.cpp usando las métricas de PPL, KLD y top-p publicadas, para validar la metodología en sus propios modelos.
- Aplicaciones de bajo consumo en Raspberry Pi o dispositivos IoT: la variante Femto-21pc (738 MiB) es la más ligera y está pensada para entornos con memoria muy restringida, aunque con mayor degradación (KLD 0,3199).

## Benchmarks y rendimiento

La model card publica métricas de cuantización (PPL, ΔPPL, KLD, RMS Δp y top-p) medidas al régimen de veredicto (contexto 4096 × 8, build 12420 de llama.cpp). No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 21,4793 | +0,0329 | 0,0037 | 1,19% | 97,3% |
| Fidelity-48pc | 1591 | 21,5766 | +0,1302 | 0,0061 | 1,65% | 96,4% |
| Precision-42pc | 1395 | 21,3425† | −0,1038 | 0,0102 | 2,15% | 95,0% |
| Q6_K-imx (stock) | 1362 | 21,1512† | −0,2952 | 0,0124 | 2,41% | 94,9% |
| Quality-36pc | 1209 | 21,1617† | −0,2847 | 0,0261 | 3,48% | 92,4% |
| Q5_K_M-imx (stock) | 1200 | 20,6560† | −0,7904 | 0,0395 | 4,24% | 90,8% |
| Compact-33pc | 1115 | 21,2737† | −0,1727 | 0,0465 | 4,54% | 89,9% |
| Mini-30pc | 1020 | 21,9163 | +0,4699 | 0,0781 | 5,75% | 86,8% |
| IQ4_XS-imx (stock) | 957 | 22,6938 | +1,2475 | 0,1512 | 8,37% | 81,5% |
| Nano-27pc | 927 | 21,1201† | −0,3262 | 0,1075 | 6,97% | 84,1% |
| Pico-24pc | 832 | 24,0923 | +2,6459 | 0,2013 | 9,79% | 78,7% |
| IQ3_M-imx (stock) | 829 | 21,1740† | −0,2723 | 0,2820 | 11,40% | 75,6% |
| Femto-21pc | 738 | 24,5435 | +3,0972 | 0,3199 | 12,28% | 73,0% |

El símbolo † indica, según la model card, valores de PPL por debajo del Q8_0 de referencia; el autor lo atribuye a la naturaleza de la medición y no debe interpretarse como una mejora real de calidad.

## Requisitos de hardware

- VRAM estimada: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0), más overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); para Q8_0 se recomienda 3 GB o más. En A100/H100 cabe holgadamente pero está sobredimensionado para este tamaño.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs de gama baja y media; las más ligeras caben incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (build 12420 en las mediciones), Ollama (formato GGUF), y transformers con `custom_code` para los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| LFM2.5-2.6B-DSpark-Paretrix | 1,73 B | no disponible | safetensors, GGUF | lfm1.0 | Cuantización Paretrix del LFM3-1.7B |
| LiquidAI/LFM3-1.7B | 1,7 B (aprox.) | no disponible | safetensors | lfm1.0 | Modelo base original, sin cuantizar |
| Q8_0 stock (llama.cpp) | 1,73 B | no disponible | GGUF | lfm1.0 | Referencia de cuantización uniforme, 1761 MiB |
| IQ4_XS-imx stock (llama.cpp) | 1,73 B | no disponible | GGUF | lfm1.0 | Cuantización uniforme de 4 bits, 957 MiB, KLD 0,1512 |

La comparación relevante es contra las cuantizaciones stock de llama.cpp: en el mismo tamaño (por ejemplo, Nano-27pc a 927 MiB frente a IQ4_XS-imx a 957 MiB), la variante Paretrix obtiene KLD 0,1075 frente a 0,1512, lo que supone una reducción de aproximadamente el 29% en divergencia de distribución con menor tamaño.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del LFM3-1.7B original, que no se documentan en la información disponible.
- Riesgo de alucinación inherente a un modelo de 1,7 B parámetros; no hay evaluación de veracidad publicada.
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Las variantes más agresivas (Pico-24pc, Femto-21pc) presentan degradación notable: KLD 0,2013 y 0,3199 respectivamente, y top-p de 78,7% y 73,0%, lo que puede afectar a la calidad conversacional.
- Los valores de PPL marcados con † no deben interpretarse como mejoras reales de calidad; el propio autor los señala como artefactos de medición.
- Las métricas se midieron con un único régimen (contexto 4096 × 8, build 12420); el comportamiento con contextos más largos u otras versiones de llama.cpp no está validado.
- El modelo requiere `custom_code` en transformers, lo que puede complicar la integración con pipelines estándar y con versiones futuras de la librería.
- El repositorio ocupa 33,9 GB por incluir todas las variantes; la descarga completa no es necesaria si solo se usa una cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/LFM2.5-2.6B-DSpark-Paretrix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Sección de benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
