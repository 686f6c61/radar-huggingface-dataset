# Xylolabs/MiniCPM5-2B-NVFP4

## Resumen

MiniCPM5-2B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs. Se trata de un checkpoint de pesos de 4 bits (FP4) generado con ModelOpt y cuantización OBS/GPTQ en grupos de 16 pesos, pensado para servir el modelo base con menor huella de memoria y aceleración nativa en hardware NVIDIA. El repositorio ocupa 2,2 GB y se distribuye bajo licencia Apache 2.0, heredada de la revisión fijada del modelo original.

El modelo base es un transformer decoder-only de tipo Llama de 2.000 millones de parámetros (según la nomenclatura del nombre, aunque el recuento exacto no está verificado), orientado a generación de texto conversacional. La versión NVFP4 mantiene las activaciones en BF16 para el modo W4A16 y admite W4A4 con aceleración nativa únicamente en GPUs NVIDIA Blackwell. Es relevante para desarrolladores que necesitan desplegar un modelo pequeño y conversacional en infraestructura con poca VRAM o en GPUs de última generación con soporte FP4.

La ficha se centra en la versión cuantizada: la mayoría de capacidades, idiomas y datos de entrenamiento provienen del modelo original y no están documentados en esta model card, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según el tag `llama`) |
| Parametros totales | 2B según el nombre del modelo (recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de la versión cuantizada; el ejemplo de servicio usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), cuantización OBS/GPTQ en grupos de 16 pesos, con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM con `modelopt_fp4`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Llama, tal como indica el tag `llama` y la librería `transformers`. La versión publicada por Xylolabs no reentrena el modelo: aplica cuantización de pesos a FP4 con el método OBS/GPTQ en grupos de 16 pesos, usando ModelOpt de NVIDIA. Las proyecciones fusionadas por vLLM comparten sus escalas FP4 globales. Se ofrecen dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas de entrada calibradas).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que estos datos pertenecen a la model card original de openbmb/MiniCPM5-2B y no se reproducen en esta ficha. La innovación técnica destacable de esta versión es el formato NVFP4 con escalas compartidas en proyecciones fusionadas, que permite comprimir el checkpoint a 2,185 GB y aprovechar aceleración FP4 nativa en Blackwell.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y los tags incluyen `conversational`.
- Razonamiento y respuesta multi-turno: heredado del modelo base, aunque no se detalla en la model card de la versión cuantizada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto configurable mediante `--max-model-len`; su tamaño de 2B y su formato FP4 permiten desplegarlo en GPUs modestas o compartidas, reduciendo coste por instancia.
- Generación de texto en producción con VRAM limitada: al ocupar 2,185 GB en disco y usar pesos de 4 bits, cabe en GPUs de consumo y en instancias cloud pequeñas, lo que facilita servir respuestas conversacionales sin infraestructura dedicada.
- Prototipado rápido de chatbots: con `vllm serve Xylolabs/MiniCPM5-2B-NVFP4 --quantization modelopt_fp4` se levanta un endpoint compatible con la API de OpenAI en minutos, útil para validar productos conversacionales antes de escalar a modelos mayores.
- Evaluación de cuantización en pipelines de investigación: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que permite comparar el impacto de NVFP4 con otras cuantizaciones (por ejemplo Q4_K_M de llama.cpp) en tareas de generación.
- Despliegue en GPUs NVIDIA Blackwell: la variante W4A4 aprovecha aceleración FP4 nativa, adecuada para entornos que ya operan con hardware de última generación y buscan maximizar throughput por vatio.
- Generación de texto asistida en herramientas internas: para resúmenes, respuestas a preguntas frecuentes o borradores de documentación donde no se requiere un modelo grande y prima la latencia baja y el coste contenido.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la cuantización NVFP4 con BF16 en WikiText-2, chat y texto retenido, midiendo divergencia KL y acuerdo top-1:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 2,185 GB | 0,036070 | 90,57% | 0,058705 | 90,27% | 0,054247 | 88,82% | 0,049674 | 23/33 + 6/7 |
| Xylolabs NVFP4-W4A4 | 2,185 GB | 0,127233 | 82,08% | 0,172782 | 82,77% | 0,167827 | 79,66% | 0,155947 | 26/33 + 7/7 |

El autor indica que W4A16 obtuvo 29/40 con KL medio de 0,049674, frente a Q4_K_M estándar de llama.cpp con 28/40 y KL medio de 0,078209. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para pesos en FP4; el total real depende de la longitud de contexto y del backend (KV cache en BF16). No se dispone de cifra oficial de VRAM total.
- GPU recomendadas: NVIDIA Hopper (H100) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración W4A4 nativa.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque la aceleración FP4 nativa requiere Blackwell; en GPUs consumer sin soporte FP4 el rendimiento puede degradarse.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; compatible con transformers y text-generation-inference según los tags.
- Latencia y throughput estimados: no disponibles. El autor solo reporta que el checkpoint generó texto coherente en dos prompts greedy, con 8 y 3 tokens coincidentes antes de divergir de BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-NVFP4 | 2B (no verificado) | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia del autor) | 2B | no disponible | GGUF Q4_K_M | Apache 2.0 (heredada) | llama.cpp |

La comparación directa con otros modelos de 2B no está disponible en la información proporcionada. El autor solo compara su NVFP4 con Q4_K_M de llama.cpp en KL medio y respuestas greedy.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card de la versión cuantizada; se heredan del modelo base, sin información disponible.
- Riesgo de alucinación: no evaluado en esta versión; el modelo base no aporta métricas al respecto en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada y los idiomas soportados no están listados; el ejemplo de servicio limita a 1024 tokens.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a la licencia de la revisión fijada del modelo upstream.
- Caveats para producción: la aceleración W4A4 requiere NVIDIA Blackwell; en otras GPUs se usa W4A16 con kernel de Hopper. La divergencia frente a BF16 en prompts greedy (8 y 3 tokens) indica que la fidelidad no es total. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revisión fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-2B/blob/42433e90dad95123ab87729fd7011e7110629556/README.md
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
