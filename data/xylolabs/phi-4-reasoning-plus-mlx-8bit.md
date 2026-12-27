# Xylolabs/Phi-4-reasoning-plus-MLX-8bit

## Resumen

Phi-4-reasoning-plus-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs con el formato y la libreria MLX de Apple. El objetivo es ofrecer la variante orientada a razonamiento de la familia Phi-4 en Apple Silicon, reduciendo el peso de los pesos a 15,58 GB mediante cuantizacion afin de 8 bits con grupo de 64. El modelo conserva las capacidades de generacion de texto, conversacion y razonamiento del modelo base.

La relevancia practica reside en el equilibrio entre fidelidad y memoria: segun el autor, frente a la referencia en BF16 se mantiene una divergencia KL media de 0,000669 en WikiText-2 y una tasa de acuerdo top-1 del 98,35%, con 0,000452 de KL y 98,73% de top-1 en prosa reservada. Esta cuantizacion esta acompanada por una version de 4 bits (Xylolabs/Phi-4-reasoning-plus-MLX-4bit) de 8,57 GB, pensada para equipos con menos memoria.

El repositorio ocupa 15,6 GB y se distribuye bajo licencia MIT, con soporte de la libreria MLX y la libreria mlx-lm para ejecucion. La model card no documenta parametros totales ni longitud de contexto original del modelo base, por lo que estos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia phi3, segun tags del repositorio); detalles del bloque no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no se considera verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; la tabla de hardware del autor indica contextos practicos de 8K con 24 GB y de 32K con 36 GB o mas |
| Tipos de cuantizacion | 8 bits, esquema MLX affine con grupo de 64 y normas, escalas y sesgos en BF16; variante de 4 bits (OBS) publicada por separado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX), repositorio de 15,6 GB; pesos cuantizados de 15,58 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint microsoft/Phi-4-reasoning-plus en su revision `69baf852`, etiquetado en el repositorio con el tipo de arquitectura phi3. La cuantizacion применada es de 8 bits en formato affine de MLX con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para limitar la perdida de precision. El autor describe tambien una variante de 4 bits cuantizada mediante OBS (optimizacion post-entrenamiento basada en compensacion).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones especificas de decodificacion o atencion. La metrica publicada para evaluar la cuantizacion es la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Razonamiento y resolucion de problemas, heredados de la variante reasoning-plus del modelo base.
- Ejecucion local en Apple Silicon mediante la libreria MLX y mlx-lm.
- Integracion en flujos de agentes a traves de mlx-lm, segun el ejemplo de la model card para agentes de codigo.
- Compatibilidad con las funciones de la libreria mlx-lm (generacion por linea de comandos y API de Python).
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en MacBook Pro y Mac mini de 24 GB: el modelo cabe en memoria unificada con un contexto practico de 8K, lo que permite uso privado sin conexion en maquinas de escritorio Apple.
- Estaciones de trabajo con 36 GB o mas: con ese margen de memoria unificada el autor indica un contexto de 32K, apto para documentos largos y conversaciones extensas.
- Agentes de codigo locales: la model card incluye un flujo para lanzar el modelo desde un agente de codigo con mlx-lm, adecuado para tareas de edicion y razonamiento sobre repositorios en local.
- Prototipado de asistentes conversacionales: el modelo se expone con `mlx_lm.generate` y la API de mlx-lm, lo que reduce el tiempo de integracion en pruebas de concepto.
- Evaluacion comparativa de cuantizacion: el autor publica metricas de KL y top-1 frente a BF16, por lo que el checkpoint sirve para medir el impacto de 8 bits frente a 4 bits en tareas reales.
- Investigacion sobre razonamiento en hardware de consumo: al no requerir GPU dedicada, permite experimentos reproducibles en entorno macOS sin infraestructura de servidores.
- Servicio de texto privado en organizaciones con flota Mac: el despliegue no exige salida a servicios en la nube y la licencia MIT facilita la distribucion interna.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, normas/escalas/sesgos BF16) | 15,58 GB | 0,000669 | 98,35% | 0,000452 | 98,73% |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,019656 | 93,26% | 0,011268 | 95,0% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 24 GB para contexto de 8K; 36 GB, 48 GB, 64 GB, 128 GB y 256 GB para contexto de 32K, segun la tabla de hardware de la model card.
- Equipos indicados: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con Apple Silicon.
- Peso de los pesos cuantizados: 15,58 GB en 8 bits, mas el espacio de trabajo de contexto y activaciones.
- Alternativa de menor huella: la variante de 4 bits ocupa 8,57 GB, pensada para equipos con menos memoria unificada.
- Despliegue: libreria MLX y mlx-lm (comando `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-plus-MLX-8bit --prompt "Hello"`).
- GPUs CUDA (A100, H100, RTX 4090): no soportadas por el formato MLX, segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad publicada | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Phi-4-reasoning-plus-MLX-8bit (Xylolabs) | 15,58 GB (8 bits) | 8K-32K segun memoria | KL 0,000669 / top-1 98,35% (WikiText-2) | MIT | Hugging Face, MLX |
| Phi-4-reasoning-plus-MLX-4bit (Xylolabs) | 8,57 GB (4 bits) | no disponible | KL 0,019656 / top-1 93,26% (WikiText-2) | MIT | Hugging Face, MLX |
| microsoft/Phi-4-reasoning-plus (BF16, referencia) | no disponible | no disponible | Referencia | MIT (segun ficha del repositorio base) | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre alternativas de otros formatos o familias comparables.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia no nula frente a BF16 (KL 0,000669 en WikiText-2), baja pero presente; para tareas sensibles a la precision conviene validar con la referencia.
- El modelo base es un modelo de razonamiento de la familia Phi-4; como todos los modelos de lenguaje, puede alucinar, especialmente en contenido factual y generacion larga. No se han publicado datos especificos de mitigacion en esta ficha.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; la evaluacion publicada usa corpus en ingles (WikiText-2 y prosa reservada).
- Restricciones de licencia: licencia MIT, sin usos prohibidos documentados en la informacion disponible; mantener el aviso de copyright en redistribuciones.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA u otros backends.
- Los parametros totales no estan verificados y no deben inferirse a partir del tamano del repositorio ni de la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
