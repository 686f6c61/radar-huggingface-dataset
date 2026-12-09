# OpenMed/LFM2-2.6B-Longevity-ONNX

## Resumen

LFM2-2.6B-Longevity-ONNX es la conversion a formato ONNX Runtime del modelo LiquidAI/LFM2-2.6B-Longevity, un ajuste fino de LFM2 desarrollado conjuntamente por Liquid AI e Insilico Medicine y especializado en biologia del envejecimiento. Esta version la publica OpenMed, que no tiene vinculo con los autores originales, y esta pensada para inferencia en dispositivo (Android, escritorio y navegador) mediante ONNX Runtime y Transformers.js.

El modelo conserva los 2.570 millones de parametros del original, pero los pesos se cuantizan a un cuerpo int4 asimetrico con capas sensibles y la tabla de embeddings compartida en int8, lo que deja el repositorio en 1,75 GiB y una media medida de 5,84 bits por peso. La fidelidad respecto al modelo fuente es alta: una divergencia KL media de 0,057 y un 88,2 % de coincidencia en el token mas probable sobre 4.092 tokens de prosa de dominio publico.

La arquitectura es un modelo hibrido de Liquid AI: 30 capas, de las cuales 8 son de atencion con grouped-query attention y 22 son convoluciones cortas con compuertas. El contexto y el vocabulario (65.536 tokens con embeddings atados) se mantienen del modelo base. Es relevante para quien necesite un modelo especializado en longevidad ejecutable sin GPU y sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (Lfm2ForCausalLM), hibrida: convoluciones cortas con compuertas y atencion GQA |
| Parametros totales | 2,57 B (2.570 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 asimetrico round-to-nearest (uint4 + zero point empaquetado, bloque 32, escalas fp32); int8 asimetrico en capas sensibles y en la tabla de embeddings/salida; media medida de 5,84 bits por peso |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (model_q4.onnx + model_q4.onnx_data), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo fuente es un transformer hibrido de la familia LFM2 de Liquid AI: 30 capas con tamano oculto 2048, de las que 8 son capas de atencion con grouped-query attention y 22 son capas de convolucion corta con compuertas. El vocabulario es de 65.536 tokens con embeddings de entrada y salida atados. Esta variante Longevity es un ajuste fino realizado por Liquid AI e Insilico Medicine sobre el modelo base, orientado a biologia del envejecimiento; no se dispone en la informacion proporcionada del volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion realizada por OpenMed parte de un grafo FP32 exportado con Liquid4All/onnx-export (el exportador oficial de Liquid) y se cuantiza con MatMulNBitsQuantizer de onnxruntime 1.30.0, sin datos de calibracion (round-to-nearest). Las capas que mas degradan a 4 bits se mantienen en 8 bits siguiendo la regla de Q4_K_M de llama.cpp: down_proj en el primer y ultimo octavo de capas y en cada tercera capa intermedia, y v_proj con la misma regla sobre las capas de atencion. El tokenizador, la plantilla de chat y los valores por defecto de generacion son los archivos originales sin modificar.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat multi-turno.
- Razonamiento y respuesta sobre biologia del envejecimiento y temas biomedicos afines (proposito del ajuste fino).
- Modo de razonamiento controlable mediante la directiva `/no_think` en el prompt.
- Ejecucion en dispositivo: navegador, Node, Android y escritorio mediante ONNX Runtime y Transformers.js.
- Inferencia con cache de estado: entradas `past_conv.*` y `past_key_values.*` realimentadas paso a paso.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de vision ni de audio.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Consulta educativa sobre biomarcadores de edad biologica: el modelo responde preguntas como que parametros de un analisis de sangre dicen mas sobre el envejecimiento y por que, con la directiva `/no_think` para respuestas directas.
- Asistente de estudio offline en el navegador: integrado con Transformers.js, permite desplegar un asistente biomedico sin servidor ni conexion, usando el pipeline `text-generation` con `dtype: "q4"`.
- Aplicacion Android de divulgacion cientifica: el grafo ONNX se ejecuta con `onnxruntime-android` y un decoder estandar, adecuado para apps que necesiten inferencia local sin envio de datos a la nube.
- Prototipado de investigación en longevidad: util para generar borradores de hipotesis o resumenes de literatura en un entorno controlado, siempre con verificacion humana de las salidas.
- Demostraciones y docencia: el tamano de 1,75 GiB y la ejecucion en CPU permiten montar talleres o demos sobre modelos especializados sin infraestructura GPU.
- Filtrado y preprocesado de textos biomedicos: generacion de resumenes o reformulaciones de fragmentos en ingles dentro de pipelines de procesamiento por lotes en CPU.
- Evaluacion comparativa de cuantizacion: sirve como caso de estudio de la perdida de fidelidad de una cuantizacion int4/int8 mixta frente al modelo BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente al modelo fuente en FP32:

| Metrica | Valor |
|---|---|
| Divergencia KL media de las distribuciones del siguiente token | 0,057 |
| Coincidencia top-1 del siguiente token | 88,2 % |
| Cambio de perplejidad | -0,2 % |
| Tokens de evaluacion | 4.092 (prosa de dominio publico, Project Gutenberg) |
| Entorno de medida | ONNX Runtime 1.30.0, CPU |

## Requisitos de hardware

- Peso de los pesos medido: 1,75 GiB (1.821,4 MiB en `onnx/model_q4.onnx_data`); el repositorio completo ocupa 1,9 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos, cabe en GPUs consumer con 4 GB o mas si se ejecuta con el execution provider CUDA, aunque las pruebas publicadas son en CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y ejecucion en dispositivo, no para aceleracion en A100/H100.
- Cabe en GPU consumer: si, por tamano de pesos, aunque no hay mediciones publicadas en GPU.
- Despliegue: ONNX Runtime 1.30 o superior (incluido `onnxruntime-android`), Transformers.js 4.3.0 o superior. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card indica que aun no se ha medido en un dispositivo Android.
- Operadores requeridos: `MatMulNBits`, `GatherBlockQuantized` y `GroupQueryAttention` del espacio `com.microsoft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenMed/LFM2-2.6B-Longevity-ONNX | 2,57 B | no disponible | ONNX int4/int8 | LFM Open License v1.0 | Conversion para on-device; sin benchmarks de tareas publicados |
| LiquidAI/LFM2-2.6B-Longevity | 2,57 B | no disponible | PyTorch BF16 | LFM Open License v1.0 | Modelo fuente; fidelidad de referencia para esta conversion |
| LFM2-2.6B (base de Liquid AI) | 2,57 B | no disponible | PyTorch, GGUF | LFM Open License v1.0 | Modelo generalista del que deriva el ajuste Longevity; sin datos de rendimiento en la informacion disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un dispositivo medico ni sustituye el consejo, diagnostico o tratamiento profesional; las salidas pueden ser erroneas y deben verificarse.
- Uso previsto limitado a investigacion y educacion sobre biologia del envejecimiento.
- Riesgo de alucinacion en contenido biomedico: el modelo puede generar afirmaciones plausibles pero incorrectas.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- La cuantizacion introduce desviaciones: 88,2 % de coincidencia top-1 y divergencia KL de 0,057 frente al modelo FP32.
- No se ha medido el rendimiento en dispositivos Android reales; las pruebas se hicieron en CPU de macOS.
- Requiere ONNX Runtime 1.30 o superior por el uso de operadores `com.microsoft`; versiones anteriores no son compatibles.
- La licencia LFM Open License v1.0 impone condiciones propias para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- OpenMed no esta afiliado ni respaldado por Liquid AI o Insilico Medicine; los grafos ONNX son archivos modificados respecto al original.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/LFM2-2.6B-Longevity-ONNX
- Modelo fuente: https://huggingface.co/LiquidAI/LFM2-2.6B-Longevity
- Revision del modelo fuente: `05b12a8dc8a1e095038ae1a0a4524f8b21153916`
- Licencia: https://huggingface.co/OpenMed/LFM2-2.6B-Longevity-ONNX/blob/main/LICENSE
- ONNX: https://onnx.ai
- ONNX Runtime: https://onnxruntime.ai
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Exportador oficial de Liquid: https://huggingface.co/Liquid4All/onnx-export
