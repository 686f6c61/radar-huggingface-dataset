# SLM-Records/User01110__CMA-8M

## Resumen

CMA 8M es un modelo de lenguaje causal de tipo generalista con arquitectura Channel-Mixing Attention (CMA), desarrollado por SLM-Records dentro de su coleccion de modelos pequenos de investigacion. Con 7.849.161 parametros y 9 capas de transformer, el modelo se ha entrenado durante 40.000 pasos sobre 20,97 mil millones de tokens de texto natural en ingles, empleando un tokenizador nativo de 4.096 tokens y una ventana de contexto de 1.024 tokens.

El modelo resuelve un problema de investigacion concreto: estudiar el efecto del mezclado de canales (channel mixing) en la posicion feed-forward a escala reducida, sustituyendo el bloque MLP tradicional por una operacion CMA que reorganiza el estado oculto de 288 canales en 12 fragmentos de 24, enruta entre ellos con 3 cabezas, aplica una mezcla con signo y una puerta SiLU y proyecta de vuelta a 288 canales. Es relevante por su caracter de modelo de laboratorio reproducible: pesos en safetensors, licencia Apache 2.0 y una mezcla de entrenamiento documentada al detalle con FineWeb-Edu, Cosmopedia v2, FineWeb-HQ y FineMath 4+.

