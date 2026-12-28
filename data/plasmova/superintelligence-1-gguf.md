# plasmova/Superintelligence-1-GGUF

## Resumen

Superintelligence-1-GGUF es la publicacion de cuantizaciones GGUF del modelo Superintelligence-1 (v1.1.0) de plasmova, un modelo de lenguaje de 72,9 millones de parametros orientado a generacion de texto y razonamiento. El repo lo distribuye el propio autor bajo licencia Apache 2.0 y ofrece tres variantes de cuantizacion (F16, Q8_0 y Q4_K_M) con tamanos de entre 50,8 MB y 146,6 MB, lo que permite ejecutarlo en portatiles, moviles y dispositivos de borde con muy pocos recursos.

El modelo base es una arquitectura propia denominada `superintelligence`, no estandar en `llama.cpp`, por lo que requiere las ramas especificas `superintelligence` de `llama.cpp` y de Ollama que mantiene el autor. La model card presenta resultados de benchmarks en tareas de matematicas y ciencia (GSM8K 19,0% pass@1, MATH-500 4,0% pass@1, ARC-Challenge 27,3%) superando, segun el autor, a modelos de miles de millones de parametros en varias de esas tareas. Su relevancia actual radica en la eficiencia extrema: un modelo de 72,9M que cabe en 50,8 MB cuantizado y que se compara con modelos de hasta 175B en ciertas pruebas.

