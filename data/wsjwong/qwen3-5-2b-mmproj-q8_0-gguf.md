# wsjwong/Qwen3.5-2B-mmproj-Q8_0-GGUF

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un proyector visual (mmproj) cuantizado para Qwen3.5-2B, el modelo multimodal de la familia Qwen 3.5 desarrollado por Alibaba. El proyector es el componente que traduce las representaciones de imagen a un espacio que el modelo de texto puede procesar, y es imprescindible para habilitar las capacidades de vision en llama.cpp. El autor, wsjwong, lo publica como una alternativa cuantizada a los ficheros F16/BF16 que distribuyen los repositorios oficiales.

La aportacion concreta es el ahorro de espacio: el mmproj pasa de 667 MB en F16 a 362 MB en Q8_0, una reduccion de aproximadamente el 46 % que resulta relevante cuando el modelo se empaqueta dentro de una aplicacion movil. El autor lo usa en No Wifi AI, una app de chat offline para iPhone. El repositorio pesa 0,4 GB y acumula 292 descargas desde su publicacion en noviembre de 2026.

Conviene subrayar que este artefacto no es usable de forma autonoma: requiere un fichero GGUF del modelo de texto Qwen3.5-2B (por ejemplo el Q4_K_M de unsloth) y una version de llama.cpp que soporte el flag `--mmproj`. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector visual (mmproj) para Qwen3.5-2B; el modelo de texto subyacente es un transformer de la familia Qwen 3.5 |
| Parametros totales | 331.416.576 (dato de safetensors del modelo base; el mmproj Q8_0 ocupa 362 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (este repositorio); el modelo base se distribuye en Q4_K_M y otras variantes GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `mmproj-Qwen3.5-2B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el proyector multimodal de Qwen3.5-2B, no el modelo completo. El mmproj es la pieza que conecta el codificador de imagen con el decodificador de texto: transforma los embeddings visuales en tokens que el transformer de lenguaje puede consumir. El autor no documenta la arquitectura interna del proyector (tipo de conexion, numero de capas, dimension del espacio latente), por lo que ese detalle queda como no disponible.

El proceso de generacion es una cuantizacion directa, no un reentrenamiento: se parte del `mmproj-F16.gguf` de unsloth/Qwen3.5-2B-GGUF (SHA-256 `7035e9cb…1830c7`) y se aplica `llama-quantize` con el tipo Q8_0 usando la build 12359 de llama.cpp. No hay fine-tuning, RLHF ni datos de entrenamiento propios; el conocimiento visual proviene integramente del modelo base de Alibaba. La innovacion es puramente de empaquetado: reducir el peso del proyector sin degradar de forma medible la calidad de la percepcion visual.

## Capacidades

- Descripcion de imagenes en texto natural (image-text-to-text), incluyendo escenas, objetos y personas.
- Lectura de texto en imagenes (OCR) sobre documentos, carteles y menus.
- Respuesta a preguntas visuales de sentido comun y razonamiento espacial basico (evaluado con RealWorldQA).
- Integracion con el pipeline multimodal de llama.cpp mediante `llama-server` y `llama-mtmd-cli`.
- Capacidades de texto heredadas del modelo Qwen3.5-2B subyacente (generacion, razonamiento y codigo), aunque este repositorio no las implementa por si mismo.
- Soporte de modo thinking del modelo base, desactivable en las pruebas del autor.
- No se documentan tool calling, agentes ni soporte de audio en este artefacto.

## Casos de uso

- Aplicaciones moviles de IA offline: empaquetar el mmproj Q8_0 junto a un GGUF Q4_K_M reduce el tamano del bundle en unos 300 MB respecto a F16, lo que facilita la distribucion en App Store. Es el uso real que el autor documenta en No Wifi AI para iPhone.
- Asistencia a personas con discapacidad visual: describir el entorno a partir de la camara del telefono en un dispositivo sin conexion, usando el par modelo de texto + proyector en local.
- Digitalizacion de menus y carteles: extraer platos y precios de fotografias de restaurantes, un escenario que el autor prueba explicitamente con menus de Hong Kong.
- Lectura de documentos y facturas: OCR sobre capturas para extraer campos estructurados en un pipeline local sin enviar imagenes a la nube.
- Moderacion de contenido visual en el borde: clasificar o describir imagenes en un servidor pequeno con llama.cpp antes de decidir si requieren revision humana.
- Prototipado de asistentes multimodales: validar rapidamente una idea de producto con `llama-mtmd-cli` y una sola GPU consumer antes de invertir en modelos mayores.
- Educacion y accesibilidad: generar descripciones alternativas de imagenes para materiales didacticos en entornos con recursos limitados.

## Benchmarks y rendimiento

El autor publica una comparacion directa entre el proyector F16 y el Q8_0, manteniendo fijo el modelo de texto (Qwen3.5-2B Q4_K_M) en llama-server build 12359 sobre Metal (Apple M2 Pro), temperatura 0 y thinking desactivado.

| Benchmark | F16 | Q8_0 |
|---|---|---|
| OCRBench (1.000 items, scoring oficial) | 847 | 847 |
| RealWorldQA (300 de 765, seed 0, exact match) | 182 (60,7 %) | 184 (61,3 %) |
| Tiempo de prompt de imagen en OCRBench | 1.794 s | 1.762 s |

En OCRBench, 137 respuestas cambian de redaccion pero solo 6 alteran la puntuacion (3 en cada direccion). En RealWorldQA difieren 6 respuestas: 1 acierta solo con F16 y 3 solo con Q8_0. El tiempo de procesamiento de imagen es practicamente identico. En la prueba cualitativa con 8 fotos de COCO val2017 y 2 menus, 6 de 10 respuestas son identicas palabra por palabra y el resto difiere en matices; el Q8_0 llega a leer "J.P. Morgan" en una pared donde el F16 no lo hace.

## Requisitos de hardware

- VRAM: el mmproj Q8_0 ocupa 362 MB en disco y una cantidad similar en memoria al cargarse; hay que sumarle el modelo de texto Qwen3.5-2B (unos 1,5 GB en Q4_K_M) y el contexto KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM libre para el conjunto completo; el autor valida en Apple M2 Pro con Metal.
- Cabe en GPU consumer: si, en tarjetas de gama media como RTX 3060, RTX 4060 o superiores, y en telefonos de gama alta con suficiente RAM unificada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `llama-mtmd-cli`); no se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia: aproximadamente 0,5 s por foto de COCO en Metal segun la prueba del autor; el throughput de generacion depende del modelo de texto y del hardware, no del proyector.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B mmproj Q8_0 (este repo) | 331 M (proyector) | no disponible | si | Apache-2.0 | GGUF |
| Qwen3.5-2B mmproj F16 (unsloth) | 331 M (proyector) | no disponible | si | Apache-2.0 | GGUF |
| Qwen3.5-2B (modelo base completo) | 2 B aprox. | no disponible | si | Apache-2.0 | safetensors, GGUF |

La comparacion relevante no es contra otros modelos, sino contra la variante F16 del mismo proyector: el Q8_0 ofrece la misma puntuacion en OCRBench (847) y una diferencia de 2 puntos sobre 300 en RealWorldQA, con la mitad de tamano. Frente al modelo base completo, este repositorio solo aporta la pieza visual. No se dispone de datos para comparar con proyectores de otras familias (LLaVA, InternVL) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un GGUF de Qwen3.5-2B y una build de llama.cpp con soporte mmproj no hace nada.
- La cuantizacion Q8_0 introduce variaciones de redaccion en las respuestas; en las pruebas del autor no degrada la puntuacion global, pero puede alterar lecturas de texto fino (precios, nombres) en casos concretos.
- Riesgo de alucinacion inherente al modelo base: el proyector no corrige errores de percepcion ni de razonamiento del decodificador.
- Idiomas soportados no documentados en este repositorio; las capacidades multilingues dependen del modelo de texto.
- No se documentan sesgos especificos del proyector; los del modelo base Qwen3.5-2B no se detallan en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datasets de evaluacion citados.
- El autor solo valida en Metal (Apple M2 Pro); el rendimiento en CUDA o ROCm no esta medido en la informacion disponible.
- La fecha de creacion (noviembre de 2026) y la version de llama.cpp (build 12359) implican dependencia de una version concreta del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wsjwong/Qwen3.5-2B-mmproj-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de referencia: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- App No Wifi AI: https://apps.apple.com/app/apple-store/id6760148642
- Sitio del autor: https://iphonellm.com/
- Dataset OCRBench: https://huggingface.co/datasets/echo840/OCRBench
- Dataset RealWorldQA: https://huggingface.co/datasets/xai-org/RealworldQA
