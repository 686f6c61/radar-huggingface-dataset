# RPGStudio/rpg-squire-1.2

## Resumen

RPG Squire 1.2 (Оруженосец 1.2) es un experimento local de la organización RPGStudio, no un producto terminado, construido como derivado de IBM Granite 3.1 3B-A800M Base. Se trata de una MoE de pequeño tamaño con unos 0,8 mil millones de parámetros activos por token, orientada a ruso e inglés, que añade a la base un vocabulario de 160 000 tokens rusos, preentrenamiento continuado en ruso, ajuste para mantener el rol de máster de juego de rol y una capa no estándar denominada Engram, una tabla de memoria por n-gramas de tokens (2- y 3-gramas, 2 millones de filas) que el modelo consulta en las capas 2 y 12.

Su relevancia es fundamentalmente experimental: explora cómo una tabla de memoria por n-gramas puede complementar a una MoE pequeña para generar ruso gramatical y fluido manteniendo formato de narrador de partida. El propio autor advierte que la calidad semántica es débil (pierde hechos, confunde nombres y puede producir frases bonitas sin sentido) y que el modelo solo se ejecuta mediante `transformers` con `trust_remote_code=True`, sin soporte para llama.cpp ni GGUF debido al carácter no estándar de la capa Engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de IBM Granite 3.1 3B-A800M Base, con capa adicional Engram (tabla de memoria por n-gramas) en las capas 2 y 12; requiere código personalizado (`granitemoe_engram`) |
| Parametros totales | no disponible |
| Parametros activos | aproximadamente 0,8 mil millones por token (según model card); alcance del recuento de parámetros sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para GGUF/llama.cpp; la model card solo documenta ejecución en `transformers` con `bfloat16` |
| Idiomas soportados | ruso (`ru`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código Python personalizado en el repo) |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 3.1 3B-A800M Base, una arquitectura MoE de Granite 3.1, sobre la que se aplica un ajuste para añadir 160 000 tokens rusos al vocabulario y se realiza preentrenamiento continuado en textos en ruso, seguido de un ajuste específico para mantener el formato de máster de juego de rol. Después se incorpora Engram: una tabla de memoria indexada por 2- y 3-gramas de tokens, con 2 millones de filas, incorporada para que el modelo la lea en las capas 2 y 12. La model card indica que el modelo ya sabe utilizar esta tabla.

La innovación técnica diferencial es la propia capa Engram, de diseño no estándar, lo que obliga a cargar el modelo con código remoto (`trust_remote_code=True`). No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF o DPO, ni técnicas adicionales como decodificación especulativa. La model card menciona que se puede desactivar la emisión de razonamientos añadiendo `[размышления: выкл]` al final del mensaje de sistema.

## Capacidades

- Generación de texto en ruso e inglés, con ruso gramatical y fluido según el autor.
- Mantenimiento del formato de máster de juego de rol, incluido el desarrollo de partidas cortas guiadas.
- Consulta de una tabla de memoria por n-gramas (Engram, 2- y 3-gramas, 2 millones de filas) en las capas 2 y 12.
- Modo de razonamiento desactivable mediante la instrucción `[размышления: выкл]` en el mensaje de sistema.
- Soporte de conversación por roles (user/assistant con plantilla de chat de `transformers`).
- No se documentan capacidades de visión, audio, tool calling, function calling, uso como agente ni matemáticas/código.

## Casos de uso

- Partidas de rol por texto en ruso: el modelo mantiene el rol de máster y el formato narrativo; es adecuado para prototipos y pruebas creativas donde se prioriza la fluidez del ruso sobre la consistencia factual.
- Prototipado de interfaces de chat con personaje: el ejemplo de la model card (un mensaje de usuario pidiendo iniciar una aventura) encaja en pruebas rápidas de integración mediante `transformers`.
- Investigación sobre memorias n-gram a nivel de capa: la combinación Granite MoE + Engram permite estudiar cómo una tabla de memoria por n-gramas afecta a la generación en ruso en capas concretas (2 y 12).
- Evaluación de templates de chat y modos de razonamiento: el interruptor `[размышления: выкл]` permite comparar salidas con y sin modo de razonamiento en un mismo pipeline.
- Generación de trama y diálogo en borradores: útil para producir borradores narrativos en ruso que luego se revisan manualmente, dado que la calidad semántica es débil.
- Docencia y demostraciones sobre arquitecturas MoE con código personalizado: sirve como ejemplo didáctico de carga con `trust_remote_code=True` y ejecución en `bfloat16` en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (9,9 GB) incluye pesos y código, y el número de parámetros totales no está verificado. La model card no ofrece cifras de VRAM.
- GPU recomendadas: no disponible; el ejemplo de ejecución usa `.cuda()` con `torch_dtype="bfloat16"`, lo que apunta a hardware con soporte bfloat16 (no se especifica modelo).
- Cabe en GPU consumer: no confirmado; no hay datos para afirmarlo.
- Opciones de despliegue: únicamente `transformers` con `trust_remote_code=True`. No hay soporte para llama.cpp, GGUF, Ollama, vLLM ni TGI, debido a la capa Engram no estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RPGStudio/rpg-squire-1.2 | ~0,8B activos (según model card; total no verificado) | no disponible | Apache 2.0 | HF, solo `transformers` | Derivado de Granite 3.1 3B-A800M con Engram |
| ibm-granite/granite-3.1-3b-a800m-base | 3B totales, 800M activos | 128K (según ficha oficial de Granite 3.1; no verificado en esta búsqueda) | Apache 2.0 | HF, soportado en transformers, llama.cpp, vLLM | Modelo base del que deriva el anterior |
| Alternativas rusas comparables | no disponible | no disponible | no disponible | no disponible | No se documentan en la información proporcionada |

## Limitaciones y advertencias

- Calidad semántica débil según el propio autor: pierde hechos, confunde nombres y puede producir frases gramaticalmente correctas pero sin sentido.
- El sentido común y el razonamiento en ruso son notablemente peores que en inglés.
- No es un producto terminado, sino un experimento local de RPGStudio; no se recomienda para uso en producción sin evaluación propia.
- La capa Engram es no estándar: no existe soporte para llama.cpp ni GGUF, lo que limita el despliegue a `transformers` en Python.
- No se dispone de datos sobre longitud de contexto, benchmarks, sesgos específicos ni comportamiento en conversaciones multi-turno largas.
- Licencia Apache 2.0, compatible con uso comercial, pero la obra es derivada de IBM Granite 3.1 3B-A800M Base (Copyright IBM Corp., Apache 2.0); deben mantenerse las atribuciones y el `NOTICE` correspondiente.
- El uso de `trust_remote_code=True` implica ejecutar código remoto; conviene auditar los archivos personalizados antes de cargarlo.
- El alcance del recuento de parámetros está sin verificar; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/RPGStudio/rpg-squire-1.2
- Modelo base referenciado en la model card: ibm-granite/granite-3.1-3b-a800m-base (no se proporciona URL en la información disponible)
