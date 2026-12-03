# SoAIHQ/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines Lab, distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde a la cuantizacion GGUF publicada por SoAI, pensada para su ejecucion en llama.cpp y en el runtime propio de SoAI. El modelo combina entrada de texto e imagen con soporte de razonamiento explicito y tool calling, y esta orientado a cargas de trabajo de agentes y flujos multi-paso.

La arquitectura es un transformer MoE "looped" de 24 capas con 128 expertos por capa y un codificador de vision. Cuenta con 26.070.385.152 parametros totales (segun los safetensors del modelo base) de los cuales solo 3.4B estan activos por token, lo que permite un coste de inferencia muy inferior al de un denso de tamano equivalente. La ventana de contexto alcanza 1.048.576 tokens (1024K), una cifra poco habitual en modelos de este rango.

El interes practico de esta publicacion es que ofrece versiones cuantizadas calibradas con imatrix sobre datos reales de chat, codigo y llamadas a herramientas, con dos niveles de calidad (IQ4_NL y Q8_0) mas un proyector multimodal en BF16. El repositorio ocupa 47,6 GB e incluye tanto los pesos como el adaptador de vision necesario para la entrada de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts con capas "looped", 24 capas, 128 expertos por capa, mas codificador de vision |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | 3.4B |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | IQ4_NL (17,6 GB) y Q8_0 (29,3 GB); proyector multimodal mmproj en BF16 (641,8 MB) |
| Idiomas soportados | Ingles y soporte multilingue general (sin lista cerrada publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas y 128 expertos por capa, descrito por el autor como "looped mixture-of-experts", es decir, con reutilizacion de capas en el paso hacia delante. Incluye un codificador de vision que permite entrada image-text-to-text, y el pipeline declarado en Hugging Face es precisamente ese. El modelo activa 3.4B parametros por token sobre un total de 26B, lo que reduce el coste computacional manteniendo la capacidad de representacion de un modelo grande.

El razonamiento esta activado por defecto y su esfuerzo se controla mediante el parametro `reasoning_effort` (valores `low` y `high`), que se pasa por peticion a traves de `chat_template_kwargs` en llama-server. La generacion usa temperature 1.0 por defecto segun la configuracion del modelo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Las cuantizaciones de SoAI se calibraron con imatrix sobre datos reales de chat, codigo y tool calls; IQ4_NL mantiene en Q8_0 la atencion, los embeddings, la cabeza de salida y los pesos de los expertos de las cuatro ultimas capas, mientras que Q8_0 cuantiza los expertos y conserva atencion, embeddings y cabeza de salida en BF16.

## Capacidades

- Generacion de texto y razonamiento explicito con modo "thinking" por defecto y control de esfuerzo (`low`/`high`).
- Entrada de imagenes (image-text-to-text) mediante el proyector mmproj en BF16.
- Tool calling y function calling, con salida en formato compatible con OpenAI (`tool_calls`) en llama-server.
- Soporte de agentes y razonamiento multi-paso, manteniendo el historial de llamadas y resultados de herramientas.
- Capacidades multilingues generales, con ingles como idioma principal.
- Contexto largo de hasta 1024K tokens para documentos extensos o conversaciones prolongadas.
- Sin soporte de audio segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1024K tokens), recordando historial e interacciones previas sin truncar, y devolviendo tool calls para consultar sistemas internos.
- Agentes de automatizacion con herramientas: gracias al tool calling compatible con OpenAI, se puede integrar en orquestadores de agentes que encadenen busquedas, consultas a bases de datos y acciones sobre APIs, manteniendo el historial de llamadas para el razonamiento multi-paso.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1024K y entrada visual permite procesar informes, facturas o capturas junto con texto largo en una sola pasada.
- Generacion y revision de codigo en pipelines: el modelo puede usarse para autocompletado, revision de parches o generacion de tests, y su soporte de function calling facilita integrarlo en herramientas de CI/CD que invoquen acciones externas.
- Asistente de razonamiento con coste controlado: al activar solo 3.4B parametros por token, es viable desplegarlo en entornos con presupuesto de GPU limitado usando la cuantizacion IQ4_NL.
- Despliegue local en estaciones de trabajo: la version IQ4_NL (17,6 GB) permite ejecutar el modelo en llama.cpp con offload parcial a CPU, util para prototipos y entornos de desarrollo sin cluster dedicado.
- Procesamiento multimodal por lotes: extraccion de informacion de imagenes combinada con texto (por ejemplo, catalogacion de productos o moderacion de contenido) usando el proyector mmproj.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion frente a BF16, medidas sobre 60 fragmentos de texto de 512 tokens con una NVIDIA RTX A4000 y offload a CPU:

| Build | Mean KLD | Cambio de PPL | Mismo token top-1 |
|---|---:|---:|---:|
| Q8_0 (SoAI) | 0,003511 | −0,13% | 97,8% |
| IQ4_NL (SoAI) | 0,008038 | +0,12% | 96,7% |
| ggml-org Q8_0 | 0,003840 | −0,04% | 97,6% |
| LM Studio Q4_K_M | 0,014679 | +0,16% | 95,2% |

## Requisitos de hardware

- VRAM estimada: IQ4_NL ocupa 17,6 GB de pesos; Q8_0 ocupa 29,3 GB. A esto hay que sumar la memoria del contexto, que crece con la longitud configurada, y 641,8 MB del proyector mmproj si se usan imagenes.
- GPU recomendadas: para Q8_0 conviene una GPU de 40-48 GB o superior (A100 40/80 GB, H100, L40S); para IQ4_NL basta con 24 GB (RTX 4090, RTX 3090, A10G) si se limita el contexto.
- Cabe en GPU de consumo: si, IQ4_NL en RTX 4090/3090 con contexto moderado; Q8_0 no cabe en 24 GB sin offload.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI y UI de chat), runtime de SoAI; el modelo base admite otros motores, pero esta cuantizacion GGUF esta pensada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo puede repartir capas entre GPU y CPU, lo que afecta directamente al rendimiento.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar de forma rigurosa con alternativas de la misma categoria. A continuacion se comparan solo caracteristicas objetivas conocidas:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta ficha) | 26B | 3.4B | 1024K | Apache 2.0 | GGUF |
| Modelo denso de ~26B (referencia generica) | 26B | 26B | variable | variable | safetensors/GGUF |
| MoE de rango similar (referencia generica) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible modelos comparables concretos con los que contrastar parametros, contexto y rendimiento de forma fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo de razonamiento por defecto no elimina este riesgo y conviene validar salidas en produccion.
- Limitaciones de contexto o idioma: el contexto maximo es de 1024K, pero la memoria necesaria crece con la longitud configurada; el soporte multilingue es "general" y el ingles es el idioma principal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los componentes de vision.
- Caveats para produccion: la cuantizacion IQ4_NL introduce una degradacion medible (KLD 0,008038, mismo token top-1 96,7%) frente a BF16; para maxima fidelidad usar Q8_0. La entrada de imagenes requiere cargar el mmproj con `--mmproj`. El modelo base no publica en esta informacion detalles de entrenamiento ni benchmarks de tareas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SoAIHQ/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Organizacion Thinking Machines Lab: https://huggingface.co/thinkingmachines
- Sitio de SoAI: https://soai.to
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
