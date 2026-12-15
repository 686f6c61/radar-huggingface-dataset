# TFDSS/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF

## Resumen

Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF es la distribucion en cuantizaciones GGUF con metodo imatrix del modelo Cyber-Ornith-1.5-9B-OBLITERATED, desarrollado por DuoNeural y cuantizado por mradermacher. Se trata de un modelo de 9.000 millones de parametros segun su denominacion, afinado con QLoRA y Unsloth sobre una base de la familia Qwen 3.5, orientado especificamente a ciberseguridad, uso de terminal y CLI, razonamiento y llamada a funciones dentro de flujos agenticos.

El modelo resuelve el problema de disponer de un asistente especializado en tareas de seguridad ofensiva y defensiva, ejecucion de comandos de shell y automatizacion de agentes que necesitan invocar herramientas de forma fiable, todo ello en un tamano que puede ejecutarse en hardware de consumo mediante cuantizacion. Su relevancia radica en que combina datos de entrenamiento especificos de ciberseguridad con datasets de razonamiento y function calling, y se publica bajo licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en entornos comerciales.

Esta ficha describe la variante cuantizada en GGUF (i1, generada con imatrix) alojada por TFDSS, que ofrece un abanico amplio de niveles de cuantizacion desde IQ1_S hasta Q6_K, permitiendo ajustar el equilibrio entre calidad y consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags del modelo) |
| Parametros totales | 9B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K y otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), con archivo imatrix adicional |

## Arquitectura y entrenamiento

El modelo base es DuoNeural/Cyber-Ornith-1.5-9B-OBLITERATED, construido sobre una arquitectura de la familia Qwen 3.5 (indicada por el tag `qwen3_5`). El afinado se realizo mediante QLoRA con la libreria Unsloth, una combinacion habitual para adaptar modelos de 9B con recursos limitados. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si enumera los conjuntos de datos utilizados, que cubren varias areas: ciberseguridad (oi-uae/cyber-security, hotdogs/uka-cyber-dataset), razonamiento (trend-cybertron/Primus-Reasoning, open-thoughts/OpenThoughts3-1.2M), generacion de codigo y terminal (Lite-Coder/LiteCoder-Terminal-SFT, emirkaanozdemr/bash_command_data_6K), conversaciones agenticas (rajistics/openhands-synthetic-conversations) y function calling (NousResearch/hermes-function-calling-v1).

No se especifica si hubo etapas de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion i1 se genero con el metodo imatrix de mradermacher, que utiliza una matriz de importancia para preservar mejor los pesos criticos en niveles bajos de bits.

## Capacidades

- Generacion de texto y razonamiento, con enfasis en tareas de ciberseguridad.
- Generacion de codigo y comandos de shell/terminal (tags `terminal`, `cli`).
- Soporte de function calling y tool use, orientado a agentes.
- Razonamiento multi-paso y flujos agenticos (tag `agentic`).
- Capacidades conversacionales multi-turno.
- Modo de razonamiento (tag `reasoning`); la model card menciona etiquetas think en el contexto de modelos de razonamiento, aunque no se detalla su uso en esta variante.
- Capacidades multilingues: limitadas al ingles segun la metadata.

## Casos de uso

- Automatizacion de tareas de seguridad: el modelo puede asistir en analisis de vulnerabilidades, interpretacion de salidas de herramientas y generacion de comandos de reconocimiento, gracias a su entrenamiento en datasets de ciberseguridad.
- Asistentes de terminal y CLI: puede traducir instrucciones en lenguaje natural a comandos de shell y explicar su funcionamiento, util en entornos de administracion de sistemas.
- Agentes autonomos con herramientas: su soporte de function calling y su entrenamiento en conversaciones agenticas (openhands) lo hacen adecuado para pipelines donde el modelo decide que herramienta invocar y con que parametros.
- Generacion de codigo en produccion: puede integrarse en flujos de CI/CD para sugerir parches o scripts, con la cautela de revisar siempre el codigo generado.
- Analisis de incidentes y triaje: con su capacidad de razonamiento multi-paso, puede ayudar a correlacionar eventos y proponer hipotesis de causa raiz en entornos SOC.
- Educacion y formacion en ciberseguridad: util como tutor interactivo para explicar conceptos de seguridad y practicar con comandos en entornos controlados.
- Despliegue en hardware de consumo: al disponer de cuantizaciones desde IQ1_S (2,8 GB) hasta Q6_K, puede ejecutarse en portatiles y GPUs de gama media para prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. IQ1_S ocupa 2,8 GB, IQ2_M 3,7 GB, Q3_K_M 4,7 GB, Q4_K_M 5,7 GB, Q5_K_M 6,4 GB y Q6_K (tamano no listado en el fragmento, pero superior a 6,4 GB). Conviene anadir margen para el contexto KV.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, GPUs con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090). Para cuantizaciones bajas (IQ2/IQ3), GPUs de 6-8 GB o incluso CPU.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones desde IQ2_M hasta Q5_K_M en GPUs de 8-12 GB; las cuantizaciones IQ1/IQ2 pueden ejecutarse en equipos con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; tambien puede usarse con vLLM si se dispone de la version no cuantizada o soporte GGUF experimental.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF | 9B | no disponible | Apache 2.0 | GGUF en HF | Especializado en ciberseguridad y agentes |
| Qwen 2.5 7B Instruct (referencia de familia) | 7B | 128K (segun version) | Apache 2.0 | Multiples formatos | Base generalista, sin especializacion en seguridad |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Multiples formatos | Generalista, buen rendimiento en codigo y tool calling |
| DeepSeek-Coder 6.7B Instruct | 6.7B | 16K | DeepSeek License | Multiples formatos | Especializado en codigo, no en seguridad |

La comparativa es orientativa: no se dispone de datos de benchmarks para Cyber-Ornith que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado solo en ingles y con datasets de ciberseguridad, puede presentar sesgos hacia terminologia tecnica y contextos occidentales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar comandos o codigo incorrecto o inseguro; es imprescindible validar las salidas antes de ejecutarlas en produccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada, por lo que conviene verificar en la model card original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento (algunos como OpenThoughts o Hermes pueden tener condiciones propias).
- Caveats para produccion: el modelo esta orientado a ciberseguridad y terminal, por lo que puede generar comandos destructivos; debe implementarse sandboxing y revision humana. Las cuantizaciones muy bajas (IQ1, IQ2) degradan notablemente la calidad. El repo tiene un tamano de 110,2 GB, lo que refleja el conjunto completo de cuantizaciones, no un unico archivo.

## Enlaces

- Hugging Face: https://huggingface.co/TFDSS/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- Modelo base: https://huggingface.co/DuoNeural/Cyber-Ornith-1.5-9B-OBLITERATED
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-GGUF
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
