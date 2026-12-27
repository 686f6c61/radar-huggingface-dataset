# Xylolabs/granite-4.2-8b-MLX-8bit

## Resumen

`Xylolabs/granite-4.2-8b-MLX-8bit` es una cuantizacion de 8 bits en formato MLX del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs. Esta pensada para ejecutar el modelo en hardware Apple Silicon mediante la libreria `mlx-lm`, con pesos en safetensors y cuantizacion afin de 8 bits con grupo de 64. Es un derivado cuantizado, no un modelo entrenado desde cero: hereda la arquitectura, los datos de entrenamiento y las capacidades del modelo base.

El modelo resuelve el problema de desplegar un LLM de 8 mil millones de parametros en equipos Mac con memoria unificada limitada, manteniendo una fidelidad alta respecto a la referencia BF16. Segun la model card, el tamaño en disco es de 9.34 GB y la divergencia KL media frente a BF16 en WikiText-2 es de 0.009481, con un 97.12 % de coincidencia top-1. El repositorio ocupa 9.3 GB.

Es relevante porque permite inferencia local en MacBook Air o Mac mini de 16 GB con contexto de 8K, y hasta 32K en configuraciones de 24 GB o mas. Se ofrece junto a una variante de 4 bits para equipos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `ibm-granite/granite-4.2-8b`; detalles de arquitectura del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamaño) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | Hasta 32K segun la model card en configuraciones de 24 GB o mas; 8K en 16 GB |
| Tipos de cuantizacion | 8-bit affine, grupo g=64, con normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `ibm-granite/granite-4.2-8b` (revision `a7042144`) al formato MLX de Apple. La cuantizacion emplea 8 bits afines con tamano de grupo 64 y mantiene las normas, escalas y sesgos en BF16. No se proporcionan detalles sobre la arquitectura interna del modelo base (tipo de atencion, atencion lineal, decodificacion especulativa) ni sobre el numero de tokens o la composicion del dataset de entrenamiento original; esos datos corresponderian a la model card de IBM.

Respecto a la fidelidad de la cuantizacion, la model card publica valores de divergencia KL media y acuerdo top-1 frente a la referencia BF16. En WikiText-2: KL 0.009481 y top-1 97.12 %. En prose held-out: KL 0.004258 y top-1 97.50 %. Existe una variante de 4 bits por observacion (OBS) con KL 0.0817 y top-1 90.02 % en WikiText-2, lo que sirve de contraste. No hay informacion sobre RLHF o DPO en el modelo cuantizado; depende del modelo base.

## Capacidades

- Generacion de texto en modo conversacional y text-generation, segun la pipeline declarada.
- Hereda las capacidades del modelo base `granite-4.2-8b`, cuyos detalles concretos (codigo, matematicas, tool calling) no se especifican en la model card de la cuantizacion.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Soporte de contexto largo hasta 32K en Mac con 24 GB o mas de memoria unificada.
- No se documentan capacidades de vision, audio, agentes o modo de razonamiento para esta cuantizacion.

## Casos de uso

- Asistente local en MacBook Air de 16 GB: el modelo cabe con 9.34 GB de pesos y deja margen para contexto de hasta 8K, util para chatbots personales o prototipos sin depender de la nube.
- Generacion de texto en herramientas de desarrollo para Mac: integracion en scripts con `mlx_lm.generate` para resumenes, generacion de borradores o extraccion estructurada en local.
- Prototipado rapido de pipelines conversacionales: al no requerir GPU NVIDIA, desarrolladores en macOS pueden iterar sin aprovisionar infraestructura externa.
- Inferencia privada en entornos de escritorio: los datos no salen del equipo, lo que es adecuado para documentos internos o analisis de informacion sensible en Mac.
- Contexto medio en tareas de documento largo: con 32K en Mac de 24 GB o mas, el modelo puede procesar articulos, informes o hilos extensos en un solo paso.
- Servicio local en Mac mini o Mac Studio: con 48-256 GB de memoria unificada, permite desplegar un modelo 8-bit como servicio interno para pequeñas cargas concurrentes.
- Base para investigacion sobre cuantizacion: la model card publica metricas de fidelidad frente a BF16 que pueden servir para estudiar perdidas de rendimiento por cuantizacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion:

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 9.34 GB | 6.55 GB |
| WikiText-2 KL | 0.009481 | 0.0816656 |
| WikiText-2 top-1 | 97.12 % | 90.02 % |
| Held-out KL | 0.004258 | 0.044837 |
| Held-out top-1 | 97.50 % | 91.72 % |

No se han publicado resultados de benchmarks de tareas.

## Requisitos de hardware

- VRAM/memoria estimada: 9.34 GB de pesos en 8 bits; en Apple Silicon se usa memoria unificada compartida con el sistema.
- Equipos recomendados por la model card: MacBook Air o Mac mini de 16 GB (contexto 8K); MacBook Pro o Mac mini de 24, 36, 48 y 64 GB (32K); Mac Studio de 128 GB y 256 GB (32K).
- No cabe en GPU consumer NVIDIA mediante este formato: los pesos estan en formato MLX y requieren Apple Silicon con `mlx-lm`.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/granite-4.2-8b-MLX-8bit --prompt "Hello"`; tambien disponible el paquete `mlx-lm` y el Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Fidelidad (WikiText-2 KL) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Xylolabs/granite-4.2-8b-MLX-8bit` | 9.34 GB | 8-bit affine g=64 | 0.009481 | Apache-2.0 | Hugging Face (MLX) |
| `Xylolabs/granite-4.2-8b-MLX-4bit` | 6.55 GB | 4-bit OBS | 0.0816656 | Apache-2.0 | Hugging Face (MLX) |
| `ibm-granite/granite-4.2-8b` | No disponible | BF16 (referencia) | 0 (referencia) | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos 8B cuantizados para Apple Silicon en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado cuantizado: la divergencia KL respecto a BF16 introduce un pequeno desvio en la distribucion de salida, aunque el top-1 se mantiene por encima del 97 %.
- La cuantizacion solo esta disponible en formato MLX; no sirve en GPU NVIDIA ni en entornos CUDA/ROCm sin reconversion.
- La longitud de contexto practica depende de la memoria unificada; en 16 GB se recomienda limitar a 8K segun la propia model card.
- Los sesgos, alucinaciones y limitaciones linguisticas del modelo base no se documentan en la model card de la cuantizacion; hay que consultar la ficha original de `ibm-granite/granite-4.2-8b`.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia y condiciones del modelo base y del codigo `mlx-lm`.
- No se han verificado los recuentos de parametros del repositorio; el tamano de pesos no debe usarse para inferir el numero exacto de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-8bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks en el repo: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit/blob/main/BENCHMARKS.md
