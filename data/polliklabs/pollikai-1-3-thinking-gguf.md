# PollikLabs/PollikAI-1.3-Thinking-GGUF

## Resumen

PollikAI-1.3-Thinking-GGUF es la distribucion en formato GGUF de PollikAI 1.3 Thinking, un modelo de chat experimental en ingles desarrollado por PollikLabs con 97.536.768 parametros y una ventana de contexto de 1.024 tokens. El modelo esta pensado para generacion de texto conversacional y emplea un bloque de razonamiento delimitado por etiquetas think que el runner muestra al usuario pero excluye del historial de conversacion.

Su relevancia practica no reside en el rendimiento, sino en que sirve como caso de estudio de una arquitectura personalizada: MLP GELU de doble proyeccion, RoPE partido por mitades y un pre-tokenizador propio. Esto implica que no funciona con llama.cpp estandar ni, presumiblemente, con Ollama o LM Studio; requiere una compilacion parcheada de llama.cpp (pollik.patch) o el runner incluido para Windows x64 con CPU que soporte AVX2, FMA y F16C.

El repositorio ocupa 0,5 GB y ofrece cinco cuantizaciones (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) bajo licencia MIT. El modelo base es PollikLabs/PollikAI-1.3-Thinking. A fecha de la ficha, el repositorio registra 0 descargas y 0 likes, lo que indica un lanzamiento reciente y sin adopcion verificada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MLP GELU de doble proyeccion, RoPE partido por mitades y pre-tokenizador propio (requiere build parcheada de llama.cpp) |
| Parametros totales | 97.536.768 (97,5 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (pesos y codigo del proyecto); llama.cpp y WordNet bajo sus propias licencias |
| Formato de pesos | GGUF (modelo base con pesos originales FP32 segun test de verificacion) |

Tamano de los ficheros GGUF publicados:

| Formato | Tamano (MB) | Coincidencias del token top sobre 32 |
|---|---:|---:|
| F16 | 195,7 | 32 |
| Q8_0 (por defecto) | 104,3 | 32 |
| Q6_K | 80,6 | 31 |
| Q5_K_M | 71,7 | 32 |
| Q4_K_M | 63,3 | 29 |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de unos 97,5 millones de parametros, con dos particularidades tecnicas que la apartan del estandar de llama.cpp: un MLP GELU de doble proyeccion y RoPE dividido en mitades, ademas de un pre-tokenizador custom. La implementacion exige aplicar pollik.patch sobre un commit concreto de llama.cpp (0fd7adf8e96a15903f4d77e452b23c9eddfe1151) para compilar el binario pollik-gguf. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El modelo incorpora etiquetas think para separar el razonamiento de la respuesta final. El runner incluido muestra el bloque de razonamiento, permite hasta 448 tokens nuevos y conserva unicamente la respuesta en el historial de la conversacion; la decodificacion es greedy, sin muestreo. Segun la model card, la verificacion de las cuantizaciones se limita a comparar el token de mayor puntuacion frente al checkpoint original FP32 en cuatro posiciones de ocho prompts cortos (fichero verification.json), una prueba que no mide calidad global de las respuestas.

## Capacidades

- Generacion de texto conversacional en ingles, en modo chat interactivo.
- Razonamiento explicito mediante bloque delimitado por etiquetas think, visible para el usuario y excluido del contexto de la conversacion.
- Generacion acotada a 448 tokens nuevos por turno en el runner de referencia.
- Decodificacion greedy determinista (sin sampling).
- Ejecucion en CPU sin Python mediante el runner pollik-gguf para Windows x64.
- Limite de contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- No hay informacion de soporte de tool calling, function calling ni agentes multi-paso.
- No hay integracion multilingue: solo ingles.
- No hay capacidades de vision ni audio.

## Casos de uso

- Asistente de chat local en CPU: el modelo puede ejecutarse desde start.bat en Windows x64 sin instalar Python, usando Q8_0 (104,3 MB) o Q4_K_M (63,3 MB), lo que lo hace util en entornos sin GPU y para pruebas de arquitecturas personalizadas.
- Demostracion de la arquitectura Pollik: investigadores interesados en RoPE partido por mitades o MLP GELU de doble proyeccion pueden reproducir el modelo desde fuente con CMake 3.20+, pollik.patch y un compilador C++17, y comparar tokens top frente al checkpoint FP32.
- Investigacion sobre bloques de razonamiento en modelos pequenos: el runner expone el contenido de las etiquetas think y solo guarda la respuesta en el historial, lo que permite estudiar cues de razonamiento y respuestas parciales en 97,5 M de parametros y 448 tokens nuevos.
- Generacion de respuestas cortas de tipo pregunta-respuesta factual en ingles: por ejemplo, ejecutar `pollik-gguf.exe PollikAI-1.3-Thinking-Q8_0.gguf chat "What is the capital of Poland?"` para obtener una respuesta de una linea en CPU.
- Base para cuantizar y comparar calidad entre formatos GGUF: los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M permiten medir degradacion de coincidencias del token top (de 32/32 en Q8_0 a 29/32 en Q4_K_M) en un modelo que cabe en menos de 105 MB.
- Integracion como endpoint compatible con los clientes del Hub: el tag endpoints_compatible sugiere que puede invocarse desde la infraestructura de inferencia del Hub, aunque la arquitectura custom y el limite de 1.024 tokens restringen su uso a pruebas breves y no a produccion.
- Evaluacion de la portabilidad de checksums GGUF en hardware antiguo: el requisito de AVX2, FMA y F16C permite documentar guardas de compatibilidad al desplegar runners propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de evaluacion son el test de verificacion de cuantizaciones (coincidencias del token top sobre 32 en cuatro posiciones de ocho prompts cortos), que no constituye un benchmark de calidad. No hay datos de throughput ni latencia publicados.

## Requisitos de hardware

- CPU: el runner de referencia exige AVX2, FMA y F16C; no requiere GPU ni Python.
- Tamano en disco/RAM: F16 195,7 MB; Q8_0 104,3 MB; Q6_K 80,6 MB; Q5_K_M 71,7 MB; Q4_K_M 63,3 MB. Con 97,5 M de parametros, la inferencia cabe holgadamente en cualquier DIY moderno.
- GPU: no se documenta uso de GPU; no hay informacion sobre compatibilidad con A100, H100 o RTX 4090 porque el backend soportado es CPU.
- Opciones de despliegue: exclusivamente el runner pollik-gguf (Windows x64) o un build parcheado de llama.cpp. No se garantiza compatibilidad con llama.cpp estandar, Ollama, LM Studio, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Backend | Licencia |
|---|---:|---:|---|---|---|
| PollikAI-1.3-Thinking-GGUF | 97,5 M | 1.024 | GGUF | llama.cpp parcheado, pollik-gguf | MIT |
| PollikAI-1.3-Thinking (base) | 97,5 M | 1.024 | pesos originales | runner propio | MIT |
| GPT-2 (124 M) | 124 M | 1.024 | safetensors | transformers, llama.cpp | MIT |
| SmolLM-135M | 135 M | 2.048 | safetensors, GGUF | transformers, llama.cpp estandar, Ollama | Apache 2.0 |

La comparacion es orientativa en cuanto a tamano y ventana de contexto; no se dispone de datos de rendimiento para PollikAI. Frente a GPT-2 o SmolLM-135M, PollikAI es ligeramente menor en parametros pero queda en desventaja operativa: contexto de 1.024 tokens, solo ingles y la necesidad de un parche propietario de llama.cpp, mientras que los alternativos funcionan con toolchains estandar.

## Limitaciones y advertencias

- La model card advierte que el modelo puede inventar hechos, repetirse y olvidar detalles; riesgo alto de alucinacion en un modelo de 97,5 M de parametros.
- Contexto limitado a 1.024 tokens: no admite documentos largos, historiales extensos ni RAG con muchas fuentes.
- Solo ingles; no hay evaluacion multilingue.
- Compatibilidad restringida: requiere la build Pollik de llama.cpp o el runner incluido; llama.cpp estandar, Ollama y LM Studio pueden fallar sin garantia.
- La decodificacion del runner es greedy, sin muestreo, lo que puede incrementar la repeticion; ademas limita la salida a 448 tokens nuevos.
- La verificacion de cuantizaciones es muy reducida (8 prompts cortos, 4 posiciones) y no mide calidad de respuesta; el caso Q4_K_M ya presenta 29/32 coincidencias.
- El runner es un ejecutable precompilado para Windows x64; la model card recomienda revisar el codigo fuente o recompilar antes de ejecutarlo, por lo que supone un riesgo de cadena de suministro en entornos de produccion.
- Licencia MIT para pesos y codigo, pero las licencias de llama.cpp y del aviso de WordNet se aplican a terceros; revisar los terminos de atribucion antes de redistribuir.
- Cero descargas y cero likes: no hay uso comunitario verificado ni validacion independiente del rendimiento.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking-GGUF
- Modelo base: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking
- Verificacion de cuantizaciones: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking-GGUF/blob/main/verification.json
- Repositorio llama.cpp utilizado en el build: https://github.com/ggml-org/llama.cpp
- Licencia MIT del proyecto: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking-GGUF/blob/main/LICENSE
- Aviso de licencia de WordNet: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking-GGUF/blob/main/WORDNET-LICENSE.txt
