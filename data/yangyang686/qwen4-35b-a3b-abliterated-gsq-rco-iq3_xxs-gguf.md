# yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF es una cuantizacion GGUF en precision mixta de 3,25 bits (esquema IQ3_XXS) del modelo Qwen4-35B-A3B en su variante "abliterated", es decir, con las capas de rechazo reducidas mediante tecnicas de abliteration. Lo publica el usuario yangyang686 sobre el modelo base SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF, y anade un motor de inferencia propio llamado Splash, empaquetado junto con los pesos para ejecutarse en Macs con Apple Silicon.

El modelo es un Mixture-of-Experts (MoE) de 35B parametros totales con unos 3B activos por token (de ahi la nomenclatura A3B), lo que permite velocidades de decodificacion propias de un modelo mucho mas pequeno. El repositorio incluye scripts de arranque que descargan los pesos, verifican integridad, descomprimen el motor y levantan un servidor compatible con la API de OpenAI en localhost, con soporte de entrada de imagen y decodificacion especulativa mediante un draft integrado.

Su relevancia practica radica en que ofrece una via llave en mano para ejecutar un modelo MoE de 35B en un Mac de 24 GB de RAM unificada con contexto de hasta 256K, algo que con cuantizaciones convencionales de 4 o 5 bits no cabria con ese margen de memoria. La licencia Apache 2.0 y la compatibilidad con llama.cpp amplian su utilidad fuera del ecosistema Splash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; nombre de modelo Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura comercial indica 35B |
| Parametros activos | ~3B (segun la denominacion A3B) |
| Longitud de contexto | Hasta 256K (configurable con `--max-context`; 60K recomendado con 16,5 GiB de GPU) |
| Tipos de cuantizacion | GGUF IQ3_XXS (3,25 bits), precision mixta GSQ/RCO, imatrix |
| Idiomas soportados | Ingles (en), vietnamita (vi), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture-of-Experts: de los 56,4 mil millones de parametros almacenados, solo alrededor de 3 mil millones se activan por token, lo que reduce el coste computacional por paso de decodificacion. La variante "abliterated" procede de un proceso de abliteration aplicado sobre el modelo base, en el que se identifican y neutralizan direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo responde a un espectro mas amplio de solicitudes sin las negativas tipicas de un modelo alineado.

La cuantizacion emplea el esquema GSQ/RCO en precision mixta con matriz de importancia (imatrix) para asignar bits de forma no uniforme segun la sensibilidad de cada tensor, dando como resultado un IQ3_XXS de 3,25 bits que ocupa unos 29 GB en disco. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 256K tokens).
- Razonamiento con modo "thinking" configurable (niveles como "high") y trazas de razonamiento internas.
- Generacion de codigo en varios lenguajes (se mencionan ejemplos en Python y HTML) y tareas de matematicas y razonamiento.
- Entrada de imagen (pipeline image-text-to-text); se puede desactivar con `IMAGES=0` para ahorrar memoria.
- Decodificacion especulativa con un draft integrado en el motor Splash, con vocabulario ampliado a 131.072 palabras para mejorar el vietnamita.
- Compatibilidad con la API de OpenAI (`/v1`), lo que permite conectar clientes compatibles.
- Soporte multilingue limitado a ingles, vietnamita y chino.
- Ejecucion en llama.cpp ademas del motor Splash, con la velocidad propia de llama.cpp.
- Sin censura practica en la mayoria de peticiones gracias a la abliteration (con las salvedades de la seccion de limitaciones).

## Casos de uso

- Asistente de programacion local en Mac: el modelo genera codigo (Python, HTML) a velocidades de 196 a 247 tokens por segundo en un M4 Pro, suficiente para autocompletado interactivo y refactorizacion en un IDE sin enviar codigo a la nube.
- Chat privado con documentos largos: con 256K de contexto y cache de prompts en disco (hasta 16 GB), se pueden cargar repositorios completos o contratos extensos y mantener conversaciones de mas de 125.000 tokens con buena fidelidad (el autor reporta 164/273 aciertos a 8 bits frente a 139/273 a 4 bits en una tarea de trazado de funciones).
- Procesamiento de imagenes en local: el soporte image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin salir del equipo, activable o desactivable segun memoria disponible.
- Generacion de contenido en vietnamita o chino: el draft ampliado a 131.072 palabras y el entrenamiento multilingue lo hacen adecuado para redaccion y traduccion en esos idiomas, con velocidades de 82 a 118 tokens por segundo en prosa.
- Razonamiento matematico y analisis tecnico: el modo thinking con nivel alto permite resolver problemas de varias etapas a unos 142-210 tokens por segundo en un M4 Pro, util para revision de calculos o analisis de datos en scripts.
- Despliegue de agentes locales compatibles con OpenAI: al exponer `/v1` en localhost, frameworks de agentes que usan la API de OpenAI pueden apuntar al servidor local para tareas de automatizacion sin coste por token.
- Evaluacion de modelos sin censura en investigacion: la variante abliterated sirve para estudiar comportamientos de modelos alineados frente a no alineados, con la advertencia de que los resultados no son representativos del Qwen4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas internas de velocidad y de calidad en tareas propias:

