# overbloom/larp-ai

## Resumen

LARP AI es un ajuste fino mediante LoRA del modelo Qwen3-1.7B, desarrollado por el usuario overbloom, orientado a conversacion en italiano con un tono de roleplay y shitposting. No es un asistente: el modelo mantiene una escena inventada, responde con total seguridad incluso cuando se equivoca y nunca explica que es un modelo. Es un experimento ludico, no una herramienta de produccion.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parametros reales segun safetensors) y aplica un adaptador LoRA de rango 16 y alpha 32, con 17,4 millones de parametros entrenables. El entrenamiento se realizo con SFT y QLoRA en nf4 sobre una unica RTX 3060 de 12 GB, con datos sinteticos exclusivamente en italiano y licencia CC0-1.0.

Su relevancia actual es limitada y acotada: sirve como ejemplo de ajuste fino ligero y de bajo coste sobre un modelo pequeno, y como caso de estudio de alineacion deliberadamente ausente. La model card advierte explicitamente de que no esta alineado, no es fiable y puede ser vulgar u ofensivo de forma intencionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.720.574.976 (1,74 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA nf4 durante entrenamiento; GGUF incluido en el repositorio (cuantizacion concreta no disponible) |
| Idiomas soportados | Italiano (entrenamiento estrictamente en italiano); comprension parcial de ingles por herencia del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, 17,4 millones de parametros entrenables) montado sobre Qwen3-1.7B, un transformer denso de la familia Qwen3. El entrenamiento se realizo con SFT y QLoRA en precision nf4 sobre una GPU consumer RTX 3060 de 12 GB, lo que confirma que el ajuste es viable en hardware de gama media.

Los datos de entrenamiento son sinteticos, exclusivamente en italiano y liberados bajo CC0-1.0; fueron generados con modelos Apache-2.0. El objetivo del ajuste no es mejorar capacidades factuales sino forzar un registro conversacional concreto: jerga de WhatsApp italiana, ambientacion contemporanea, ausencia de fantasia por defecto y respuestas seguras incluso cuando son incorrectas. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en italiano con registro coloquial y jerga de WhatsApp.
- Mantenimiento de una escena de roleplay inventada a lo largo de la conversacion.
- Respuestas con tono seguro y asertivo, incluso ante preguntas para las que no tiene respuesta correcta.
- Comprension parcial de ingles por herencia del modelo base, con respuesta en italiano por defecto y cambio a ingles solo si se solicita explicitamente.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el objetivo del modelo).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Incluye scripts `chat.py` y `guard.py` que usan solo la biblioteca estandar de Python y se comunican exclusivamente con `127.0.0.1:11434` (Ollama local), sin llamadas externas.

## Casos de uso

- Prototipado de personajes conversacionales: el modelo mantiene una escena y un registro coloquial italiano, util para probar dialogos de ficcion o bots de entretenimiento antes de invertir en modelos mayores.
- Experimentacion con ajuste fino de bajo coste: sirve como referencia reproducible de un pipeline SFT + QLoRA nf4 sobre una RTX 3060 para quienes quieran replicar el proceso con sus propios datos.
- Demostraciones de comportamiento no alineado: util en docencia o investigacion para ilustrar los riesgos de un modelo que responde con confianza sin base factual.
- Pruebas de filtros de seguridad: el script `guard.py` y el filtro por patrones de `chat.py` permiten evaluar la eficacia (y las carencias) de un filtrado basado en palabras clave frente a parafrasis.
- Chat local sin conexion: al ejecutarse con Ollama sobre GGUF y scripts sin dependencias externas, encaja en entornos aislados o sin red para pruebas internas.
- Generacion de texto informal en italiano para prototipos de interfaz: permite validar flujos de UI conversacional con respuestas realistas en registro coloquial sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1,74 B parametros; en cuantizacion de 4 bits cabe holgadamente en GPUs de 6-8 GB, y en fp16 requiere aproximadamente 3,5 GB solo para pesos mas overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070); el entrenamiento del adaptador se realizo en una RTX 3060 de 12 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: Ollama (soporte documentado con `Modelfile` y GGUF incluido), llama.cpp mediante el GGUF, y PEFT/Transformers para cargar el adaptador LoRA sobre Qwen3-1.7B. vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LARP AI (overbloom) | 1,74 B (LoRA sobre Qwen3-1.7B) | No disponible | Roleplay y shitposting en italiano | Apache-2.0 | Hugging Face, GGUF y Ollama |
| Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha | Asistente general multilingue | Apache-2.0 | Hugging Face, multiples formatos |
| Adaptadores LoRA comunitarios sobre modelos pequenos | Variable | Variable | Roleplay, personajes, estilos | Variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks del modelo.

## Limitaciones y advertencias

- No es un asistente ni esta alineado: puede ser vulgar y ofensivo de forma deliberada.
- Riesgo alto de alucinacion: responde con seguridad a preguntas factuales aunque la respuesta sea incorrecta.
- El filtro por patrones de `chat.py` no es una garantia: erratas, parafrasis y menciones indirectas lo sortean. La model card reconoce que temas como Epstein o las Torres Gemelas no estan protegidos de forma fiable.
- El modo sin filtro (`ollama run larp-ai`) es completamente crudo y no garantiza nada respecto a tragedias reales.
- El modelo se entreno estrictamente en italiano; el cambio a ingles solo funciona bajo peticion explicita y no es fiable como modelo bilingue.
- No apto para informacion seria, atencion al cliente real ni ningun contexto donde la precision importe.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento del modelo hace inviable su uso en produccion responsable; se incluye NOTICE por ser derivado de Qwen3-1.7B.
- Longitud de contexto no documentada: no se debe asumir un contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/overbloom/larp-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del modelo (incluye `chat.py`, `guard.py`, `Modelfile` y carpeta `gguf/`): https://huggingface.co/overbloom/larp-ai/tree/main
