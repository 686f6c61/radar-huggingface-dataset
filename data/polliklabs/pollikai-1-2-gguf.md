# PollikLabs/PollikAI-1.2-GGUF

## Resumen
PollikAI 1.2 GGUF es la distribucion cuantizada en formato GGUF del modelo experimental de chat en ingles PollikAI 1.2, desarrollado por PollikLabs. Se trata de un modelo pequeno, de arquitectura transformer propia y 97,6 millones de parametros, pensado para ejecucion local en CPU y para experimentacion con arquitecturas no estandar dentro del ecosistema llama.cpp.

El modelo requiere una compilacion parcheada de llama.cpp (el "Pollik build") porque emplea un MLP GELU de dos proyecciones, RoPE split-half y un pre-tokenizador propio. No hay garantia de compatibilidad con llama.cpp estandar, Ollama ni LM Studio. Incluye un runner Windows x64 precompilado para CPU con AVX2, FMA y F16C.

La ventana de contexto es de solo 1.024 tokens y el entrenamiento esta orientado exclusivamente al ingles. Con metricas de sentido comun en el entorno del 25-78 % segun la tarea, el modelo esta lejos de los modelos modernos de su tamano; su interes es fundamentalmente arquitectonico y didactico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (MLP GELU de dos proyecciones, RoPE split-half, red residual en FP32 tras la RMSNorm final) |
| Parametros totales | 97.645.706 (108.938 corresponden a la red residual final) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16, Q8_0 (por defecto), Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 0,5 GB) |

## Arquitectura y entrenamiento
El modelo utiliza un transformer con innovaciones propias respecto al llama.cpp canonico: un MLP GELU de dos proyecciones en lugar del MLP SwiGLU habitual, RoPE con particion split-half y un pre-tokenizador personalizado. Tras la RMSNorm final se anade una red residual aprendida que permanece en FP32 en todas las variantes GGUF (108.938 parametros) y que no esta presente en PollikAI 1.1, por lo que el runner 1.1 no es compatible.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los archivos GGUF se generan a partir del checkpoint FP32 ("checkpoint L") y que la red residual final se conserva en FP32 para evitar perdidas de precision.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Razonamiento basico y conocimiento del mundo medido en tareas de eleccion multiple (ARC, PIQA, HellaSwag, SWAG).
- Recuerdo de informacion dentro de la ventana de contexto, aunque con rendimiento bajo en las pruebas internas (8/72 en context recall para la version 1.2).
- Soporte de chat interactivo mediante el runner incluido, con comandos `/reset` y `/exit`.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible segun la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no disponibles.

## Casos de uso
- Experimentacion con arquitecturas no estandar en llama.cpp: sirve para validar modificaciones del kernel (MLP GELU de dos proyecciones, RoPE split-half) sobre un modelo de menos de 100 M de parametros que cabe en cualquier maquina.
- Evaluacion de pipelines de cuantizacion: las tablas de fidelidad de tokens (Q8_0, Q6_K, Q5_K_M y Q4_K_M comparadas contra FP32) permiten estudiar el impacto de cada formato sin gastar GPU.
- Chat local en CPU Windows x64: el runner precompilado con AVX2 permite conversar sin Python ni dependencias externas, util en entornos aislados o educativos.
- Docencia sobre ciclo de vida de un modelo: desde los pesos FP32 hasta el GGUF y el ejecutable, el repositorio contiene todo el material para explicar tokenizacion, cuantizacion y despliegue.
- Pruebas de regresion de infraestructura: el repositorio incluye `verification.json` y scripts de build reproducibles con commit fijado de llama.cpp, utiles para comprobar que un entorno de compilacion produce los mismos pesos.
- Prototipado de pipelines de generacion cortos: con 1.024 tokens de contexto encaja en tareas de completado de frase o generacion breve en entornos de baja memoria.

## Benchmarks y rendimiento

Resultados de la version FP32 en tareas de evaluacion (comparativa 1.1 vs 1.2):

| Tarea | Metrica | Preguntas | 1.1 | 1.2 | Cambio (pp) |
|---|---|---:|---:|---:|---:|
| ARC-Challenge | acc_norm | 1.172 | 24,74 % | 25,51 % | +0,77 |
| PIQA | acc | 1.838 | 61,92 % | 64,15 % | +2,23 |
| ARC-Easy | acc | 2.376 | 47,69 % | 50,34 % | +2,65 |
| Social IQA | acc | 1.954 | 38,64 % | 38,89 % | +0,26 |
| SciQ | acc | 1.000 | 77,90 % | 77,80 % | -0,10 |
| SWAG | acc_norm | 20.006 | 49,36 % | 50,73 % | +1,37 |
| HellaSwag | acc_norm | 10.042 | 32,12 % | 32,50 % | +0,39 |
| Media macro | pesos iguales | 38.388 | 47,48 % | 48,56 % | +1,08 |

