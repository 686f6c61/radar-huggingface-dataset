# YounessBe/frag-die-karte-qwen3-0.6b-onnx

## Resumen

Frag die Karte es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por el usuario YounessBe, orientado a un caso de uso muy concreto: convertir preguntas en aleman sobre ruido nocturno, calor, trafico y contaminacion ambiental en la ciudad de Berlin en una unica llamada JSON (function calling). El modelo no calcula ni devuelve cifras: la web que lo consume consulta los datos abiertos del estado de Berlin y renderiza los resultados, de modo que el modelo actua como traductor de lenguaje natural a una estructura de llamada predefinida.

El ajuste se realizo con LoRA (r=16) mediante Unsloth durante 2 epocas sobre aproximadamente 4.000 ejemplos sinteticos generados a partir de plantillas de frases y toponimos oficiales (espacios de planificacion, calles y distritos de Berlin, datos bajo licencia dl-de-zero-2.0). La distribucion se ofrece en formato ONNX con pesos cuantizados a 8 bits (MatMulNBits, tamano de bloque 128) y tabla de palabras en fp16, pensada para ejecutarse en el navegador con Transformers.js (`dtype: "q8"`) sobre WebGPU.

Su relevancia es acotada pero ilustrativa: muestra el patron de especializar un modelo pequeno (0,6B) para una tarea de enrutamiento estructurada y desplegarlo en cliente sin servidor, con el repositorio ocupando 0,9 GB. Es un ejemplo de fine-tuning de bajo coste con datos abiertos y de cuantizacion ONNX para inferencia web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste con LoRA r=16 sobre el modelo base |
| Parametros totales | 0,6B (heredados de Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX con pesos a 8 bits (MatMulNBits, block size 128); tabla de palabras fp16 |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para Transformers.js, `dtype: "q8"`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. El ajuste se aplico mediante LoRA con rango 16 usando Unsloth, durante 2 epocas, sobre unos 4.000 ejemplos sinteticos construidos a partir de plantillas de frases y toponimos del estado de Berlin (espacios de planificacion, calles y distritos), con datos bajo licencia dl-de-zero-2.0. No se menciona el uso de RLHF, DPO ni tecnicas adicionales de alineamiento en la informacion disponible.

La innovacion practica del proyecto no esta en la arquitectura sino en el pipeline de despliegue: el modelo se exporta a ONNX cuantizado a 8 bits con MatMulNBits (bloque de 128) y tabla de palabras en fp16, de forma que puede ejecutarse en navegador con Transformers.js sobre WebGPU. El contrato de salida esta restringido a una unica llamada JSON; las preguntas ajenas al dominio se redirigen a `{"tool": "hilfe"}`.

## Capacidades

- Generacion de texto en aleman orientada a un dominio muy acotado (ruido nocturno, calor, trafico, contaminacion ambiental en Berlin).
- Function calling: produce una unica llamada JSON con el formato de herramienta definido por el proyecto.
- Enrutamiento de dominio: devuelve `{"tool": "hilfe"}` ante consultas fuera de alcance.
- Conversacion de un solo turno orientada a extraccion de parametros (toponimos, tipos de consulta).
- No genera cifras ni mediciones: delega el calculo en la web que consume los datos abiertos.
- Capacidades multilingues: aleman unicamente (etiqueta `language: de`).
- No se documentan capacidades de razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Asistente ciudadano de datos abiertos: integrado en una web que consulta los datasets de Berlin, el modelo convierte preguntas en lenguaje natural en la llamada JSON que dispara la consulta a la API de datos abiertos; es adecuado porque su salida esta restringida a un esquema fijo y ligero.
- Widget de consulta en navegador sin backend: al estar en ONNX q8 y ejecutarse con Transformers.js sobre WebGPU, permite ofrecer un cuadro de busqueda en lenguaje natural en una pagina estatica sin coste de servidor.
- Portales de transparencia municipal: cualquier administracion con catalogos abiertos similares podria reutilizar el patron de fine-tuning LoRA con plantillas y toponimos oficiales para enrutar preguntas a su propio esquema de herramientas.
- Prototipado rapido de function calling en cliente: util como referencia para equipos que quieran validar un pipeline ONNX + Transformers.js con un modelo de 0,6B antes de escalar a modelos mayores.
- Filtro de intencion en formularios: el modelo puede clasificar si una pregunta pertenece al dominio soportado y, si no, redirigir a ayuda, reduciendo llamadas innecesarias a la API de datos.
- Demostracion educativa de fine-tuning con Unsloth: el repositorio documenta un flujo completo (LoRA r=16, 2 epocas, ~4.000 ejemplos sinteticos, exportacion ONNX 8 bits) replicable con presupuesto minimo.

## Benchmarks y rendimiento

| Prueba | Resultado | Detalle |
|---|---|---|
| Test interno del modelo ONNX | 19 de 20 respuestas completamente correctas | Preguntas de prueba con plantillas propias y toponimos no vistos en entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el test interno descrito en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6B en ONNX q8 con repositorio de 0,9 GB, el peso en memoria es inferior a 1 GB; no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por tamano, cabe en cualquier GPU de consumo moderna; el despliegue previsto es WebGPU en navegador, por lo que depende del soporte WebGPU del navegador y del dispositivo del usuario.
- Opciones de despliegue: Transformers.js con `dtype: "q8"` sobre WebGPU (opcion documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frag die Karte Qwen3-0.6B ONNX | 0,6B | No disponible | Fine-tuning LoRA para function calling en aleman (Berlin) | Apache 2.0 | Hugging Face (ONNX) |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion proporcionada | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Otras alternativas de 0,6B para function calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la informacion proporcionada otros ajustes equivalentes de 0,6B especializados en function calling sobre datos abiertos de Berlin.

## Limitaciones y advertencias

- Dominio muy restringido: solo reconoce el formato de llamada definido por el proyecto; las preguntas fuera de tema se redirigen a `{"tool": "hilfe"}`.
- Idioma unico: aleman; no se garantiza comportamiento en castellano ni en otros idiomas.
- No genera cifras: cualquier expectativa de que el modelo responda con mediciones es incorrecta por diseno; los valores los calcula la web a partir de los datos abiertos.
- Riesgo de alucinacion en toponimos: al haberse entrenado con plantillas y nombres de lugares, puede confundir o inventar nombres de calles, distritos o espacios de planificacion no vistos.
- Evaluacion limitada: el unico dato de calidad es un test interno de 20 preguntas (19 correctas), insuficiente para estimar robustez en produccion.
- Dependencia de WebGPU: el despliegue previsto en navegador requiere soporte WebGPU, que no esta disponible en todos los navegadores y dispositivos.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento derivan de datos del estado de Berlin bajo dl-de-zero-2.0, cuyas condiciones de atribucion deben respetarse al distribuir derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/YounessBe/frag-die-karte-qwen3-0.6b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
