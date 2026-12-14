# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. Se trata de una conversion de pesos que aplica cuantizacion de 4 bits en punto flotante sobre 224 proyecciones lineales del transformer original, con el objetivo de reducir el espacio en disco y la memoria necesaria para inferencia manteniendo una fidelidad alta respecto a la referencia en BF16.

El modelo base es un transformer decoder-only de 8.000 millones de parametros desarrollado por Meta, con una ventana de contexto de 128.000 tokens y entrenamiento de instrucciones orientado a conversacion. La version de Xylolabs no modifica la arquitectura ni el entrenamiento: solo cambia la representacion numerica de los pesos, por lo que hereda todas las capacidades y limitaciones del modelo original.

Su relevancia actual radica en que permite desplegar un modelo de 8B en GPUs con soporte de NVFP4 (fundamentalmente hardware Blackwell de NVIDIA) con un footprint de aproximadamente 6 GB, lo que abarata el coste por token y facilita el despliegue en produccion. La model card reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA) sobre 224 proyecciones lineales; pesos en 4 bits con escalas |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta 8 idiomas oficiales, pero no se detalla aqui) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y 32 capas. El modelo original fue entrenado por Meta con un corpus de mas de 15 billones de tokens y posteriormente ajustado con SFT y RLHF para seguir instrucciones y mantener conversaciones multi-turno. Esta version de Xylolabs no reentrena ni modifica el modelo: aplica cuantizacion post-entrenamiento con ModelOpt de NVIDIA en formato NVFP4, afectando a 224 proyecciones lineales.

La innovacion tecnica de esta publicacion es precisamente el esquema de cuantizacion: NVFP4 usa bloques de 4 bits con escalas compartidas, lo que reduce el tamano de los pesos a unos 6 GB (frente a los aproximadamente 16 GB en BF16) y permite aprovechar las unidades de tensor de cuarta generacion de NVIDIA. La model card indica que la conversion se hizo con GPTQ/OBS sobre los pesos del checkpoint `0e9e39f2` del modelo base. No se detalla la composicion exacta del dataset de calibracion ni el numero de muestras usadas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas del modelo base.
- Razonamiento basico y respuesta a instrucciones complejas.
- Generacion de codigo en lenguajes populares (Python, JavaScript, etc.) y explicacion de codigo.
- Matematicas de nivel medio, aritmetica y resolucion de problemas paso a paso.
- Soporte de tool calling y function calling (heredado de Llama 3.1 Instruct).
- Capacidad de seguir instrucciones con formato y system prompts.
- No incluye vision, audio ni modo thinking explicito.
- Multilingue segun el modelo base (8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque la model card no lo detalla.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128.000 tokens, lo que permite incluir historiales largos o documentacion de producto en el prompt sin truncar.
- Generacion de codigo en produccion: al soportar tool calling y estar disponible en vLLM con cuantizacion `modelopt_fp4`, se puede integrar en pipelines de CI/CD o asistentes de IDE con latencia reducida y bajo consumo de VRAM.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o articulos que superan los 100.000 tokens en una sola pasada.
- Chatbots internos y asistentes de conocimiento: despliegue on-premise en GPUs Blackwell con un footprint de 6 GB, adecuado para entornos con requisitos de privacidad.
- Clasificacion y etiquetado de texto a escala: generacion de etiquetas, categorias o respuestas estructuradas en batch con throughput alto gracias a la cuantizacion.
- Traduccion y adaptacion de contenido: uso multilingue heredado del modelo base para traduccion entre los idiomas soportados.
- Prototipado rapido de agentes: combinacion con frameworks de agentes que requieren function calling y contexto largo sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 6,03 GB |
| WikiText-2 KL | 0,032744 |
| WikiText-2 top-1 | 91,78% |
| Chat KL | 0,022928 |
| Chat top-1 | 93,65% |
| Held-out KL | 0,031570 |
| Held-out top-1 | 91,29% |
| Answer check | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB para los pesos en NVFP4, mas overhead de KV cache y activaciones (dependiente de la longitud de contexto).
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) por soporte nativo de NVFP4; el backend `modelopt_fp4` de vLLM requiere hardware compatible con FP4.
- En GPUs consumer: no hay confirmacion de soporte en RTX 40xx o 50xx en la informacion disponible; el uso de NVFP4 esta ligado a generaciones recientes de NVIDIA.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; tambien es compatible con transformers segun los tags, aunque el rendimiento optimo se obtiene en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-NVFP4 (Xylolabs) | 8B | 128k | NVFP4 (4 bits) | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128k | BF16 | Llama 3.1 Community | Hugging Face |
| Llama-3.1-8B-Instruct en GPTQ/AWQ (comunidad) | 8B | 128k | 4 bits INT | Llama 3.1 Community | Hugging Face |

La ventaja principal frente a las cuantizaciones INT4 tradicionales es el soporte nativo en hardware Blackwell y la fidelidad reportada (KL bajo). Frente al modelo BF16, reduce el tamano a menos de la mitad con una perdida de acuerdo top-1 de aproximadamente 6-8 puntos porcentuales en las metricas reportadas.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16 (KL de hasta 0,033 en WikiText-2), lo que puede degradar tareas sensibles a la precision numerica.
- Requiere hardware NVIDIA compatible con NVFP4; no es un formato universal y limita el despliegue en GPUs antiguas o de otros fabricantes.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos heredados del corpus de entrenamiento de Llama 3.1, no evaluados en esta publicacion.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y cumplimiento de la Acceptable Use Policy).
- No se detalla el dataset de calibracion ni el proceso completo de cuantizacion, lo que dificulta reproducir los resultados.
- El modelo no incluye vision ni audio; el contexto de 128k puede degradarse en calidad en los extremos de la ventana.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del toolkit de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
