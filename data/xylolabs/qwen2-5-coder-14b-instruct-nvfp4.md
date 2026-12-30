# Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) del modelo Qwen2.5-Coder-14B-Instruct, desarrollado por Alibaba Qwen y empaquetado por Xylolabs. El original es un transformer decoder-only de 14.000 millones de parametros especializado en generacion de codigo y tareas conversacionales, con una ventana de contexto nativa de 32.768 tokens.

El modelo resuelve el problema de servir un modelo de codigo de 14B en GPUs con memoria limitada. Frente a los pesos BF16 originales (aproximadamente 28 GB), esta version NVFP4 ocupa 10,55 GB en disco, lo que permite ejecutarla en una unica GPU de 24 GB con vLLM. La cuantizacion emplea el formato NVFP4 de NVIDIA y la herramienta modelopt, con cuantizacion de pesos a 4 bits y activaciones en 16 bits (W4A16).

Es relevante porque los pesos se publicaron el 13 de diciembre de 2026 y se actualizaron por ultima vez el 28 de diciembre de 2026, tras un cambio en los tres shards de pesos el 23 de diciembre. El autor reporta una divergencia KL media de 0,0124 respecto a BF16 y una coincidencia top-1 del 94,8 %, lo que permite usar el modelo en produccion con una perdida de calidad acotada y medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2); pesos cuantizados NVFP4 (W4A16) |
| Parametros totales | 14B (modelo base Qwen2.5-Coder-14B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM: `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16), etiqueta adicional "8-bit" en los tags del repo; cuantizacion via modelopt |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards; tamano total del repo 10,5 GB) |
| Tamano de los pesos | 10,55 GB |
| Cache KV para 32K | 6,4 GB |
| Framework de inferencia | vLLM 0.35.0 (cuantizacion `modelopt_fp4`) |
| Descargas / likes | 805 descargas / 0 likes |
| Fecha de publicacion | 13-12-2026 (actualizado el 28-12-2026) |

## Arquitectura y entrenamiento

El modelo base, Qwen2.5-Coder-14B-Instruct, es un transformer decoder-only con atencion por ventanas deslizantes combinada con atencion completa, QKV bias, RoPE y normalizacion RMSNorm. La ficha de Xylolabs no detalla la arquitectura interna ni los datos de entrenamiento del modelo base: se limita a indicar que es una cuantizacion del checkpoint instruct de Qwen2.5-Coder-14B.

La innovacion tecnica del checkpoint es la cuantizacion NVFP4 (W4A16) realizada con NVIDIA modelopt. Los pesos se almacenan en bloques de 4 bits con escalas compartidas para las capas que vLLM fusiona. El autor documenta una evaluacion de calidad comparando con BF16: KL media de 0,0124 en la media de tres conjuntos (WikiText-2, chat y texto retenido), con 94,8 % de coincidencia top-1 en la prediccion del siguiente token. El repositorio se actualizo el 23 de diciembre de 2026 para reemplazar los tres shards de pesos tras unificarse las escalas de las capas fusionadas por vLLM.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredado de Qwen2.5-Coder).
- Razonamiento y matemticas aplicadas a tareas de programacion (explicacion de codigo, depuracion, refactorizacion).
- Mode instruct con soporte de conversacion multi-turno.
- Tool calling / function calling: no documentado de forma explicita en la card del checkpoint; la card remite a la ficha original de Qwen para las capacidades heredadas.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas en la card).
- Vision y audio: no soportadas.
- Inferencia compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Asistente de codigo en IDE o terminal: el modelo de 14B especializado en codigo puede completar y explicar fragmentos con un contexto de 32K tokens, util para ficheros completos y repositorios pequenos. La version NVFP4 reduce la VRAM a 24 GB y permite mantenerlo en una sola GPU.
- Depuracion y refactorizacion de codigo: con el contexto largo y el modo instruct, se pueden pasar trazas de error, ficheros relacionados y reproducir pasos de refactorizacion en conversaciones multi-turno.
- Generacion de pruebas unitarias: el modelo puede generar tests a partir de firmas y documentacion del codigo, aprovechando el contexto de 32K para incluir la interfaz completa de un modulo.
- Integracion en pipelines CI/CD: mediante vLLM como servidor compatible con la API de OpenAI, se puede exponer el modelo para revisiones automatizadas de cambios o generacion de descripciones de pull requests.
- Agentes de codigo: la combinacion de mode instruct y tool calling (segun la ficha original) permite usarlo como cerebro de agentes que ejecutan funciones, aunque la card del checkpoint no lo documenta explicitamente.
- Evaluacion comparada frente al original: los datos de KL y top-1 del repositorio permiten comparar en produccion la degradacion de cuantizacion antes de adoptar NVFP4 como reemplazo de BF16.
- Servicio en GPU de 24 GB: al caber en una RTX 4090 o L4 con vLLM y 32K de contexto (10,55 GB de pesos + 6,4 GB de cache KV), es un candidato para despliegues on-premise.

## Benchmarks y rendimiento

Solo hay datos de fidelidad a BF16 reportados por el autor; no hay benchmarks de tareas (SWE-Bench, HumanEval, MMLU, etc.) en la card del checkpoint. La ficha remite a la card original de Qwen2.5-Coder-14B-Instruct para el rendimiento del modelo base.

| Metrica | Valor (NVFP4) |
|---|---|
| Tamano en disco (GB) | 10,55 |
| WikiText-2 KL | 0,0131 |
| Chat KL | 0,0121 |
| Texto retenido KL | 0,0119 |
| Media KL | 0,0124 |
| Coincidencia Top-1 respecto a BF16 | 94,8 % |

No se han publicado resultados de benchmarks de tareas (HumanEval, MMLU, GSM8K, SWE-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,55 GB de pesos + 6,4 GB de cache KV para 32K de contexto; con buffers de vLLM, aproximadamente 24 GB en total.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia de la card con vLLM 0.35.0); practicamente cualquier GPU con 24 GB o mas y soporte NVFP4 (por ejemplo RTX 4090, L4 en configuraciones reducidas, L40S, A100, H100). El uso de NVFP4 requiere kernels especificos, por lo que no es portable a GPUs sin soporte de FP4.
- Cab en GPU de consumo: si, en GPUs de 24 GB con soporte NVFP4 y vLLM compatible (RTX 4090 como referencia orientativa).
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --max-model-len 32768`. El checkpoint no se describe para llama.cpp ni Ollama; el formato NVFP4/modelopt no es habitual en esas herramientas.
- Latencia y throughput estimados: no disponible (la card no aporta cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 | 14B | 32K | KL 0,0124 vs BF16; Top-1 94,8 % | Apache-2.0 | HF, vLLM 0.35.0, 10,55 GB |
| Qwen/Qwen2.5-Coder-14B-Instruct (BF16) | 14B | 32K | Referencia sin cuantizar | Apache-2.0 | HF, vLLM, llama.cpp (via GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K | Menor, benchmarks en ficha original de Qwen | Apache-2.0 | HF |
| Qwen2.5-Coder-32B-Instruct | 32B | 32K | Mayor, benchmarks en ficha original de Qwen | Apache-2.0 | HF |

El checkpoint NVFP4 se diferencia del BF16 en que reduce el espacio en disco de ~28 GB a 10,55 GB y permite ejecutarlo en una GPU de 24 GB con 32K de contexto, a cambio de una degradacion medida (KL 0,0124; 94,8 % de coincidencia top-1). Los modelos de 7B y 32B son alternativas de distinto tamano; el primero cabe en GPUs menores pero con menor calidad; el segundo tiene mejor rendimiento probablemente pero no cabe en una 24 GB salvo con cuantizaciones extremas. No se han aportado benchmarks de tareas para establecer comparativas de rendimiento cuantitativas del modelo base en esta ficha; deben consultarse en la card de Qwen.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medida: KL media de 0,0124 y 94,8 % de coincidencia top-1 respecto a BF16, lo que puede afectar a tareas muy sensibles (codigo de baja incidencia, tests de frontera).
- Requiere GPU con soporte FP4 y kernels de vLLM `modelopt_fp4`; no es portable a entornos CPU ni a muchas GPUs de generaciones anteriores.
- La card del checkpoint no lista idiomas ni capacidades explicitas de tool calling; es necesario consultar la ficha original de Qwen2.5-Coder-14B-Instruct para conocer las capacidades heredadas.
- Riesgo de alucinacion de codigo y APIs inexistentes, propio de los modelos de codigo de este tamano; conviene validar las salidas con tests.
- Sesgos: no documentados en la ficha; el modelo hereda los del entrenamiento del base Qwen.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse el NOTICE y la licencia del modelo base.
- Los shards de pesos se reemplazaron el 23 de diciembre de 2026; si se descargo antes de esa fecha, hay que volver a descargarlos para tener las escalas unificadas de las capas fusionadas por vLLM.
- El contenido de `BENCHMARKS.md` no se incluye en el material proporcionado; no se pueden verificar las comparaciones con otros publicadores.
- El recuento de parametros del repositorio no esta verificado por el autor; las cifras de 14B provienen del nombre del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-coder-14b-instruct-nvfp4/
- Repositorio de Xylolabs (referenciado en las imagenes de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: ./BENCHMARKS.md (ruta relativa dentro del repo de Hugging Face)
- Licencia y avisos: ./LICENSE y ./NOTICE (rutas relativas dentro del repo de Hugging Face)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
