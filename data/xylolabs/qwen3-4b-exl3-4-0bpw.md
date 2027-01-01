# Xylolabs/Qwen3-4B-EXL3-4.0bpw

## Resumen

Qwen3-4B-EXL3-4.0bpw es una version cuantizada en formato EXL3 (ExLlamaV3) de 4.0 bits por peso del modelo Qwen/Qwen3-4B, publicada por Xylolabs en el Hub de Hugging Face. El modelo base pertenece a la familia Qwen3 de Alibaba y esta orientado a generacion de texto y conversacion en ingles y otros idiomas, con una longitud de contexto de 32 768 tokens. La cuantizacion reduce el tamano del checkpoint a 2,891 GB en safetensors, lo que permite ejecutar un modelo de 4B en GPUs de consumo y en servidores con VRAM moderada.

Su relevancia practica reside en el equilibrio entre fidelidad numerica y compresion: segun la model card, el checkpoint alcanza una divergencia KL media de 0,0333 frente a BF16 en una bateria de evaluacion con ExLlamaV3 1.7.5 sobre NVIDIA H200 (8 ventanas de WikiText-2, 8 ventanas held-out y 2 ventanas de chat), con un top-1 medio del 94,62 %. Se distribuye bajo licencia Apache-2.0, lo que facilita el uso comercial, y esta pensado para servirse con motores compatibles con EXL3 como TabbyAPI.

La ficha se centra en los datos disponibles en el Hub y en la model card; los detalles del modelo base no documentados en esa informacion se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B); cuantizacion EXL3 de 4.0 bits por peso |
| Parametros totales | 1.445.558.656 (recuento de pesos del checkpoint), no equivalente al total de parametros del modelo original Qwen3-4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 4.0 bpw; 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-4B (revision `1cfa9a72`), realizada con EXL3, el formato de cuantizacion de ExLlamaV3. Se trata de una cuantizacion de 4.0 bits por peso que combina cuantizacion de grupo con ajuste porfines (calibracion de pesos) para reducir el error respecto al modelo en BF16. No se ha realizado un nuevo entrenamiento del modelo base: el checkpoint hereda las capacidades y datos de entrenamiento del Qwen3-4B original, que no se detallan en la informacion disponible.

Como innovacion destacable, la model card reporta la fidelidad de la cuantizacion medida mediante divergencia KL frente a BF16: 0,0275 en WikiText-2, 0,0480 en held-out, 0,0246 en chat y una media de 0,0333, con un top-1 medio del 94,62 %. Estas medidas se obtuvieron con ExLlamaV3 1.7.5 sobre NVIDIA H200.

## Capacidades

- Generacion de texto y conversacion (pipeline_tag: text-generation; tag: conversational).
- Razonamiento y matematicas: heredadas del modelo base Qwen3; no se aportan datos especificos del checkpoint cuantizado.
- Generacion de codigo y soporte de tool calling / function calling: atribuibles al modelo base Qwen3, sin verificar en la informacion disponible.
- Capacidades multilingues: el tag de idiomas no esta disponible, por lo que no se confirma el conjunto de idiomas.
- Modo thinking con etiquetas think: caracteristica del Qwen3 original; la model card de esta cuantizacion no la documenta explicitamente.
- Compatibilidad con motores EXL3: carga en TabbyAPI / ExLlamaV3 mediante descarga directa del checkpoint.

## Casos de uso

- Atencion al cliente automatizada: el modelo base es conversacional y el checkpoint mantiene la funcionalidad de chat con una fidelidad KL baja (0,0246 en chat), por lo que es adecuado para dialogos multi-turno en entornos con presupuesto de VRAM reducido.
- Asistentes personales en local: al ocupar 2,891 GB en safetensors, puede ejecutarse en GPUs de consumo y ofrecer generacion de texto en cliente sin dependencias de la nube.
- Generacion de codigo asistida en editor: la herencia del Qwen3-4B permite usar el modelo como copiloto local; el rendimiento en codigo no se reporta especificamente en la informacion disponible.
- Prototipado rapido de aplicaciones de IA generativa: es util como modelo de desarrollo en pipelines que luego se escalan a checkpoints de mayor tamano del mismo formato EXL3, manteniendo coherencia de resultados.
- Evaluacion de motores de inferencia: sirve de referencia para comparar el rendimiento de EXL3 frente a BF16 y otras cuantizaciones en tareas de texto, con métricas KL documentadas.
- Despliegue en entornos con requisitos de marca blanca: la licencia Apache-2.0 y el formato EXL3 facilitan integrar el modelo en productos propios sin obligaciones de redistribucion restrictivas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 KL | 0,027495937 |
| Held-out KL | 0,047980742 |
| Chat KL | 0,024567754 |
| Mean KL | 0,033348144 |
| Mean top-1 | 94,6167 % |
| Tamano del checkpoint | 2,891245 GB |
| Referencia | ExLlamaV3 1.7.5 sobre NVIDIA H200, frente a BF16 (8 ventanas WikiText-2, 8 held-out, 2 chat) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el checkpoint EXL3 de 4.0 bits, mas overhead de contexto (memoria KV cache) segun longitud de secuencia.
- GPUs recomendadas: NVIDIA H200 es la plataforma utilizada por el autor para medir la precision; cualquier GPU NVIDIA compatible con EXL3 (Ampere o posterior) es apropiada.
- Cabe en GPU de consumo: si, de forma amplia, dado el tamano de aproximadamente 3 GB; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 (documentado en la model card); otros motores compatibles con EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-EXL3-4.0bpw | 1.445.558.656 (pesos del checkpoint) | no disponible | Apache-2.0 | safetensors (EXL3) | Hugging Face |
| Qwen/Qwen3-4B (BF16) | no disponible | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | no disponible | no disponible | Apache-2.0 | GGUF / otros | Hugging Face |

El modelo se compara directamente con el Qwen3-4B en BF16 (frente al que reporta KL de 0,0333) y con el resto de la escalera EXL3 del autor, cuyos resultados por tamano de checkpoint se publican en `accuracy-by-size.csv`.

## Limitaciones y advertencias

- Cuantizacion a 4 bits: introduce una degradacion medible respecto a BF16 (KL media de 0,0333; top-1 media del 94,62 %), con posible perdida de precision en tareas sensibles.
- Idiomas soportados no documentados en esta model card: conviene verificar el comportamiento en castellano antes de usar en produccion.
- Riesgo de alucinacion: inherente al modelo base y no mitigado por la cuantizacion; no se proporcionan datos especificos sobre tasas de alucinacion.
- Contexto maximo: no confirmado en la informacion disponible; la longitud de contexto debe validarse con el modelo base.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` para atribuciones y avisos.
- Dependencia de ExLlamaV3: el checkpoint EXL3 requiere motores compatibles; no es directamente utilizable en frameworks que solo cargan pesos en safetensors estandar sin soporte EXL3.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte y comunidad limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/tree/263a74089a418e02405573278d215287511dbe5d
- Repositorio de utilidades del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark details: BENCHMARKS.md (incluido en el repositorio del modelo)
- CSV de precision por tamano: accuracy-by-size.csv (incluido en el repositorio del modelo)
