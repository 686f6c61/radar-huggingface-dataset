# tjarvis91/Llama-3.2-1B-Instruct-quanted

## Resumen
Llama-3.2-1B-Instruct-quanted es una version cuantizada del modelo Llama 3.2 1B Instruct de Meta, publicada por Thomas D. Jarvis (JE Horizon LLC) en Hugging Face. El paquete reduce los pesos originales en BF16 (2,302 GiB) a 0,567 GiB mediante un esquema propietario llamado LookAtMyQuant (LAMQ), que combina una transformada de Hadamard con cuantizacion row-trellis, logrando una compresion efectiva de 4,06x y 3,941 bits por peso.

El modelo resuelve el problema de ejecutar un LLM de ~1.200 millones de parametros en entornos con VRAM muy limitada, manteniendo una degradacion acotada: la perplejidad en validacion pasa de 54,5122 a 58,3534 (+7,0%) y la divergencia KL frente a BF16 es de 0,15415 nats/token. Su relevancia actual radica en la veta de cuantizacion agresiva para inferencia local y en que el formato requiere un runtime compatible con LAMQ, por lo que no es un drop-in en herramientas estandar como llama.cpp.

No obstante, se trata de un artefacto con un ecosistema muy restringido: la libreria es `lookatmyquant`, la licencia del Hub no esta declarada y la model card remite a la Llama 3.2 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados con Hadamard + row-trellis (LAMQ) |
| Parametros totales | 1.520.000.000 aproximadamente (1,24B declarados por el autor; 152.757.504 tensores de pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | LookAtMyQuant (LAMQ) con transformada de Hadamard y row-trellis; 3,941 bits por peso efectivos |
| Idiomas soportados | en (ingles) |
| Licencia | no declarada en el Hub; la model card indica Llama 3.2 Community License para los pesos |
| Formato de pesos | safetensors empaquetado (`model.safetensors`) + `lamq.json` |

Datos adicionales del paquete: 0,6 GB de tamano de repositorio, 180 descargas, 0 likes, creado el 11 de diciembre de 2026 y actualizado el 30 de diciembre de 2026. Pipeline: text-generation.

## Arquitectura y entrenamiento
El modelo subyacente es Llama 3.2 1B Instruct de Meta, un transformer decoder-only con atencion por ventana deslizante, normalizacion RMSNorm pre-norm y activacion SwiGLU. El autor no documenta detalles del entrenamiento del modelo base ni del proceso de calibracion empleado para cuantizar; unicamente especifica el metodo de compresion: transformada de Hadamard seguida de cuantizacion row-trellis, con un presupuesto de 3,941 bits por peso.

Las metricas de calidad publicadas son: perplejidad en validacion de 54,5122 (BF16) frente a 58,3534 (LAMQ), lo que supone un incremento del 7,0%; divergencia KL de siguiente token respecto a BF16 de 0,15415 nats/token; y RMSE relativo medio de reconstruccion de matrices de 0,07966. La carga se realiza con `model.safetensors` y el fichero de configuracion `lamq.json` mediante un runtime compatible con LookAtMyQuant. No se indica si hubo RLHF o DPO adicional, ni la composicion del dataset de calibracion.

## Capacidades
- Generacion de texto autoregresiva en ingles, con formato instructivo y conversacional (pipeline `text-generation`, tags `conversational`, `text-generation`).
- Razonamiento basico y respuesta a instrucciones heredados del modelo base Llama 3.2 1B Instruct.
- Generacion de codigo sencillo y tareas de matematicas elementales, limitadas por el tamano de 1B del modelo base.
- Soporte de conversaciones multi-turno, sujeto a la ventana de contexto del modelo base (no confirmada en la informacion disponible).
- Capacidad multilingue limitada: el campo `language` del Hub solo declara `en`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso
- Inferencia local en equipos con poca VRAM: el paquete de 0,567 GiB permite cargar un instructivo de 1B en GPUs integradas o tarjetas de 4-8 GB, util para prototipado en portatiles sin acceso a la nube.
- Asistentes de escritorio offline: al pesar menos de 0,6 GB, se puede distribuir dentro de aplicaciones de escritorio o entornos air-gapped que requieran un modelo de chat en ingles sin conexion.
- Generacion de texto de bajo coste en CPU: con el runtime LAMQ, el modelo cabe en memoria RAM y permite tareas de resumen o reescritura en lotes donde el throughput no sea critico.
- Clasificacion y etiquetado de texto en pipelines de datos: usar el modelo como filtro o clasificador de prompts cortos en ingles, aprovechando su huella reducida para ejecutar varias instancias en paralelo.
- Educacion y experimentacion con cuantizacion: sirve como caso de estudio reproducible de cuantizacion trellis a ~3,9 bits por peso, con metricas de perplejidad y KL publicadas para comparar frente a metodos como GGUF IQ2/IQ3 o AWQ.
- Chatbot interno para prototipos: permite validar prompts y flujos conversacionales en ingles antes de migrar a un modelo mayor, con un coste de recursos minimo.
- Evaluacion de runtimes LAMQ: util para desarrolladores que implementan o prueban el runtime `lookatmyquant` y necesitan un checkpoint pequeno con el que verificar la carga y la fidelidad numerica.

## Benchmarks y rendimiento

| Metrica | BF16 (base) | LAMQ (cuantizado) | Diferencia |
|---|---:|---:|---:|
| Perplejidad en validacion | 54,5122 | 58,3534 | +7,0% |
| KL de siguiente token vs BF16 | 0 | 0,15415 nats/token | no aplica |
| RMSE relativo medio de reconstruccion | no aplica | 0,07966 | no aplica |
| Tamano de pesos | 2,302 GiB | 0,567 GiB | 4,06x de compresion |
| Bits por peso efectivos | 16 | 3,941 | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 0,567 GiB; la memoria total depende de la longitud de contexto, la cache KV y el backend, segun indica la model card.
- GPU recomendadas: no se especifican modelos concretos; el tag `low-vram` sugiere tarjetas consumer de gama baja. Cualquier GPU con 2 GB o mas de VRAM deberia poder alojar los pesos, aunque el runtime LAMQ no esta verificado en todos los backends.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 4 GB o superiores (GTX 1650, RTX 3050, RX 6500 XT) y en GPUs integradas con memoria compartida, siempre que el runtime LAMQ sea compatible.
- Opciones de despliegue: runtime compatible con LookAtMyQuant (`github.com/ShinMegamiBoson/lookatmyquant`). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF ni safetensors estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota del autor: la model card menciona Pool Forge (JE Horizon) para agrupar varias NVIDIA sin NVLink en Windows 11, orientado a modelos mayores, no especificamente a este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-quanted (este) | ~1,24B | no disponible | LAMQ safetensors | Llama 3.2 Community License (segun model card) | 0,567 GiB, 3,941 bpw, solo runtime LAMQ |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K tokens (modelo base) | safetensors BF16 | Llama 3.2 Community License | 2,302 GiB, ecosistema amplio (Transformers, vLLM) |
| Llama 3.2 1B Instruct en GGUF Q4_K_M | 1,24B | 128K tokens (modelo base) | GGUF | Llama 3.2 Community License | ~0,8-0,9 GB, soporte en llama.cpp y Ollama |
| Qwen2.5-Coder-1.5B-Instruct-quanted (mismo autor) | 1,5B | no disponible | LAMQ safetensors | no disponible | Mismo esquema LAMQ, orientado a codigo |

La ventaja principal de este checkpoint es el tamano (0,567 GiB frente a ~0,8-0,9 GB de un GGUF Q4 tipico de 1B), a cambio de requerir un runtime especifico y de no estar integrado en las herramientas de inferencia mas habituales.

## Limitaciones y advertencias
- Dependencia de runtime: solo se carga con un runtime compatible con LookAtMyQuant; no funciona directamente en Transformers, llama.cpp, Ollama, vLLM ni TGI.
- Degradacion de calidad medible: +7,0% de perplejidad y KL de 0,15415 nats/token frente a BF16; en tareas sensibles puede traducirse en respuestas menos fieles.
- Idioma: solo se declara ingles (`en`); el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- Tamano del modelo base: 1B parametros implica limitaciones notables en razonamiento multi-paso, matematicas y codigo complejo.
- Riesgo de alucinacion: inherente a un modelo de 1B, agravado por la cuantizacion agresiva a ~3,9 bits por peso.
- Licencia: el Hub no declara licencia; la model card remite a Llama 3.2 Community License, que impone condiciones de uso (incluida la politica de uso aceptable y obligaciones de atribucion) y no es una licencia permisiva tipo Apache 2.0, pese al badge del README.
- Contexto: no se documenta la longitud de contexto soportada en este paquete cuantizado; debe verificarse antes de usarlo en produccion con prompts largos.
- Madurez: 180 descargas y 0 likes; el repositorio es reciente (diciembre de 2026) y sin validacion independiente de las metricas publicadas.
- La model card incluye contenido promocional de terceros (Pool Forge, Discord, enlaces de JE Horizon) que no debe interpretarse como documentacion tecnica del modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/Llama-3.2-1B-Instruct-quanted
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Revision del modelo base citada: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Web de JE Horizon: https://jehorizon.com/
- Publicaciones de investigacion: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Coleccion de investigacion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Discord del autor: https://discord.gg/PtuHZDv5ju
- Pool Forge (herramienta del autor): https://jehorizon.com/poolforge/
- Ficheros de licencia y uso citados en la model card: `LICENSE.txt` y `USE_POLICY.md` dentro del repositorio
