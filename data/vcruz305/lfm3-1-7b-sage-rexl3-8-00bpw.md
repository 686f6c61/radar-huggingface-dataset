# vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw

## Resumen

LFM3-1.7B-SAGE-REXL3-8.00bpw es una cuantizacion de precision mixta del modelo LiquidAI/LFM3-1.7B, publicada por el usuario vcruz305 en Hugging Face. Se distribuye en formato ExLlamaV3 (EXL3/REXL3) a 8.00 bits por peso (bpw), lo que reduce el repositorio a 2,3 GB frente a los aproximadamente 2,26 GB que ocuparian los pesos en BF16 a partir de los 1.128.055.552 parametros completos declarados en los metadatos del Hub. El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a generacion de texto y conversacion en dispositivos con recursos limitados.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 1,1 mil millones de parametros con calidad cercana a la de un modelo sin cuantizar usando el motor ExLlamaV3, pensado para GPU NVIDIA; por otro, la licencia lfm1.0 y el acceso restringido (gated) condicionan su uso en produccion, por lo que conviene revisar los terminos antes de integrarlo. No se han publicado resultados de benchmarks ni detalles de entrenamiento especificos de esta cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; el repo declara custom_code) |
| Parametros totales | 1.128.055.552 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3/REXL3 de precision mixta a 8.00 bpw (formato propietario de ExLlamaV3) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt |
| Licencia | lfm1.0 (etiqueta Hub: other) |
| Formato de pesos | safetensors con cuantizacion EXL3 (requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un modelo de 1,1 mil millones de parametros de la familia LFM3 de Liquid AI. La informacion disponible no detalla si la arquitectura es un transformer clasico, un modelo de espacio de estados (SSM) o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El repositorio de cuantizacion declara el uso de codigo personalizado (custom_code), lo que implica que la carga del modelo depende de la libreria exllamav3 y no de una implementacion estandar de transformers.

La innovacion tecnica principal de esta publicacion es la cuantizacion REXL3 a 8.00 bpw con precision mixta: en lugar de aplicar un unico esquema de cuantizacion a todas las capas, se asignan distintos niveles de bits segun la sensibilidad de cada tensor, buscando preservar la calidad del modelo original con un tamano de repositorio de 2,3 GB. Esta tecnica esta pensada para el motor ExLlamaV3, que acelera la inferencia en GPU mediante kernels especificos para pesos EXL3.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones, segun las capacidades del modelo base LFM3-1.7B.
- Soporte multilingue en nueve idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano y portugues.
- Ejecucion eficiente en GPU gracias a la cuantizacion EXL3 de 8.00 bpw.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo thinking, vision o audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo puede gestionar dialogos multi-turno en nueve idiomas con un consumo de memoria reducido, adecuado para prototipos en estaciones de trabajo con GPU de gama media.
- Generacion de texto en aplicaciones de escritorio: al ocupar 2,3 GB en disco y requerir ExLlamaV3, puede integrarse en herramientas de escritorio o servidores pequenos con GPU NVIDIA.
- Traduccion y atencion multilingue: su cobertura de ingles, arabe, chino, frances, aleman, italiano, japones, coreano y portugues permite usarlo como base para tareas de traduccion o atencion al cliente en varios idiomas.
- Experimentacion en investigacion: util como punto de partida para estudiar el impacto de la cuantizacion de precision mixta a 8.00 bpw frente al modelo base en BF16.
- Clasificacion y resumen de textos: con 1,1 mil millones de parametros, es viable para tareas de resumen o etiquetado en lotes sobre GPU consumer.
- Evaluacion de pipelines ExLlamaV3: sirve para validar despliegues con exllamav3 antes de escalar a modelos mayores cuantizados con la misma tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB de pesos mas overhead de contexto y kernels de ExLlamaV3; se estima un uso total en torno a 3-4 GB en funcion de la longitud de contexto.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ExLlamaV3; para un modelo de este tamano son suficientes RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA con al menos 4 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 (libreria declarada), con integracion en servidores compatibles con EXL3; no se indica compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-SAGE-REXL3-8.00bpw | 1,13 B | no disponible | EXL3 (8.00 bpw) | lfm1.0 | Gated en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,13 B | no disponible | safetensors (BF16) | lfm1.0 | Hugging Face |
| Otros modelos de ~1-2 B cuantizados | no disponible | no disponible | GGUF / EXL3 | variable | Hugging Face |

La comparativa se limita al modelo base y a la propia cuantizacion, ya que la informacion disponible no incluye datos de rendimiento ni de contexto de alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia lfm1.0: conviene revisar las restricciones de uso comercial antes de desplegarlo en produccion.
- La cuantizacion a 8.00 bpw con precision mixta puede introducir degradaciones de calidad frente al modelo base en BF16; no se han publicado evaluaciones que lo cuantifiquen.
- Requiere la libreria exllamav3 y codigo personalizado, lo que limita la portabilidad a otros motores de inferencia.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni limitaciones por idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