Pruebas internas de conversacion (cifras del autor, no comparables con benchmarks publicos):

| Prueba | 1.1 | 1.2 |
|---|---:|---:|
| Instruction500 | 148/500 | 62/500 |
| PollikChat puntuados | 183/625 | 113/625 |
| Memoria de conversacion (subconjunto PollikChat) | 83/150 | 60/150 |
| Recuerdo de contexto | 27/72 | 8/72 |
| Alertas de repeticion (menor es mejor) | 67/375 | 16/375 |
| Color no especificado adivinado (menor es mejor) | 0/30 | 3/30 |
| Reconoce color ausente | 30/30 | 23/30 |

Nota del autor: los archivos GGUF no se evaluaron en la suite completa; las metricas superiores corresponden a FP32. Las pruebas internas reutilizaron prompts de desarrollo y pueden sobreestimar el rendimiento en conversaciones nuevas.

## Requisitos de hardware
- VRAM/RAM estimada segun tamano de fichero: F16 (196,1 MB), Q8_0 (104,7 MB), Q6_K (81,1 MB), Q5_K_M (72,2 MB) y Q4_K_M (63,8 MB). Ninguna variante exige GPU dedicada.
- GPU recomendadas: el modelo esta pensado para CPU. La model card solo documenta un runner Windows x64 para CPU con AVX2, FMA y F16C. GPU recomendadas no disponibles.
- Cabe en cualquier consumer GPU (incluso iGPU), pero la ejecucion de referencia es CPU.
- Opciones de despliegue: runner propio `pollik-gguf.exe` (Windows x64) o compilacion desde fuente con CMake 3.20+, C++17 y el parche `pollik.patch` sobre llama.cpp en el commit `0fd7adf8e96a15903f4d77e452b23c9eddfe1151`. llama.cpp estandar, Ollama y LM Studio no tienen compatibilidad garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento de referencia |
|---|---:|---:|---|---|---|
| PollikAI 1.2 GGUF | 97,6 M | 1.024 | MIT | GGUF | Media macro 48,56 % en tareas de eleccion multiple |
| PollikAI 1.1 | no disponible | no disponible | MIT | Repositorio separado | Media macro 47,48 % |
| Otros modelos de <100 M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmark cruzado con modelos publicos de su tamano (Pythia-70M, GPT-2 small, TinyLlama, etc.) en la informacion proporcionada.

## Limitaciones y advertencias
- El propio autor advierte de que el modelo puede inventar hechos, repetirse o olvidar detalles.
- Contexto de solo 1.024 tokens: insuficiente para dialogos largos o documentos.
- Solo ingles; no hay pruebas ni soporte documentado para castellano.
- Requiere una compilacion modificada de llama.cpp. Sin el parche `pollik.patch`, no cargara o producira resultados incorrectos.
- El runner 1.1 no es compatible con los pesos 1.2 por la red residual final.
- Regresiones documentadas en 1.2 frente a 1.1: Instruction500 cae de 148/500 a 62/500, PollikChat de 183/625 a 113/625, recuerdo de contexto de 27/72 a 8/72 y reconocimiento de color ausente de 30/30 a 23/30.
- Las pruebas internas se reutilizaron durante el desarrollo y pueden sobreestimar resultados en conversaciones nuevas.
- La verificacion de los GGUF se limita a un test de coincidencia de token top-1 en 4 posiciones de 8 prompts cortos; no mide calidad de respuesta.
- Licencia MIT, pero los terminos de terceros (llama.cpp y WordNet) pueden imponer condiciones adicionales; revisar `LICENSE-llama.cpp.txt` y `WORDNET-LICENSE.txt` antes de uso comercial.
- El binario Windows no requiere Python, pero el autor recomienda revisar el codigo fuente o compilarlo uno mismo antes de ejecutarlo.
- Cero descargas y cero likes en Hugging Face en el momento de la ficha: no hay evidencia de uso en produccion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/PollikLabs/PollikAI-1.2-GGUF
- Modelo base: https://huggingface.co/PollikLabs/PollikAI-1.2
- Modelo anterior: https://huggingface.co/PollikLabs/PollikAI-1.1
- Resultados en FP32 (scores.csv): https://huggingface.co/PollikLabs/PollikAI-1.2/blob/main/scores.csv
- Revision de Sulat: https://news.sulat.com/2026/12/30/pollikai/
- llama.cpp (repositorio base para el parche): https://github.com/ggml-org/llama.cpp
- Commit fijado de llama.cpp: 0fd7adf8e96a15903f4d77e452b23c9eddfe1151
