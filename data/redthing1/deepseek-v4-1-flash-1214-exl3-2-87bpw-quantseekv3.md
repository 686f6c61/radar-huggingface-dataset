# redthing1/DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3 es una cuantizacion de precision mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario redthing1 bajo el metodo Quantseek v3. No es un modelo entrenado desde cero, sino un checkpoint derivado que comprime los expertos enrutados del modelo original de 307,22 GB a 206,82 GB (un ahorro de 100,40 GB) manteniendo una fidelidad alta respecto al modelo base.

La relevancia de esta publicacion radica en su enfoque de cuantizacion consciente de la ruta de expertos: en lugar de aplicar una precision uniforme, mide el error de cada experto sobre sus activaciones reales y asigna 2,87 bits por peso de media a los pesos enrutados, preservando intactos los expertos MXFP4 mas criticos, la atencion en FP8, los expertos compartidos y la cabeza de salida en BF16. El resultado es un modelo MoE multimodal (image-text-to-text) con contexto de 1.048.576 tokens que conserva el 99,25 % de acuerdo en el token mas probable en posiciones de tool calling respecto al original.

El checkpoint incluye vision, las tres etapas de draft DSpark calibradas y requiere cargar dos shards Engram originales del modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados), multimodal image-text-to-text, con etapas de draft DSpark |
| Parametros totales | no disponible (el repo ocupa 206,8 GB; los pesos enrutados cuantizados suman 543,58 mil millones de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 (2,874 bits por peso de media) combinado con MXFP4 nativo, FP8 en atencion y expertos compartidos, BF16 en la cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere lector de referencia `quantseek_v3.py` para decodificar formatos sin perdida) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 40 capas que contienen expertos enrutados: 768 expertos enrutados en las dos primeras capas y, en total, 7.478 expertos MXFP4 originales mas 7.882 expertos recodificados en EXL3. La cuantizacion se calibro capturando activaciones y rutas sobre 3.415.605 tokens de razonamiento largo y uso de herramientas, midiendo el error de cada experto sobre sus entradas reales y probando cambios de precision en el modelo completo.

El metodo Quantseek v3 mantiene los expertos MXFP4 que concentran el 85,26 % del peso de enrutamiento en tokens de asistente de validacion, codifica el resto en EXL3 y, en 691 expertos tempranos, anade un coeficiente de seis bits por canal de salida que predice parte de la proyeccion gate a partir de la up, encajado dentro de las escalas FP16 existentes. La atencion FP8, los expertos compartidos y la cabeza de salida BF16 se conservan sin perdida. No se detalla en la informacion disponible el dataset de preentrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de largo alcance, con modos de razonamiento alto o maximo ("high" o "max").
- Generacion y depuracion de codigo en proyectos tecnicos largos (listas de omision concurrentes, bosques dinamicos, construccion SSA, fusion de bucles, optimizacion SIMD de un decodificador de video de 10 bits).
- Soporte de tool calling y function calling, con un 99,25 % de acuerdo en el token mas probable frente al modelo original en posiciones de llamada a herramienta.
- Capacidades de agente y razonamiento multi-paso sobre historiales largos de razonamiento, codigo, resultados de herramientas y depuracion.
- Capacidades multimodales image-text-to-text (incluye vision en el checkpoint).
- Contexto extenso de 1.048.576 tokens, con fidelidad medida tambien mas alla de 128K tokens.
- Decodificacion especulativa mediante las tres etapas de draft DSpark incluidas y calibradas.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de programacion sobre repositorios grandes: el modelo puede mantener historiales de razonamiento, codigo y resultados de herramientas a lo largo de cientos de miles de tokens, lo que permite iterar sobre proyectos tecnicos completos sin perder contexto.
- Automatizacion de tool calling en pipelines: con un 99,25 % de fidelidad en posiciones de llamada a herramienta respecto al original, es adecuado para orquestar APIs y ejecutar acciones estructuradas donde un token incorrecto rompe el flujo.
- Depuracion asistida de sistemas de bajo nivel: los proyectos de validacion incluyen construccion SSA, fusion de bucles y optimizacion SIMD, escenarios donde el modelo razona sobre codigo y resultados de compilacion o ejecucion.
- Analisis de documentos e imagenes tecnicas: al ser image-text-to-text, puede procesar diagramas, capturas o figuras junto con texto en una misma conversacion de contexto largo.
- Razonamiento matematico y algoritmico extenso: el checkpoint conserva el 100 % de las elecciones de alta confianza en razonamiento (269.421 de 269.421), lo que lo hace util en tareas de derivacion matematica larga como el analisis de fragmentacion aleatoria.
- Despliegue con restricciones de memoria: al reducir el peso de 307,22 GB a 206,82 GB, permite servir el modelo en configuraciones de GPU donde el original no cabe, manteniendo una divergencia KL de 0,009834 nats frente al original.
- Evaluacion comparativa de cuantizaciones: util como referencia para estudiar el impacto de la cuantizacion consciente de expertos en modelos MoE de gran escala.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad frente al modelo original DeepSeek-V4.1-Flash-1214 sobre siete proyectos tecnicos fuera de calibracion, comparando las 129.280 probabilidades de siguiente token en cada posicion:

