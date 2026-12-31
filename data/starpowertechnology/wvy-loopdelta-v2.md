# StarpowerTechnology/WVY-LoopDelta-v2

## Resumen

WVY-LoopDelta v2 es un transformer "looped" (con capas reutilizadas en bucle) de 10,53 millones de parámetros desarrollado por StarpowerTechnology y entrenado íntegramente desde cero sobre una CPU Xeon de 8 núcleos. Su propósito no es la generación de texto abierta, sino actuar como capa de control para un motor de escenas 3D: tras una petición en lenguaje natural, el modelo selecciona un elemento real de la librería Three.js propia del autor (vehículos, objetos, islas, escenas) y emite una combinación estructurada de color, material, cielo, cámara y velocidad que un runtime fijo aplica en vivo. Además mantiene conversación general y explícita sus negativas cuando la petición queda fuera de su catálogo.

La arquitectura combina atención lineal con compuertas por chunks de 512 tokens (estado recurrente de tamaño fijo) y atención softmax local con RoPE sobre una ventana también de 512 tokens, alternándose dentro del bucle. El diseño apunta a contextos largos con coste lineal, aunque en esta versión el servidor de chat conserva solo los últimos turnos y el entrenamiento de fase 2 alcanzó escenas completas de hasta 8.192 tokens. El modelo se publica en safetensors float32, habla únicamente inglés y no declara licencia.

