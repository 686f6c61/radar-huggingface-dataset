# niconates/gpt-oss-120b

## Resumen
gpt-oss-120b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, disenado para razonamiento avanzado, tareas agenticas y casos de uso generales en produccion. Se trata de un transformer con arquitectura Mixture of Experts (MoE) de 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que permite ejecutarlo en una unica GPU de 80 GB como una NVIDIA H100 o una AMD MI300X.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones de copyleft ni riesgo de patentes. Incorpora un formato de respuesta propio denominado harmony, con el que fue entrenado, y que resulta obligatorio para su correcto funcionamiento. Ademas, expone un nivel de esfuerzo de razonamiento configurable (bajo, medio, alto) y acceso completo a la cadena de pensamiento.

La relevancia actual del modelo radica en su combinacion de capacidades agenticas nativas (function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas) con un tamano que cabe en hardware de un solo nodo. La version alojada en el repositorio niconates/gpt-oss-120b es una copia de los pesos oficiales de OpenAI, con 116.829.156.672 parametros verificados en safetensors y un tamano de repositorio de 195,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 116.829.156.672 (117B) |
| Parametros activos | 5.100 millones (5.1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (cuantizacion post-entrenamiento de los pesos MoE); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
gpt-oss-120b emplea una arquitectura transformer con capas de mezcla de expertos (MoE), en la que cada token activa aproximadamente 5.100 millones de parametros de un total de 117.000 millones. Los pesos de las capas MoE fueron cuantizados en formato MXFP4 durante la fase de post-entrenamiento, y todas las evaluaciones publicadas se realizaron con esa misma cuantizacion, lo que garantiza coherencia entre el rendimiento reportado y el comportamiento del modelo distribuido.

El modelo fue entrenado con el formato de respuesta harmony, un esquema de conversacion propio de OpenAI que estructura los turnos, los canales de razonamiento y las llamadas a herramientas. El uso de este formato es obligatorio: la model card advierte explicitamente que el modelo no funcionara correctamente con otros formatos. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de las fases de RLHF o DPO. Si se documenta la existencia de una cadena de pensamiento completa y accesible, asi como un esfuerzo de razonamiento configurable en tres niveles.

## Capacidades
- Generacion de texto conversacional y razonamiento de alta complejidad, con acceso completo a la cadena de pensamiento (no destinada a mostrarse al usuario final).
- Nivel de esfuerzo de razonamiento configurable: bajo, medio y alto, para ajustar latencia y profundidad segun el caso de uso.
- Capacidades agenticas nativas: function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas (structured outputs).
- Soporte de tool calling y flujos de multiples pasos.
- Capacidad de ajuste fino (fine-tuning) sobre los pesos.
- Compatibilidad con el formato harmony para estructurar turnos, canales y herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Razonamiento de alta complejidad en produccion: con el nivel de esfuerzo alto y acceso a la cadena de pensamiento, el modelo es adecuado para tareas analiticas que requieren descomposicion en pasos y verificacion intermedia, como analisis de documentos tecnicos o diagnostico de incidencias.
- Agentes autonomos con herramientas: gracias al function calling nativo y al soporte de salidas estructuradas, puede integrarse en orquestadores de agentes que encadenen busquedas web, consultas a APIs y ejecucion de codigo en un mismo flujo.
- Automatizacion de tareas de desarrollo: la ejecucion de codigo Python y las salidas estructuradas permiten usarlo en pipelines que generen, ejecuten y validen fragmentos de codigo o transformaciones de datos.
- Atencion al cliente avanzada: su capacidad conversacional multi-turno y el control del esfuerzo de razonamiento permiten equilibrar coste y latencia en funcion de la dificultad de cada consulta.
- Investigacion y experimentacion: al estar bajo Apache 2.0 y ser ajustable, es adecuado para equipos que necesiten modificar el modelo o desplegarlo en infraestructura propia sin restricciones de copyleft.
- Despliegue en un solo nodo: al caber en una GPU de 80 GB (H100 o MI300X), resulta viable para entornos de produccion con requisitos de privacidad que impidan usar APIs externas.
- Generacion de informes y sintesis documental: el contexto de razonamiento completo facilita la trazabilidad de las conclusiones en tareas de resumen o extraccion de informacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el modelo completo en MXFP4 cabe en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X), segun la model card.
- GPU recomendadas: NVIDIA H100 (80 GB) y AMD MI300X (192 GB) para produccion; el modelo de 20B se ejecuta en 16 GB de memoria.
- GPU de consumo: la model card no confirma que la variante de 120B quepa en GPU de consumo; para hardware de consumo se recomienda la variante gpt-oss-20b mediante Ollama o LM Studio.
- Opciones de despliegue: Transformers (pipeline y Transformers Serve), vLLM (version 0.10.1+gptoss con indice de wheels especifico), PyTorch/Triton con implementaciones de referencia, Ollama (`gpt-oss:120b`) y LM Studio (`lms get openai/gpt-oss-120b`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo solo funciona correctamente con el formato harmony; usarlo con otros formatos de prompt produce resultados incorrectos.
- La cadena de pensamiento completa no esta pensada para mostrarse al usuario final; exponerla puede revelar informacion interna del razonamiento.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion medido; deben evaluarse en el caso de uso concreto.
- No se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- La cuantizacion MXFP4 es parte del post-entrenamiento y todas las evaluaciones se hicieron con ella; cambiar el esquema de cuantizacion puede alterar el comportamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones de los componentes de terceros y de los formatos asociados (harmony) antes de un despliegue en produccion.
- El repositorio niconates/gpt-oss-120b es una copia no oficial con 0 descargas y 0 likes; para produccion se recomienda usar los pesos oficiales de OpenAI.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/niconates/gpt-oss-120b
- Repositorio oficial: https://huggingface.co/openai/gpt-oss-120b
- Coleccion oficial: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Model card (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del modelo: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Repositorio harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Guia de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