| Predicciones | Posiciones | Mismo token top | Solapamiento de probabilidad | KL (nats) |
|---|---:|---:|---:|---:|
| Todos los tokens de asistente | 911.574 | 96,59 % | 97,22 % | 0,007170 |
| Razonamiento | 626.127 | 95,44 % | 96,32 % | 0,009406 |
| Tool calls | 284.690 | 99,25 % | 99,30 % | 0,002032 |
| Tokens de asistente mas alla de 128K | 222.582 | 97,22 % | 97,68 % | 0,006024 |
| Tool calls mas alla de 128K | 101.439 | 98,88 % | 98,99 % | 0,002834 |

Precision numerica: sobre 89.704 predicciones de asistente de 18 proyectos de calibracion, cambiar solo el tamano de chunk de prefill del original de 8.192 a 2.048 tokens produce 0,009821 KL, frente a 0,009834 KL al cambiar a v3 con chunk fijo de 8.192. En elecciones de alta confianza (ventaja de al menos dos nats del primer candidato sobre el segundo), el checkpoint preserva 530.046 de 530.047 en siete proyectos tecnicos y 269.421 de 269.421 en razonamiento.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 206,8 GB en disco; en precision completa de carga se necesitan al menos ~207 GB de VRAM, mas los dos shards Engram originales del modelo base y el espacio de activaciones para un contexto de hasta 1.048.576 tokens.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, requiere configuraciones multi-GPU de clase H100/A100 de 80 GB (al menos tres unidades solo para pesos).
- No cabe en GPU de consumo (RTX 4090, etc.) dado el tamano de 206,8 GB.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el autor proporciona un lector de referencia en Python (`quantseek_v3.py`) que decodifica EXL3, escalas y coeficientes de gate. Se debe usar la plantilla de chat 1214, razonamiento high o max, temperatura 1, top-p 1 y el contexto completo de 1.048.576 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible (307,22 GB) | 1.048.576 | no disponible | safetensors | Referencia de fidelidad; requiere 100,40 GB mas de almacenamiento |
| DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3 | no disponible (206,82 GB) | 1.048.576 | MIT | safetensors + lector de referencia | Cuantizacion consciente de expertos; 99,25 % de acuerdo en tool calls |
| Otras cuantizaciones de la misma familia | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar los shards 47 y 48 del modelo base DeepSeek-V4.1-Flash-1214 (Engram) junto al checkpoint, lo que anade dependencia externa y almacenamiento.
- Requiere un lector personalizado (`quantseek_v3.py`) para decodificar los formatos EXL3 y sin perdida; no se indica compatibilidad con motores de inferencia estandar.
- La fidelidad no es total: el acuerdo en tokens de razonamiento baja al 95,44 % y la divergencia KL en razonamiento es de 0,009406 nats, superior a la de tool calls.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de despliegue en produccion.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; al ser una cuantizacion, hereda el comportamiento del modelo base.
- La licencia MIT del checkpoint no aclara si cubre los pesos del modelo base; conviene verificar la licencia de DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El contexto de 1.048.576 tokens exige gestion de memoria de activaciones muy alta; no hay datos de latencia para ese regimen.

## Enlaces

- Hugging Face: https://huggingface.co/redthing1/DeepSeek-V4.1-Flash-1214-EXL3-2.87bpw-Quantseekv3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Shard Engram 47 del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/resolve/8108c1f477ea07125394e8be834696f6f9b13cfe/model-00047-of-00048.safetensors
- Shard Engram 48 del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/resolve/8108c1f477ea07125394e8be834696f6f9b13cfe/model-00048-of-00048.safetensors
- Lector de referencia (en el repo): `quantseek_v3.py`