Su relevancia radica en ser un ejemplo extremo de modelo especializado y ligero: 10,53 M de parámetros, entrenado y desplegado en CPU, con un esquema de salida restringido que evita la alucinación de elementos inexistentes a cambio de renunciar a generalidad. No es un modelo de propósito general y su uso fuera del ecosistema WVY es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (prelude 1 bloque, core de 2 bloques repetido 4 veces, coda 1 bloque); alterna gated linear attention por chunks y softmax attention local con RoPE |
| Parametros totales | 10.530.828 (10,53 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Diseño objetivo hasta 500.000 tokens; en chat se conservan los últimos turnos; fase 2 entrenada con escenas de hasta 8.192 tokens; chunk de 512 tokens con estado recurrente |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32), librería pytorch |
| Anchura (d_model) | 384 |
| Cabezas de atencion | 6 |
| FFN | SwiGLU, 1024 |
| Normalizacion | RMSNorm |
| Embeddings | Tied input/output |
| Vocabulario | 8.192 tokens, BPE a nivel de byte, con 11 tokens especiales |
| Ventana de atencion local | 512 tokens |
| Bucle | 4 iteraciones (2 con gradiente durante entrenamiento) |
| Tamano del repo | 0,0 GB (metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo es un transformer con pesos compartidos entre iteraciones: un bloque de prelude aplica gated linear attention por chunks (estado recurrente de tamaño constante, memoria por paso fija y tiempo lineal con la longitud), un núcleo de dos bloques se ejecuta cuatro veces alternando atención lineal con compuertas y atención softmax local con RoPE de ventana 512, y una coda final de atención softmax local cierra el cómputo. La generación avanza en chunks de 512 tokens arrastrando el estado recurrente, lo que permite ampliar la ventana nominal sin multiplicar la memoria. Los embeddings están atados y se usa RMSNorm.

El entrenamiento es completamente propio: no hay datos raspados de internet, solo material de StarpowerTechnology (303 películas y vehículos animados, 1.593 objetos sueltos y 173 guías de habilidades extraídas de WVY-World-Art, WVY-World-Vehicles, 3d-Objects, WVY-World-V1 y ThreeJS-Art). La fase 1 comprende un preentrenamiento de contexto largo con secuencias de 2.048 tokens y 5,39 M de tokens en 120 pasos (loss de 9,08 a 4,22), seguido de un ajuste supervisado de 1.500 pasos con mejor loss de validación de 0,1285. La fase 2 se centró en código de escena completa de 4k a 8k tokens durante 40 pasos. Los ejemplos supervisados incluyen reformulaciones de cada petición (jerga, erratas, sinónimos), conversación y negativas honestas, de modo que el modelo aprende a distinguir entre construir, conversar y rechazar. Todo el proceso se ejecutó en una CPU Xeon de 8 núcleos.

## Capacidades

- Generacion de codigo estructurado de escena 3D: emite bloques delimitados por las etiquetas de escena `|scene|` y `|/scene|` con campos ITEM, COLOR, MATERIAL, SKY, CAMERA y SPEED.
- Seleccion de activos reales de la libreria WVY (por ejemplo, `vehicle/blacked-out-suv`), sin inventar piezas inexistentes.
- Edicion incremental de escena: interpreta ordenes de seguimiento del tipo "hazlo de cristal bajo un cielo de atardecer" y modifica solo los campos afectados.
- Robustez ante formulaciones descuidadas: jerga, erratas y orden alterado de los atributos.
- Conversacion general en ingles: saludos, preguntas sobre Three.js y cine, con respuestas en texto delimitadas por etiquetas de respuesta.
- Negativa explicita ante peticiones fuera de catalogo o fuera del dominio 3D, ofreciendo alternativas disponibles.
- Soporte de contexto largo mediante atencion lineal con estado recurrente y chunks de 512 tokens.
- No dispone de tool calling, function calling, capacidades multimodales, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de escenas 3D interactivas en el navegador: el modelo traduce una peticion en lenguaje natural a una seleccion de activo y una configuracion de color, material, cielo, camara y velocidad que un runtime Three.js aplica en vivo, lo que permite prototipar visualizaciones 3D sin que el usuario escriba codigo.
- Edición conversacional de escenas: en una sesion de diseno, cada turno modifica unicamente el atributo solicitado (material, hora del dia, camara) manteniendo el activo en pantalla, lo que reduce la friccion frente a reescribir la escena completa.
- Control por voz o chat de demostraciones artisticas: dado que el modelo interpreta jerga y erratas ("mkae a chrome blacked-out suv at night bro"), encaja en interfaces donde el texto proviene de transcripcion o de usuarios no tecnicos.
- Asistente educativo sobre Three.js y cine: responde preguntas del dominio en texto en lugar de emitir codigo, aprovechable como chatbot de apoyo en talleres de arte 3D.
- Filtrado de peticiones fuera de dominio: la politica de negativa honesta con sugerencia de alternativas sirve como capa de moderacion en un catalogo cerrado de activos, evitando que el usuario reciba escenas fabricadas.
- Despliegue en entornos con CPU exclusivamente: con 10,53 M de parametros en float32 (unos 42 MB de pesos) y decodificacion por chunks con estado recurrente, el modelo puede ejecutarse en servidores sin GPU o en portatiles modestos para demos y pruebas.
- Evaluacion comparativa de arquitecturas looped con atencion lineal: el paquete de entrenamiento y la arquitectura documentada lo convierten en una referencia reproducible para investigar transformers con pesos compartidos a escala pequena.

## Benchmarks y rendimiento

La model card menciona un benchmark propio de 56 prompts con calificacion "Pass" en las muestras mostradas y remite a un Space de chat para consultarlo, pero no publica una tabla de resultados por prompt ni metricas agregadas. Tampoco incluye MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 42 MB para los pesos en float32 (10.530.828 parametros); el estado recurrente y las cachas de atencion local de 512 tokens son despreciables a esta escala.
- GPU recomendadas: no requiere GPU; el autor indica que se entreno y se ejecuta en CPU (Xeon de 8 nucleos). Cualquier GPU consumer (RTX 3060, RTX 4090) sirve sobradamente, pero no aporta ventaja practica.
- Cabe en GPU consumer y en equipos integrados sin GPU dedicada.
- Opciones de despliegue: el modelo se distribuye en formato pytorch/safetensors, por lo que se carga directamente con la libreria de PyTorch; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF impide usarlo con esos runners sin conversion.
- Latencia y throughput: no disponibles; la model card indica generacion token a token sobre el estado recurrente en chunks de 512 tokens, pero no reporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY-LoopDelta v2 | 10,53 M | Hasta 500k en diseno; 8.192 en entrenamiento; 512 por chunk | Transformer looped con atencion lineal y control de escenas 3D | No disponible | Hugging Face (StarpowerTechnology) |
| GPT-2 small | 124 M | 1.024 tokens | Transformer denso, texto en ingles | MIT | Ampliamente disponible |
| Qwen3-0.6B | 0,6 B | 32.768 tokens | Transformer denso multilingue con razonamiento | Apache-2.0 | Ampliamente disponible |
| SmolLM2-135M | 135 M | 8.192 tokens | Transformer denso, texto en ingles | Apache-2.0 | Ampliamente disponible |

La comparativa con modelos de la misma categoria es desfavorable en generalidad: WVY-LoopDelta v2 es un orden de magnitud menor que GPT-2 small o SmolLM2-135M y no compite en tareas abiertas de texto. Su ventaja, si existe, es especifica: un esquema de salida cerrado y validado para una libreria 3D concreta y una arquitectura looped de interes academico. No hay modelos directamente comparables de control de escena Three.js con parametros publicados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso de uso comercial ni de redistribucion en produccion; es imprescindible contactar con el autor antes de integrarlo.
- Dominio extremadamente restringido: solo conoce los 303 filmes y vehiculos, 1.593 objetos y 173 guias de su propio conjunto de datos, y solo dentro de su esquema de campos ITEM, COLOR, MATERIAL, SKY, CAMERA y SPEED.
- Solo ingles: cualquier peticion en otro idioma degradara el rendimiento, y en castellano se espera comportamiento no verificado.
- Contexto efectivo reducido en chat: aunque el diseno apunta a ventanas de hasta 500k tokens, el servidor conserva solo los ultimos turnos y la fase 2 se entreno con escenas de hasta 8.192 tokens, por lo que ventanas muy largas son una promesa no demostrada en esta publicacion.
- Riesgo de alucinacion contenido pero no eliminado: el entrenamiento incluye negativas honestas, pero no hay evaluacion publicada de la tasa de activos inexistentes a escala.
- Sin cuantizaciones publicadas: la ausencia de pesos GGUF o int8 limita el despliegue en runners de CPU optimizados y obliga a inferencia en PyTorch float32.
- Repositorio de pesos sin benchmarks ni cifras de rendimiento verificables; las imagenes de muestra son renders del propio autor y no una evaluacion independiente.
- Riesgo de sesgo derivado de un corpus cerrado y unico: las respuestas reproducen el sesgo estetico y de catalogacion del autor.
- Licencia, formato y dependencias no documentadas para integracion en pipelines ajenos al ecosistema WVY-World-Art.

## Enlaces

- Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-LoopDelta-v2
- Space de demostracion y benchmark: https://huggingface.co/spaces/StarpowerTechnology/WVY-LoopDelta-v2-Chat
- Repositorio WVY-World-Art: https://github.com/StarpowerTechnology/WVY-World-Art
- Space WVY-World-Art: https://huggingface.co/spaces/StarpowerTechnology/WVY-World-Art
- Dataset WVY-World-Vehicles: https://huggingface.co/datasets/StarpowerTechnology/WVY-World-Vehicles
- Dataset 3d-Objects: https://huggingface.co/datasets/StarpowerTechnology/3d-Objects
- Dataset WVY-World-V1 (privado): https://huggingface.co/datasets/StarpowerTechnology/WVY-World-V1
- Dataset ThreeJS-Art (privado): https://huggingface.co/datasets/StarpowerTechnology/ThreeJS-Art
- Paper: no disponible
- Blog tecnico: no disponible
