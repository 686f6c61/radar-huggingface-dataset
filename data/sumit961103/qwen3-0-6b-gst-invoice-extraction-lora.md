# sumit961103/qwen3-0.6b-gst-invoice-extraction-lora

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario sumit961103, orientado a la extraccion estructurada de campos de cabecera de facturas GST (impuesto indio sobre bienes y servicios) a partir de texto OCR ruidoso con etiquetas mixtas en hindi e ingles. El adaptador devuelve un objeto JSON con seis campos concretos (tipo de documento, modo de pago, nombre del proveedor, GSTIN, fecha de factura e importe total), marcando como `null` los campos ausentes en el texto de entrada.

El modelo resuelve un problema muy especifico de automatizacion documental: convertir texto OCR imperfecto de facturas en datos estructurados y validables por esquema. Segun la model card, los pesos son una copia sin modificar del adaptador publicado por el usuario ravipanchal en el repositorio digital-darwin-invoice-lora, en el commit 353d75606a5be5a0ae6a2dac0b3f3b34d174855f, y forman parte de un ejercicio academico ("Digital Darwin Home Assignment 2, Section B"). Todos los datos de entrenamiento y evaluacion son sinteticos.

La relevancia practica es limitada pero ilustrativa: demuestra que un adaptador LoRA de apenas 5 millones de parametros entrenables sobre un modelo de 0,6 mil millones de parametros puede alcanzar un F1 de campo de 0,9717 y un exact match del 80,50% en su dominio sintetico, con un coste de entrenamiento de unos 15 minutos en una GPU T4 de Google Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-0.6B con aproximadamente 0,6 mil millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3, no confirmadas aqui) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 8, alpha 16 y dropout 0 sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca). El numero de parametros entrenables es de 5.046.272. El entrenamiento se realizo en una GPU T4 de Google Colab con precision mixta FP16 y parametros LoRA en FP32, durante 2 epocas y 186 pasos de optimizador, con tamano de lote 2, acumulacion de gradientes 8, tasa de aprendizaje 2e-4, warmup del 5%, longitud maxima de 1.024 tokens y checkpointing de gradientes. La funcion de perdida es entropia cruzada calculada solo sobre los tokens de respuesta del asistente, incluido el token de fin. La mejor perdida de validacion fue 0,0206 y el entrenamiento completo duro 912 segundos.

El dataset es enteramente sintetico y se genero con un script Python con semilla fija: primero se eligen los hechos etiquetados y despues se redactan facturas ficticias alrededor de ellos. El split de entrenamiento tiene 1.500 filas de 100 a 134 palabras por entrada, el de validacion 200 filas de 109 a 141 palabras y el de test 200 filas de 106 a 146 palabras. Cada split emplea su propia familia de nombres de proveedor, redaccion de etiquetas, orden de lineas y texto boilerplate. Los campos se omiten de forma aleatoria (aproximadamente el 5,5% para `doc_type` y el 12% para el resto) para que el modelo vea casos con valor `null`. Se aplicaron comprobaciones automaticas de esquema, recuento de palabras, filas duplicadas, solapamiento de proveedores y similitud de trigramas de palabras entre splits, ademas de una revision manual de 100 filas.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR ruidoso de cabeceras de facturas GST en un objeto JSON con seis campos.
- Generacion de JSON valido: el 100% de las respuestas crudas del adaptador en zero-shot parsean como JSON (frente al 0% del modelo base en zero-shot, que siempre envolvia la respuesta en un bloque de codigo Markdown).
- Manejo de valores ausentes: devuelve `null` cuando un campo no aparece en el texto de entrada.
- Normalizacion de texto: el nombre del proveedor y el GSTIN se comparan tras normalizar Unicode, mayusculas y espaciados, lo que sugiere cierta robustez ante variaciones de formato.
- Procesamiento bilingue hindi-ingles en el dominio de facturas.
- Generacion de texto conversacional (heredada del modelo base Qwen3-0.6B).
- No se menciona soporte de tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.
- No se menciona un modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Digitalizacion de facturas GST en entornos de prueba de concepto: el adaptador recibe el texto OCR de la cabecera de una factura y devuelve los seis campos clave en JSON, lo que permite evaluar rapidamente un pipeline de extraccion documental antes de invertir en un modelo mayor.
- Validacion de esquema en pipelines de contabilidad: al garantizar JSON valido en el 100% de los casos zero-shot dentro del dominio sintetico, el adaptador puede integrarse como primer filtro en un flujo que descarte o marque entradas mal formadas antes de pasarlas a un sistema contable.
- Prototipado de bajo coste en hardware modesto: con un modelo base de 0,6 mil millones de parametros y un adaptador de 5 millones de parametros entrenables, es viable ejecutar pruebas en una GPU de consumo o incluso en CPU con cuantizacion, lo que lo hace adecuado para experimentacion academica y demos.
- Extraccion de campos con valores ausentes: el entrenamiento con omision aleatoria de campos (5,5% para `doc_type`, 12% para el resto) permite usar el modelo en escenarios donde las facturas llegan incompletas y es necesario distinguir entre "campo ausente" y "campo no reconocido".
- Generacion de datos sinteticos de entrenamiento: el enfoque de generador con semilla fija descrito en la model card puede replicarse para crear datasets etiquetados de facturas en otros formatos o idiomas, usando este adaptador como referencia de calidad.
- Investigacion sobre LoRA en tareas de extraccion: sirve como caso de estudio reproducible de como un adaptador de rango 8 sobre un modelo pequeno logra un salto de F1 de 0,3996 (base zero-shot) a 0,9717 (adaptador zero-shot) en una tarea de extraccion estructurada.
- Evaluacion comparativa de estrategias de prompting: la model card documenta que el modo two-shot degrada el exact match del adaptador del 80,50% al 60,00%, lo que convierte al modelo en un ejemplo util para estudiar cuando los ejemplos en el prompt perjudican el rendimiento.

