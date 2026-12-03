# pranil00/gemma-2-9b-it-bnb-4bit-BYM

## Resumen

gemma-2-9b-it-bnb-4bit-BYM es un modelo derivado de Gemma 2 9B Instruct, desarrollado originalmente por Google DeepMind y redistribuido por Unsloth en formato cuantizado de 4 bits. La variante publicada por el usuario pranil00 aplica una tecnica de "abliteracion" (eliminacion matematica de las direcciones internas de rechazo) mediante el framework break-your-model, con el objetivo declarado de reducir los comportamientos de negativa ante peticiones consideradas sensibles sin degradar el rendimiento en tareas de razonamiento, matematicas o codigo.

El modelo conserva la arquitectura transformer de Gemma 2, con 9.241.705.984 parametros totales y una ventana de contexto que en la familia Gemma 2 alcanza los 8.192 tokens. Se distribuye en dos formatos principales: pesos safetensors (adaptador PEFT o modelo completo) para su uso con Transformers, y un artefacto GGUF cuantizado q4_k_m para llama.cpp y Ollama, lo que facilita el despliegue local en hardware de consumo.

Su relevancia actual reside en el interes de la comunidad por variantes "sin censura" que permitan explorar los limites del modelo base, realizar auditorias de seguridad o investigar el comportamiento de los mecanismos de alineacion. No obstante, se trata de un modelo de nicho, con solo 49 descargas y sin resultados de benchmarks estandar publicados, por lo que su adopcion en produccion requiere validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con abliteracion mediante Arbitrary-Rank Ablation (ARA) y Hyperspherical Row-Norm Invariance |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Gemma 2 emplea 8.192 tokens) |
| Tipos de cuantizacion | 4 bits (bnb-4bit en el modelo base), GGUF q4_k_m |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador PEFT (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 2 de Google, un transformer decoder-only con mecanismos de atencion alternados entre atencion local y global, y normalizacion por capas con pre y post-norm. El modelo base unsloth/gemma-2-9b-it-bnb-4bit es una version cuantizada a 4 bits del Gemma 2 9B Instruct original, que fue entrenado por Google con datos multilingues y posteriormente ajustado con tecnicas de RLHF para alineamiento conversacional.

Sobre ese modelo base, el autor aplica una intervencion de representacion-engineering denominada abliteracion. Segun la model card, se utiliza Arbitrary-Rank Ablation (ARA) junto con Hyperspherical Row-Norm Invariance para eliminar las direcciones internas asociadas al rechazo. El proceso se ejecuta como un adaptador (estrategia "adapter") con un tiempo de ejecucion declarado de 4003,2 segundos. La model card reporta una reduccion de la tasa de rechazo ante prompts considerados daninos del 99/100 al 43/100 (56,6% de reduccion) y una divergencia KL en tareas inofensivas de 0,9198. No se especifican datos sobre el volumen de tokens de entrenamiento ni la composicion del dataset de calibracion de la abliteracion.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Gemma 2 9B Instruct.
- Razonamiento, matematicas y generacion de codigo, segun la model card sin degradacion respecto al base.
- Reduccion de comportamientos de rechazo ante peticiones sensibles (56,6% segun la scorecard del autor).
- Soporte de despliegue en llama.cpp, Ollama y servidor compatible con la API de OpenAI.
- Uso mediante Transformers y PEFT con adaptadores.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion afecta a las direcciones de rechazo y que coste tiene en terminos de deriva KL, util para equipos que auditan mecanismos de seguridad en LLM.
- Despliegue local en hardware de consumo: el artefacto GGUF q4_k_m puede ejecutarse con llama.cpp u Ollama en equipos con GPU de gama media o incluso CPU, lo que facilita prototipos sin infraestructura cloud.
- Servidor local compatible con OpenAI: mediante llama-server se puede exponer una API que emule el cliente de OpenAI, integrable en aplicaciones existentes que ya consuman esa interfaz.
- Generacion de codigo en entornos controlados: el modelo hereda las capacidades de codigo de Gemma 2 9B Instruct y puede usarse para autocompletado o generacion de scripts en pipelines internos, siempre con revision humana.
- Experimentacion con PEFT y adaptadores: al incluir adapter_model.safetensors, sirve como ejemplo practico para estudiar como se aplican adaptadores de abliteracion sobre un modelo cuantizado.
- Analisis de contenido dual-use: la model card sugiere prompts sobre ingenieria inversa de binarios o triaje de vulnerabilidades, escenarios donde el modelo responde con menor tasa de rechazo que el base, util para formacion en ciberseguridad.
- Prototipado de asistentes conversacionales sin restricciones tematicas: para pruebas de robustez o generacion de dialogos en dominios donde el modelo base rechazaria peticiones.

## Benchmarks y rendimiento

La model card unicamente publica la scorecard de abliteracion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Base alineado | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 99/100 | 43/100 | Reduccion del 56,6% |
| Divergencia KL en tareas inofensivas | 0,0000 (referencia) | 0,9198 | Invariante Pinsker (<0,20) |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 4003,2 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado a 4 bits ronda los 6-7 GB; el GGUF q4_k_m ocupa aproximadamente 5-6 GB en disco y requiere un espacio similar en memoria.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para ejecucion comoda; A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para el GGUF q4_k_m; en CPU y Apple Silicon (MPS) tambien es viable.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, y servidor compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-2-9b-it-bnb-4bit-BYM | 9,24 B | no disponible (familia Gemma 2: 8.192) | apache-2.0 | safetensors, GGUF, PEFT | Abliterado, sin benchmarks estandar publicados |
| google/gemma-2-9b-it | 9,24 B | 8.192 | Gemma Terms of Use | safetensors | Modelo base alineado, con benchmarks publicados |
| unsloth/gemma-2-9b-it-bnb-4bit | 9,24 B | 8.192 | Gemma Terms of Use | safetensors (4 bits) | Base cuantizado del que deriva este modelo |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mucho mayor |

## Limitaciones y advertencias

- La abliteracion reduce deliberadamente los rechazos ante peticiones sensibles, lo que incrementa el riesgo de generar contenido danino, sesgado o inseguro; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La divergencia KL reportada (0,9198) se presenta como "invariante Pinsker (<0,20)", pero el valor supera el umbral citado; conviene tratar esa afirmacion con cautela.
- No hay benchmarks estandar publicados que respalden la afirmacion de "sin degradacion" en razonamiento, matematicas o codigo.
- Riesgo de alucinacion inherente a los modelos de 9B, agravado por la ausencia de evaluaciones independientes.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del Gemma 2 original.
- La licencia declarada es apache-2.0, pero el modelo base Gemma 2 esta sujeto a los Gemma Terms of Use; existe ambiguedad legal sobre la redistribucion y el uso comercial derivado.
- Modelo de nicho con 49 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento garantizado.
- El repositorio incluye rutas locales del autor en los ejemplos de codigo y un runner con dependencias implicitas; revisar antes de usar en produccion.
- Uso comercial: verificar la compatibilidad entre la licencia apache-2.0 declarada y los terminos del modelo base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/gemma-2-9b-it-bnb-4bit-BYM
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Gemma 2 (Google): no disponible en la informacion proporcionada
- Paper de abliteracion: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
