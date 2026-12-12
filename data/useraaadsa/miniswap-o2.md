# Useraaadsa/Miniswap-O2

## Resumen

Miniswap-O2 es un modelo de lenguaje experimental presentado por el usuario Useraaadsa en Hugging Face bajo licencia MIT. Se describe como una "small language model" orientada a codigo, ingenieria web, algoritmos, matematicas y STEM, empaquetada en un unico fichero JSON del formato `llm-maker` v2, acompanada de una edicion reducida llamada Miniswap-O2 Mini. La model card declara 17 000 000 de parametros y una arquitectura transformer decoder-only con RoPE, RMSNorm y SwiGLU, 10 capas, 5 cabezas, hidden size 320 y FFN de anchura 960, con vocabulario BPE de 11 504 tokens y contexto de 2048 tokens.

El dato real de safetensors del repositorio indica 6414 parametros totales, lo que supone una discrepancia sustancial con los 17 millones declarados en la model card. El repositorio ocupa 0.0 GB y no registra descargas, con un unico like. La model card admite ademas que los tensores exportados en el bundle JSON estan inicializados de forma determinista y alineados al vocabulario para compatibilidad con `llm-maker`, y que los pesos entrenados por gradiente requeririan un entrenamiento externo sobre el dataset incluido.

La relevancia de esta ficha es limitada y debe enmarcarse como lo que es: un artefacto educativo y experimental, no un modelo listo para produccion. Su interes esta en el flujo de trabajo de un unico JSON y en la demo Miniswap-O2 Studio, que segun la propia model card responde mediante un solucionador aritmetico determinista, coincidencia por similitud de pares y recuperacion de conocimiento a nivel de frase, no mediante un forward pass neuronal sobre las matrices de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE + RMSNorm + SwiGLU) |
| Parametros totales | 17 000 000 declarados en model card; 6414 reales en safetensors del repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | int8 por tensor con escalas float32; float32 sin cuantizar |
| Idiomas soportados | ingles unicamente |
| Licencia | MIT |
| Formato de pesos | JSON unico `llm-maker` v2 (`Miniswap-O2.json`, ~21.8 MB INT8 o ~95 KB compacto); safetensors en el repo |

Otros datos tecnicos declarados: 10 capas, 5 cabezas de atencion, hidden size 320, FFN width 960, vocabulario de 11 504 tokens con embeddings atados. Tamano del repo en Hugging Face: 0.0 GB. Descargas: 0. Likes: 1. Creado el 2026-12-12 y actualizado el mismo dia.

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer decoder-only con las innovaciones habituales de los LLM modernos: codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y activacion SwiGLU en la FFN. El modelo tiene 10 capas, 5 cabezas y una dimension oculta de 320, con una FFN de 960 de anchura. El vocabulario es un BPE hibrido de 11 504 tokens con embeddings atados entre entrada y salida. La precision de despliegue es int8 por tensor con escalas float32, o float32 sin cuantizar.

Los datos de entrenamiento declarados son 132 pares pregunta-respuesta curados manualmente mas una base de conocimiento multidisciplinar de 1847 palabras que cubre programacion, algoritmos, matematicas, ciencia, ingenieria de IA y entradas verificadas de WikiText. No se menciona RLHF, DPO ni un pipeline de alineacion. La model card es explicita al senalar que los tensores exportados en el bundle JSON estan inicializados de forma determinista y alineados al vocabulario para compatibilidad con `llm-maker`, y que los pesos entrenados por gradiente completos requeririan una ejecucion de entrenamiento externa sobre el dataset incluido. Es decir, el artefacto publicado no contiene pesos derivados de un entrenamiento supervisado completo, sino una inicializacion compatible con el formato.

## Capacidades

