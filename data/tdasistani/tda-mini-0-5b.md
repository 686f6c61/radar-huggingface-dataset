# TDAsistani/TDA-Mini-0.5B

## Resumen

TDA Mini 0.5B es un adaptador LoRA experimental para el modelo base Qwen2.5-0.5B-Instruct, desarrollado por el proyecto Türk Dünyası Asistani (TDA). El adaptador se ha entrenado mediante Supervised Fine-Tuning (SFT) sobre un conjunto de datos turco propio y está pensado para tareas de conversación, pregunta-respuesta, programación y generación de respuestas seguras en turco. No se distribuye como modelo completo, sino como pesos LoRA que deben cargarse junto al modelo base Qwen.

El modelo se enmarca en una iniciativa de bajo coste computacional: el entrenamiento se realizó en una única GPU NVIDIA a través de Kaggle, con un límite de aproximadamente 55 minutos y un conjunto de 1.672 registros. El adaptador usa rango LoRA 16, alpha 32 y dropout 0,05, con una longitud máxima de secuencia de 2.048 tokens durante el entrenamiento.

Su relevancia es limitada y de carácter experimental: no hay benchmarks publicados, el volumen de datos de entrenamiento es reducido, la licencia es Apache 2.0 y el modelo base es de escala 0,5B. Resulta útil como ejemplo de fine-tuning ligero en turco y para prototipos dentro del ecosistema TDA, pero no como solución de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5B (modelo base); los pesos del adaptador LoRA no se especifican en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el entrenamiento no uso cuantizacion de 4 bits; no se documentan formatos de cuantizacion para inferencia) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El fine-tuning se realizo con LoRA: rank 16, alpha 32, dropout 0,05, learning rate 0,0002, hasta 4 epocas y longitud maxima de secuencia de 2.048 tokens. Los pesos del modelo base permanecieron congelados y solo se actualizaron los parametros LoRA. No se uso cuantizacion de 4 bits durante el entrenamiento. El entrenamiento se ejecuto en una unica GPU NVIDIA en Kaggle, con un limite de tiempo de aproximadamente 55 minutos y parada temprana, por lo que el numero real de epocas puede ser inferior a 4.

El conjunto de datos de entrenamiento procede del repositorio tda-knowledge-base, fijado al commit 7bf5f9a8ccb16e4862fe1e4687931ca6ec9ad167. Los archivos usados fueron TDA-Code.jsonl (30 registros), TDA-Dataset.json (1.250), TDA-Safety.json (365) y TDA_tarih_ve_dis_politika_SFT.json (27), con un total de 1.672 registros, divididos en 1.505 de entrenamiento y 167 de validacion. La model card advierte de que se uso la version antigua del archivo de historia y politica exterior en lugar de la version v2 recomendada por el repositorio. La verificacion SHA-256 de los datos se realizo en el notebook de entrenamiento. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en turco, con formato de chat compatible con la plantilla de Qwen2.5.
- Pregunta-respuesta de conocimiento general, limitada al contenido de los datos de entrenamiento.
- Generacion de codigo y asistencia a la programacion a partir de ejemplos de codigo en turco (30 registros especificos).
- Generacion de respuestas orientadas a seguridad, entrenada con 365 ejemplos de la categoria TDA-Safety.
- Contenido de historia y politica exterior en turco, a partir de 27 ejemplos SFT.
- Integracion en el ecosistema TDA como adaptador cargable con PEFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no disponible: el modelo esta entrenado y etiquetado unicamente para turco.

## Casos de uso

- Prototipos de chat en turco: el adaptador puede cargarse sobre Qwen2.5-0.5B-Instruct con PEFT para generar respuestas conversacionales en turco en entornos de prueba, con un coste de computo minimo.
- Asistencia basica de programacion en turco: dado el pequeno conjunto de ejemplos de codigo, puede usarse para sugerencias sencillas o para demostrar pipelines de fine-tuning orientados a codigo en turco.
- Filtrado y generacion de respuestas seguras: los 365 ejemplos de seguridad permiten experimentar con respuestas mas conservadoras en un asistente turco de bajo recursos.
- Educacion y demostraciones de fine-tuning: sirve como caso practico de SFT con LoRA en una sola GPU y en menos de una hora, util para talleres y cursos.
- Respuestas sobre historia y politica exterior en turco: con 27 ejemplos especificos, puede emplearse en demos acotadas a ese dominio, siempre con verificacion humana.
- Integracion en el ecosistema TDA: el adaptador puede incorporarse a aplicaciones del proyecto TDA que ya usen el modelo base Qwen2.5-0.5B-Instruct y necesiten un tono y contenido en turco.
- Evaluacion comparativa de adaptadores LoRA: util como referencia para medir el efecto de un adaptador pequeno frente al modelo base en tareas turcas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una evaluacion oficial ni publicada y que no se formulan afirmaciones de superioridad o exito no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa (fp16) ocupa aproximadamente 1 GB de pesos; con overhead de activaciones y cache KV, cabe en GPUs con 4-6 GB de VRAM. El adaptador LoRA anade una cantidad minima de memoria.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers + PEFT + accelerate (documentado por el autor); tambien es posible fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp tras conversion a GGUF, aunque estos flujos no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|---|
| TDA Mini 0.5B (adaptador LoRA) | 0,5B base | 2.048 (entrenamiento) | Turco | Apache 2.0 | Safetensors (PEFT) | No |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion proporcionada | Multilingue | Apache 2.0 | Safetensors | Si (en su model card original) |
| Otros adaptadores LoRA turcos de escala 0,5B | No disponible | No disponible | Turco | Variable | Safetensors (PEFT) | No disponible |

La comparativa se limita al modelo base y a la categoria de adaptadores LoRA; no se dispone de datos de benchmarks del adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo puede generar informacion incorrecta o incompleta; la model card lo advierte explicitamente.
- No garantiza precision sobre eventos actuales.
- El tamano de 0,5B limita el rendimiento en tareas complejas de razonamiento, matematicas o codigo extenso.
- Puede reflejar sesgos presentes en los datos de entrenamiento.
- El conjunto de datos es reducido (1.672 registros), lo que limita la generalizacion.
- Se uso una version antigua del archivo de historia y politica exterior en lugar de la v2 recomendada por el repositorio de datos.
- El entrenamiento estuvo limitado a unos 55 minutos y con parada temprana, por lo que el numero de epocas puede ser inferior al maximo de 4.
- El modelo esta orientado unicamente al turco; no se documenta soporte de otros idiomas.
- No hay benchmarks publicados que permitan validar su calidad frente al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y recomienda verificar las salidas con fuentes fiables para decisiones importantes.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/TDA-Mini-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de datos de entrenamiento: https://github.com/tdaresmi/tda-knowledge-base
- Web del proyecto TDA: https://tdaresmi.vercel.app
- GitHub del proyecto TDA: https://github.com/tdaresmi
- Logo del proyecto: https://raw.githubusercontent.com/tdaresmi/tda-releases/b9a1b89a00d2e0c56de45189d0e1132264708b54/Logo.png
