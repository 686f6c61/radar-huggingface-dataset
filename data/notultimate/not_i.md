# notultimate/NOT_i

## Resumen

NOT_i es un ajuste fino (finetune) del modelo Llama-3.2-3B-Instruct en version cuantizada a 4 bits (bnb-4bit) publicado por el usuario notultimate en Hugging Face. El modelo se distribuye como un repositorio de 0,2 GB en formato safetensors compatible con transformers y text-generation-inference, con licencia Apache 2.0 y soporte declarado unicamente para ingles.

Se trata de un modelo de generacion de texto de 3.000 millones de parametros derivado de la familia Llama 3.2 de Meta, ajustado mediante las herramientas de Unsloth y TRL sobre el checkpoint cuantizado de un tercero. La model card es una plantilla minima generada automaticamente por Unsloth: no documenta el dataset de ajuste, el objetivo de entrenamiento ni la tarea concreta para la que fue afinado, por lo que su proposito especifico no puede determinarse a partir de la informacion disponible.

Su relevancia practica es limitada dado que no registra descargas ni likes en el momento de la consulta y carece de documentacion tecnica detallada. Resulta util sobre todo como ejemplo de flujo de trabajo de ajuste fino de bajo coste con Unsloth sobre un modelo de 3B cuantizado, y como punto de partida si el autor publica posteriormente detalles del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado sobre checkpoint cuantizado a 4 bits |
| Parametros totales | 3B (heredados de Llama-3.2-3B-Instruct); no disponible el numero exacto tras cuantizacion |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la familia Llama 3.2 3B soporta 128K en el original) |
| Tipos de cuantizacion | bnb-4bit (bitsandbytes 4 bits) en el modelo base; no se detalla cuantizacion adicional |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso de 3.000 millones de parametros con atencion por grupos de consultas (GQA), normalizacion RMSNorm y activacion SwiGLU, segun la especificacion publica de esta familia. El checkpoint de partida es `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una version ya cuantizada a 4 bits mediante bitsandbytes y redistribuida por Unsloth.

El ajuste se realizo con Unsloth y TRL, segun las etiquetas y la plantilla de la model card. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni sobre hiperparametros (LoRA, QLoRA, rango, tasa de aprendizaje). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio pipeline de Unsloth, que acelera el entrenamiento aproximadamente 2x segun la propia card. Esta ausencia de informacion impide evaluar la calidad o el sesgo introducido por el ajuste.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Llama-3.2-3B-Instruct.
- Instrucciones conversacionales basicas, dado el formato Instruct del checkpoint de partida.
- Razonamiento y generacion de codigo de complejidad baja o media, limitado por el tamano de 3B y la cuantizacion a 4 bits.
- Compatibilidad con text-generation-inference y con la libreria transformers.
- Posible soporte de tool calling heredado del modelo base; no documentado en la model card.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento extendido, etiquetas think) para este ajuste concreto.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede desplegarse en una GPU de consumo gracias a su tamano de 3B cuantizado a 4 bits, lo que permite iterar sobre prompts sin infraestructura dedicada.
- Evaluacion de pipelines de ajuste fino con Unsloth: sirve como caso de referencia para reproducir un QLoRA sobre un modelo Llama 3.2 3B y comparar tiempos y consumo de memoria frente al entrenamiento estandar.
- Generacion de texto de bajo coste en entornos de desarrollo: integrable via transformers o TGI en pruebas unitarias de sistemas de generacion de texto, con requisitos de VRAM reducidos.
- Investigacion sobre efectos de la cuantizacion: al partir de un checkpoint bnb-4bit, permite estudiar como el ajuste sobre pesos cuantizados afecta a la calidad de la generacion.
- Clasificacion y extraccion de informacion en ingles: el modelo puede emplearse en tareas de resumen corto o etiquetado de textos breves, siempre que se valide su calidad frente al modelo base.
- Base para nuevos ajustes especificos: por su licencia Apache 2.0 y formato safetensors, puede retomarse como punto de partida para afinar sobre dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 a 3 GB con cuantizacion a 4 bits (tamano del repo de 0,2 GB solo cubre los pesos del ajuste; el modelo base cuantizado completo ocupa del orden de 2 GB). Con pesos en fp16 se requieren del orden de 6 GB.
- GPU recomendadas: cualquier GPU consumer reciente con 6 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070) puede ejecutar el modelo en 4 bits; para fp16 se recomienda RTX 3080/4070 o superior.
- Cabe en GPU consumer: si, en modelos con 6 GB o mas de VRAM en cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta declarada), llama.cpp y Ollama si se convierte a GGUF; vLLM segun compatibilidad estandar de Llama 3.2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| notultimate/NOT_i | 3B (4 bits) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Finetune sin documentar |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (segun especificacion publica) | Llama 3.2 Community License | Ampliamente disponible en HF | Modelo oficial de referencia del que deriva |
| unsloth/Llama-3.2-3B-Instruct-bnb-4bit | 3B (4 bits) | 128K (segun especificacion publica) | Apache 2.0 (redistribucion Unsloth) | HF | Modelo base directo de este ajuste |

## Limitaciones y advertencias

- Modelo sin documentacion del dataset de ajuste: no puede evaluarse si el finetune degrada, refuerza o altera comportamientos del checkpoint base.
- Riesgo de alucinacion: inherente a un modelo de 3B en ingles y potencialmente agravado por la cuantizacion a 4 bits.
- Idioma: solo ingles declarado; no se garantiza rendimiento en castellano u otros idiomas.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste y la cuantizacion.
- Licencia: Apache 2.0 en el repositorio de este ajuste, pero el modelo original Llama 3.2 de Meta se distribuye bajo Llama 3.2 Community License, con condiciones de uso y atribucion propias; conviene revisar la compatibilidad antes de uso comercial.
- Estado de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- Advertencia de procedencia: el autor puede no ser el propietario original del checkpoint y la model card no documenta el proposito del ajuste; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/notultimate/NOT_i
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
