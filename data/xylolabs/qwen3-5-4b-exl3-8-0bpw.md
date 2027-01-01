# Xylolabs/Qwen3.5-4B-EXL3-8.0bpw

## Resumen

Xylolabs/Qwen3.5-4B-EXL3-8.0bpw es una cuantizacion EXL3 (ExLlamaV3) del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs. El checkpoint se distribuye en formato safetensors optimizado para el motor de inferencia exllamav3 y esta pensado para cargarse directamente en runners que soporten EXL3, como TabbyAPI. El objetivo de la publicacion es ofrecer una version comprimida del modelo base que reduzca el espacio en disco y los requisitos de memoria, manteniendo una fidelidad numerica muy alta respecto al checkpoint original en BF16.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5, orientada a generacion de texto y conversacion. Segun los metadatos del Hub, el checkpoint completo tiene 2.977.164.288 parametros y el repositorio ocupa 6,0 GB, de los cuales el archivo de pesos `model.safetensors` son 5,954570 GB en cuantizacion de 8,0 bits por peso (bpw). El autor declara una divergencia KL media de 0,000447311 y una coincidencia top-1 media del 99,2189 % frente a BF16 en sus mediciones con ExLlamaV3 1.7.5 sobre H200.

Es relevante ahora porque permite ejecutar un modelo de ~3.000 millones de parametros con calidad casi equivalente a BF16 en entornos donde la memoria es un limite, siempre que el runtime disponga de soporte EXL3. La licencia Apache-2.0 facilita su integracion en productos y pipelines propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B); cuantizacion EXL3 para exllamav3 |
| Parametros totales | 2.977.164.288 |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 8,0 bpw (8 bits por peso); sin otras variantes publicadas en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El articulo publicado no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que deriva de Qwen/Qwen3.5-4B en el commit `851bf6e806`. Los metadatos del Hub identifican la arquitectura como `qwen3_5` y confirman que el modelo es de tipo transformer. No se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas del modelo base.

Lo que si documenta el autor es el proceso de cuantizacion: pesos EXL3 a 8,0 bits por peso generados con ExLlamaV3 1.7.5. El checkpoint incluye la plantilla de chat original del modelo base, lo que evita tener que reinyectarla manualmente. La evaluacion de fidelidad se realizo sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out en NVIDIA H200, midiendo divergencia KL y coincidencia top-1 frente a BF16.

## Capacidades

- Generacion de texto y conversacion: el checkpoint conserva la plantilla de chat del modelo base.
- Instrucciones conversacionales multi-turno: la plantilla de chat incluida permite uso directo en runners de chat.
- Integracion con motores compatibles con exllamav3, como TabbyAPI, mediante carga del checkpoint EXL3.
- Fidelidad numerica elevada respecto a BF16: coincidencia top-1 media del 99,2189 % en la evaluacion del autor.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, idiomas) no estan documentadas en la informacion disponible y dependen del modelo Qwen/Qwen3.5-4B original.

## Casos de uso

- Despliegue en memoria limitada: cargar el checkpoint EXL3 8,0 bpw (5,954570 GB de pesos) en GPUs donde el BF16 equivalente no cabe con comodidad, siempre que el runtime sea exllamav3 o compatible (por ejemplo, TabbyAPI).
- Servidor de chat interno con TabbyAPI: el repositorio documenta el flujo de descarga y arranque (`hf download ... --local-dir` y `./start.sh --model-name`), lo que facilita levantar un endpoint de chat sobre la plantilla original.
- Evaluacion comparativa de cuantizaciones: usar las metricas KL y top-1 publicadas (KL media 0,000447311; top-1 99,2189 %) como referencia para decidir si esta cuantizacion es aceptable en un pipeline concreto.
- Prototipado de aplicaciones de generacion de texto en local: el tamano de ~3.000 millones de parametros y 6,0 GB de repositorio permiten experimentar con inferencia en una sola GPU sin infraestructura distribuida.
- Integracion en pipelines de inferencia sobre NVIDIA H200 u otras GPUs de datacenter: el autor valido el checkpoint con ExLlamaV3 1.7.5 en H200, por lo que es un entorno de referencia probado.
- Base para fine-tuning o derivaciones: al estar bajo Apache-2.0 y conservar la plantilla de chat, sirve como punto de partida para productos propietarios que requieran redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | Valor |
|---|---:|
| Tamano del archivo de pesos | 5,954570 GB |
| WikiText-2 KL | 0,000338791 |
| Chat KL | 0,000787991 |
| Held-out KL | 0,000215152 |
| KL media | 0,000447311 |
| Coincidencia top-1 media | 99,2189 % |
| Entorno de medida | ExLlamaV3 1.7.5 en NVIDIA H200; 80 ventanas WikiText-2, 40 chat, 40 held-out |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5,954570 GB en EXL3 8,0 bpw; a eso hay que sumar memoria para el contexto KV y overhead del runtime, no cuantificado en la informacion disponible.
- GPU recomendada por el autor para la evaluacion: NVIDIA H200.
- Cabe en GPU de consumo: no disponible (no se documenta compatibilidad ni VRAM efectiva en consumer GPU; depende del soporte EXL3 de exllamav3 y de la longitud de contexto).
- Opciones de despliegue: exllamav3, TabbyAPI (documentado en la model card); otros servidores (vLLM, llama.cpp, Ollama, TGI) no estan confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-EXL3-8.0bpw | 2.977.164.288 | no disponible | safetensors EXL3 8,0 bpw | Apache-2.0 | Cuantizacion EXL3; KL media 0,000447311; top-1 99,2189 % |
| Qwen/Qwen3.5-4B (BF16) | ~3B | no disponible | safetensors | Apache-2.0 (segun repositorio derivado) | Modelo base de referencia; pesos notablemente mayores |
| Otras cuantizaciones de ~3B (GGUF, AWQ, GPTQ) | ~3B | no disponible | GGUF / safetensors | variable | No disponible en la informacion proporcionada; no se comparan cifras |

## Limitaciones y advertencias

- Dependencia de runtime: el formato EXL3 solo es utilizable con exllamav3 o servidores compatibles (TabbyAPI); no se puede cargar en motores que no soporten esta cuantizacion.
- Evaluacion limitada: el autor solo publica metricas de fidelidad KL/top-1 frente a BF16; no hay benchmarks de tareas ni evaluaciones de seguridad.
- Metadatos incompletos: no se documentan longitud de contexto, idiomas soportados ni capacidad de tool calling o agentes en este repositorio.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de ~3B; no hay datos especificos para esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantizacion en la informacion disponible.
- Fecha de creacion del repositorio: 2027-01-01, con 0 descargas y 0 likes en el momento de la consulta; disponibilidad y mantenimiento no verificados.
- Licencia Apache-2.0: permite uso comercial siempre que se respeten las obligaciones de atribucion y avisos del proyecto (LICENSE y NOTICE).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Detalles de benchmark (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio
- Recursos graficos referenciados en la model card: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
