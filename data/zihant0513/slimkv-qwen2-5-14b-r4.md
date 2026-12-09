# Zihant0513/SlimKV-Qwen2.5-14B-r4

## Resumen

SlimKV-Qwen2.5-14B-r4 es una variante del modelo Qwen2.5-14B-Instruct de Alibaba, modificada para aplicar compresion conjunta de la cache KV (key-value) en las dimensiones de token y de caracteristica. Lo publica el usuario Zihant0513 como parte de la coleccion SlimKV, asociada al articulo "SlimKV: Joint Token-Feature KV Cache Compression with Reconstruction-Free Beacon Attention" (arXiv:2610.02953). El sufijo r4 indica una compresion 4x en la dimension de caracteristica de las representaciones KV de tipo beacon, que corresponde a la variante SlimKV-f4 del paper.

El modelo resuelve el problema del coste de memoria de la cache KV en inferencia de contexto largo: en lugar de almacenar todas las representaciones clave-valor de tokens historicos a plena dimension, SlimKV comprime tanto el numero de tokens (mediante un intervalo de beacon configurable) como la dimension de las caracteristicas (factor fijo por modelo), y realiza atencion en espacio latente sin reconstruccion sobre la memoria comprimida. Esto permite reducir el consumo de memoria de la cache sin reentrenar el modelo base desde cero.

La relevancia actual reside en que la ventana de contexto de Qwen2.5-14B-Instruct es de 32.768 tokens y la cache KV a esa longitud, con 48 capas y atencion multi-cabeza con GQA, supone un coste de memoria considerable en despliegues de produccion. SlimKV ofrece un mecanismo de compresion que combina factores de token y de caracteristica para alcanzar reducciones nominales de 8x, 16x o 32x. El modelo se distribuye con licencia Apache 2.0 sobre los pesos, aunque el codigo de inferencia SlimKV tiene licencia NTU de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cache KV comprimida SlimKV (atencion beacon en espacio latente) |
| Parametros totales | 16.179.668.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Qwen2.5-14B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (pesos); codigo SlimKV bajo licencia NTU no comercial |
| Formato de pesos | safetensors |
| Tamano del repo | 32,4 GB |
| Factor de compresion de caracteristica | 4x (variante SlimKV-f4) |
| Factor de compresion de token | configurable via intervalo de beacon |
| Compresion total nominal | producto de factor de token x factor de caracteristica (8x, 16x, 32x segun configuracion) |

## Arquitectura y entrenamiento

SlimKV parte de Qwen2.5-14B-Instruct, un transformer decoder-only con 48 capas, atencion con grouped-query attention y RoPE. La modificacion introducida por SlimKV actua sobre la gestion de la cache KV: comprime conjuntamente la dimension de token (mediante un mecanismo de beacon que agrupa tokens historicos a un intervalo configurable) y la dimension de caracteristica (mediante compresion de bajo rango de las representaciones beacon). Los rangos latentes especificos por capa se asignan de forma adaptativa bajo un presupuesto global de caracteristicas, segun la seccion 3.3 del paper.