| Metrica | Valor | Contexto |
|---|---|---|
| Acierto en primera eleccion sobre 3.205 posiciones de codigo | 74,2% (frente a 74,1% de la version anterior) | Version del 30 de diciembre de 2026 |
| Trazado de funciones a 125K tokens, thinking off, 8 bits | 164/273 | Frente a 139/273 con formato nvfp4 de 4 bits |
| Velocidad de lectura de prompts (M4 Max) | +6% a 330 tokens, +7% a 6.000, +9% a 25.000 | Frente a la version anterior |
| Tokens por segundo, codigo HTML (M4 Pro, 16 GPU cores, 24 GB) | 226 (rango 196-247) | Mac frio |
| Tokens por segundo, matematicas y razonamiento | 176 (rango 142-210) | Mac frio |
| Tokens por segundo, prosa en vietnamita o ingles | 97 (rango 82-118) | Mac frio |
| Tokens por segundo, codigo HTML | 139-192 | Mac caliente tras ejecuciones largas |
| Tokens por segundo, razonamiento (M4 Max, 40 GPU cores, 128 GB) | ~300 | Respuestas de 400 tokens con thinking high |
| Lectura de prompt nuevo de 6.000 tokens (M4 Max) | ~1.900 tokens/s | - |
| Atencion en chats largos (125K tokens, 24 preguntas) | 174 -> 185 tokens/s | Mejora de la version del 27 de diciembre |

## Requisitos de hardware

- VRAM/RAM unificada: 24 GB minimo en Apple Silicon; el modelo arranca con 17 GiB de GPU con contexto completo de 256K. Con 16,5 GiB hay que limitar a `--max-context 60K`. La entrada de imagen requiere 17,5 GiB.
- Almacenamiento: unos 35 GB libres en disco mas hasta 16 GB de cache en `~/Library/Caches/Splash-qwen4-turbo`.
- Sistema: macOS 26.4 o posterior en Apple Silicon.
- GPU recomendadas: M4 Pro (16 GPU cores, 24 GB) medido; M4 Max (40 GPU cores, 128 GB) medido. M3, M5 y otros tamanos de memoria no han sido probados segun el autor.
- Despliegue: motor Splash incluido (servidor OpenAI-compatible en `http://127.0.0.1:8000/v1`) o llama.cpp con los mismos ficheros GGUF.
- Latencia y throughput: ver tabla de benchmarks; en un M4 Pro se alcanzan 196-247 tokens/s en codigo y 82-118 en prosa, con penalizacion de aproximadamente un 30-40% en Mac caliente tras ejecuciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF (este) | 56,4B totales, ~3B activos | 256K | Apache 2.0 | GGUF, motor Splash para Apple Silicon | Cuantizacion 3,25 bits, abliterated, multilingue en/vi/zh |
| Qwen4-35B-A3B (original, sin abliterar) | 35B nominales, ~3B activos | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Version alineada; no se dispone de datos comparativos |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 56,4B totales | no disponible | Apache 2.0 | GGUF | Modelo base de esta cuantizacion; misma arquitectura, sin el empaquetado Splash |
| llama.cpp con el mismo GGUF | 56,4B totales | 256K | Apache 2.0 | Multiplataforma | Mismo modelo, velocidad inferior a Splash segun el autor |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina parte de las capas de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danoso; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 3B activos: el autor reporta un 74,2% de acierto en primera eleccion sobre codigo, lo que implica un 25,8% de fallos en esa tarea.
- Idiomas limitados a ingles, vietnamita y chino; el espanol no figura entre los idiomas declarados.
- El contexto de 256K consume 17 GiB de GPU; con menos memoria hay que reducirlo a 60K, y por debajo de 17,5 GiB se pierde la entrada de imagen.
- El rendimiento cae de forma apreciable en Macs calientes tras ejecuciones largas (hasta un 40% en prosa).
- El motor Splash solo ha sido medido en M4 Pro y M4 Max; en M3 y M5 las mejoras de lectura de prompts no se aplican.
- La primera ejecucion tras actualizar el motor tarda 20-40 segundos adicionales por compilacion de codigo GPU.
- El servidor escucha solo en localhost; no esta pensado para exposicion en red sin un proxy delante.
- La cuantizacion de 3,25 bits introduce perdida de calidad frente a precisiones mayores; el autor documenta diferencias de redaccion entre versiones y una caida de fidelidad en chats largos cuando se usa el formato nvfp4 de 4 bits.
- Aunque la licencia declarada es Apache 2.0, el modelo base y la cadena de derivaciones no detallan condiciones adicionales en la informacion disponible; conviene verificar la licencia del Qwen4 original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Script de arranque: https://huggingface.co/yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF/resolve/main/start.sh
- Interfaz local tras arrancar: http://127.0.0.1:8000 (API OpenAI-compatible en http://127.0.0.1:8000/v1)
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