La ficha se centra en la version GGUF; para detalhes completos de arquitectura y evaluacion el autor remite al repositorio del modelo base y al repositorio GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propia (`superintelligence`), soporte nativo en rama `superintelligence` de llama.cpp |
| Parametros totales | 72.903.699 (~72,9M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de ficheros GGUF:

| Fichero | Cuantizacion | Tamano | Uso recomendado (autor) |
|---|---|---|---|
| `Superintelligence-1-F16.gguf` | F16 | 146,6 MB | Referencia a precision completa y evaluacion |
| `Superintelligence-1-Q8_0.gguf` | Q8_0 | 78,3 MB | Mejor relacion calidad/tamano (escritorio y Ollama) |
| `Superintelligence-1-Q4_K_M.gguf` | Q4_K_M | 50,8 MB | Inferencia en borde y movil |

## Arquitectura y entrenamiento

La arquitectura es una implementacion propia del autor llamada `superintelligence`, con soporte nativo en una rama especifica de `llama.cpp` (rama `superintelligence`) y en una rama homonima de Ollama. No se dispone de detalles adicionales sobre atencion, normalizacion, composicion de capas ni sobre el corpus de entrenamiento: la model card de la version GGUF no incluye datos de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO. Los metadatos del Hub indican 72.903.699 parametros y el modelo base es `plasmova/Superintelligence-1` (v1.1.0).

No se describe ninguna innovacion tecnica concreta en la informacion disponible (decodificacion especulativa, atencion lineal, etc.). La model card menciona unicamente la inclusión de una cadena de sistema ("Reasoning effort: medium") en los ejemplos de uso, pero no detalla si ello activa un modo de razonamiento especifico. Para arquitectura y metodo de entrenamiento, el autor remite a `plasmova/Superintelligence-1` y al repositorio GitHub `CyberTofue/Superintelligence-1`.

## Capacidades

- Generacion de texto en ingles (tags: `text-generation`, `conversational`).
- Razonamiento matematico basico: evaluado en GSM8K (19,0% pass@1, 23,6% maj@8) y MATH-500 (4,0% pass@1, 7,2% maj@8, 19,0% pass@8).
- Razonamiento cientifico y de sentido comun: SciQ 79,4%, ARC-Easy 47,5%, ARC-Challenge 27,3%, WinoGrande 50,9%, HellaSwag 31,8%, PIQA 58,7%.
- Capacidad de muestreo multiple (`maj@8`, `pass@8`) para mejorar precisión en tareas de razonamiento.
- Compatible con inferencia GGUF en `llama.cpp` y Ollama (ramas especificas del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no descrito; el modelo es de 72,9M y no hay evidencia de entrenamiento para agentes.
- Capacidades multilingues: solo ingles segun los metadatos.
- Modo thinking/razonamiento explicito con etiquetas: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Inferencia en dispositivos de borde y movil: con 50,8 MB en Q4_K_M cabe en un telefono o en una Raspberry Pi; util para generar texto corto sin conexion.
- Aplicaciones de escritorio con Ollama: la variante Q8_0 (78,3 MB) es la recomendada por el autor para escritorio; permite crear un Modelfile local y ofrecer un asistente de chat ligero sin salida a red.
- Generacion de texto en pipelines de bajo coste: al caber en CPU y en 150-200 MB de RAM, permite generar descripciones, respuestas cortas o validaciones sin GPU.
- Prototipado de pipelines de razonamiento con muestreo multiple: configurar `maj@8`/`pass@8` para tareas de aritmetica sencilla (GSM8K) en entornos educativos o de investigacion sobre metodos de muestreo.
- Investigacion sobre cuantizacion y arquitecturas propias: el repo ofrece F16 de referencia para estudiar perdida de precision al bajar a Q8_0 y Q4_K_M.
- Pruebas de evaluacion rapida en CI: con 50,8 MB y licencia Apache 2.0, se puede integrar en tests automatizados de generacion de texto en entornos sin GPU.
- Configuracion de chat local con system prompt ("Reasoning effort: medium") para experimentos de control de esfuerzo de razonamiento desde `llama-cli` u Ollama.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card para v1.1.0 (Q4_K_M / Q8_0):

| Benchmark | Superintelligence-1 | Comparativa citada por el autor |
|---|---|---|
| GSM8K (pass@1) | 19,0% (23,6% maj@8) | LLaMA-1 13B 17,8%; Gemma 1 2B 17,7%; MobileLLM-R1 140M 16,3%; GPT-3 175B 15,6%; Llama-2 7B 14,6%; LaMDA 137B 14,3%; Qwen1.5 0.5B 12,2%; TinyLlama 1.1B 1,4%; Gemma 3 270M 1,4% |
| MATH-500 (pass@1) | 4,0% (7,2% maj@8; 19,0% pass@8) | Llama-2 13B 3,9%; LLaMA-1 13B 3,9%; Llama-2 7B 2,5%; PaLM 8B 1,5% |
| ARC-Challenge | 27,3% | BLOOM 1.7B 26,9%; Pythia 1B 26,5%; BLOOM 1.1B 25,7%; Pythia 410M 24,3%; OPT-350M 23,9% |
| SciQ | 79,4% | supera a OPT-350M (valor no detallado) |
| ARC-Easy | 47,5% | supera a OPT-350M y GPT-2 (valores no detallados) |
| WinoGrande | 50,9% | supera a BLOOM 560M y OPT-125M (valores no detallados) |
| HellaSwag | 31,8% | no disponible |
| PIQA | 58,7% | no disponible |

Nota: los valores absolutos son bajos en terminos generales; las comparativas destacadas por el autor se refieren a modelos mucho mayores en varias filas (GPT-3 175B, LaMDA 137B, Llama-2 13B). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: F16 ~146,6 MB de pesos; Q8_0 ~78,3 MB; Q4_K_M ~50,8 MB. Con overhead de contexto, entrada en 200-400 MB de RAM aproximadamente (estimacion conservadora; no publicado por el autor).
- GPU recomendadas: no se publican recomendaciones; por tamano, cualquier GPU consumer sirve (GTX 1050, RTX 3050, RTX 4090), aunque el modelo esta disenado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU y tambien en CPU.
- Despliegue: `llama.cpp` (rama `superintelligence` del fork de CyberTofue) y Ollama (rama `superintelligence` del fork de CyberTofue). TGI, vLLM y otras plataformas: no disponibles por ahora al no existir arquitectura estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superintelligence-1 (GGUF) | 72,9M | No disponible | 19,0% pass@1 | Apache 2.0 | Hugging Face (GGUF), rama llama.cpp/Ollama |
| MobileLLM-R1 140M (comparativa del autor) | 140M | No disponible | 16,3% | No disponible en la ficha | No disponible |
| Gemma 3 270M (comparativa del autor) | 270M | No disponible | 1,4% | No disponible en la ficha | No disponible |
| TinyLlama 1.1B (comparativa del autor) | 1,1B | No disponible | 1,4% | No disponible en la ficha | No disponible |

Nota: la unica comparativa provista por el autor es en GSM8K; para el resto de benchmarks se citan valores de modelos mayores sin ficha completa. No se dispone de datos comparativos adicionales (contexto, licencia o disponibilidad de los competidores en la informacion recibida).

## Limitaciones y advertencias

- Sesgos: no se documentan; al entrenarse solo en ingles, puede reflejar sesgos culturales y de idioma del corpus.
- Alucinacion: con 72,9M de parametros el riesgo de alucinacion es alto, especialmente en hechos y matematicas multistep; los resultados de GSM8K (19,0%) y MATH-500 (4,0%) indican baja fiabilidad en razonamiento.
- Contexto: no se publica la longitud de contexto soportada; no asumir valores altos.
- Idioma: solo ingles; no confirmado soporte en castellano.
- Licencia: Apache 2.0, permisiva para uso comercial, pero requiere conservar avisos de copyright y atribucion.
- Integracion: la arquitectura `superintelligence` no es estandar en `llama.cpp` ni en Ollama, por lo que es necesario compilar desde la rama especifica del autor; la portabilidad a vLLM, TGI u otros motores no esta garantizada.
- Madurez: la model card no documenta arquitectura ni proceso de entrenamiento; el modelo es muy reciente (diciembre de 2026) y con pocas descargas (1.469) y likes (14), lo que limita la validacion comunitaria.
- No usar en produccion para tareas que requieran fiabilidad factual o matematica alta sin validacion humana o verificacion externa.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/plasmova/Superintelligence-1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/plasmova/Superintelligence-1
- Repositorio GitHub del autor: https://github.com/CyberTofue/Superintelligence-1
- Fork de llama.cpp con soporte `superintelligence`: https://github.com/CyberTofue/llama.cpp/tree/superintelligence
- Fork de Ollama con soporte `superintelligence`: https://github.com/CyberTofue/ollama/tree/superintelligence
- Logos/assets del repositorio: https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/logo.svg
