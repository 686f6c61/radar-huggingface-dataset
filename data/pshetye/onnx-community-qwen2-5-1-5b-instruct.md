# pshetye/onnx-community-Qwen2.5-1.5B-Instruct

## Resumen

Este repositorio es una copia sin modificaciones de los pesos ONNX de Qwen2.5-1.5B-Instruct, publicada por el usuario pshetye para que la herramienta TinyBench.Tools pueda descargarlos de forma fiable. El modelo original es Qwen2.5-1.5B-Instruct, desarrollado por el equipo Qwen de Alibaba Cloud, un modelo de lenguaje de 1.500 millones de parametros con arquitectura transformer densa y ventana de contexto de 32.768 tokens (ampliable a 131.072 mediante YaRN). La relevancia de esta copia es puramente operativa: se trata de una distribucion ONNX cuantizada en q4f16 lista para inferencia en entornos sin GPU dedicada o con ONNX Runtime.

El repositorio no aporta ninguna modificacion tecnica sobre el original; su interes radica en que ofrece el modelo ya exportado a ONNX con cuantizacion de 4 bits de pesos y activaciones en float16, lo que reduce el peso a 1,22 GB y permite ejecutarlo en CPU o en GPUs de gama baja con un consumo de memoria muy contenido. Para desarrolladores que quieran integrar Qwen2.5-1.5B-Instruct en aplicaciones ligeras (edge, navegador, movil o servidores sin acelerador), esta version ONNX es directamente consumible con onnxruntime-genai u ONNX Runtime Web.

La ficha describe el modelo subyacente (Qwen2.5-1.5B-Instruct) y las particularidades de esta distribucion ONNX. Cualquier dato no presente en la informacion proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN (segun especificaciones del modelo original Qwen2.5) |
| Tipos de cuantizacion | q4f16 (4 bits de pesos, activaciones float16) en esta distribucion ONNX; el original admite otras cuantizaciones ONNX y GGUF |
| Idiomas soportados | no disponibles en la informacion proporcionada (Qwen2.5 declara soporte multilingue en su model card original, pero el detalle no consta aqui) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`, 1.221.878.940 bytes); tokenizer.json, config.json y generation_config.json adjuntos |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card original de Qwen2.5-1.5B-Instruct. La familia Qwen2.5 incorpora mejoras conocidas en generacion de codigo, matematicas y seguimiento de instrucciones estructuradas, pero esta ficha no puede confirmar cifras concretas de entrenamiento porque no constan en la informacion disponible.

La unica innovacion tecnica documentada en este repositorio es la exportacion a ONNX con cuantizacion q4f16, que combina pesos de 4 bits con activaciones en float16. Esta combinacion reduce el tamano del fichero a 1,22 GB y permite ejecucion en ONNX Runtime con kernels optimizados para CPU y para GPUs integradas. El repositorio es una copia byte a byte del original (revision `d54957e3af1be04546436e874a60fe386041b244`), verificada con SHA-256, por lo que no introduce cambios en pesos, tokenizer ni configuracion.

## Capacidades

- Generacion de texto en modo instruct (chat), con soporte de plantillas de conversacion mediante tokenizer.json.
- Razonamiento basico y respuesta a preguntas de dominio general.
- Generacion de codigo y asistencia de programacion (capacidad declarada de la familia Qwen2.5; no verificada con benchmarks en esta informacion).
- Matematicas de nivel escolar y problemas aritmeticos de varios pasos (capacidad declarada de la familia; sin cifras en esta ficha).
- Soporte de tool calling / function calling: la familia Qwen2.5-Instruct lo incorpora, pero la informacion proporcionada no lo detalla para esta distribucion ONNX concreta.
- Capacidades multilingues: declaradas por Qwen2.5 en su model card original, aunque el listado de idiomas no consta en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking en esta distribucion.

## Casos de uso

- Asistente conversacional en el navegador: al estar exportado a ONNX q4f16 (1,22 GB), puede cargarse con ONNX Runtime Web y ejecutarse en el cliente sin backend, gestionando conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Clasificacion y etiquetado de texto en lote: el modelo cabe en CPU y permite procesar grandes volumenes de documentos con latencia aceptable, usando prompts de few-shot para tareas de extraccion de entidades o categorizacion.
- Generacion de codigo en herramientas de desarrollo locales: integrable en editores o plugins que necesiten autocompletado o explicacion de fragmentos sin enviar codigo a la nube, gracias a la licencia Apache-2.0.
- Prototipado rapido de agentes: con soporte de tool calling (segun la familia Qwen2.5-Instruct), sirve para construir prototipos de agentes multi-paso en entornos de desarrollo con recursos limitados.
- Procesamiento en dispositivos edge: su tamano reducido tras cuantizacion permite desplegarlo en Raspberry Pi, mini-PC o moviles con ONNX Runtime, para tareas de resumen o respuesta a preguntas offline.
- Filtrado y moderacion de contenido: puede usarse como clasificador de segundo nivel en pipelines de moderacion, con prompts que devuelvan etiquetas estructuradas, a un coste computacional muy bajo.
- Educacion y tutoria automatizada: generacion de explicaciones paso a paso en entornos sin conectividad, con contexto suficiente para mantener el hilo de una sesion de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,6 GB con la cuantizacion q4f16 incluida (pesos de 1,22 GB mas overhead de activaciones y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3050, RTX 4060, GTX 1660 o integradas modernas pueden ejecutarlo. En A100/H100 el modelo esta infrautilizado, pero funciona.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), onnxruntime-genai, ONNX Runtime Web para navegador. No se incluyen pesos GGUF en este repositorio, por lo que llama.cpp u Ollama requeririan la conversion desde el modelo original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (esta distribucion ONNX) | 1,5B | 32.768 (131.072 con YaRN) | Apache-2.0 | ONNX q4f16 | Copia verificada del original, orientada a TinyBench |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32.768 (131.072 con YaRN) | Apache-2.0 | safetensors, GGUF, ONNX | Repositorio oficial de Qwen |
| Llama 3.2 1B Instruct | 1,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Contexto mayor, licencia no Apache |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Mayor numero de parametros, contexto menor |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Es una copia no oficial: aunque los ficheros son byte a byte identicos al original (verificado con SHA-256), el mantenimiento y las actualizaciones dependen de pshetye, no del equipo Qwen.
- Modelo de 1,5B parametros: capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de 7B o superiores; riesgo elevado de alucinacion en dominios especializados.
- La cuantizacion q4f16 introduce perdida de precision respecto a los pesos originales en float16 o bfloat16; puede degradar tareas sensibles a matices numericos o de codigo.
- La lista de idiomas soportados no consta en la informacion disponible; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de copyright y la licencia original incluidos en la carpeta `original/`.
- Solo se incluye el formato ONNX; para otros runtimes (llama.cpp, vLLM, TGI) es necesario recurrir al repositorio original de Qwen.
- No se documentan medidas de seguridad, alineacion ni filtros de contenido en esta distribucion; deben aplicarse controles externos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/onnx-community-Qwen2.5-1.5B-Instruct
- Modelo original ONNX: https://huggingface.co/onnx-community/Qwen2.5-1.5B-Instruct/tree/d54957e3af1be04546436e874a60fe386041b244
- TinyBench.Tools: https://tinybench.tools
- Repositorio oficial de Qwen2.5-1.5B-Instruct: no disponible en la informacion proporcionada
- Paper o blog de Qwen2.5: no disponible en la informacion proporcionada
