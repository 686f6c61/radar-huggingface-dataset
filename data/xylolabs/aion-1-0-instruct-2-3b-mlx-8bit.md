# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 8-bit es una cuantizacion en 8 bits del modelo instructivo Aion 1.0 Instruct 2.3B de Microsoft, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un transformer denso de 2.300 millones de parametros orientado a generacion de texto conversacional, y esta version cuantizada reduce el espacio en disco a 2,43 GB manteniendo una fidelidad muy alta respecto a los pesos BF16 de referencia, con una divergencia KL media de 0,00047 y un 98,96% de acuerdo top-1.

La relevancia de esta publicacion radica en que permite ejecutar un modelo instructivo multilingue en ocho idiomas sobre hardware de consumo de Apple (chips de la familia M5) con una ventana de contexto de 32.000 tokens, algo poco habitual en el rango de 2-3B de parametros. Xylolabs no solo cuantiza los pesos, sino que aporta `aion_instruct.py`, un port propio del codigo del modelo a MLX, lo que permite cargarlo con `mlx-lm` previa activacion de `--trust-remote-code`.

Se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en productos. La model card incluye una tabla de seleccion de fichero por hardware y una comparativa de fidelidad frente a la variante de 4 bits del mismo autor, lo que ayuda a decidir entre calidad y footprint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Microsoft Aion 1.0 Instruct 2.3B); codigo MLX propio en `aion_instruct.py` |
| Parametros totales | 2,3 mil millones (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.000 tokens (32K) |
| Tipos de cuantizacion | 8 bits (MLX); disponible tambien variante de 4 bits del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2.300 millones de parametros de Microsoft, afinado para instrucciones y conversacion. Esta publicacion no reentrena el modelo: aplica cuantizacion de pesos a 8 bits en formato MLX y anade un fichero de codigo Python (`aion_instruct.py`) que implementa la arquitectura en MLX, necesario porque `mlx-lm` no incluye de forma nativa el modelo Aion. La cuantizacion se evaluo contra los pesos BF16 en float32 sobre un conjunto reservado de chat y WikiText-2, obteniendo una divergencia KL media de 0,00047 y un acuerdo top-1 del 98,96%, lo que indica una degradacion practicamente despreciable en la distribucion de salida.

No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativa; se trata de un transformer denso convencional con contexto de 32K.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones).
- Respuesta a instrucciones y formato chat, segun la etiqueta `aion_instruct` y el pipeline `text-generation`.
- Razonamiento basico y redaccion de texto general derivados del modelo instructivo base.
- Capacidad multilingue amplia para su tamano, con contexto de 32K tokens que permite conversaciones y documentos largos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Ejecucion local en Apple Silicon mediante `mlx-lm` 0.32.2 o superior.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto ejecutandose integramente en un Mac con chip M5, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Redaccion y resumen de documentos largos: gracias a la ventana de 32K, se pueden resumir informes, articulos o transcripciones de decenas de paginas en una sola pasada sobre hardware de consumo.
- Atencion al cliente en varios idiomas: al cubrir ocho idiomas, sirve para prototipar bots de soporte multilingues en local antes de escalar a modelos mayores.
- Prototipado rapido en desarrollo de apps macOS/iOS: con `mlx-lm` y 2,43 GB de pesos, se puede integrar en una app de escritorio para funciones de texto sin dependencias de servidor.
- Traduccion y adaptacion de contenido entre los idiomas soportados: util para equipos que trabajan con documentacion en espanol, portugues, italiano, frances, aleman, chino o japones.
- Generacion de texto en entornos offline o embebidos: al caber en memoria unificada de 36 GB o menos, es viable en portatiles y estaciones de trabajo sin GPU dedicada.
- Educacion y experimentacion: su tamano y licencia MIT lo hacen adecuado para ensenar tecnicas de cuantizacion e inferencia local en MLX.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 2,43 GB | 1,639 GB |
| Divergencia KL media (texto mixto) | 0,00047 | 0,01738 |
| Acuerdo top-1 | 98,96% | 94,17% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: los pesos ocupan 2,43 GB; con overhead de inferencia y cache KV para 32K de contexto conviene reservar varios GB adicionales de memoria unificada.
- Hardware objetivo segun el autor: Mac Studio M5 Max, MacBook Pro 14 pulgadas con M5 Max (GPU de 32 o 40 nucleos), Mac Studio M5 Ultra, con configuraciones de 36 GB, 48 GB, 64 GB, 96 GB, 128 GB, 256 GB y 512 GB de memoria unificada.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA; el formato es MLX.
- Despliegue: `mlx-lm` 0.32.2 o superior, con `--trust-remote-code` obligatorio para cargar `aion_instruct.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Aion 1.0 Instruct 2.3B MLX 8-bit | 2,3B | 32K | MLX safetensors 8-bit | MIT | Fidelidad 98,96% top-1 vs BF16 |
| Xylolabs Aion 1.0 Instruct 2.3B MLX 4-bit | 2,3B | 32K | MLX safetensors 4-bit | MIT | 1,64 GB, 94,17% top-1 |
| Microsoft Aion 1.0 Instruct 2.3B (base) | 2,3B | 32K | safetensors BF16 | no disponible en la informacion | Modelo original sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion a 8 bits, existe una degradacion minima pero no nula frente a BF16 (KL 0,00047); para tareas de altisima precision puede preferirse el modelo base.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo Python del repositorio (`aion_instruct.py`); conviene auditar dicho fichero antes de usarlo en produccion.
- Solo funciona con MLX en Apple Silicon; no es portable a CUDA ni a otros backends sin conversion adicional.
- Riesgo de alucinacion inherente a un modelo de 2,3B: su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Aunque soporta ocho idiomas, la calidad puede variar entre ellos; no se aportan metricas por idioma.
- La licencia MIT permite uso comercial, pero el modelo base de Microsoft puede tener sus propias condiciones que conviene revisar.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/blob/main/BENCHMARKS.md
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
