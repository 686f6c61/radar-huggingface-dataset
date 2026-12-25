# Xylolabs/Phi-4-reasoning-plus-GGUF

## Resumen

Phi-4-reasoning-plus-GGUF es la colección de cuantizaciones GGUF del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles con el formato GGUF. El modelo base es un transformer denso de aproximadamente 14.660 millones de parámetros (14,66B) orientado a razonamiento de varios pasos y generación de texto conversacional.

El problema que resuelve esta distribución es el de ejecutar un modelo de razonamiento de gran tamaño en hardware local: las cuantizaciones calibradas con imatrix permiten ir desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB), con curvas de degradación medidas frente a la referencia BF16 en WikiText-2 y texto held-out. Según la model card, la variante Q8_0 cabe en GPUs de 24 GB o más y en Apple Silicon con contextos de hasta 32K.

Es relevante ahora porque el modelo base se publicó con licencia MIT, lo que permite uso comercial sin restricciones de pesos abiertos típicas de otras familias, y porque las cuantizaciones publicadas incluyen métricas de fidelidad (KL media y acuerdo top-1) que permiten elegir el compromiso tamaño/calidad con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning-plus); no se detalla en la informacion disponible |
| Parametros totales | 14.659.507.200 (~14,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K segun la model card (en configuracion de hardware indicada) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 77,1 GB con todos los ficheros) |

## Arquitectura y entrenamiento

La informacion proporcionada corresponde a una distribucion cuantizada, no a la model card del modelo base. Se sabe que el modelo base es un transformer denso de 14,66B parámetros, etiquetado como text-generation y conversational, con soporte de razonamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion técnica de esta publicación concreta es el proceso de cuantizacion: las variantes se han calibrado con imatrix y se publican métricas de fidelidad frente a la referencia BF16 GGUF. Para cada cuantizacion se reporta divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa held-out, además del tamaño en disco. Esto permite auditar la perdida de calidad de cada nivel (por ejemplo, Q4_K_M tiene un KL de 0,014306 y un top-1 de 94,41% en WikiText-2; Q8_0 baja el KL a 0,000406 y sube el top-1 a 99,05%).

## Capacidades

- Generacion de texto conversacional y razonamiento de varios pasos, segun la naturaleza del modelo base (Phi-4-reasoning-plus).
- Capacidad de "thinking mode" heredada del modelo base; la model card no detalla la sintaxis exacta de las etiquetas think, por lo que conviene consultar la documentacion del modelo original.
- Integracion con llama.cpp y ecosistemas compatibles con GGUF (Ollama, servidores basados en llama.cpp, endpoints compatibles).
- Ejecucion local en GPU de consumo y Apple Silicon thanks a las cuantizaciones por debajo de 16 GB.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para esta distribucion.

## Casos de uso

