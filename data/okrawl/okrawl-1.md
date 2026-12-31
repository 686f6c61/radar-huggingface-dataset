# okrawl/OKrawl-1

## Resumen
OKrawl-1 es un modelo de lenguaje de pequeno tamano (42,1 millones de parametros) desarrollado por okrawl y entrenado desde cero exclusivamente con texto sobre criptomonedas y blockchain recopilado de la web abierta mediante rastreadores propios. No es un modelo instruccional ni de chat: es un modelo base que completa texto, disenado como pieza fundacional de una escalera de versiones donde cada nueva entrega se reentrena desde cero con todo el corpus acumulado.

Con arquitectura Llama (RMSNorm, RoPE y SwiGLU), 8 capas, anchura 512, 8 cabezas de atencion con 8 cabezas key/value y una ventana de contexto de 1024 tokens, el modelo se posiciona como un experimento de dominio muy especifico y de bajo coste computacional. Su tokenizador BPE a nivel de byte de 32.000 tokens se entreno con los mismos datos.

Su relevancia es limitada pero concreta: demuestra un flujo completo de recopilacion, limpieza, deduplicacion, anonimizacion y registro criptografico de datos (raiz de Merkle y firmas ML-DSA-65) aplicado al entrenamiento de un modelo de nicho, y ofrece un punto de partida para investigar el comportamiento de modelos pequenos en un dominio tecnico acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (RMSNorm, RoPE, SwiGLU), 8 capas, anchura 512, 8 cabezas (8 key/value) |
| Parametros totales | 42.082.816 (42,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
OKrawl-1 emplea una arquitectura transformer tipo Llama con normalizacion RMSNorm, codificacion posicional rotatoria (RoPE) y activacion SwiGLU. Consta de 8 capas, una anchura de 512 y 8 cabezas de atencion con igual numero de cabezas key/value (sin agrupacion de consultas). El tokenizador es un BPE a nivel de byte de 32.000 tokens entrenado sobre el mismo corpus.

El entrenamiento se realizo desde cero con 99,9 millones de tokens. El corpus de la version de dataset `v1` contiene 118.501.540 tokens procedentes de 50.107 documentos de 2.796 sitios web, aportados por 5 rastreadores distintos. Cada pagina se abrio en un navegador, se limpio, se deduplico y se puntuo por relevancia cripto antes de conservarse; se eliminaron correos electronicos, direcciones IP y claves API antes del entrenamiento. La integridad del conjunto se documenta con una raiz de Merkle (`2b65ef11d8d93f971ad5d82a4862d47b45094fbae25b926913a6e704aeb9f162`) sobre los hashes de los fragmentos del manifiesto, y cada contribucion diaria de cada rastreador se firma con ML-DSA-65, quedando registrada en X Layer en las jornadas con recompensa. El texto rastreado no se redistribuye. No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Generacion de texto y continuacion de prompts en ingles (modelo base, no instruccional ni de chat).
- Prediccion de probabilidades por token, lo que permite evaluaciones por verosimilitud de opciones (el autor reporta una prueba de 40 preguntas de opcion multiple sobre conceptos cripto).
- Conocimiento superficial de vocabulario y conceptos de criptomonedas y blockchain derivado del corpus de entrenamiento.
- Sin soporte de tool calling ni function calling declarado.
- Sin soporte de agentes ni razonamiento multi-paso declarado.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Multilenguaje limitado al ingles: no se declaran otros idiomas.

## Casos de uso
- Investigacion de modelos de dominio: entrenamiento y analisis de un modelo base de 42,1 M de parametros sobre un corpus especializado, util como caso de estudio reproducible en articulos sobre modelos de nicho.
- Pruebas de pipelines de datos: validar el flujo de rastreo, limpieza, deduplicacion, anonimizacion y registro con raiz de Merkle usando el modelo como consumidor final del corpus.
- Completado de texto tecnico en ingles sobre cripto: dado un prefijo como "A rollup is", el modelo genera continuaciones utiles para explorar distribuciones linguisticas del dominio.
- Evaluacion comparativa de modelos pequenos: usar la prueba de 40 preguntas de opcion multiple del autor (scoring por verosimilitud y `acc_norm`) para comparar modelos base de baja escala en un dominio concreto.
- Prototipado educativo con transformers: con 42,1 M de parametros y pesos safetensors de 0,1 GB, cabe en CPU y en GPU de gama media, lo que facilita demostraciones de inferencia autoregresiva en entornos docentes.
- Filtrado o puntuacion previa de textos cripto: explotar la verosimilitud asignada por el modelo para clasificar o priorizar fragmentos del dominio antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento
El autor publica una prueba de conocimiento cripto de 40 preguntas de opcion multiple, evaluada comparando la verosimilitud de cada respuesta. La adivinacion aleatoria obtiene un 25%.

| Modelo | acc | acc_norm |
|---|---|---|
| OKrawl-1 | 17.5% | 45.0% |
| EleutherAI/pythia-70m | 12.5% | 32.5% |
| HuggingFaceTB/SmolLM2-135M | 22.5% | 50.0% |

Dato adicional del modelo: perdida de validacion de 4,332 (perplejidad 76,1). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra publicada; con 42,1 M de parametros y un repositorio de 0,1 GB en safetensors, los pesos en precision completa caben en menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es mas que suficiente; el modelo puede ejecutarse en CPU sin dificultad.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (por ejemplo RTX 3060, RTX 4090, incluso GPU integradas) y en CPU.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (ejemplo oficial de la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints. No se documentan soporte GGUF ni Ollama, ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark cripto (acc / acc_norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OKrawl-1 | 42,1 M | 1024 | 17,5% / 45,0% | Apache 2.0 | Hugging Face (okrawl/OKrawl-1) |
| EleutherAI/pythia-70m | 70 M | no disponible en la informacion | 12,5% / 32,5% | Apache 2.0 (no verificado aqui) | Hugging Face |
| HuggingFaceTB/SmolLM2-135M | 135 M | no disponible en la informacion | 22,5% / 50,0% | no disponible en la informacion | Hugging Face |

OKrawl-1 es mas pequeno que ambos alternativas y queda por delante de pythia-70m pero por detras de SmolLM2-135M en la prueba propia del autor, que esta sesgada hacia el dominio cripto y favorece al modelo entrenado sobre ese corpus.

## Limitaciones y advertencias
- Modelo base: continua texto, no sigue instrucciones ni mantiene conversaciones; no debe usarse como asistente.
- Alucinacion alta: el propio autor advierte que inventa hechos, cifras y direcciones; nunca hay que fiarse de direcciones, contratos o enlaces generados.
- Conocimiento congelado: no sabe nada posterior a la recopilacion de su corpus.
- Contexto muy corto (1024 tokens) y solo ingles.
- Sesgos desconocidos: no se publica analisis de sesgos; el corpus proviene de 2.796 sitios web de tematica cripto y puede arrastrar sesgos del sector.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el texto rastreado original no se redistribuye y pertenece a los sitios de origen.
- No usar para decisiones financieras: advertencia explicita del autor.
- Modelo de investigacion, sin garantias de calidad y con cero descargas y cero likes en el momento de la consulta.
- No se documentan versiones cuantizadas ni soporte para inferencia optimizada en vLLM o llama.cpp.

## Enlaces
- Hugging Face: https://huggingface.co/okrawl/OKrawl-1
- Sitio web: https://okrawl.fun
- Repositorio GitHub: https://github.com/okrawl/okrawl
- Perfil en X: https://x.com/okrawl