Sus cifras de evaluacion son coherentes con su escala: perplexity de 19,89 en WikiText-103 y precisiones de 28,19% en HellaSwag, 35,35% en ARC-Easy, 23,29% en ARC-Challenge, 58,22% en PIQA y 29,12% en ArithMark-2. No es un modelo de produccion, sino una pieza experimental para comparar alternativas al MLP en modelos de menos de 10 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Channel-Mixing Attention causal LM (transformer de 9 bloques) |
| Parametros totales | 7.849.161 (1.179.648 en embeddings con pesos atados; 6.669.513 no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones; pesos en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Ancho / capas | 288 / 9 |
| Cabezas de atencion | 6 query / 2 KV (grouped-query attention) |
| CMA | chunk 24 / 3 cabezas / expansion 2 |
| Codificacion posicional | RoPE de mitad contigua |
| Tokenizador | AxiomicLabs/GPT-S-5M (revision df47402), vocabulario de 4.096 tokens |
| Pasos de entrenamiento | 40.000 |
| Tokens de entrenamiento | 20.971.520.000 |
| Runtime | PyTorch 2.5+ (SDPA nativo con grouped-query attention) |
| Libreria | transformers con custom_code (trust_remote_code=True) |

## Arquitectura y entrenamiento

CMA 8M es un transformer causal de 9 bloques con anchura de 288 y pesos de embedding de entrada y salida atados. En cada bloque, la atencion causal sobre tokens (6 cabezas de query y 2 de clave-valor, con RoPE de mitad contigua) va seguida de una capa CMA en la posicion que normalmente ocupa la red feed-forward. La CMA toma el estado oculto de 288 canales de cada token, lo redivide en 12 fragmentos de 24 canales, enruta entre esos fragmentos con 3 cabezas, aplica una mezcla con signo y una puerta SiLU con factor de expansion 2, y proyecta de nuevo a 288 canales. El tokenizador es el nativo GPT-S de 4.096 tokens, sin modificaciones.

El entrenamiento se realizo sobre 20.971.520.000 tokens extraidos por streaming de cuatro corpus de texto natural: FineWeb-Edu 100BT shuffled (55,00%), Cosmopedia v2 (25,00%), FineWeb-HQ (10,00%) y FineMath 4+ (10,00%). FineMath 4+ aporta explicaciones y razonamiento matematico de alta calidad como texto de lenguaje causal ordinario. No se documenta uso de RLHF, DPO ni etapas de alineamiento por preferencias. La trayectoria de validacion registrada muestra una reduccion de bits por byte normalizados de 3,7838 a 1,3520 y de la perdida de validacion de 8,3686 a 2,9903 a lo largo de los checkpoints registrados.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de contexto de 1.024 tokens.
- Modelado de lenguaje generalista sobre texto de web educativa, contenido enciclopedico y material matematico.
- Razonamiento matematico basico y explicaciones matematicas, favorecido por el 10% de FineMath 4+ en la mezcla.
- Generacion con muestreo configurable (temperatura, top-p) mediante la API estandar de `transformers`.
- Ejecucion con grouped-query attention nativa en PyTorch 2.5+ mediante SDPA.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso estructurado.
- No dispone de modalidad de vision, audio ni modo de pensamiento explicito.
- Multilinguismo no disponible: solo ingles.

## Casos de uso

- Experimentacion academica en arquitecturas alternativas al MLP: el modelo sirve como banco de pruebas reproducible para comparar la CMA con bloques feed-forward convencionales a la misma escala de 9 capas y 288 canales.
- Generacion de texto educativo en ingles: con el 55% de FineWeb-Edu en la mezcla, puede emplearse en tareas de continuacion de texto divulgativo y demostraciones docentes de modelos de lenguaje entrenados desde cero.
- Prototipado de pipelines de `transformers`: su carga con `trust_remote_code=True`, safetensors y PyTorch 2.5+ permite validar integraciones de modelos con codigo personalizado antes de escalar a checkpoints mayores.
- Estudio de eficiencia de tokenizadores pequenos: su vocabulario de 4.096 tokens y contexto de 1.024 permiten analizar el compromiso entre longitud de secuencia, tamano de embedding y calidad de modelado en corpus en ingles.
- Generacion de explicaciones matematicas elementales: el 10% de FineMath 4+ lo hace util para demostraciones de continuacion de enunciados y resoluciones matematicas simples, siempre con verificacion humana.
- Benchmarks reproducibles de bajo coste: sus resultados zero-shot en HellaSwag, ARC-Easy, ARC-Challenge, PIQA y ArithMark-2, junto con WikiText-103, permiten montar comparativas rapidas de tecnicas de entrenamiento en modelos de menos de 10 millones de parametros.
- Docencia e investigacion sobre mezclas de datos: la mezcla documentada al 55/25/10/10 facilita estudiar el impacto de la composicion del corpus en la perdida de validacion y en bits por byte.

## Benchmarks y rendimiento

Resultados zero-shot en el paso 40.000 (pesos en float32 y softmax; metrica de precision normalizada de `lm-eval` 0.4.12 cuando esta disponible; ArithMark con la regla oficial de suma de log-verosimilitudes de continuacion):

| Benchmark | Resultado |
|---|---:|
| HellaSwag | 28,19% |
| ARC-Easy | 35,35% |
| ARC-Challenge | 23,29% |
| PIQA | 58,22% |
| ArithMark-2 | 29,12% |

Validacion en WikiText-103:

| Metrica | Valor |
|---|---:|
| Perdida | 2,9903 |
| Perplexity | 19,89 |
| BPB normalizado | 1,3520 |
| Tokens evaluados | 358.911 |
| Bytes UTF-8 normalizados | 1.145.226 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,06 GB solo para pesos (9,1 millones de parametros), mas las activaciones de la ventana de 1.024 tokens y el vocabulario de 4.096; en la practica cabe con holgura en cualquier GPU con 1 GB o mas.
- VRAM estimada en float16 o bfloat16: aproximadamente 0,03 GB de pesos.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090), T4, L4, A10, A100 o H100 es sobredimensionada para el modelo.
- Cabe en GPU consumer y en CPU; el modelo es incluso ejecutable en portatiles sin GPU dedicada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI. Al requerir codigo personalizado, el soporte en servidores de inferencia estandar no esta garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a modelos de la misma categoria. Los modelos de menos de 10 millones de parametros con arquitectura transformer causal y licencia permisiva son poco frecuentes en el ecosistema publico, por lo que no se dispone de alternativas documentadas directamente comparables en parametros, contexto y rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CMA 8M (SLM-Records) | 7.849.161 | 1.024 | HellaSwag 28,19%; WikiText-103 ppl 19,89 | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay evaluaciones de sesgo publicadas; la mezcla de entrenamiento (web educativa, contenido sintetico de Cosmopedia y matematicas) puede arrastrar sesgos de esas fuentes no cuantificados.
- Riesgo de alucinacion alto: con 7,85 millones de parametros y precisiones zero-shot por debajo del 60% en todas las tareas evaluadas, el modelo producira texto plausible sin fundamento fiable en tareas factuales.
- Limitacion de contexto: 1.024 tokens es una ventana muy corta; no es adecuado para documentos largos ni conversaciones multi-turno extensas.
- Limitacion de idioma: solo ingles; no debe usarse para generacion en castellano ni en otros idiomas.
- Restriccion de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (FineWeb-Edu, FineWeb-HQ, FineMath y los corpus de smollm-corpus) de forma independiente.
- Codigo personalizado: requiere `trust_remote_code=True`, por lo que el codigo del repositorio se ejecutara localmente; es preciso auditar el codigo antes de usarlo en entornos de produccion.
- Dependencia de version: el grouped-query attention se apoya en SDPA nativo de PyTorch 2.5+; versiones anteriores pueden no ofrecer el rendimiento esperado.
- No apto para produccion: no hay soporte documentado de tool calling, agentes ni alineamiento por preferencias; su uso previsto es la investigacion y la experimentacion.
- El tokenizador proviene de `AxiomicLabs/GPT-S-5M` en la revision `df47402`; un cambio en esas referencias puede romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/User01110__CMA-8M
- Model card del autor (referenciada): https://huggingface.co/User01110/CMA-8M
- Diagrama de arquitectura: https://huggingface.co/User01110/CMA-8M/resolve/main/assets/cma-architecture.svg?v=5
- Grafica de trayectoria de entrenamiento: https://huggingface.co/User01110/CMA-8M/resolve/main/assets/training-trajectory.svg?v=5
- Tokenizador GPT-S-5M: https://huggingface.co/AxiomicLabs/GPT-S-5M (revision df47402)
- Dataset FineWeb-Edu 100BT shuffled: https://huggingface.co/datasets/HuggingFaceFW/fineweb_edu_100BT-shuffled
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