La innovacion principal es la atencion en espacio latente sin reconstruccion: durante la decodificacion, el modelo atiende directamente sobre la memoria beacon comprimida sin reconstruir las representaciones a plena dimension, lo que evita el coste computacional de una etapa de reconstruccion. La cola de tokens crudos a plena dimension y los tokens sink se mantienen sin comprimir, de modo que la reduccion real de memoria de la cache es menor que el factor nominal. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; el modelo es un fine-tune del base con los componentes SlimKV anadidos.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada de Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base Qwen2.5-14B-Instruct, no verificadas de forma independiente en esta variante.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en la variante SlimKV.
- Soporte de agentes y razonamiento multi-paso: heredado del base, sujeto a la ventana de contexto efectiva.
- Capacidades multilingues: la model card declara unicamente ingles (`en`); el base soporta mas idiomas, pero esta variante solo declara ingles.
- Capacidad especial: compresion de cache KV en las dimensiones de token y caracteristica, con atencion beacon en espacio latente sin reconstruccion.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Inferencia de contexto largo con memoria limitada: el modelo permite mantener conversaciones o documentos largos con una cache KV comprimida hasta 32x en la memoria historica, reduciendo la VRAM necesaria frente al Qwen2.5-14B-Instruct sin comprimir.
- Servicio de atencion al cliente multi-turno: el intervalo de beacon configurable permite ajustar el equilibrio entre memoria y fidelidad en conversaciones largas, manteniendo la cola de tokens recientes a plena dimension para respuestas precisas.
- Procesamiento de documentos extensos en un solo paso: la compresion de la dimension de caracteristica a 4x reduce el coste de almacenar el historial de tokens, adecuado para resumen y extraccion sobre textos largos.
- Despliegue en servidores con GPUs de memoria media: al reducir la cache KV, el modelo puede servirse en configuraciones donde el Qwen2.5-14B-Instruct a plena cache no cabria con contextos largos.
- Investigacion en compresion de cache KV: el modelo sirve como referencia reproducible de la variante SlimKV-f4 para comparar con f2 y f8 de la misma coleccion.
- Evaluacion de calidad bajo compresion: util para medir la degradacion de calidad al combinar factores de token y caracteristica (t4f4, t2f8, etc.) en tareas de generacion y razonamiento.
- Prototipado de asistentes conversacionales en ingles: el modelo declara soporte de ingles y pipeline de text-generation, adecuado para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las secciones 3.3 y 5.1 y a la tabla 2 del paper (arXiv:2610.02953) para las definiciones de compresion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de calidad bajo compresion en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, los pesos en safetensors ocupan 32,4 GB en el repositorio; en precision completa (fp16/bf16) los 16.179.668.992 parametros requieren aproximadamente 32 GB solo para pesos, mas la cache KV comprimida y el estado de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, se requieren GPUs con al menos 40-48 GB para fp16 (A100 40/80 GB, H100, L40S 48 GB) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no en fp16 en una unica GPU de 24 GB (RTX 4090); requeriria cuantizacion, no documentada para esta variante, o reparto entre varias GPUs.
- Opciones de despliegue: la model card indica que debe usarse la implementacion de inferencia SlimKV correspondiente y que la carga con Transformers sin modificar no esta verificada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion de cache KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimKV-Qwen2.5-14B-r4 | 16.179.668.992 | no disponible (base: 32.768) | 4x en caracteristica, token configurable | Apache 2.0 (pesos); codigo NTU no comercial | Hugging Face, 124 descargas |
| Qwen2.5-14B-Instruct | 14.700 millones aprox. | 32.768 | ninguna | Apache 2.0 | Hugging Face |
| SlimKV-Qwen2.5-14B-r2 | no disponible | no disponible | 2x en caracteristica | Apache 2.0 (pesos) | Hugging Face (coleccion SlimKV) |
| SlimKV-Qwen2.5-14B-r8 | no disponible | no disponible | 8x en caracteristica | Apache 2.0 (pesos) | Hugging Face (coleccion SlimKV) |

Los datos de parametros del Qwen2.5-14B-Instruct y de las variantes r2/r8 no se han verificado en la informacion proporcionada; se indican como referencia aproximada o no disponible.

## Limitaciones y advertencias

- La model card advierte de que la carga con una implementacion de Transformers sin modificar no esta verificada; es necesario usar la implementacion SlimKV del repositorio de GitHub.
- El codigo SlimKV tiene licencia NTU de uso no comercial, aunque los pesos sean Apache 2.0; el uso comercial del pipeline completo requiere revisar ambas licencias.
- La reduccion real de memoria es menor que el factor nominal, porque la cola de tokens crudos y los tokens sink se mantienen a plena dimension.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta verificado.
- La calidad bajo compresion agresiva (factores de token altos combinados con 4x de caracteristica) puede degradarse; no se aportan cifras de evaluacion.
- Riesgo de alucinacion heredado del modelo base, no cuantificado en esta variante.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del Qwen2.5-14B-Instruct.
- El repositorio tiene 124 descargas y 0 likes, por lo que la validacion por parte de la comunidad es muy limitada.
- Los pesos y la configuracion han sido modificados respecto al Qwen2.5-14B original; no es una release oficial de Alibaba (ver MODEL_MODIFICATIONS.md).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zihant0513/SlimKV-Qwen2.5-14B-r4
- Coleccion SlimKV: https://huggingface.co/collections/Zihant0513/slimkv-6ad04fca65b3da5fceae5a21
- Paper SlimKV: https://arxiv.org/abs/2610.02953
- Codigo SlimKV (GitHub): https://github.com/ntuliuteam/SlimKV
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
