# nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal es un paquete de ficheros GGUF pre-divididos en el formato Strata-Metal, derivado de una cuantizacion IQ3_XXS del modelo base Qwen/Qwen4-35B-A3B (35.037.607.040 parametros segun los metadatos del Hub). Lo publica el usuario nonsonpratico y esta pensado para su uso con el motor RiccardoTOTI/strata-metal y la herramienta Open Model Kit (omk), no como un checkpoint convencional de transformers.

El interes practico del repositorio no esta en el modelo base, sino en la disposicion de los pesos: incluye un trunk de 40 capas en GGUF, un fichero de expertos con alineacion de lectura unica para Metal, un directorio pack con tablas densas, de indice y de expertos mas el tokenizer, un perfil de enrutamiento calibrado con REAP y un vocabulario de borrador para decodificacion especulativa DFlash 2. Todo ello apunta a inferencia sobre Apple Silicon (Metal) con carga en streaming de expertos.

El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos (según la nomenclatura A3B del identificador), bajo licencia Apache-2.0. La cuantizacion IQ3_XXS reduce el peso en disco a unos 29 GB de repositorio, lo que lo hace viable en equipos de gama alta con memoria unificada, a costa de una perdida de precision notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del identificador A3B y de los ficheros de expertos; no detallada en la model card) |
| Parametros totales | 35.037.607.040 (metadatos del Hub) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO, ISTA-DASLab), con imatrix |
| Idiomas soportados | no disponibles (el perfil de enrutamiento y el vocabulario de borrador estan orientados a en, code y ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk40.gguf), layout STRX de expertos (trunk40.gguf.experts), pack de tablas y tokenizer, ficheros .bin de perfil y vocabulario |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.037.607.040 parametros totales y aproximadamente 3B activos por token, segun la nomenclatura del identificador. La model card de este repositorio no documenta la arquitectura interna, el numero de capas del modelo original, el regimen de atencion ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO): esa informacion corresponde al repositorio del modelo base y aqui no se reproduce.

La parte diferencial de este repositorio es el empaquetado. El trunk se ha dividido en 40 capas mediante `terminal/tools/qwen4_split_gguf.py`; los expertos se han reorganizado en un layout STRX alineado para lectura unica con `engine/metal/tools/stream_experts.py`, lo que permite cargar expertos bajo demanda en Metal sin reordenar buffers en cada paso. El directorio `pack/` se genera con `terminal/tools/iq_pack.py --compat-bf16` e incluye tablas densas, de indice y de expertos mas el tokenizer. Ademas se incluye `expert-profile-en-code-ru.bin`, un perfil de enrutamiento calibrado con REAP descrito como lossless, y `draft_vocab_en_code_ru_85k.bin`, un vocabulario de borrador de 85.000 entradas sin CJK para decodificacion especulativa DFlash 2. La cuantizacion IQ3_XXS proviene de ISTA-DASLab con el metodo GSQ-RCO y usa imatrix.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline de chat estan presentes en los metadatos.
- Razonamiento y codigo: el vocabulario de borrador y el perfil de enrutamiento estan calibrados para ingles, codigo y ruso, lo que sugiere un uso previsto en tareas de programacion.
- Mezcla de expertos con enrutamiento calibrado: el perfil REAP permite mantener la seleccion de expertos del modelo original tras la cuantizacion.
- Decodificacion especulativa: soportada mediante el vocabulario de borrador DFlash 2 incluido.
- Carga en streaming de expertos en Metal: capacidad del runtime Strata-Metal, no del modelo en si.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; los artefactos de calibracion cubren en, code y ru.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el layout STRX y el trunk de 40 capas estan disenados para el motor strata-metal, de modo que un Mac con memoria unificada suficiente puede ejecutar el MoE cargando expertos en streaming en lugar de residentes en memoria.
- Asistente de programacion en estacion de trabajo: el vocabulario de borrador sin CJK y el perfil calibrado para codigo reducen el coste de la decodificacion especulativa en tareas de autocompletado y generacion de codigo.
- Despliegue con memoria limitada: la cuantizacion IQ3_XXS rebaja el peso del repositorio a 29 GB, lo que permite servir un MoE de 35B en equipos donde un checkpoint en bf16 no cabria.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como caso de estudio reproducible de GSQ-RCO con imatrix y de calibracion REAP sobre un MoE, comparando el perfil de enrutamiento con el del modelo base.
- Integracion en pipelines con endpoints compatibles: el tag `endpoints_compatible` indica que los ficheros pueden servirse desde infraestructura compatible con la API de endpoints de Hugging Face, aunque el formato Strata-Metal requiere el runtime correspondiente.
- Investigacion en decodificacion especulativa: el vocabulario de borrador de 85.000 entradas permite medir la tasa de aceptacion de DFlash 2 en dominios en, code y ru frente a un vocabulario completo.
- Chat conversacional en ruso e ingles: el perfil de enrutamiento calibrado para esos idiomas orienta el uso a asistencia conversacional en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 29,0 GB; con el trunk, el pack y los ficheros auxiliares cargados, el pico de memoria unificada se situa en torno a esa cifra mas el overhead del runtime y la cache KV, que no se documenta.
- GPU recomendadas: el layout esta orientado a Metal (Apple Silicon); no hay datos de soporte en CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 32 GB de memoria unificada o mas; en GPUs NVIDIA de consumo no hay informacion de compatibilidad con este layout.
- Opciones de despliegue: motor RiccardoTOTI/strata-metal con Open Model Kit (omk); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos ficheros pre-divididos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal | 35,04B totales / ~3B activos | no disponible | IQ3_XXS (GSQ-RCO) | Apache-2.0 | Hugging Face, layout Strata-Metal |
| Qwen/Qwen4-35B-A3B (base) | 35,04B totales / ~3B activos | no disponible | bf16/fp16 original | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS | 35,04B totales / ~3B activos | no disponible | IQ3_XXS (GSQ-RCO) | Apache-2.0 | Hugging Face (GGUF estandar) |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no identifica alternativas de otros fabricantes con prestaciones verificables. La diferencia entre las tres filas es el formato de empaquetado y el runtime objetivo, no la arquitectura.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS es agresiva (aproximadamente 3 bits por peso): cabe esperar degradacion medible en tareas de razonamiento y codigo frente al modelo base en bf16, aunque no se publican cifras.
- El repositorio no es un checkpoint estandar: requiere el runtime strata-metal y los ficheros de layout; no funciona cargandolo directamente con transformers, llama.cpp ni vLLM.
- El perfil de enrutamiento y el vocabulario de borrador estan calibrados para ingles, codigo y ruso; el rendimiento en castellano u otros idiomas no esta documentado.
- El vocabulario de borrador excluye CJK, por lo que la decodificacion especulativa no es adecuada para chino, japones o coreano.
- La model card no documenta longitud de contexto, datos de entrenamiento ni evaluaciones; cualquier decision de produccion deberia validarse contra el modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el autor del empaquetado no ofrece garantias sobre el comportamiento del modelo cuantizado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repositorio tiene 0 likes y 1.915 descargas en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata-Metal: https://github.com/RiccardoTOTI/strata-metal
