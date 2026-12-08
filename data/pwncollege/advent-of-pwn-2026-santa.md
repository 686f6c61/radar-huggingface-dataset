# pwncollege/advent-of-pwn-2026-santa

## Resumen

Advent of Pwn 2026 Santa es un modelo de lenguaje de tipo conversacional derivado de LiquidAI/LFM2.5-350M-GGUF, publicado por pwn.college como parte del reto CTF "Advent of Pwn 2026". Se trata de un ajuste fino mediante LoRA sobre el checkpoint QAD FP32 de LFM2.5-350M en la revision `657e078c94084481950a2d555a941481f715536b`, cuyo adaptador se fusiono con los pesos base, se convirtio a formato GGUF y se cuantizo a Q4_0. El resultado es un unico fichero `santa.gguf` pensado para ejecutarse de forma autonoma en el contexto del desafio.

El modelo hereda la arquitectura y el tamano del LFM2.5-350M original: 354.483.968 parametros totales, lo que lo situa en la categoria de modelos ultra-ligeros aptos para inferencia en CPU o GPU de consumo. Su proposito no es el uso generalista, sino servir como personaje "Santa Claus" dentro del reto de seguridad ofensiva, de modo que su valor practico fuera de ese contexto es limitado.

Es relevante ahora por dos motivos: primero, porque demuestra el flujo completo de personalizacion de un modelo pequeno (LoRA, merge, conversion a GGUF y cuantizacion) documentado de forma transparente; segundo, porque ilustra el uso de modelos ligeros como componentes de retos CTF y entornos educativos de seguridad. La licencia declarada es `other` con nombre `lfm1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2.5-350M; el autor no la detalla) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unica publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint QAD FP32 de LFM2.5-350M de Liquid AI, en la revision `657e078c94084481950a2d555a941481f715536b`. Sobre el se aplico un ajuste fino con LoRA, se fusiono el adaptador con los pesos base, se convirtio el resultado a GGUF y se cuantizo a Q4_0. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

No se documentan innovaciones tecnicas propias mas alla del pipeline de personalizacion. La arquitectura subyacente corresponde al modelo base LFM2.5-350M, pero el autor no reproduce sus detalles (tipo de atencion, capas, vocabulario) en la ficha. El tag `base_model:quantized:LiquidAI/LFM2.5-350M-GGUF` confirma la relacion de cuantizacion respecto al original.

## Capacidades

- Generacion de texto conversacional en el rol de Santa Claus, segun el proposito declarado del reto.
- Al ser un ajuste fino de un modelo de 350M, conserva las capacidades generales del base, aunque no se documentan explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reto CTF educativo: el modelo actua como personaje "Santa" dentro de Advent of Pwn 2026, donde los participantes interactuan con el para resolver el desafio; su tamano reducido permite desplegarlo localmente sin infraestructura dedicada.
- Demostracion de pipeline de personalizacion: sirve como ejemplo reproducible de LoRA + merge + conversion a GGUF + cuantizacion Q4_0 para quienes quieran adaptar modelos pequenos a un dominio concreto.
- Inferencia en entornos con recursos limitados: con 354M parametros y cuantizacion Q4_0, cabe en CPU y en GPU de consumo, lo que lo hace util para pruebas de concepto offline.
- Generacion de dialogos tematicos: puede emplearse en prototipos de chatbots navidenos o de rol, siempre que se acepte su naturaleza de ajuste especifico y no generalista.
- Material docente sobre seguridad de modelos: permite estudiar como un ajuste fino puede alterar el comportamiento de un modelo base y como auditar sus respuestas.
- Base para experimentos de cuantizacion: al publicarse en Q4_0, es un punto de partida para comparar calidad frente a otras cuantizaciones del mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 354M parametros en Q4_0, el fichero ronda los 0,2 GB (tamano del repo), por lo que la inferencia requiere muy poca memoria, del orden de 1 GB o menos incluyendo overhead.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier modelo actual (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Advent of Pwn 2026 Santa | 354.483.968 | no disponible | lfm1.0 | GGUF Q4_0 | Ajuste LoRA sobre LFM2.5-350M para un CTF |
| LiquidAI/LFM2.5-350M-GGUF | ~350M | no disponible | lfm1.0 | GGUF | Modelo base sin ajuste especifico |
| Modelos de ~350M de proposito general | ~350M | no disponible | variable | safetensors/GGUF | Alternativas genericas; rendimiento no comparable sin datos |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: ajustado para un reto CTF, su comportamiento fuera de ese contexto puede ser erratico o poco util.
- Riesgo de alucinacion elevado por su tamano reducido (354M parametros) y por el ajuste fino acotado.
- Idiomas soportados no documentados; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no disponible; no debe asumirse una ventana amplia.
- Licencia `other` (lfm1.0): es necesario revisar el fichero LICENSE del repo y las condiciones de la licencia LFM1.0 antes de cualquier uso comercial.
- Unica cuantizacion publicada (Q4_0), lo que limita el ajuste fino de calidad frente a velocidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; conviene auditar las respuestas antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pwncollege/advent-of-pwn-2026-santa
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Revision del checkpoint base: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF/tree/657e078c94084481950a2d555a941481f715536b/qad
- Reto Advent of Pwn 2026: https://pwn.college/advent-of-pwn/2026/
