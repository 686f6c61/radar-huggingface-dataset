# SubMaroon/Kitchoon-31B

## Resumen

Kitchoon-31B es un ajuste fino de tipo roleplay y ERP (roleplay erótico) construido sobre el modelo denso Gemma 4 31B, en concreto sobre la variante abliterada `coder3101/gemma-4-31B-it-heretic`. Lo desarrolla el usuario de Hugging Face SubMaroon y su objetivo declarado es conservar la capacidad de razonamiento e instruccion del Gemma original ("keeps Gemma's intelligence") mientras reduce los patrones de estilo característicos del modelo base ("sounding less like Gemma"). Con 31.273.086.512 parámetros reales en safetensors y un repositorio de 62,6 GB, es un modelo denso de gran tamano pensado para inferencia en GPU de gama alta.

El modelo se entrena en dos etapas: primero un SFT con LoRA sobre atención y MLP denso aplicando pérdida GEM y enmascaramiento de "slop" y plantillas en la loss, y después una etapa de FTPO (Final Token Preference Optimization) siguiendo el método Auto-antislop de Sam Paech. La relevancia actual reside en su enfoque técnico para combatir la repetición y el estilo formulaico en modelos de rol, un problema endémico en este tipo de ajustes, con métricas concretas de reducción de repetición reportadas por el autor.

La información disponible sobre el modelo es limitada: se trata de un modelo reciente (publicado en diciembre de 2026), con pocas descargas (54) y sin licencia declarada ni resultados de benchmarks estándar publicados. La model card está íntegramente en inglés y el modelo solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B), multimodal image-text-to-text |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 durante el entrenamiento SFT (contexto nativo del base: no disponible) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Gemma 4, con capacidades multimodales de entrada imagen-texto según el pipeline declarado. El ajuste se realiza en dos etapas sobre el checkpoint base abliterado `coder3101/gemma-4-31B-it-heretic`.

La primera etapa es un SFT con LoRA selectivo: LoRA en `o_proj` y `v_proj` de las capas 20 a 59 (r=32, alpha=64) y LoRA en el MLP denso de las capas 20 a 41 (r=8, alpha=16). Se usa pérdida GEM con beta 0,7, contexto de 8192 tokens, learning rate 2,5e-5 y una época, con bake OV 1.1 / MLP 1.1. Durante el entrenamiento se enmascaran de la loss frases "slop" estándar, n-gramas frecuentes del propio dataset, ciertas construcciones de frase, preguntas de cierre tipo "either-or", el eco de la línea del usuario, la copia de la ficha de personaje y la repetición de respuestas previas del modelo.

La segunda etapa aplica Auto-antislop más FTPO. Se generan datos con 1000 escenas de rol (excluyendo las de evaluación), en dos pasadas (perfilado base y pasada de muestreo con listas de prohibición activas), con temperatura 0,85, min-p 0,05 y hasta 600 tokens nuevos; se prohíben unas 1480 palabras, frases y n-gramas perfilados contra escritura humana. La métrica de repetición baja de 154,5 a 124,7 por 100k caracteres (−19%). Se recogen 5240 eventos de preferencia y se usan 1406 para entrenar. El FTPO usa LoRA en `up_proj` y `down_proj` de las últimas 3 capas (57-59), r=512, alpha=256, learning rate 4,5e-5 con 10% de warmup y decaimiento lineal, batch efectivo 12, 117 pasos (1 época), con margen de preferencia de 2 logits, MSE tether de 0,4 sobre el resto del vocabulario y 0,05 sobre los logits objetivo, bake a fuerza 1.0 con redondeo bf16 estocástico.

## Capacidades

