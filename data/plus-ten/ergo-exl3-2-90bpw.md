# Plus-Ten/Ergo-EXL3-2.90bpw

## Resumen

Ergo EXL3 2.90 bpw es una cuantización de precisión mixta del modelo Ergo, un transformer de tipo mezcla de expertos (MoE) publicado originalmente por Amazon bajo la licencia Amazon Ergo Open Weight. El pack lo distribuye el usuario Plus-Ten en Hugging Face y deriva directamente del empaquetado EXL3 de 3.08 bits por peso de HawkBearPig, que a su vez cuantiza los pesos BF16 oficiales de Amazon (Amazon-FMR/Ergo-bf16). El objetivo es reducir el espacio ocupado por los expertos enrutados para liberar memoria de caché KV y permitir contextos de hasta un millón de tokens en hardware de gama alta de consumo profesional.

La particularidad tecnica es que no se recuantiza el modelo entero: solo 23 matrices de expertos enrutados bajan un bit (de 3 a 2 bits en las capas up de las capas 9 a 21, y de 4 a 3 bits en varias matrices down y up de capas superiores), mientras el resto de tensores, el layout y los nombres de fichero se mantienen idénticos al pack de 3.08 bpw. Esto permite que cualquier runtime que cargue el pack de 3.08 cargue también este sin cambios. El resultado baja el peso de los expertos por rango de 96,21 GiB a 90,46 GiB en tensor parallel 4, lo que en cuatro DGX Spark (GB10) amplía el pool de KV de 0,55M a 1,26M tokens.

Es relevante porque demuestra una estrategia de cuantización selectiva guiada por el ruido medido por matriz, manteniendo una fidelidad cercana al pack de mayor precisión: la divergencia KL global frente al pack de 3.08 es de 0,0110 y la concordancia de tokens del 98,32 %. El repositorio ocupa 410,4 GB y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) cuantizado en formato EXL3 (exllamav3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens en 4x DGX Spark GB10 con tensor parallel 4 (pool KV de 1,26M tokens) |
| Tipos de cuantizacion | EXL3 de precisión mixta, 2,9017 bits por peso de media; matrices up en 2-4 bits y down en 3 bits |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors por capas (layer-NNN.safetensors) con config.json, requant_report.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) desarrollado por Amazon, con matrices de expertos enrutados y matrices compartidas. La cuantización EXL3 se realizó con exllamav3 (commit 56e52987) y el flujo ergoq para los pasos de expertos: 720 filas de calibración, Hessianos calculados sobre el propio stream cuantizado del pack con los cambios previos ya instalados, forma de afinidad eps 0,01 + 65.536 filas planas, lotes de 16 expertos, semilla igual al número de capa, codebook mul1 y Hessiano escalado.

La innovación de este pack es la selección de las 23 matrices a degradar: se rankearon a partir del quantization_report.json del pack de 3.08 bpw combinando el ruido de stream medido de cada matriz, los pesos de capa del pack y el coste medido de un bit adicional. Cada matriz degradada se recuantizó desde BF16 con un bit menos, no añadiendo ruido sobre el pack anterior. Tras el cambio, las capas 1-21 usan up en 2 bits y down en 3 bits, y las capas 22-63 usan up en 3-4 bits y down en 3 bits. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación de código fuente, con una divergencia KL frente al pack de 3.08 de 0,0082 y un 98,50 % de concordancia de tokens.
- Redacción técnica y prosa literaria con alta fidelidad (KL de 0,0059 y 0,0051 respectivamente).
- Function calling y tool calling: en sesiones de NousResearch/hermes-function-calling-v1 la divergencia es la más baja de todas las categorías (KL 0,0014, 99,39 % de concordancia).
- Soporte de contexto largo: el pool KV ampliado permite peticiones de hasta 1M tokens en el hardware de referencia.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales de contexto largo: con un pool KV de 1,26M tokens en cuatro DGX Spark GB10, se pueden mantener sesiones multi-turno con documentos extensos sin truncar el historial.
- Automatización de function calling en producción: la baja divergencia en sesiones de tool calling (KL 0,0014) lo hace adecuado para pipelines de agentes que invocan APIs externas de forma repetida.
- Generación de código en entornos con recursos limitados: 410 GB de pesos frente a los 626 GB del MXFP4 oficial permiten desplegarlo en menos nodos manteniendo una fidelidad de código del 98,50 % respecto al pack de 3.08.
- Redacción técnica y documentación: la divergencia de 0,0059 en escritura técnica lo hace viable para generar documentación de producto o referencias de API.
- Procesamiento de repositorios completos: el contexto de 1M tokens permite analizar codebases enteras en una sola pasada para tareas de revisión o resumen.
- Despliegue en clústeres pequeños de GPUs profesionales: el formato EXL3 y el soporte de tensor parallel 4 permiten servirlo en cuatro máquinas de 128 GB en lugar de requerir hardware de mayor escala.
- Investigación sobre cuantización selectiva: sirve como referencia reproducible para estudiar el impacto del ruido por matriz en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

