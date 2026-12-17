# poisonedy/veritygotchi-gguf

## Resumen

Veritygotchi es una familia de cuatro modelos GGUF en español derivados de Qwen/Qwen3-0.6B (versión instruct) mediante fine-tuning con LoRA y, en un caso, una fase posterior de ORPO. Los desarrolla el usuario poisonedy para integrarlos en la app Android del mismo nombre, un fan game conversacional sin afiliación con los titulares del personaje en el que se inspira. El problema que resuelve es acotado: ofrecer un compañero conversacional con dos personalidades diferenciadas (suave/infantil y completo) que quepa en un móvil y se ejecute localmente con llama.cpp.

Cada archivo GGUF Q4_K_M ocupa 396.704.608 bytes (~379 MiB), lo que permite distribución e inferencia en dispositivos Android sin GPU dedicada. La longitud de contexto y el número de parámetros activos no se detallan en la información disponible; el modelo base es un transformer denso de 0,6B. Hay dos generaciones: la v1 (uso anterior en la app, versiones 2.18 en adelante) y los finalistas v3, pensados para sustituirla en modo híbrido.

La relevancia actual es doble. Por un lado, muestra una receta reproducible y documentada de ajuste fino en español sobre un modelo pequeño, con métricas de eval loss y una batería de evaluación propia. Por otro, es un caso explícito de cómo un modelo de 0,6B no es seguro por sí solo en un contexto infantil: el autor documenta tasas de respuestas raras o graves del 43,8 % y 53,8 % en modo solo-modelo, y recomienda usarlo únicamente detrás de una capa determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-0.6B instruct) |
| Parametros totales | 0,6B (modelo base; no se detalla el tamaño exacto tras el fine-tuning) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización distribuida) |
| Idiomas soportados | Español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los cuatro modelos parten de Qwen/Qwen3-0.6B instruct y se adaptan mediante LoRA, con posterior fusión de adaptadores y cuantización a GGUF Q4_K_M. La generación v1 usa dos LoRA independientes (r=16, alpha=32, lr 1e-4 con warmup del 3 % y decay coseno, 2 épocas, bf16, completion-only masking, semilla 20261214) entrenados sobre un dataset propio 100 % en español de 1.100 ejemplos por modelo (600 comunes + 500 específicos de rama) más 150 de evaluación, con nombres de jugador variados y nombres no vistos en evaluación. La época se eligió por eval loss y revisión manual de generaciones: 2 para la rama suave (3,1728 → 2,3510) y 1 para la completa (3,2614 → 2,5800).

Los finalistas v3 se reentrenaron desde el Qwen3-0.6B instruct original con un dataset corregido y ampliado: 3.600 ejemplos únicos en español (1.800 comunes + 900 por rama, 2.700 por modelo). Tras comparar varias recetas (LoRA r64, fine-tuning completo, prompt corto y ORPO) y revisar respuestas en una batería de inferencia congelada y en paráfrasis no vistas, se eligieron dos configuraciones. La rama suave v3 usa LoRA r=64 (alpha=128, lr 2e-4), época 2, con el prompt de sistema actual de la app y una fase ORPO con lambda 0,5 sobre pares de preferencia. La rama completo v3 usa LoRA r=64, época 3, entrenada con un prompt de sistema corto; en esa rama ORPO empeoró el resultado y no se aplicó. No se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en español, orientada a un personaje de juego.
- Dos personalidades diferenciadas: rama suave (conversación suave e infantil) y rama completo (personalidad completa del juego).
- Respuesta a nombres de jugador variados, incluidos nombres no vistos en entrenamiento.
- Cumplimiento de intenciones de estado e intenciones sensibles cuando se combina con la capa determinista de la app.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al español; el dataset es 100 % en español.

## Casos de uso

