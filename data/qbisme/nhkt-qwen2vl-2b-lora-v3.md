# qbisme/nhkt-qwen2vl-2b-lora-v3

## Resumen

NHKT 2026 document extraction LoRA v3 es un adaptador LoRA desarrollado por el usuario qbisme sobre el modelo base Qwen2-VL-2B-Instruct de Alibaba Qwen. Su proposito es la extraccion estructurada de informacion a partir de imagenes de documentos, generando como salida un unico objeto JSON. El adaptador se publica bajo licencia Apache 2.0 y esta orientado a un caso de uso muy concreto: la comprension de documentos en vietnamita dentro de un contexto de competicion o tarea de extraccion (NHKT 2026).

Tecnicamente se trata de un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base, con 18.464.768 parametros de adaptador sobre un total de 2.227.450.368 parametros (base mas adaptador). La torre de vision, el vocabulario del tokenizador y la arquitectura original de Qwen2-VL-2B-Instruct se mantienen intactos, por lo que el modelo conserva las capacidades multimodales del base y solo modifica el comportamiento de generacion de texto.

Es relevante ahora porque demuestra un patron de ajuste eficiente (LoRA sobre un VLM de 2B con cuantizacion de 4 bits durante el entrenamiento) para una tarea de extraccion documental, con una mejora sustancial reportada en la metrica de la competicion (de 0,131566 a 0,745964) y una tasa de JSON estricto que pasa de 0,0000 a 1,0000 en el subconjunto de validacion. El repositorio es pequeno (0,1 GB) y las descargas y likes son nulos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL) con adaptador LoRA sobre capas de atencion y MLP |
| Parametros totales | 2.227.450.368 (base mas adaptador); adaptador: 18.464.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens para la conversacion completa (presupuesto de entrenamiento); limite experimental del procesador de imagen de 3.211.264 pixeles (hasta 4.096 tokens de imagen) |
| Tipos de cuantizacion | Base de entrenamiento en 4 bits (unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit); despliegue nativo en FP16 verificado; otras cuantizaciones no disponibles |
| Idiomas soportados | Vietnamita (orientado a documentos); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-2B-Instruct, un transformer multimodal que combina una torre de vision con un modelo de lenguaje. El LoRA tiene rango 16 y alpha 16 y se inserta en las capas de atencion y MLP del bloque de lenguaje, dejando intactos la torre de vision, el vocabulario del tokenizador y la arquitectura general. El numero de parametros del adaptador es 18.464.768, sobre un total de 2.227.450.368 parametros incluyendo el base.

El entrenamiento partio del modelo base cuantizado en 4 bits (unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit) y uso 1.058 registros sinteticos de tarea, una epoca, 133 pasos de optimizador, tasa de aprendizaje 1e-4 y tamano de lote efectivo 8. Las imagenes de origen conservan sus dimensiones nativas y el presupuesto de contexto de entrenamiento es de 8.192 tokens para la conversacion completa. La validacion se hizo sobre un subconjunto fijo de 16 registros de tarea provenientes de ocho imagenes sinteticas reservadas; segun el autor, no mide el conjunto oculto de la competicion. No se documentan tecnicas de RLHF o DPO ni innovaciones adicionales de decodificacion mas alla de la decodificacion greedy recomendada.

## Capacidades

- Extraccion estructurada de documentos: recibe una imagen y un esquema (schema) y genera un unico objeto JSON como salida.
- Comprension de imagen y texto (image-text-to-text) heredada del base Qwen2-VL-2B-Instruct.
- Generacion de JSON estricto: en validacion alcanza una tasa de objeto JSON estricto de 1,0000 (16/16 en el subconjunto de validacion).
- Seguimiento de instrucciones mediante prompts definidos en `submission_config.json` (parte 1 con imagen y esquema; parte 2 con imagen).
- Decodificacion greedy recomendada con limite de salida igual al menor entre 4.096 tokens y el presupuesto de contexto restante.
- Capacidades multilingues generales del base no verificadas para este adaptador; el ajuste esta orientado a vietnamita.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido para este adaptador.

## Casos de uso