## Benchmarks y rendimiento

Los resultados proceden de 200 facturas sinteticas de test no vistas, decodificacion greedy y limite de 256 tokens. Las filas zero-shot se obtuvieron en Google Colab T4; las two-shot en una RTX 2050 con FP16, PyTorch 2.14.1+cu130 y Transformers 4.51.3, usando las filas de entrenamiento TR-0000 y TR-0001 como ejemplos.

| Modelo y prompt | JSON crudo valido | Payload JSON valido | Esquema valido | F1 de campo | Exact match |
|---|---:|---:|---:|---:|---:|
| Base, zero-shot | 0,00% | 100,00% | 88,00% | 0,3996 | 0,00% |
| Adaptador, zero-shot | 100,00% | 100,00% | 100,00% | 0,9717 | 80,50% |
| Base, two-shot | 59,00% | 100,00% | 75,00% | 0,6214 | 9,50% |
| Adaptador, two-shot | 100,00% | 100,00% | 100,00% | 0,9539 | 60,00% |

Definiciones segun la model card: "JSON crudo valido" indica que toda la respuesta parsea como JSON; "payload JSON valido" indica que parsea tras eliminar un unico bloque de codigo Markdown envolvente; el F1 de campo es la media micro sobre coincidencias de campos no nulos, comparando nombre de proveedor y GSTIN tras normalizacion de Unicode, mayusculas y espaciados; el exact match exige los seis campos correctos. La recomendacion del autor es usar el adaptador en modo zero-shot, ya que anadir ejemplos al prompt reduce el exact match del 80,50% al 60,00%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. El modelo base Qwen3-0.6B en FP16 requiere aproximadamente 1,2 GB solo para pesos, mas el adaptador LoRA (unos 20 MB en FP32 para 5 millones de parametros), mas memoria para el contexto y el estado de inferencia.
- GPU recomendadas: el autor entreno en una T4 de Google Colab y evaluo en una RTX 2050, lo que indica que el modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, segun la evidencia de entrenamiento y evaluacion en T4 y RTX 2050.
- Opciones de despliegue: el autor documenta un script `predict.py` del proyecto y uso directo con PyTorch, Transformers, PEFT y Accelerate. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Version de dependencias indicada: torch 2.6.0, transformers 4.51.3, peft 0.15.2, accelerate 1.6.0.
- Latencia y throughput: no disponibles. El unico dato temporal es el tiempo de entrenamiento (912 segundos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-0.6B + LoRA) | Base ~0,6 B; adaptador 5.046.272 entrenables | 1.024 tokens en entrenamiento | LoRA sobre Qwen3-0.6B para extraccion de facturas GST | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (base) | ~0,6 B | No disponible en la informacion | Modelo generativo generalista | Apache 2.0 (segun el tag del adaptador) | Hugging Face |
| ravipanchal/digital-darwin-invoice-lora (origen) | Mismo adaptador | Mismo | Mismo adaptador, commit de origen | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y al repositorio de origen, ya que la informacion proporcionada no incluye otros adaptadores de extraccion de facturas ni modelos especializados comparables. No se dispone de datos de benchmarks de terceros para contrastar.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador solo se ha entrenado y evaluado en cabeceras de facturas GST sinteticas con texto OCR ruidoso y etiquetas mixtas hindi-ingles. No hay evidencia de generalizacion a facturas reales, otros formatos documentales ni otros idiomas.
- Datos enteramente sinteticos: el generador con semilla fija produce facturas ficticias, por lo que el rendimiento en documentos reales puede degradarse de forma significativa. La model card no reporta evaluacion con datos reales.
- Copia sin retrenar: los pesos son una copia del repositorio ravipanchal/digital-darwin-invoice-lora y no han sido modificados ni reentrenados por el autor de este repositorio, segun la propia model card.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion. El modelo puede inventar valores de campos cuando el texto de entrada es ambiguo o esta muy degradado, aunque el entrenamiento con omision aleatoria de campos busca mitigar los casos de campo ausente.
- Dependencia de la version del modelo base: el adaptador se entreno sobre la revision c1899de289a04d12100db370d81485cdf75e47ca de Qwen3-0.6B; usar otra revision puede alterar el comportamiento.
- Prompt fijo: la model card indica que el prompt debe mantenerse exactamente como se escribio durante el entrenamiento, lo que reduce la flexibilidad de integracion.
- Two-shot contraproducente: anadir ejemplos al prompt reduce el exact match del 80,50% al 60,00%, por lo que las estrategias habituales de few-shot no son recomendables.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un adaptador sobre un modelo base de terceros conviene verificar la licencia y condiciones del modelo Qwen3-0.6B subyacente antes de desplegarlo en produccion.
- Contexto limitado: la longitud maxima de secuencia usada en entrenamiento es de 1.024 tokens, insuficiente para facturas con cabeceras muy largas o documentos completos.
- Sesgos: no se documentan sesgos conocidos, pero al ser datos sinteticos con familias de nombres de proveedor generadas, el modelo puede no representar la diversidad de nombres reales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sumit961103/qwen3-0.6b-gst-invoice-extraction-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de origen de los pesos: https://huggingface.co/ravipanchal/digital-darwin-invoice-lora
- Commit de origen: 353d75606a5be5a0ae6a2dac0b3f3b34d174855f
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
