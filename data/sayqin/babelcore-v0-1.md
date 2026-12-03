# sayqin/BabelCore-v0.1

## Resumen

BabelCore v0.1 es un sistema composite de razonamiento multilingue publicado por el usuario sayqin en Hugging Face. No es un modelo fundacional nuevo, sino un empaquetado en un unico checkpoint (`BabelCore-v0.1.pt`) que integra dos redes preexistentes: K2 Horizon 3.7B en cuantizacion Q4_K_M como nucleo de razonamiento y NLLB-200 1.3B como red de traduccion bidireccional. El flujo de inferencia es una cascada de texto: entrada en idioma nativo, traduccion a ingles, razonamiento en ingles y traduccion de vuelta al idioma original; las entradas en ingles omiten la traduccion.

El objetivo declarado es reducir la brecha de rendimiento entre el ingles y lenguas de bajos recursos en modelos pequenos, sin pretraining, fine-tuning ni RL adicional. El autor reporta, sobre una evaluacion parcial de 48 preguntas del benchmark AZ-Eval v2.0.1, que la precision relativa en azerbaiyano pasa del 15,4% (K2 Horizon 3.7B sin cascada) al 84,6% respecto a la referencia en ingles, que se normaliza a 1,00.

El modelo es relevante como propuesta de investigacion sobre transferencia cross-lingual mediante arquitecturas modulares, y como ejemplo de empaquetado de modelos heterogeneos en un unico artefacto con loader propio. Su utilidad en produccion es limitada por el estado preliminar de las evaluaciones y por la complejidad de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Composite: cascada de traduccion (NLLB-200 1.3B) + razonamiento (K2 Horizon 3.7B Q4_K_M); no es un transformer unico |
| Parametros totales | Aproximadamente 5.0B (3.7B de K2 Horizon + 1.3B de NLLB-200) |
| Parametros activos | no disponible (no es MoE; ambos componentes se ejecutan en la cascada) |
| Longitud de contexto | no disponible (depende del contexto de K2 Horizon 3.7B; no especificado en la informacion) |
| Tipos de cuantizacion | K2 Horizon en Q4_K_M; NLLB-200 en FP16 en inferencia; no se documentan otras cuantizaciones del composite |
| Idiomas soportados | Aproximadamente 200 lenguas y variedades via NLLB; lista explicita de 41 idiomas en la model card (turkicas, europeas, caucasicas, Oriente Medio, Asia del Sur, Asia Oriental y Sudoriental, africanas) |
| Licencia | `other` / `mixed-upstream-licenses` (ver LICENSES.md en el repo) |
| Formato de pesos | Checkpoint unico `.pt` con loader propio; K2 embebido como GGUF byte-identico; NLLB como tensores con precision original |

## Arquitectura y entrenamiento

BabelCore v0.1 no entrena ni fusiona matematicamente sus componentes. Empaqueta dos redes preexistentes en un unico checkpoint: K2 Horizon 3.7B se conserva como su representacion GGUF byte-identica (Q4_K_M) y NLLB-200 1.3B como tensores con nombre y precision original, ejecutandose en FP16 en inferencia. Un loader personalizado restaura ambas redes e invoca internamente el runtime fijado de K2. La inferencia sigue una cascada de texto: traduccion del idioma nativo al ingles con NLLB, razonamiento con K2 en ingles y traduccion de vuelta con NLLB; las entradas en ingles evitan la traduccion.

No hay pretraining, fine-tuning, RLHF ni DPO adicionales sobre los componentes. La innovacion es de integracion y empaquetado, no de aprendizaje. El autor indica que una implementacion menor (K2 0.9B + NLLB 600M) paso un piloto de cinco preguntas en CPU con respuestas identicas en ingles antes y despues del empaquetado, y que el checkpoint completo paso una prueba de humo de dos prompts en CPU. No se documentan datos de entrenamiento propios ni innovaciones como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto y razonamiento en ingles a traves de K2 Horizon 3.7B.
- Traduccion bidireccional multilingue mediante NLLB-200, con cobertura de aproximadamente 200 lenguas.
- Razonamiento en lenguas de bajos recursos mediante la cascada traduccion-razonamiento-traduccion, incluyendo azerbaiyano, turco, kazajo, uzbeco y otras lenguas turkicas.
- Capacidades multilingues amplias: la model card lista 41 idiomas y menciona grupos adicionales (punyabi, marathi, birmano, jemer, lao, igbo, afrikaans, pashto, hebreo).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Razonamiento en lenguas de bajos recursos: el sistema permite plantear preguntas en azerbaiyano u otras lenguas turkicas y obtener respuestas en el mismo idioma, aprovechando el razonamiento en ingles de K2 mediante la cascada de traduccion.
- Investigacion en transferencia cross-lingual: sirve como linea base reproducible para estudiar si el conocimiento de un modelo pequeno puede transferirse a lenguas subrepresentadas sin reentrenamiento, comparando la precision normalizada frente al modelo original.
- Traduccion asistida con razonamiento: la integracion de NLLB permite usar el sistema como traductor bidireccional con capacidad de responder preguntas sobre el texto traducido en el mismo flujo.
- Evaluacion de empaquetado de modelos heterogeneos: el checkpoint unico con loader propio es un caso de estudio para ingenieria de despliegue de sistemas compuestos con componentes de distinta precision y formato (GGUF y tensores FP16).
- Prototipado en CPU: el autor reporta pruebas de humo en CPU con el checkpoint completo y un piloto con la variante menor, lo que permite experimentar sin GPU dedicada en fases iniciales.
- Atencion multilingue de bajo coste: para consultas en idiomas cubiertos por NLLB, la cascada puede ofrecer respuestas en el idioma del usuario con un modelo de aproximadamente 5B de parametros totales, adecuado para entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados preliminares sobre AZ-Eval v2.0.1 (1.006 preguntas paralelas en ingles y azerbaiyano), con indice de rendimiento relativo donde la precision en ingles de K2 Horizon 3.7B se normaliza a 1,00. La evaluacion usa 48 preguntas emparejadas con exact-match normalizado, no el scorer oficial del benchmark.