Los datos disponibles comparan este pack con el de 3.08 bpw y con BF16, no con benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Texto | 3.08 vs BF16 | Amazon MXFP4 vs BF16 | KL 3.08 → 2.90 | Concordancia con 3.08 |
|---|---:|---:|---:|---:|
| Sesiones de chat | 0,0113 | 0,0140 | 0,0067 | 97,90 % |
| Function calling (10 sesiones) | — | — | 0,0014 | 99,39 % |
| Tool-call sessions | 0,1111 | 0,1104 | 0,0361 | 95,64 % |
| Código fuente | 0,0131 | 0,0143 | 0,0082 | 98,50 % |
| Escritura técnica | 0,0155 | 0,0126 | 0,0059 | 99,22 % |
| Prosa literaria | 0,0061 | 0,0053 | 0,0051 | 99,46 % |
| Conjunto total (29.161 posiciones) | 0,0237 | 0,0250 | 0,0110 | 98,32 % |

La distancia estimada frente a BF16 del pack de 2.90 es de aproximadamente 0,030 (0,0237 + 3/5 × 0,0110), inferior a la del MXFP4 oficial de Amazon (0,0250) pese a ocupar 410 GB frente a 626 GB.

## Requisitos de hardware

- Peso de los expertos enrutados por rango: 90,46 GiB con tensor parallel 4 (frente a 96,21 GiB del pack de 3.08).
- Repositorio completo: 410,4 GB en disco.
- Hardware de referencia: cuatro DGX Spark con GB10 y 128 GB cada una, en tensor parallel 4, con 5,75 GiB por rango destinados a caché KV.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB); requiere un clúster de varias máquinas o GPUs profesionales de gran memoria.
- Despliegue mediante exllamav3 (formato EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Bits por peso | Tamaño | Contexto | Fidelidad vs BF16 | Licencia |
|---|---|---:|---|---:|---|
| Ergo EXL3 2.90 bpw (este) | 2,9017 | 410 GB | hasta 1M tokens en 4x GB10 | ~0,030 (estimado) | amazon-ergo-open-weight-license |
| Ergo EXL3 3.08 bpw | 3,0808 | no disponible | no disponible | 0,0237 | amazon-ergo-open-weight-license |
| Amazon Ergo MXFP4 | 4 (MXFP4) | 626 GB | no disponible | 0,0250 | amazon-ergo-open-weight-license |
| Amazon Ergo MXFP8 | 8 (MXFP8) | no disponible | no disponible | no disponible | amazon-ergo-open-weight-license |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara cobertura multilingüe.
- El pack degrada deliberadamente 23 matrices de expertos, lo que cuadruplica el ruido de stream en esas capas (por ejemplo, de 3,58e-4 a 1,59e-3 en la capa 9 up).
- La mayor divergencia se da en tool-call sessions (KL 0,0361, concordancia 95,64 %), el punto más débil del pack.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K), por lo que la evaluación se limita a métricas de divergencia de distribución.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial.
- El tamaño de 410 GB y la necesidad de tensor parallel 4 limitan el despliegue a infraestructura especializada.
- No se dispone de información sobre sesgos, riesgo de alucinación ni proceso de alineación del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plus-Ten/Ergo-EXL3-2.90bpw
- Pack base de 3.08 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Pesos BF16 oficiales: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Release MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Release MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
