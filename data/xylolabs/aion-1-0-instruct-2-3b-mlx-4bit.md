# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion-1.0-Instruct-2.3B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, publicada por Xylolabs. El repositorio incluye los pesos convertidos al formato de MLX (safetensors) junto con un puerto propio del codigo del modelo, `aion_instruct.py`, que permite ejecutarlo en el ecosistema Apple Silicon mediante `mlx-lm`.

El modelo resuelve el problema de ejecutar un modelo conversacional de 2.3B parametros en hardware Apple con memoria unificada, reduciendo el peso de 1.64 GB en 4 bits frente a los 2.43 GB de la variante 8-bit del mismo autor. La cuantizacion mantiene una divergencia KL media de 0.01738 y una tasa de acuerdo top-1 del 94.17% respecto a los pesos BF16 de referencia, evaluados en float32 sobre chat reservado y WikiText-2.

Es relevante para desarrolladores que despliegan modelos de chat multilingues (ocho idiomas) en Macs con Apple Silicon, con una ventana de contexto de 32K y licencia MIT, lo que facilita su uso comercial y su integracion en flujos locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo incluye `aion_instruct.py`, puerto MLX del codigo del modelo base) |
| Parametros totales | 2.3B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamano del repo 1.7 GB, fichero de pesos 1.64 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO. La model card de esta cuantizacion no documenta ninguno de esos detalles y se limita a describir el proceso de conversion a MLX 4-bit y la inclusion del fichero `aion_instruct.py`.

La innovacion tecnica documentada es la propia cuantizacion: los pesos se convierten a 4 bits para MLX y se evalua la fidelidad frente a BF16 en float32 mediante divergencia KL media y acuerdo top-1. Los resultados reportados son 0.01738 de KL y 94.17% de top-1 para la variante 4-bit, frente a 0.00047 de KL y 98.96% de top-1 para la variante 8-bit de 2.43 GB. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en modo instructivo (etiqueta `aion_instruct`, pipeline `text-generation`).
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Conversaciones multi-turno dentro de una ventana de contexto de 32K tokens.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede atender chat multi-turno en el portatil o sobremesa del desarrollador gracias a sus 1.64 GB de pesos y 32K de contexto, sin necesidad de GPU dedicada ni conexion a la nube.
- Prototipado rapido de aplicaciones de chat: con `mlx-lm` y una sola linea de comando se puede validar un flujo conversacional antes de invertir en infraestructura de servidor.
- Atencion al cliente en varios idiomas: al cubrir ocho idiomas, sirve para respuestas automatizadas en espanol, portugues, italiano, frances, aleman, chino y japones en despliegues de bajo coste.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse en local con licencia MIT, es adecuado para procesar documentos internos que no pueden salir de la organizacion.
- Educacion y experimentacion: su tamano reducido y su fidelidad del 94.17% top-1 frente a BF16 lo hacen util para ensenar tecnicas de cuantizacion y evaluar el impacto de 4 bits en la calidad.
- Integracion en herramientas de escritorio para macOS: el formato MLX y el fichero `aion_instruct.py` permiten incrustar el modelo en aplicaciones nativas de Apple Silicon con requisitos de memoria moderados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16 y frente a la variante 8-bit, lo que facilita estudios de compromiso entre tamano y calidad.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a los pesos BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit (1.64 GB) | MLX 8-bit (2.43 GB) |
|---|---:|---:|
| Divergencia KL media (texto mixto) | 0.01738 | 0.00047 |
| Acuerdo top-1 | 94.17% | 98.96% |

Evaluado en float32 sobre chat reservado y WikiText-2. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1.64 GB de pesos en 4 bits; con cache KV para 32K de contexto el consumo real sera mayor, aunque no se cuantifica en la model card.
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla del autor lista Mac Studio M5 Max (36, 48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB) y MacBook Pro 14 pulgadas M5 Max (32 y 40 nucleos de GPU).
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para consumer GPU de otras plataformas, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y la bandera `--trust-remote-code` obligatoria para cargar `aion_instruct.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-MLX-4bit (este) | 2.3B | 32K | MLX safetensors 4-bit | MIT | KL 0.01738, top-1 94.17% vs BF16 |
| Aion-1.0-Instruct-2.3B-MLX-8bit (mismo autor) | 2.3B | 32K | MLX safetensors 8-bit | MIT | KL 0.00047, top-1 98.96% vs BF16 |
| Aion-1.0-Instruct-2.3B (base, Microsoft) | 2.3B | No disponible | No disponible | No disponible en esta ficha | Referencia BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de fidelidad: 94.17% de acuerdo top-1 frente a BF16, con divergencia KL de 0.01738, aproximadamente 37 veces mayor que la variante 8-bit.
- Requiere `--trust-remote-code` para ejecutarse, porque `mlx-lm` solo carga `aion_instruct.py` con esa bandera; esto implica ejecutar codigo del repositorio y debe revisarse antes de usarlo en produccion.
- Dependencia de MLX: no es portable a entornos CUDA ni a servidores Linux con GPU NVIDIA sin reconvertir los pesos.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- El contexto de 32K solo se indica en la tabla de hardware; no se detalla el comportamiento del modelo cerca del limite de la ventana.
- El recuento de parametros (2.3B) proviene del nombre del modelo y no esta verificado, segun la propia nota del repositorio.
- No se especifica el uso comercial mas alla de la licencia MIT, que en principio lo permite, pero no hay declaracion del autor sobre restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de ficheros: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/BENCHMARKS.md