- Razonamiento local en estaciones de trabajo: ejecutar Phi-4-reasoning-plus con `llama-cli -hf Xylolabs/Phi-4-reasoning-plus-GGUF:Q4_K_M` en una GPU de 24 GB sin depender de APIs en la nube, con ~9 GB de pesos en disco.
- Analisis de documentos largos: utilizar contextos de hasta 32K con Q8_0 en GPU de 24 GB o Mac con Apple Silicon para resumir o razonar sobre contratos, informes o código extenso.
- Asistentes de programacion privados: desplegar el modelo en local con llama.cpp para tareas de explicacion y refactorizacion sin enviar codigo propietario a terceros.
- Prototipado de agentes: usar el endpoint compatible de llama.cpp como backend para agentes de varios pasos, evaluando el comportamiento del razonamiento del modelo en entornos controlados.
- Investigacion en cuantizacion: aprovechar las metricas publicadas (KL media y top-1 por cuantizacion) como referencia para estudiar el impacto de Q2_K frente a Q8_0 en tareas de razonamiento.
- Despliegue en entornos con hardware heterogeneo: elegir Q2_K (5,92 GB) para GPUs modestas y Q8_0 (15,58 GB) para hardware de 24 GB, manteniendo un mismo formato GGUF y flujo de despliegue con llama.cpp.
- Evaluacion de fidelidad en produccion: usar los ficheros BENCHMARKS.md del repositorio para seleccionar el nivel de cuantizacion que cumple un umbral de KL o acuerdo top-1 antes de pasar a produccion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), solo métricas de fidelidad de cuantizacion frente a la referencia BF16 GGUF.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,143677 | 83,69% | 0,130583 | 84,62% |
| Q3_K_M | 7,37 GB | 0,039850 | 90,81% | 0,034512 | 91,94% |
| IQ4_XS | 8,19 GB | 0,016618 | 93,95% | 0,013888 | 94,66% |
| Q4_K_S | 8,46 GB | 0,017551 | 93,71% | 0,012843 | 94,75% |
| Q4_K_M | 9,06 GB | 0,014306 | 94,41% | 0,010237 | 95,28% |
| Q5_K_M | 10,50 GB | 0,004569 | 96,86% | 0,003716 | 97,20% |
| Q6_K | 12,03 GB | 0,001739 | 97,81% | 0,002206 | 98,25% |
| Q8_0 | 15,58 GB | 0,000406 | 99,05% | 0,000282 | 99,28% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~6 GB con Q2_K hasta ~16 GB con Q8_0, mas margen para el contexto activo (el contexto de hasta 32K requiere VRAM adicional para la cache KV).
- GPU recomendadas: la model card indica compatibilidad con GPUs de 24 GB o mas (por ejemplo RTX 3090/4090, A5000, L4, A10) usando Q8_0 a hasta 32K de contexto.
- GPU de consumo: Q2_K (5,92 GB), Q3_K_M (7,37 GB), IQ4_XS (8,19 GB) y Q4_K_M (9,06 GB) caben en GPUs de 8-12 GB, siempre segun el contexto configurado.
- Apple Silicon: soportado segun la model card, con Q8_0 para contextos de hasta 32K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF cualquier runtime derivado como Ollama o servidores basados en llama.cpp. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-GGUF | 14,66B (GGUF, cuantizado) | Hasta 32K segun model card | GGUF (Q2_K a Q8_0) | MIT | Hugging Face, llama.cpp |
| microsoft/Phi-4-reasoning-plus | 14,66B | No disponible en la informacion | Pesos originales (no GGUF) | MIT | Hugging Face |
| Otras cuantizaciones GGUF de Phi-4-reasoning-plus | 14,66B | Depende del runtime | GGUF | MIT | No disponible en la informacion |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de otro tamaño o familia. La unica comparacion objetiva disponible es con la referencia BF16 del propio modelo (tabla de fidelidad anterior).

## Limitaciones y advertencias

- La distribucion no incluye datos sobre idiomas soportados; el comportamiento multilingue no esta documentado en la informacion proporcionada.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran una degradacion notable: Q2_K cae a 83,69% de acuerdo top-1 en WikiText-2 frente a 99,05% de Q8_0; para tareas de razonamiento se recomienda IQ4_XS o superior.
- Riesgo de alucinacion: no cuantificado en la model card; al ser un modelo de razonamiento, conviene validar salidas en dominios sensibles.
- El modelo base es de tipo conversacional y de razonamiento; no se documenta soporte de vision, audio ni tool calling en esta distribucion.
- Licencia MIT: permite uso comercial segun el texto del repositorio; revisar LICENSE y NOTICE del repo para condiciones adicionales.
- Contexto de hasta 32K: depende del hardware y de la cuantizacion elegida; no se garantiza en configuraciones con poca VRAM.
- No se han publicado metricas de latencia ni throughput; es necesario medirlas en el hardware objetivo antes de dimensionar un servicio.
- La model card no es la del modelo base; para detalles de entrenamiento, alineamiento y limitaciones conviene consultar la ficha de microsoft/Phi-4-reasoning-plus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets/benchmarks del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