- Extraccion de campos de facturas y recibos en vietnamita: se envia la imagen del documento junto con un esquema JSON y el adaptador devuelve un objeto con los campos solicitados, aprovechando la tasa de JSON estricto reportada.
- Digitalizacion de formularios administrativos: el modelo puede mapear los campos de un formulario escaneado a un esquema predefinido, lo que facilita la ingestion en bases de datos estructuradas.
- Procesamiento por lotes de documentos en pipelines ETL: al generar un unico objeto JSON por imagen, la salida se puede validar y cargar directamente sin parseo adicional en la mayoria de los casos.
- Extraccion de datos de documentos con esquema variable: el prompt de la parte 1 recibe el esquema como entrada, lo que permite adaptar la extraccion a distintos tipos de documento sin reentrenar.
- Tareas de competicion o evaluacion de extraccion documental: el adaptador esta disenado para el flujo de la competicion NHKT 2026, con prompts y limites de salida documentados.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 2B, se puede cargar junto al base en una GPU de consumo para pruebas de extraccion documental.
- Verificacion de formato en produccion: la alta tasa de JSON estricto permite usarlo como primer paso de un pipeline que luego valide con un parser y reglas de negocio.

## Benchmarks y rendimiento

Los datos disponibles provienen de la validacion del autor sobre 16 registros de tarea de ocho imagenes sinteticas reservadas, no del conjunto oculto de la competicion.

| Metrica | Antes | Despues |
|---|---:|---:|
| Puntuacion combinada del notebook del organizador | 0,131566 | 0,745964 |
| Tasa de objeto JSON estricto | 0,0000 | 1,0000 |
| Limites de salida alcanzados | 4 | 0 |

Comprobacion de despliegue nativo en FP16 (Transformers + PEFT sobre el base oficial, mismos 16 registros): puntuacion combinada del notebook de 0,702601, tasa de JSON estricto de 14/16 y un limite de salida alcanzado. El autor indica que los resultados con el base de entrenamiento en 4 bits difieren de esta comprobacion de despliegue y que la carga en vLLM o en el servidor de la competicion no se ha probado.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2-VL-2B-Instruct en FP16 requiere aproximadamente 4,5 GB solo para pesos; con overhead de activaciones y procesador de imagen conviene prever 6-8 GB. En 4 bits, los pesos del base bajan a unos 1,2-1,5 GB, mas el adaptador (unos 37 MB en FP16).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con FP16; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB usando cuantizacion de 4 bits del base.
- Opciones de despliegue: Transformers + PEFT (verificado por el autor en FP16); vLLM no probado segun el autor; llama.cpp, Ollama y TGI no documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qbisme/nhkt-qwen2vl-2b-lora-v3 | 2,23B (base mas adaptador) | 8.192 tokens de conversacion | LoRA de extraccion documental sobre Qwen2-VL-2B | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen2-VL-2B-Instruct | 2,2B | Contexto nativo del base (no detallado aqui) | VLM generalista image-text-to-text | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de extraccion documental sobre VLMs de 2B | Variable | Variable | Ajuste especifico de tarea | Variable | No disponible |

La comparativa con alternativas equivalentes de extraccion documental no esta disponible en la informacion proporcionada; los datos de rendimiento del adaptador solo son comparables con su propio base en el subconjunto de validacion del autor.

## Limitaciones y advertencias

- Validacion limitada: solo 16 registros de tarea de ocho imagenes sinteticas reservadas; el autor advierte que no mide el conjunto oculto de la competicion.
- Diferencia entre entrenamiento y despliegue: los resultados con el base en 4 bits (0,745964) no coinciden con la comprobacion en FP16 (0,702601, JSON estricto 14/16), por lo que el rendimiento en produccion puede ser inferior al reportado en entrenamiento.
- Carga en vLLM y en el servidor de la competicion no probada; no hay garantia de compatibilidad con esos entornos.
- Entrenamiento con datos sinteticos (1.058 registros), lo que puede limitar la generalizacion a documentos reales con ruido, rotaciones o calidades de escaneo distintas.
- Orientado a vietnamita y a un esquema de extraccion concreto; el rendimiento en otros idiomas o dominios no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede inventar valores de campo cuando la imagen no contiene la informacion solicitada; se recomienda validacion posterior con parser y reglas de negocio.
- Limite de salida: la salida se debe limitar al menor entre 4.096 tokens y el presupuesto de contexto restante; superar ese limite provoca fallos de formato.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del base Qwen2-VL-2B-Instruct; conviene revisar la licencia y condiciones del modelo base.
- Sin descargas ni likes en el momento de la consulta y sin documentacion sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/qbisme/nhkt-qwen2vl-2b-lora-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
