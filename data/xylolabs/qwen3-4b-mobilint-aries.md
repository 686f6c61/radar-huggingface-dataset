# Xylolabs/Qwen3-4B-Mobilint-ARIES

## Resumen

Qwen3-4B-Mobilint-ARIES es un paquete de pesos cuantizados del modelo base Qwen/Qwen3-4B, empaquetados en formato `.mxqpack` para su ejecucion sobre aceleradores neuronales (NPU) Mobilint ARIES MLA100. El artefacto lo publica Xylolabs Inc. y se distribuye con licencia Apache 2.0, manteniendo la relacion de derivacion "quantized" declarada sobre Qwen3-4B.

El valor diferencial no es una mejora de capacidades linguisticas, sino la portabilidad a hardware especifico: los archivos se compilan con `aries-open-compiler` y se ejecutan con `aries-open-runtime` sobre `aries-open-driver`, exponiendo metricas de precision (divergencia KL, top-1), consumo energetico y velocidad medidas sobre una MLA100 real con firmware 1.2.8. La coleccion incluye seis variantes que cubren pesos de 4, 6 y 8 bits con activaciones de 8 o 16 bits, lo que permite elegir el compromiso entre huella de memoria, fidelidad numerica y latencia.

Es relevante ahora porque demuestra un flujo de despliegue completo en NPU de borde para un modelo de 4B parametros: desde 2.927 MiB de DRAM con la variante W4A16 hasta 3.883 MiB con las W8A16, con rendimientos de 11,40 a 17,06 tokens/s en decodificacion y MMLU estable en el rango 67,2-68,4 % en las cinco variantes evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B); no se detalla el tipo exacto en la informacion disponible |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica: no es un modelo MoE segun la informacion disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W6A16 Global8, W8/W6A16 Global8, W8A16 Global8 (m64/h4), W8A16 4-core, W8A8 4-core, W4A16 mixed W8/s8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (paquetes para runtime ARIES / MLA100); no hay safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y no ha sido reentrenado: el repositorio contiene unicamente artefactos cuantizados. La cuantizacion se realiza mediante herramientas de Xylolabs (se referencia el repositorio `tensix-bfp-gptq`) y se compila con `aries-open-compiler` (ficheros de 6 bits compilados con v0.2.0, el fichero Global8 de 8 bits con v0.1.1 y el resto con v0.1.0) para ejecutarse sobre `aries-open-runtime` y `aries-open-driver` en `/dev/aries0`.

Las variantes Global8 procesan 64 tokens de prompt a la vez (campo `m64`), mientras que las variantes 4-core procesan un token por paso, lo que explica las diferencias de prefill (pp128 de 462-656 ms frente a pp51 de 3.028-3.868 ms). La evaluacion de calidad compara contra BF16 sobre 2.048 tokens de WikiText-2; no se describe en la informacion proporcionada si el proceso de cuantizacion empleo calibracion adicional, dataset de calibracion ni tecnicas mas alla de la mencionada GPTQ implicita en el nombre del repositorio de herramientas. No hay datos sobre RLHF/DPO adicional ni sobre datos de entrenamiento, ya que corresponderian al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas cubiertos por el modelo base (politica multilingue).
- Razonamiento y generacion de codigo heredados de Qwen3-4B, sujetos a la perdida por cuantizacion descrita en las metricas KL y top-1.
- Modo conversacional (`--chat` en `aries-rt pack-llm`) con plantilla de chat del modelo base.
- Ejecucion en el acelerador NPU MLA100 mediante los bundles `.mxqpack`.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no confirmado en la informacion proporcionada para este empaquetado concreto.
- Capacidades de vision o audio: no disponibles; la tarea declarada es text-generation.

## Casos de uso

- Inferencia local en dispositivos con NPU Mobilint MLA100: el bundle W6A16 Global8 ocupa 2.936 MiB de DRAM y sostiene 17,06 tokens/s con 24,20 W, apto para sobremesa o appliances dedicadas al consumo de energia de 1,418 J/token.
- Asistentes de texto embebidos en appliances de bajo consumo: la variante W4A16 mixed reduce la huella a 2.927 MiB con 22,61 W, pensada para casos donde prime el minimo consumo energetico por token en lugar de la fidelidad numerica.
- Generacion de codigo y documentacion asistida en entornos sin GPU: el paquete funciona sobre el runtime ARIES y no exige CUDA, lo que permite integrarlo en estaciones de trabajo con la NPU dedicada.
- Procesamiento de lotes con prefill por bloques de 64 tokens: las variantes Global8 amortiguan el coste de prefill (pp128 de 462-656 ms) y son adecuadas para aplicaciones donde entra prompt largo antes de generar.
- Evaluacion de cuantizacion y calibracion: el repo aporta datos de KL, top-1 y MMLU por variante, utiles como referencia comparativa al diseñar pipelines de cuantizacion propios sobre Qwen3-4B.
- Servicio multilingue ingles-coreano en edge: el soporte declarado de ambos idiomas permite desplegar tareas de traduccion o atencion basica en regiones con carga mixta.

## Benchmarks y rendimiento

Datos medidos sobre MLA100 con firmware 1.2.8, decodificacion greedy y 128 tokens generados. Calidad frente a BF16 sobre 2.048 tokens de WikiText-2.

