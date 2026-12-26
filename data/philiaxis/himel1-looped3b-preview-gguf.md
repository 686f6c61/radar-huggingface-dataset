# Philiaxis/HIMEL1-looped3B-preview-GGUF

## Resumen
HIMEL1-looped3B-preview-GGUF es una cuantización en formato GGUF de HIMEL1-looped3B-preview, un modelo de generación de texto de aproximadamente 4.170 millones de parámetros publicado por Philiaxis bajo licencia Apache 2.0. Deriva de Nanbeige4.3-3B, del que hereda su peculiar estructura de transformer con bucle, en la que las mismas 22 capas se recorren dos veces por cada token generado. El autor lo distribuye como archivo de 2,78 GB pensado para inferencia local y sin conexión con llama.cpp y como fichero de modelo del cliente HIMEL Agent.

La relevancia de este artefacto es práctica más que de investigación: es una versión preliminar (el tag `preview` lo indica) que añade a los pesos cuantizados metadatos específicos para controlar cuándo el modelo termina su fase de razonamiento, una función que solo interpreta HIMEL Agent y que no tiene efecto en otros runners. El modelo base reconoce inglés, chino y japonés y está orientado exclusivamente a texto.

Conviene tratarlo como material experimental en fase muy temprana: el repositorio acumula cero descargas y cero valoraciones en el momento de redactar esta ficha, sólo se ha probado en macOS con una versión concreta de llama.cpp (b11982) y el propio autor advierte de que no cuenta con el respaldo de Nanbeige LLM Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer): las mismas 22 capas se ejecutan en dos pasadas; las etiquetas think se gestionan mediante coeficientes en metadatos |
| Parametros totales | 4.169.800.704 (según metadatos del Hub para los pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con precisión mixta de 4 y 8 bits |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, compatible con llama.cpp y endpoints |

## Arquitectura y entrenamiento
El modelo es una conversión a GGUF de Nanbeige4.3-3B, un transformer de 4.170 millones de parámetros cuyo rasgo diferencial es el reciclado de capas: los tokens atraviesan dos veces el mismo bloque de 22 capas, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros almacenados. Philiaxis documenta dos modificaciones respecto al modelo base: la conversión a GGUF con cuantización mixta de 4 y 8 bits, y la inserción en los metadatos del fichero de coeficientes para ajustar el momento en que el modelo termina de producir etiquetas think. La arquitectura de dos pasadas sobre las mismas 22 capas proviene íntegramente del modelo original.

No se han publicado datos sobre el corpus de entrenamiento, el número de tokens empleados, la composición del dataset ni si se aplicaron fases de ajuste con RLHF o DPO, más allá de la mención genérica en el tag `conversational` y del origen en Nanbeige. Tampoco se detallan innovaciones de inferencia adicionales más allá del bucle de capas y los coeficientes de corte de razonamiento.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`) en inglés, chino y japonés.
- Fase de razonamiento explícita mediante etiquetas think, con un mecanismo de control de su duración basado en coeficientes guardados en metadatos.
- Inferencia local sin conexión una vez descargado el fichero de 2,78 GB.
- Uso como endpoint compatible (`endpoints_compatible`) y dentro de llama.cpp.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado en la información disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles; el modelo es solo de texto.
- Integración nativa con el cliente HIMEL Agent, que sí aprovecha los coeficientes de corte de razonamiento.

## Casos de uso
- Cliente de escritorio sin conexión con HIMEL Agent: el fichero está pensado específicamente para esta aplicación, de modo que su uso más directo es ofrecer razonamiento conversacional local en Mac sin llamadas a la nube.
- Asistente multilingüe inglés/chino/japonés en red local: para equipos con documentación y atención en esos tres idiomas, un modelo de 2,78 GB puede ejecutarse en portátiles sin GPU dedicada.
- Prototipado de agentes Conversacionales con control de razonamiento: los coeficientes en metadatos permiten acortar o alargar la cadena de pensamiento dentro de HIMEL Agent, útil para experimentos de coste/precisión.
- Evaluación de arquitecturas con bucle de capas: investigadores que quieran comparar un transformer de 22 capas ejecutadas dos veces frente a configuraciones equivalentes en profundidad nominal pueden desplegarlo con llama.cpp y analizar latencia y calidad.
- Generación de texto en entornos con presupuesto de memoria muy reducido: la cuantización mixta 4/8 bits y el formato GGUF permiten CPU o GPU modesta, adecuado para demostraciones en Raspberry Pi o portátiles antiguos, con expectativas de calidad moderadas.
- Base para ajuste fino ligero en nichos concretos: al ser Apache 2.0, se puede partir del modelo cuantizado o de su origen Nanbeige4.3-3B para LoRA sobre conversaciones internas en inglés o japonés.
- Flujos de datos sensibles que no pueden salir del equipo: todas las solicitudes se atienden offline, lo que encaja en análisis de texto confidencial en macOS sin conexión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor confirma únicamente que el fichero funciona con llama.cpp b11982 y recomienda temperature 0.6, top-k 20 y top-p 0.95. Advierte además de que las medidas publicadas en la página de la versión MLX no corresponden a este fichero GGUF.

## Requisitos de hardware
- VRAM estimada: el peso en disco es de 2,78 GB por la cuantización mixta de 4/8 bits, de modo que en inferencia conviene reservar unos 3,5-4 GB de memoria total entre pesos y caché KV; la longitud de contexto no está publicada, por lo que la cifra de caché es orientativa.
- GPU recomendadas: funciona en CPU y en Apple Silicon con llama.cpp; para GPU dedicadas, cualquier tarjeta con 6 GB o más de VRAM cubre el modelo con contexto moderado (RTX 3060, RTX 4060). A100 y H100 no tienen sentido en términos de coste/rendimiento para un modelo de 4,17B.
- ¿Cabe en GPU de consumo? Sí, en GPUs de 6 GB o superiores; en GPUs de 4 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (b11982 verificado), servidor compatible con endpoints, Ollama si se adapta el fichero GGUF, y HIMEL Agent como cliente principal; en Mac existe una variante MLX separada.
- Latencia y throughput: no disponibles. Solo se indica que la prueba se realizó en Mac; iPhone e iPad no se han verificado en dispositivo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| HIMEL1-looped3B-preview-GGUF | 4,17 B | Transformer con bucle (2 pasadas de 22 capas) | No disponible | en, zh, ja | Apache 2.0 | Preview, 0 descargas |
| Nanbeige4.3-3B | No disponible en la información; el nombre sugiere ~3 B | Transformer con bucle (origen de la arquitectura) | No disponible | No disponible | No disponible | Modelo base completo |
| HIMEL1-looped3B-preview (MLX) | 4,17 B | Transformer con bucle | No disponible | en, zh, ja | Apache 2.0 | Variante para MLX en Mac |

No se dispone de referencias a otros modelos comparables en la información suministrada; los dos únicos artefactos relacionados son el modelo base y la versión MLX del propio HIMEL1.

## Limitaciones y advertencias
- Estado preliminar: es un `preview` con 0 descargas y 0 valoraciones; no hay garantía de estabilidad ni de soporte continuado.
- Solo probado en Mac con llama.cpp b11982; los dispositivos iOS reales no se han verificado, pese a que la aplicación está orientada a ese ecosistema.
- El ajuste de cuándo termina la fase de razonamiento depende de HIMEL Agent; en otros runners las etiquetas think se comportarán sin ese control.
- Riesgo de alucinación reconocido por el autor; recomienda verificar cualquier dato relevante con otra fuente.
- Solo texto: sin visión, audio ni otras modalidades.
- Idiomas limitados a inglés, chino y japonés declarados; el español no figura entre los idiomas soportados, por lo que la calidad en castellano no está avalada.
- Los resultados publicados para la versión MLX no son trasladables a este fichero GGUF.
- Sin respaldo de Nanbeige LLM Lab, desarrollador del modelo base, pese a derivar de él.
- Licencia Apache 2.0 permite uso comercial, pero conviene comprobar las condiciones de redistribución que herede del modelo base Nanbeige4.3-3B.
- Falta de datos sobre longitud de contexto, benchmarks y ajuste conversacional específico dificulta su uso en producción sin validación previa.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/Philiaxis/HIMEL1-looped3B-preview-GGUF
- Variante MLX para Mac: https://huggingface.co/Philiaxis/HIMEL1-looped3B-preview
- Cliente HIMEL Agent: https://himel.philiaxis.com
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión concreta del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/1839e48bbb22c1991b1b7ff53122a26d981fc82d
