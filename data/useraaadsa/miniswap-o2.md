# Useraaadsa/Miniswap-O2

## Resumen

Miniswap-O2 es un modelo de lenguaje experimental de 17 millones de parametros publicado por el usuario Useraaadsa en Hugging Face bajo licencia MIT. Se presenta como una evolucion de Miniswap-1 y esta empaquetado en un unico archivo JSON del formato `llm-maker` v2, acompanado de una edicion reducida de 3 millones de parametros llamada Miniswap-O2 Mini. Su orientacion es educativa y experimental: cubre programacion web, algoritmos, matematicas, ciencias y fundamentos de transformers.

La arquitectura declarada es un transformer decoder-only con RoPE, RMSNorm y SwiGLU, de 10 capas, 5 cabezas de atencion, dimension oculta 320 y anchura FFN de 960, con vocabulario BPE de 11.504 tokens y embeddings atados. El contexto maximo es de 2048 tokens y solo soporta ingles.

Su relevancia es limitada y de nicho: sirve para experimentar con flujos de trabajo de un solo JSON en `llm-maker` v2 y para probar modelos de conocimiento a muy pequena escala. El propio autor advierte que no esta pensado para uso en produccion de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE + RMSNorm + SwiGLU), 10 capas, 5 cabezas |
| Parametros totales | 17.000.000 (metadatos del Hub: 6.414 parametros de pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | INT8 por tensor con escalas float32; float32 sin cuantizar |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | JSON unico de `llm-maker` v2 (unos 21,8 MB en INT8 o unos 95 KB en JSON compacto); tambien safetensors segun los tags del Hub |

Datos adicionales: dimension oculta 320, anchura FFN 960, vocabulario de 11.504 tokens BPE-hibrido con embeddings atados, tamano del repositorio 0,0 GB, 114 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con atencion multi-cabeza, codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y activacion SwiGLU. Consta de 10 capas con 5 cabezas de atencion, dimension oculta de 320 y capa feed-forward de 960. El vocabulario es un BPE hibrido de 11.504 tokens con embeddings atados entre entrada y salida.

Los datos de entrenamiento declarados son 132 pares de pregunta y respuesta curados manualmente, junto con una base de conocimiento multidominio de 1.847 palabras que cubre programacion, algoritmos, matematicas, ciencias, ingenieria de IA y entradas verificadas de WikiText. No se menciona el uso de RLHF, DPO ni un proceso de entrenamiento por gradiente completo: la model card indica explicitamente que los tensores de pesos exportados en el paquete JSON se inicializan de forma determinista y alineados con el vocabulario para compatibilidad con `llm-maker`, y que obtener pesos entrenados por gradiente completos requiere una ejecucion de entrenamiento externa sobre el dataset incluido. Esta es una advertencia tecnica importante: los pesos publicados no equivalen a un checkpoint entrenado de extremo a extremo.

La demo asociada, Miniswap-O2 Studio, no ejecuta un forward pass neuronal sobre las matrices de 17M de parametros, sino que responde mediante un solucionador aritmetico determinista, coincidencia por similitud de pares y recuperacion de conocimiento a nivel de frase.

## Capacidades

- Generacion de texto en ingles dentro de dominios acotados: programacion web, algoritmos, matematicas, ciencias y conocimientos enciclopedicos presentes en su corpus.
- Programacion y desarrollo web: semantica HTML5, CSS3 Flexbox y Grid, JavaScript moderno (ES2024), TypeScript, Python, consultas SQL y defensa frente a inyeccion SQL, APIs REST, flujos de Git y depuracion.
- Algoritmos y estructuras de datos: complejidad Big-O, tablas hash, busqueda binaria, recorrido de grafos BFS/DFS, listas enlazadas, balanceo de parentesis y programacion dinamica.
- Matematicas y ciencias: orden de operaciones, ecuaciones lineales y cuadraticas, geometria, derivadas e integrales, teorema de Bayes, biologia molecular (ADN y ARNm), leyes de Newton y ley de Ohm.
- Fundamentos de IA y transformers: tokenizacion BPE, atencion multi-cabeza, RoPE, SwiGLU, RMSNorm, perdida y retropropagacion, LoRA y cuantizacion INT8.
- Conocimiento enciclopedico destilado de WikiText: entradas sobre Du Fu, emperadores romanos como Neron y Nerva, tecnica Dvorak, Gibraltar en la Segunda Guerra Mundial, la Comision de Tumbas de Guerra de la Commonwealth, Manila, la pelicula The Hustler y otras.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision o audio).