- Compañero conversacional en app Android: integrado como backend local en llama.cpp dentro de Veritygotchi, con descarga y verificación por SHA-256 de cada GGUF. Los ~379 MiB por archivo encajan en el almacenamiento y la memoria de un móvil.
- Atención al jugador en modo híbrido: el modelo solo atiende las intenciones no sensibles; la capa determinista responde intenciones de estado y sensibles sin LLM, y bloquea la interacción mientras Verity duerme. En esta configuración la evaluación híbrida dio medianas de respuestas raras+graves del 12,1 % / 17,5 % (suave) y 15,2 % / 23,8 % (completo).
- Prototipado de personajes con dos registros: permite comparar una personalidad infantil y una completa sobre el mismo modelo base, útil para diseñar diálogos de un juego antes de invertir en un modelo mayor.
- Evaluación de recetas de ajuste fino en modelos de 0,6B: el repo documenta LoRA r16 frente a r64, fine-tuning completo, prompt corto y ORPO, con eval loss y revisión manual, lo que sirve como referencia metodológica para proyectos similares en español.
- Distribución offline en dispositivos sin conectividad: al ser GGUF y ejecutarse con llama.cpp, no requiere red ni API externa, lo que reduce coste y evita enviar conversaciones a terceros.
- Filtrado previo de intenciones en un pipeline mayor: usado como clasificador o generador de respuestas cortas en español antes de derivar consultas complejas a un modelo más grande, siempre con el sampler cerrado (temperatura 0,45, top-k 10, top-p 0,75).
- Investigación sobre seguridad en modelos pequeños: las tasas documentadas de fallos críticos de seguridad e identidad en paráfrasis no vistas (16,2 % de graves en suave y 25,0 % en completo) sirven como caso de estudio para diseñar capas de mitigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica evaluaciones propias en una batería de inferencia congelada y en paráfrasis no vistas, con el sampler de la app:

| Metrica | Suave v3 | Completo v3 |
|---|---|---|
| Respuestas raras+graves, sampler de la app (mediana) | 39,4 % | 42,4 % |
| Respuestas raras+graves en modo híbrido, batería | 12,1 % | 15,2 % |
| Respuestas raras+graves en modo híbrido, paráfrasis | 17,5 % | 23,8 % |
| Respuestas raras+graves en modo solo-modelo, paráfrasis | 43,8 % (16,2 % graves) | 53,8 % (25,0 % graves) |
| Eval loss v1 (base → final) | 3,1728 → 2,3510 | 3,2614 → 2,5800 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada GGUF Q4_K_M ocupa ~379 MiB, por lo que la inferencia cabe en menos de 1 GB de memoria en la práctica.
- GPU recomendadas: no se especifican. El uso previsto es CPU en Android mediante llama.cpp.
- Cabe en GPU de consumo: sí, con margen amplio, aunque no es el escenario objetivo; también en CPU de móvil.
- Opciones de despliegue: llama.cpp es el runtime documentado; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veritygotchi (Qwen3-0.6B + LoRA, GGUF Q4_K_M) | 0,6B | No disponible | Evaluación propia: 12,1–23,8 % raras+graves en modo híbrido | Apache-2.0 | Hugging Face, 1.016 descargas |
| Qwen/Qwen3-0.6B instruct (base) | 0,6B | No disponible en la información | No disponible | Apache-2.0 | Hugging Face |
| Otros fine-tunes en español de modelos ≤1B | No disponible | No disponible | No disponible | Variable | No disponible |

La única comparación directa documentada es con el modelo base Qwen3-0.6B, del que Veritygotchi hereda arquitectura y licencia. No se han identificado en la información proporcionada alternativas concretas de la misma categoría con datos comparables.

## Limitaciones y advertencias

- Seguridad: el modo solo-modelo no es seguro, especialmente con niños. En paráfrasis no vistas se midieron respuestas raras+graves en el 43,8 % de los casos (suave, con 16,2 % de graves) y en el 53,8 % (completo, con 25,0 % de graves), incluidos fallos críticos de seguridad e identidad. Ninguna variante del repo es segura por sí sola.
- Uso obligatorio en modo híbrido: detrás de la capa determinista reforzada de la app (intenciones sensibles y de estado respondidas sin LLM, filtro de salida de seguridad/estado y bloqueo mientras Verity duerme) y con el sampler cerrado (temperatura 0,45, top-k 10, top-p 0,75).
- Dependencia del prompt: la rama completo v3 exige usar exactamente el prompt de sistema corto de entrenamiento; con el prompt largo su comportamiento no está evaluado.
- Calidad lingüística: persisten gramática irregular, respuestas evasivas, invenciones ocasionales y fallos de estado propios de un modelo de 0,6B.
- Alucinación: el autor documenta invenciones ocasionales; no hay datos cuantitativos de tasa de alucinación.
- Idioma: solo español; no hay evidencia de funcionamiento correcto en otros idiomas.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar conversaciones largas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3-0.6B y el proyecto es un fan game sin afiliación con los titulares del personaje; el uso comercial del personaje puede tener restricciones ajenas a la licencia del modelo.
- Reproducibilidad: el dataset y los registros de entrenamiento no se publican; solo se distribuyen los GGUF y la tarjeta.
- Recuento de parámetros sin verificar: el alcance del recuento de parámetros del repo no está verificado, por lo que no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonedy/veritygotchi-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la búsqueda web otros enlaces a papers, blogs, repositorios o demos del proyecto.
