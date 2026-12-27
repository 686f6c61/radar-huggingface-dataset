# shebxyd/gemma-3-270m-it-cybersec-sft-GGUF

## Resumen

`shebxyd/gemma-3-270m-it-cybersec-sft-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo afinado `shebxyd/gemma-3-270m-it-cybersec-sft` (v2), derivado de Gemma 3 270M Instruct de Google. Lo publica el usuario shebxyd en Hugging Face el 23 de diciembre de 2026 y esta orientado a tareas de ciberseguridad y codigo seguro, con soporte de conversacion en ingles y espanol.

El modelo base es un transformer de 268.098.176 parametros (270M), optimizado para ejecucion en CPU, moviles y GPUs de muy baja capacidad. El ajuste fino (SFT) se realizo sobre una mezcla equilibrada de tres conjuntos de 600 ejemplos cada uno: `scthornton/securecode-v2`, `mlabonne/FineTome-100k` y `bertin-project/alpaca-spanish`. El repo GGUF incluye 7 cuantizaciones (de Q2_K a F16) y un `Modelfile` listo para Ollama.

Su relevancia practica radica en que permite desplegar un asistente especializado en codigo seguro en entornos con menos de 1 GB de memoria, sin GPU dedicada, con licencia Gemma y compatible con llama.cpp y Ollama. El repo acumula 2747 descargas y un total de 4,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), no disponible el detalle exacto (atencion, capas) |
| Parametros totales | 268.098.176 (~270M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | en, es |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (con `Modelfile` para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 270M Instruct, una arquitectura transformer densa de 268M de parametros. No se dispone de informacion detallada en la model card sobre el numero de capas, cabezas de atencion, dimension de embedding ni sobre la longitud de contexto nativa del modelo base.

El ajuste fino supervisado (SFT) de la version v2 se realizo con 1800 ejemplos en total: 600 de `scthornton/securecode-v2` (codigo seguro), 600 de `mlabonne/FineTome-100k` (instrucciones generales) y 600 de `bertin-project/alpaca-spanish` (instrucciones en espanol). No se mencionan tecnicas de RLHF, DPO, decodificacion especulativa ni innovaciones de atencion. Las cuantizaciones GGUF se generaron con llama.cpp a partir del modelo afinado en safetensors.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y espanol.
- Asistencia en ciberseguridad y codigo seguro (el dataset `securecode-v2` cubre patrones de programacion segura).
- Generacion y explicacion de codigo en contextos de instrucciones generales (via FineTome-100k).
- Instrucciones en espanol gracias a alpaca-spanish.
- Compatible con el protocolo conversacional de Ollama y llama.cpp (chat templates de Gemma 3).
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito.
- No se documenta capacidad de matematica avanzada ni generacion multimodal.

## Casos de uso

- Revision de fragmentos de codigo en busca de vulnerabilidades comunes: el modelo puede actuar como asistente local que sugiere correcciones y explica riesgos, adecuado porque el SFT incluye 600 ejemplos de `securecode-v2` y el tamano permite ejecutarlo en un portatil.
- Asistente de documentacion de seguridad en espanol: sirve para redactar notas, checklists o explicaciones de controles en castellano gracias a los 600 ejemplos de `alpaca-spanish`.
- Integracion en IDE o extension de editor para autocompletado y sugerencias de codigo seguro en maquinas sin GPU, usando la cuantizacion Q8_0 (286 MB) o Q4_K_M (250 MB) con llama.cpp.
- Chatbot de formacion interna sobre buenas practicas de programacion: se despliega con Ollama (`ollama create gemma3-cybersec -f Modelfile`) y se sirve en CPU para sesiones conversacionales de bajo coste.
- Clasificacion y triaje de avisos de seguridad en pipelines ligeros: el modelo puede resumir alertas o sugerir categorias, siempre que se valide la salida por la tendencia a alucinar de un modelo de 270M.
- Prototipado rapido de asistentes de codigo en entornos aislados o air-gapped: al ser un GGUF de menos de 300 MB y sin dependencias de red, encaja en contenedores o dispositivos de borde.
- Evaluacion academica de metodos de SFT y cuantizacion en modelos pequenos: el repo ofrece siete niveles de cuantizacion para comparar perdida de calidad frente a memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 234 MB (Q2_K) y 526 MB (F16); el autor recomienda Q8_0 (286 MB).
- Cabe ampliamente en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) y tambien ejecuta en CPU.
- GPU recomendadas: ninguna especifica; el modelo esta pensado para CPU, iGPU, moviles o GPU de gama baja.
- Opciones de despliegue: llama.cpp, Ollama (con el `Modelfile` incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.
- Memoria total necesaria en Ollama: aproximadamente 300-500 MB segun cuantizacion, mas overhead del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `shebxyd/gemma-3-270m-it-cybersec-sft-GGUF` | 268M | no disponible | Gemma Terms | GGUF | SFT en ciberseguridad + espanol |
| Gemma 3 270M Instruct (Google) | 270M | no disponible en esta ficha | Gemma Terms | safetensors/GGUF | Modelo base, sin SFT especifico en seguridad |
| `shebxyd/gemma-3-270m-it-cybersec-sft` | 268M | no disponible | Gemma Terms | safetensors | Version sin cuantizar del mismo SFT |
| Qwen2.5 0.5B Instruct | ~500M | no disponible | Apache 2.0 | safetensors/GGUF | Alternativa de tamano similar, licencia permisiva |

Los datos de contexto y benchmarks de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 270M de parametros: capacidad de razonamiento y profundidad de conocimiento muy limitada, con alto riesgo de alucinacion en preguntas tecnicas complejas.
- El conjunto de afinado es muy pequeno (1800 ejemplos): el efecto de especializacion en ciberseguridad probablemente sea superficial.
- No se han publicado evaluaciones de seguridad, sesgos ni tasas de fallo; en aplicaciones reales de ciberseguridad debe usarse como apoyo y no como fuente unica de verdad.
- Licencia Gemma Terms of Use: impone condiciones de uso (prohibiciones y requisitos de atribucion); hay que revisar los terminos antes de un despliegue comercial.
- Soporte linguistico limitado a ingles y espanol; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada en el repo GGUF; no asumir ventanas extensas para tareas con mucho contexto.
- Las cuantizaciones Q2_K y Q3_K_M, segun el propio autor, presentan perdida de calidad significativa.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento; no asumirlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Dataset de codigo seguro: https://huggingface.co/datasets/scthornton/securecode-v2
- Dataset de instrucciones generales: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset de instrucciones en espanol: https://huggingface.co/datasets/bertin-project/alpaca-spanish
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