## Casos de uso

- Experimentacion con formatos de un solo JSON: el modelo permite probar el flujo de trabajo de `llm-maker` v2 empaquetando pesos y metadatos en un unico archivo, util para validar herramientas de conversion y despliegue ligero.
- Prototipado educativo de transformers: al declarar una arquitectura completa (RoPE, RMSNorm, SwiGLU, 10 capas), sirve como ejemplo didactico para explicar los componentes internos de un transformer decoder-only a estudiantes.
- Banco de pruebas de cuantizacion: la disponibilidad de variantes INT8 por tensor con escalas float32 y float32 sin cuantizar permite comparar el impacto de la cuantizacion en un modelo de 17M de parametros sin coste de infraestructura.
- Asistente de consulta sobre fundamentos de programacion: dentro de su corpus, puede responder preguntas concretas sobre inyeccion SQL, Flexbox, Git o Big-O, adecuado para entornos de formacion controlados.
- Evaluacion de tecnicas de recuperacion frente a generacion neuronal: la demo Studio combina recuperacion por similitud de pares y conocimiento a nivel de frase, lo que permite comparar enfoques deterministas frente a inferencia neuronal en un mismo modelo.
- Desarrollo de demos en navegador: el tamano reducido del JSON compacto (unos 95 KB) facilita integrar el modelo en sandboxes web o cuadernos de demostracion sin GPU.
- Investigacion sobre modelos de juguete: util para estudiar como se comporta un modelo de 17M de parametros en tareas de conocimiento acotado y que limites aparecen por capacidad y por corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 17M de parametros, en float32 serian aproximadamente 68 MB de pesos; en INT8, unos 17 MB. La huella real sera ligeramente superior por activaciones y buffers, pero en cualquier caso inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; no requiere A100, H100 ni aceleradores de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (RTX 4090, RTX 3060, GTX 1650 o incluso inferencia en CPU).
- Opciones de despliegue: el formato nativo es un JSON de `llm-maker` v2; los tags del Hub indican compatibilidad con `transformers` y safetensors. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 17M de parametros, la latencia esperada en hardware consumer seria muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado de pesos |
|---|---|---|---|---|---|
| Miniswap-O2 | 17M | 2048 | Ingles | MIT | Inicializacion determinista; requiere entrenamiento externo |
| Miniswap-O2 Mini | 3M | No disponible | Ingles | MIT | Edicion reducida del mismo proyecto |
| Miniswap-1 | No disponible | No disponible | Ingles | No disponible | Version anterior del mismo proyecto |

No se dispone de datos de benchmarks ni de modelos comparables externos en la informacion proporcionada. Las alternativas de la misma categoria (modelos de menos de 50M de parametros para experimentacion) no se detallan en la fuente.

## Limitaciones y advertencias

- Capacidad muy limitada: con 17M de parametros, el modelo no puede abordar arquitecturas de software multiarchivo complejas, hechos web en tiempo real ni temas fuera de su corpus, y puede producir respuestas incompletas o inexactas.
- Pesos no entrenados por gradiente: la model card advierte que los tensores exportados en el JSON se inicializan de forma determinista y alineados con el vocabulario; obtener un checkpoint entrenado requiere ejecutar un entrenamiento externo sobre el dataset incluido. Esto implica que el modelo publicado puede no comportarse como un modelo de lenguaje funcional en inferencia neuronal directa.
- Corpus de entrenamiento muy reducido: 132 pares de pregunta-respuesta y una base de conocimiento de 1.847 palabras, lo que limita severamente la generalizacion.
- Solo ingles: no hay soporte multilingue.
- Riesgo de alucinacion: alto fuera de los dominios cubiertos por el corpus, y potencialmente alto tambien dentro de ellos si los pesos no estan entrenados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el autor declara explicitamente que no esta pensado para uso en produccion de alto riesgo.
- Demo no neuronal: Miniswap-O2 Studio responde con un solucionador aritmetico, coincidencia por similitud de pares y recuperacion de conocimiento, no con un forward pass sobre las matrices de pesos; los resultados de la demo no reflejan el rendimiento de la inferencia neuronal.
- Sin soporte declarado de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Useraaadsa/Miniswap-O2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