| Fichero | Precision | Tamano | DRAM NPU | Calidad | MLA100 (prefill / tg128) |
|---|---|---:|---:|---|---|
| `qwen3_4b_w6a16o16_global8.mxqpack` | W6A16, Global8 | 3,87 GB | 2.936 MiB | KL 0,0107, top-1 95,31 %, MMLU 68,2 % | pp128 656 ms / 17,06 tok/s, 24,20 W, 1,418 J/tok |
| `qwen3_4b_w8w6a16o16_global8.mxqpack` | W8/W6A16, Global8 | 4,36 GB | 3.400 MiB | KL 0,0042, top-1 96,78 %, MMLU 67,5 % | pp128 560 ms / 15,45 tok/s, 24,51 W, 1,587 J/tok |
| `qwen3_4b_w8a16o16_global8_m64_h4.mxqpack` | W8A16, Global8 | 4,87 GB | 3.882 MiB | KL 0,0030, top-1 97,80 %, MMLU 67,2 % | pp128 462 ms / 13,95 tok/s, 24,74 W, 1,771 J/tok |
| `qwen3_4b_w8a16_4core.mxqpack` | W8A16, 4-core | 4,85 GB | 3.883 MiB | KL 0,0023, top-1 98,00 %, 7/8 QA | pp51 3.868 ms / 11,40 tok/s |
| `w8a8/qwen3_4b_w8a8_4core.mxqpack` | W8A8, 4-core | 4,85 GB | 3.874 MiB | KL 0,0341, top-1 89,50 %, MMLU 68,4 % | pp51 3.724 ms / 11,72 tok/s |
| `w4a16/qwen3_4b_w4a16o16_mixedw8_s8.mxqpack` | W4A16 mixed | 3,80 GB | 2.927 MiB | KL 0,1028, top-1 88,13 %, MMLU 67,2 % | pp51 3.028 ms / 13,92 tok/s, 22,61 W, 1,624 J/tok |

Segun el autor, la variante W6A16 Global8 decodifica un 22 % mas rapido que la W8A16 Global8 y usa un 24 % menos de DRAM; las cinco variantes con MMLU evaluado se mantienen en el mismo nivel estadistico.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES MLA100 con firmware 1.2.8 (referencia de las mediciones).
- Memoria: de 2.927 MiB a 3.883 MiB de DRAM de la NPU segun variante; el repo pesa 26,6 GB por incluir los seis bundles.
- Software: `aries-open-driver` y `aries-rt` de `aries-open-runtime` v0.1.5 o superior en `/dev/aries0`; versiones anteriores tokenizan incorrectamente tailandes, hindi y escrituras similares.
- Compilador: `aries-open-compiler` (v0.2.0 para ficheros de 6 bits, v0.1.1 para Global8 de 8 bits, v0.1.0 para el resto).
- GPU consumer (RTX 4090 y similares): no aplica; el formato `.mxqpack` no esta soportado por backends CUDA como vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Rendimiento: 11,40-17,06 tokens/s en decodificacion; prefill de 462-656 ms para 128 tokens en variantes Global8 y de 3.028-3.868 ms para 51 tokens en variantes 4-core.
- Inicio rapido: `hf download Xylolabs/Qwen3-4B-Mobilint-ARIES --local-dir qwen3-4b-aries` y `aries-rt pack-llm qwen3-4b-aries/qwen3_4b_w6a16o16_global8.mxqpack --chat --prompt "..." --max-tokens 32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Mobilint-ARIES | 4B (cuantizado W4-W8) | No disponible | `.mxqpack` | Apache 2.0 | NPU Mobilint MLA100 |
| Qwen/Qwen3-4B | 4B | No disponible | safetensors | Apache 2.0 | GPU convencional (CUDA) |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | No disponible | GGUF, safetensors | Apache 2.0 | CPU, GPU, Apple Silicon |

La comparativa detallada con alternativas de cuantizacion para NPU no esta disponible en la informacion proporcionada; no se dispone de benchmarks cruzados frente a otros bundles del mismo formato.

## Limitaciones y advertencias

- Dependencia estricta de hardware y runtime propietarios o especificos (MLA100, `aries-open-driver`, `aries-rt`); el modelo no es portable a stacks habituales de inferencia.
- Las variantes con cuantizacion agresiva pierden fidelidad: la W4A16 mixed alcanza KL 0,1028 y top-1 88,13 %, frente a KL 0,0023 y top-1 98,00 % de la W8A16 4-core.
- Las variantes 4-core tienen un prefill mucho mas lento (uno a 51 tokens frente a bloques de 64 en Global8), lo que penaliza prompts largos.
- Requiere `aries-open-runtime` v0.1.5 o superior: versiones anteriores producen tokenizacion incorrecta en escrituras como tailandes e hindi.
- La evaluacion de calidad se limita a 2.048 tokens de WikiText-2 y MMLU; no hay datos publicados de HumanEval, GSM8K ni otras tareas en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: heredados de Qwen3-4B y potencialmente amplificados por la cuantizacion; no se detallan estudios de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las marcas Mobilint y ARIES son propiedad de Mobilint, Inc.; el proyecto declara no estar afiliado, respaldado ni patrocinado por dicha empresa.
- La fecha de ultima actualizacion muestra anadidos recientes (2026-12-22) con dos ficheros de 6 bits, uno de ellos nuevo predeterminado; conviene fijar la version del bundle en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Detalle de benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Aviso legal del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES/blob/main/NOTICE