- Generacion de texto en ingles sobre temas de programacion, algoritmos, matematicas, ciencia e ingenieria de IA.
- Cobertura de ingenieria web: HTML5 semantico, CSS3 Flexbox/Grid, JavaScript ES2024, TypeScript, Python, SQL y defensa frente a inyeccion, APIs REST, flujos de Git y depuracion.
- Algoritmos y estructuras de datos: complejidad Big-O, hash maps, busqueda binaria, recorrido BFS/DFS, listas enlazadas, parentesis balanceados y programacion dinamica.
- Matematicas y ciencia: orden de operaciones, ecuaciones lineales y cuadraticas, geometria, derivadas e integrales, teorema de Bayes, biologia molecular DNA/mRNA, leyes de Newton y ley de Ohm.
- Internals de IA y transformers: tokenizacion BPE, self-attention multi-cabeza, RoPE, SwiGLU, RMSNorm, loss y backpropagation, LoRA y cuantizacion INT8.
- Conocimiento enciclopedico destilado del corpus de test de WikiText (Du Fu, emperadores romanos, tecnica Dvorak, Gibraltar en la Segunda Guerra Mundial, entre otros).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Aprendizaje del flujo `llm-maker` v2: el modelo sirve como ejemplo practico de empaquetado de un modelo en un unico fichero JSON, util para quien quiera entender el formato y construir sus propias variantes.
- Docencia de fundamentos de transformers: al cubrir tokenizacion BPE, atencion multi-cabeza, RoPE, SwiGLU y RMSNorm en su corpus, puede emplearse como material de consulta en asignaturas introductorias de IA.
- Prototipado de demos interactivas: la demo Miniswap-O2 Studio permite comparar Miniswap-O2, Miniswap-O2 Mini y Miniswap-1 en el navegador, adecuada para talleres y presentaciones.
- Consulta rapida de sintaxis y patrones de codigo: para preguntas acotadas sobre CSS Grid, TypeScript o consultas SQL parametrizadas, siempre con verificacion humana posterior.
- Repaso de conceptos STEM: ecuaciones cuadraticas, ley de Ohm o teorema de Bayes como apoyo a estudiantes, con la advertencia de que el modelo no garantiza correccion.
- Pruebas de cuantizacion INT8 en modelos diminutos: el bundle INT8 de ~21.8 MB permite experimentar con tecnicas de cuantizacion por tensor en un entorno de recursos minimos.
- Benchmarking de pipelines de retrieval de conocimiento: por su naturaleza de recuperacion a nivel de frase en la demo, sirve para comparar estrategias de recuperacion sencillas frente a forward passes neuronales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8 (~21.8 MB de pesos declarados); en float32, del orden de decenas de MB segun el tamano real.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque no se aprovecharan.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al estar empaquetado como JSON de `llm-maker` v2 y no como safetensors estandar de transformers, las opciones habituales (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas como compatibles. La libreria declarada es transformers, pero el formato de pesos principal es el JSON propietario.
- Latencia y throughput estimados: no disponibles. Con 6414 parametros reales en safetensors, la inferencia seria practicamente instantanea en cualquier hardware, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Miniswap-O2 | 17 000 000 declarados / 6414 reales | 2048 | MIT | Hugging Face, 0 descargas | Experimental, pesos inicializados de forma determinista |
| Miniswap-O2 Mini | 3 000 000 | no disponible | MIT (presumible) | Incluido como companero | Edicion reducida del mismo autor |
| Miniswap-1 | no disponible | no disponible | no disponible | Version previa | Predecesor del modelo |

No se dispone de datos de benchmarks ni de comparaciones objetivas con alternativas de la misma categoria. La comparativa se limita a los modelos del mismo autor citados en la model card.

## Limitaciones y advertencias

- Discrepancia critica de parametros: la model card declara 17 000 000, pero los safetensors del repositorio contienen 6414 parametros. Cualquier evaluacion debe partir del dato real.
- Pesos no entrenados por gradiente: la model card admite que los tensores del bundle JSON estan inicializados de forma determinista; el modelo no incorpora un checkpoint entrenado completo. No debe esperarse calidad de generacion propia de un LLM entrenado.
- La demo Miniswap-O2 Studio no ejecuta un forward pass neuronal: responde con un solucionador aritmetico determinista, similitud de pares y recuperacion de frases. Los resultados de la demo no reflejan las capacidades del modelo.
- Solo ingles: no hay soporte multilingue.
- Riesgo elevado de alucinacion y de respuestas incompletas fuera del corpus de entrenamiento (132 pares QA y 1847 palabras).
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Sin datos de sesgos publicados; al ser un corpus curado y minimo, la cobertura es muy estrecha y no representativa.
- Uso comercial: la licencia MIT lo permite tecnicamente, pero el autor lo desaconseja explicitamente para produccion de alto riesgo.
- Formato de pesos no estandar: la integracion con ecosistemas convencionales (vLLM, llama.cpp) no esta confirmada.
- Repositorio sin traccion: 0 descargas y 1 like en el momento de la consulta, sin senales de mantenimiento ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Useraaadsa/Miniswap-O2
- Perfil del autor: https://huggingface.co/Useraaadsa
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos externas mas alla de la demo Miniswap-O2 Studio citada en la model card.
