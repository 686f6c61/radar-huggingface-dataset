# niconates/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, publicado bajo licencia Apache 2.0. Forma parte de la familia gpt-oss junto al modelo mayor gpt-oss-120b. Se trata de un transformer con arquitectura Mixture-of-Experts (MoE) de 20.914.757.184 parametros totales, de los cuales aproximadamente 3.600 millones estan activos por token, lo que lo situa en el rango de modelos que pueden ejecutarse en hardware de consumo.

El modelo esta disenado para tareas de razonamiento, uso agentico, function calling y generacion de codigo, con un modo de razonamiento configurable (low, medium, high) y acceso completo a la cadena de pensamiento. Los pesos se distribuyen con cuantizacion MXFP4 aplicada a las capas MoE, lo que permite que el modelo se ejecute dentro de aproximadamente 16 GB de memoria, un umbral alcanzable por GPUs de consumo de gama alta.

La relevancia actual del modelo radica en su licencia permisiva (sin copyleft ni riesgo de patentes), su capacidad de fine-tuning y su integracion con el ecosistema de inferencia (Transformers, vLLM, Ollama, LM Studio). El repositorio concreto `niconates/gpt-oss-20b` es una copia/derivado del modelo original de OpenAI alojado en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | ~3,6 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (cuantizacion de pesos MoE aplicada en post-entrenamiento); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas Mixture-of-Experts, en la que solo una fraccion de los parametros (aproximadamente 3,6 B de los 20,9 B totales) se activa por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. Los pesos MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas por el autor se realizaron con esa misma cuantizacion.

El modelo fue entrenado sobre el formato de respuesta harmony de OpenAI, y la model card indica explicitamente que debe usarse exclusivamente con dicho formato para funcionar correctamente. Se ofrece un modo de razonamiento configurable (low, medium, high) que ajusta el esfuerzo de computo dedicado al razonamiento, asi como acceso completo a la cadena de pensamiento (chain-of-thought) para depuracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible, pensada para depuracion y no para mostrarse al usuario final.
- Function calling y tool calling nativo.
- Navegacion web y ejecucion de codigo Python como capacidades agenticas.
- Salidas estructuradas (Structured Outputs).
- Capacidades de codigo y matematicas derivadas de su entrenamiento para razonamiento.
- Fine-tuning completo mediante ajuste de parametros.
- Compatibilidad con el formato harmony de OpenAI (obligatorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en local: el modelo puede generar y explicar codigo ejecutandose en una GPU de consumo gracias a su huella de memoria de ~16 GB con cuantizacion MXFP4, lo que permite integrarlo en entornos de desarrollo sin dependencia de la nube.
- Agentes autonomos con tool calling: su soporte nativo de function calling y salidas estructuradas permite construir pipelines multi-paso que invocan APIs externas, interpretan resultados y encadenan acciones.
- Ejecucion de codigo Python en pipelines de analisis: la capacidad agentica de ejecutar Python permite usar el modelo como orquestador de tareas de calculo o transformacion de datos dentro de un flujo automatizado.
- Razonamiento con presupuesto de latencia ajustable: el modo de razonamiento low/medium/high permite desplegar el mismo modelo en escenarios que priorizan latencia (low) o precision (high) sin cambiar de modelo.
- Fine-tuning para dominios especializados: al ser fine-tuneable y tener licencia Apache 2.0, es adecuado para adaptar el modelo a vocabularios o tareas verticales (legal, sanitario, industrial) sin restricciones de copyleft.
- Prototipado y experimentacion academica: la licencia permisiva y la disponibilidad de pesos en safetensors facilitan la investigacion reproducible y la comparacion de tecnicas sobre un modelo de referencia abierto.
- Despliegue en infraestructura propia con vLLM: la integracion con vLLM y el servidor compatible con OpenAI permiten servir el modelo en produccion interna con control total sobre los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con cuantizacion MXFP4 (dato indicado en la model card para gpt-oss-20b).
- GPU recomendadas: el modelo mayor de la familia (gpt-oss-120b) cabe en una NVIDIA H100 de 80 GB o AMD MI300X; para gpt-oss-20b la model card apunta a hardware de consumo, sin especificar modelos concretos.
- Cabe en GPU de consumo: si, segun la model card, dentro de ~16 GB de memoria; se sugiere Ollama y LM Studio para este escenario.
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (version `0.10.1+gptoss` con indices de wheels especificos), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`), PyTorch/Triton con implementaciones de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | ~20,9 B | ~3,6 B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-120b | ~117 B | ~5,1 B | no disponible | Apache 2.0 | Hugging Face, vLLM, H100/MI300X |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada en la informacion disponible es con gpt-oss-120b, el modelo mayor de la misma familia, orientado a produccion y razonamiento de alta exigencia en una sola GPU de 80 GB. No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony de OpenAI; la model card advierte que no funcionara correctamente de otro modo.
- La cadena de pensamiento completa no esta pensada para mostrarse al usuario final; exponerla puede revelar razonamiento interno y aumentar el riesgo de fuga de informacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue sin datos.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El repositorio `niconates/gpt-oss-20b` es un derivado con 0 descargas y 0 likes; para produccion conviene verificar la procedencia y usar el repositorio oficial `openai/gpt-oss-20b`.
- La licencia Apache 2.0 permite uso comercial sin copyleft, pero el usuario debe verificar el cumplimiento de las condiciones de la licencia y de las dependencias (vLLM, kernels, etc.).
- La cuantizacion MXFP4 es la referencia de las evaluaciones publicadas; otros formatos de cuantizacion pueden alterar el rendimiento.

## Enlaces

- Repositorio Hugging Face del derivado: https://huggingface.co/niconates/gpt-oss-20b
- Repositorio oficial del modelo: https://huggingface.co/openai/gpt-oss-20b
- Coleccion gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio oficial: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Lista de recursos gpt-oss: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Guia de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Descarga de Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