| Modelo | Ingles | Azerbaiyano |
|---|---:|---:|
| K2 Horizon 3.7B | 1,00 (referencia) | 0,154 |
| BabelCore v0.1 | 1,00 | 0,846 |

El autor advierte que estos resultados se obtuvieron con la ejecucion original de dos componentes, antes del empaquetado en checkpoint unico, y que no han sido reproducidos de forma independiente con el composite completo. No se presentan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 17,3 GB y combina K2 en Q4_K_M con NLLB en FP16, por lo que se requiere espacio para ambos componentes simultaneamente.
- GPU recomendadas: no especificadas en la informacion; por tamano, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100) seria el entorno natural, aunque no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente en GPUs con 24 GB o mas, aunque no confirmado; el autor reporta pruebas de humo en CPU.
- Opciones de despliegue: loader propio del checkpoint `.pt`; K2 internamente usa su runtime GGUF (compatible con llama.cpp); NLLB se ejecuta en FP16. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BabelCore v0.1 | ~5,0B (composite) | no disponible | Cascada traduccion + razonamiento | mixed-upstream-licenses | Hugging Face (checkpoint `.pt`) |
| K2 Horizon 3.7B | 3,7B | no disponible | Razonamiento monolingue principal en ingles | segun modelo base | Hugging Face (GGUF) |
| NLLB-200 1.3B | 1,3B | no disponible | Traduccion multilingue | CC-BY-NC-4.0 (segun publicacion original de Meta) | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos multilingues de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son preliminares: 48 preguntas emparejadas, exact-match normalizado y no el scorer oficial de AZ-Eval; no han sido reproducidos con el checkpoint composite completo.
- El indice de rendimiento relativo de 1,00 en ingles no implica precision perfecta ni acuerdo pregunta a pregunta.
- La cascada de traduccion puede introducir errores acumulados: un fallo de NLLB en la traduccion de entrada o salida degrada la respuesta final.
- El rendimiento en lenguas distintas del azerbaiyano no esta evaluado en la informacion disponible.
- Riesgo de alucinacion heredado de K2 Horizon 3.7B, no cuantificado en la model card.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia mixta (`mixed-upstream-licenses`): es imprescindible revisar LICENSES.md antes de cualquier uso comercial, ya que las condiciones de los componentes upstream pueden restringirlo.
- El modelo no es un checkpoint estandar de Transformers; requiere el loader propio y el runtime fijado de K2, lo que limita la portabilidad a ecosistemas como vLLM o TGI.
- El autor no garantiza rendimiento state-of-the-art y califica el proyecto como investigacion.
- El checkpoint ocupa 17,3 GB, lo que condiciona el despliegue en entornos con almacenamiento o memoria limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayqin/BabelCore-v0.1
- Licencias: https://huggingface.co/sayqin/BabelCore-v0.1/blob/main/LICENSES.md
- Prueba de humo de integracion: https://huggingface.co/sayqin/BabelCore-v0.1/blob/main/integration_smoke_test.json
- Snapshot parcial de benchmarks: https://huggingface.co/sayqin/BabelCore-v0.1/blob/main/benchmarks/azeval_partial_48.json
- Benchmark AZ-Eval v2.0.1: https://doi.org/10.5281/zenodo.22695092
- Ficha de K2 Horizon 3.7B en Artificial Analysis: https://artificialanalysis.ai/models/k2-horizon-3-7b
- Modelo base K2 Horizon 3.7B GGUF: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Modelo base NLLB-200 1.3B: https://huggingface.co/facebook/nllb-200-1.3B
