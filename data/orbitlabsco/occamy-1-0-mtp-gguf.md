# OrbitLabsCo/occamy-1.0-mtp-gguf

## Resumen

Occamy 1.0 MTP (GGUF) es una conversión comunitaria del cabezal borrador MTP (multi-token prediction) del modelo experimental Occamy 1.0, desarrollado por Accio Lab. No se trata de un modelo de lenguaje autónomo, sino de un componente auxiliar diseñado para decodificación especulativa en llama.cpp junto al modelo objetivo Occamy 1.0. El repositorio lo publica OrbitLabsCo, sin afiliación con Accio Lab, Qwen ni el proyecto llama.cpp.

El modelo base subyacente es Occamy 1.0, derivado a su vez de Qwen3.6-35B-A3B, una arquitectura MoE de la familia Qwen. El cabezal MTP se ha adaptado sobre datos de Occamy y se distribuye en formato GGUF en tres precisiones (BF16, Q8_0 y Q4_K_M) para su uso como draft model en llama.cpp mediante el tipo de especulación `draft-mtp`.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un artefacto de inferencia (un drafter especulativo) empaquetado como repositorio independiente, con advertencias explícitas sobre su carácter experimental y sobre la variabilidad de las tasas de aceptación. El recuento de parámetros del repositorio (1.861.761.536) corresponde al cabezal y artefactos asociados, no al modelo objetivo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) sobre base Qwen3.6 MoE (tag `qwen3_5_moe`) |
| Parametros totales | 1.861.761.536 (según safetensors del repo; corresponde al drafter, no al modelo objetivo) |
| Parametros activos | no disponible (el modelo objetivo Qwen3.6-35B-A3B es MoE, pero el dato del drafter no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El artefacto es un cabezal MTP, es decir, un módulo que predice varios tokens por paso para alimentar la decodificación especulativa. Se ha adaptado sobre datos de Occamy a partir de la arquitectura Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE). El proceso de conversión documentado consiste en ensamblar el cabezal con el checkpoint de Occamy 1.0 y exportar únicamente el cabezal mediante el conversor de llama.cpp con la opción `--mtp`.

El entrenamiento del cabezal upstream es experimental y Accio Lab lo documenta como un draft head separado, no como un modelo autónomo. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La conversión a GGUF y las cuantizaciones Q8_0 y Q4_K_M se realizaron con las herramientas de llama.cpp a partir de la conversión BF16.

## Capacidades

- Decodificación especulativa: actúa como draft model para acelerar la generación del modelo objetivo Occamy 1.0 en llama.cpp.
- Predicción multi-token (MTP): genera varios tokens candidatos por paso, que el modelo objetivo verifica.
- Integración con llama.cpp mediante `--spec-type draft-mtp` y `--spec-draft-n-max`.
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo ni soporta tool calling, agentes ni razonamiento multi-step de forma independiente.
- Capacidades multilingües: no disponibles para el drafter; dependen del modelo objetivo.
- No soporta visión, audio ni modo thinking por sí mismo.

## Casos de uso

- Aceleración de inferencia local: usar el drafter BF16 junto a Occamy 1.0 en llama.cpp para reducir la latencia de generación en hardware de consumo, midiendo la tasa de aceptación con la configuración recomendada.
- Despliegue en servidores con llama-server: configurar `-md` con el GGUF MTP y `--spec-draft-n-max 2` para servir el modelo objetivo con decodificación especulativa.
- Evaluación de precisión del drafter: comparar BF16, Q8_0 y Q4_K_M con el mismo prompt, sampler y build de llama.cpp para determinar si la cuantización reduce la aceptación.
- Investigación sobre decodificación especulativa: usar el drafter como banco de pruebas para estudiar cómo varía la aceptación entre tareas de código y tareas generales.
- Optimización de pipelines de generación de código: en cargas de trabajo de programación, donde la model card reporta un comportamiento de aceptación diferenciado, medir el throughput en wall-clock antes de adoptarlo en producción.
- Reproducibilidad de resultados: publicar métricas siguiendo la plantilla de la model card (commit de llama.cpp, GGUF objetivo, contexto, KV cache, sampler, tokens drafted/accepted) para comparar configuraciones entre equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la información disponible. La model card reporta observaciones locales anecdóticas con el drafter BF16 en llama.cpp:

| Metrica | Valor observado |
|---|---|
| Tasa de aceptación (BF16) | aproximadamente 50–75% según prompt |
| Diferencia por carga | comportamiento distinto en código vs. uso general |
| Naturaleza del dato | anecdótico, no benchmark |

La propia model card advierte de que la tasa de aceptación no implica una mejora proporcional del throughput y que debe medirse la velocidad de generación en wall-clock.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 2,0 GB, por lo que el drafter BF16 requiere del orden de esa cifra y Q4_K_M bastante menos.
- GPU recomendadas: no especificadas; al ser un drafter pequeño, cabe en GPUs de consumo, pero debe convivir con el modelo objetivo Occamy 1.0, que condiciona la VRAM total.
- Cabe en GPU de consumo: sí para el drafter; el modelo objetivo determina el requisito conjunto.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con soporte MTP; se recomienda un build reciente porque el soporte evoluciona.
- Latencia y throughput: no disponibles; la model card insiste en medir tok/s baseline frente a tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Occamy 1.0 MTP (este repo) | Cabezal MTP para decodificación especulativa | 1.861.761.536 (drafter) | no disponible | Apache 2.0 | GGUF comunitario |
| Accio-Lab/occamy-1.0-MTP | Cabezal MTP upstream | no disponible | no disponible | Apache 2.0 | Hugging Face oficial |
| Accio-Lab/occamy-1.0 | Modelo objetivo | no disponible | no disponible | Apache 2.0 | Hugging Face oficial |
| Qwen/Qwen3.6-35B-A3B | Modelo MoE base | 35B totales / A3B activos (según nombre) | no disponible | Apache 2.0 | Hugging Face oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: los GGUF contienen únicamente el cabezal MTP y deben usarse con Occamy 1.0 como objetivo.
- No está pensado para objetivos arbitrarios de la familia Qwen: la model card lo restringe explícitamente a Occamy 1.0.
- El cabezal upstream es experimental y la validación publicada por Accio Lab no cubre estas conversiones comunitarias.
- La cuantización del drafter puede reducir la tasa de aceptación; BF16 es la referencia para decidir si merece la pena usar Q8_0 o Q4_K_M.
- El soporte MTP en llama.cpp está en desarrollo activo y el comportamiento puede cambiar entre builds.
- La tasa de aceptación varía con el prompt, la cuantización del objetivo y del drafter, el sampler, el contexto, `--spec-draft-n-max`, la versión de llama.cpp y el hardware.
- Sesgos y riesgo de alucinación: no documentados para el drafter; heredados del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar la atribución upstream y los avisos NOTICE si existen en las revisiones originales.
- Este repositorio no está afiliado ni respaldado por Accio Lab, Qwen ni llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/occamy-1.0-mtp-gguf
- Modelo upstream MTP: https://huggingface.co/Accio-Lab/occamy-1.0-MTP
- Modelo objetivo Occamy 1.0: https://huggingface.co/Accio-Lab/occamy-1.0
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