- Generación de texto conversacional orientado a roleplay y ERP, con estilo menos formulaico que el base.
- Roleplay multi-personaje: según las pruebas del autor, el orden de intervención de personajes varía entre generaciones a partir de fuerza 1.0 y los personajes secundarios reciben líneas propias.
- Entrada multimodal imagen-texto (pipeline image-text-to-text declarado).
- Capacidades de instrucción y razonamiento heredadas de Gemma 4 31B (no cuantificadas en la información disponible).
- Reducción de repetición y de patrones "slop": menos solapamiento de trigramas entre generaciones (de 0,097/0,085 en el base a 0,018/0,012 a fuerza 1.0).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo está entrenado específicamente para mantener personajes coherentes en conversaciones multi-turno, con contexto de entrenamiento de 8192 tokens y respuestas largas (recomendado ≥900 tokens), lo que encaja en plataformas de rol por chat.
- Roleplay multi-personaje: gracias a la variación en el orden de intervención y a las líneas propias de personajes secundarios, es adecuado para escenas con varios personajes gestionados por un mismo modelo.
- Escritura creativa asistida con estilo no formulaico: el enmascaramiento de n-gramas y frases "slop" y la etapa FTPO reducen la repetición, útil para generar borradores de ficción que no suenen a plantilla.
- Generación de diálogo para videojuegos narrativos: el modelo puede poblar NPC con respuestas variadas entre partidas, evitando que el jugador vea las mismas frases repetidas (el base repetía líneas completas entre generaciones; el ajustado no).
- Investigación sobre mitigación de repetición y "slop": el pipeline documentado (SFT con pérdida GEM + Auto-antislop + FTPO) sirve como referencia reproducible para estudiar técnicas antirrepetición en modelos de 31B.
- Filtrado y evaluación de datasets de rol: al ser un modelo afinado para estilo conversacional, puede usarse como generador de referencia en la comparación de la calidad estilística de otros ajustes de rol.
- Prototipado de asistentes de ficción interactiva con entrada de imagen: al declarar pipeline image-text-to-text, permite escenarios donde el usuario aporta una imagen y el modelo responde en personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta métricas internas del pipeline de entrenamiento:

| Metrica | Base | Kitchoon-31B (fuerza 1.0) |
|---|---|---|
| Solapamiento de trigramas entre dos swipes (tarjeta 1-on-1) | 0,097 | 0,018 |
| Solapamiento de trigramas entre dos swipes (tarjeta multijugador) | 0,085 | 0,012 |
| Repeticion por 100k caracteres (pipeline Auto-antislop) | 154,5 | 124,7 (−19%) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,5 GB solo para pesos (31,27B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 24 GB con sharding). El repo de 62,6 GB no cabe en una única GPU consumer.
- Cabe en GPU consumer: no en bf16; solo con cuantización agresiva (no se ofrecen pesos GGUF en el repo, por lo que habría que cuantizar manualmente).
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-31B | 31,27B denso | 8192 (entrenamiento) | Roleplay/ERP antislop sobre Gemma 4 31B | no disponible | Hugging Face (54 descargas) |
| coder3101/gemma-4-31B-it-heretic (base) | 31B denso | no disponible | Gemma 4 abliterado | no disponible | Hugging Face |
| Modelos de rol sobre Gemma 3 27B (receta FTPO de referencia) | 27B denso | no disponible | Roleplay con FTPO | no disponible | Hugging Face / paper arXiv:2510.15061 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado como ERP y roleplay, por lo que puede generar contenido sexual explícito; requiere control de acceso y moderación en despliegues públicos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor o asumir la licencia del base Gemma 4 (no verificada aquí).
- Solo inglés declarado: el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado; no hay benchmarks de fidelidad factual.
- Sesgos: no documentados por el autor; al derivar de un base abliterado, pueden aflorar sesgos y contenido sin los filtros de seguridad originales de Gemma.
- Contexto de entrenamiento de 8192 tokens: conversaciones más largas pueden degradar la coherencia aunque el base soporte más contexto.
- Configuración sensible: el autor recomienda temperatura 0,85, min-p 0,05, repetition penalty y DRY desactivados, y respuestas de al menos 900 tokens; desviarse puede aumentar la repetición.
- Repositorio de 62,6 GB: requiere hardware de gama alta; no hay cuantizaciones publicadas.
- Modelo muy reciente y con poca adopción (54 descargas, 6 likes): sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SubMaroon/Kitchoon-31B
- Modelo base: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Paper FTPO / Auto-antislop: https://arxiv.org/abs/2510.15061
- Código Auto-antislop: https://github.com/sam-paech/auto-antislop
- Autor del dataset de rol: https://huggingface.co/Indexnusrefather
