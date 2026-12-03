# Parakon/Parakon-Pocket

## Resumen

Parakon Pocket es un modelo de lenguaje especializado en tool calling y function calling, desarrollado por Parakon y publicado en Hugging Face bajo la licencia Parakon Community License. Con 290 millones de parámetros, su propuesta es radicalmente distinta a la de los grandes modelos generalistas: en lugar de competir en conocimiento o razonamiento abierto, se centra en una única tarea crítica para asistentes en dispositivo, que es interpretar una petición en lenguaje natural y traducirla a llamadas de herramientas con argumentos correctos.

El modelo emplea una arquitectura híbrida de tipo Granite MoE Hybrid, distribuida en formato MLX cuantizado a 4 bits, con un peso en disco de 170 MB y un pico de memoria de aproximadamente 207 MB en un Mac con chip M3. Su ventana de contexto es de 2.000 tokens, suficiente para unas 15 herramientas definidas en JSON Schema junto con el historial de conversación inmediato.

La relevancia actual de Parakon Pocket reside en su enfoque on-device: no requiere nube, ni clave de API, ni conexión de red, y alcanza el primer token en 33-46 ms con una velocidad de decodificación de unos 170 tokens por segundo. Está diseñado para ejecutarse íntegramente en un iPhone mediante mlx-swift o en un portátil Apple Silicon, lo que lo convierte en una pieza plausible para asistentes personales con privacidad estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (transformer híbrido con mezcla de expertos, según tag `granitemoehybrid`) |
| Parametros totales | 290.120.704 (290M) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.000 tokens (aproximadamente 15 herramientas por prompt) |
| Tipos de cuantizacion | 4 bits (MLX); no se detallan otras variantes |
| Idiomas soportados | inglés (`en`) |
| Licencia | Parakon Community License (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `granitemoehybrid`, lo que indica una arquitectura híbrida basada en la familia Granite de IBM, combinando capas de atención con componentes de mezcla de expertos. No se especifica en la información disponible el número de expertos, los parámetros activos por token ni la proporción de capas híbridas. El modelo se distribuye ya cuantizado a 4 bits en formato MLX, con un tamaño de repositorio de 0,2 GB.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que Pocket es un derivado modificado de un modelo con licencia Apache-2.0 (referenciado en `LICENSE-APACHE`), pero no identifica el modelo base. Sí se documenta una innovación técnica relevante: el runtime incluido aplica decodificación restringida (constrained decoding) mediante xgrammar, de modo que una llamada solo puede nombrar una herramienta listada y generar argumentos que cumplan su esquema JSON. También se indica que el modelo comprende fechas relativas ("tomorrow", "in 20 minutes") a partir del reloj del dispositivo.

## Capacidades

- Generación de llamadas a herramientas (tool calling) a partir de una lista de herramientas en JSON Schema, con rellenado de argumentos.
- Emisión de múltiples llamadas en una sola respuesta cuando la petición contiene varias acciones.
- Formulación de preguntas de aclaración cuando falta un argumento obligatorio.
- Respuesta breve cuando ninguna herramienta encaja, con especial énfasis en la detección de irrelevancia (no invocar herramientas innecesariamente).
- Comprensión de expresiones temporales relativas basadas en el reloj del dispositivo.
- Decodificación restringida por esquema para garantizar que las llamadas sean válidas respecto a las herramientas declaradas.
- Ejecución on-device en Apple Silicon (MLX) y en iPhone mediante mlx-swift.
- Capacidades multilingües: no disponible; el modelo solo declara inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistentes personales en el móvil: el modelo interpreta órdenes habladas o escritas y las traduce a llamadas de herramientas del sistema (alarmas, mensajes, calendario) sin salir del dispositivo, lo que preserva la privacidad y elimina la latencia de red.
- Automatización de tareas del hogar: con un conjunto de hasta 15 herramientas, puede encadenar acciones como ajustar termostatos, programar luces o enviar notificaciones a partir de peticiones en lenguaje natural.
- Atención al cliente en quioscos o dispositivos empotrados: al funcionar con 170 MB en disco y unos 207 MB en memoria, cabe en hardware de gama baja y puede gestionar flujos de intents acotados con confirmación de acciones sensibles.
- Enrutamiento de intenciones en pipelines de agentes: Pocket puede actuar como primera etapa que clasifica la petición y emite la llamada de herramienta adecuada, derivando las consultas de conocimiento general a un modelo mayor, tal como recomienda la propia model card.
- Integración en aplicaciones iOS nativas: mediante mlx-swift, el mismo archivo de pesos se ejecuta en iPhone, lo que permite asistentes embebidos en apps sin backend ni coste de API.
- Pruebas y evaluación de sistemas de function calling: su licencia permite uso libre en investigación y benchmarking, y su tamaño reducido facilita experimentos reproducibles en portátiles.
- Prototipado rápido de interfaces de voz: con un primer token en 33-46 ms y 170 tokens/s, la respuesta es prácticamente instantánea para interacciones conversacionales de baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Todas las cifras de Pocket se midieron sobre el archivo cuantizado a 4 bits del repositorio; los modelos competidores se ejecutaron en precisión completa con sus plantillas oficiales, a temperatura 0.

BFCL v3, single-turn (3.473 ítems):

| Modelo | Parámetros | BFCL global | Llamadas correctas | Detecta que no hay herramienta adecuada |
|---|---|---|---|---|
| LFM2.5-350M (Liquid AI) | 354M | 66,5 | 59,9 | 77,5 |
| Parakon Pocket | 290M | 63,6 | 58,0 | 79,0 |
| FunctionGemma 270M (Google) | 268M | 49,2 | 34,3 | 70,7 |
| LFM2-350M (Liquid AI) | 354M | 46,4 | 34,8 | 67,8 |

Conjuntos internos de Parakon (peticiones reales, no usadas en entrenamiento):

| Prueba | Parakon Pocket | LFM2.5-350M | FunctionGemma |
|---|---|---|---|
| Peticiones habladas desordenadas | 86,3 | 61,9 | 53,8 |
| Herramientas nunca vistas en entrenamiento | 81,4 | 63,1 | 51,0 |
| Varias peticiones en un mismo mensaje | 43,0 | 25,8 | 5,0 |

El autor señala además una puntuación de 82,2 en BFCL live irrelevance, la más alta de los modelos probados. Los conjuntos internos reflejan el tipo de peticiones para las que se diseñó el modelo, por lo que deben interpretarse como medida de ajuste y no como comparación neutral; BFCL es la referencia imparcial.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 207 MB de pico en un Mac con M3; 170 MB en disco para el archivo de 4 bits.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y posteriores) mediante MLX; ejecución en iPhone a través de mlx-swift.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el formato MLX está orientado a Apple Silicon. No disponible para RTX 4090, A100 o H100 en la información proporcionada.
- Opciones de despliegue: runtime propio incluido (`toolcall_mlx.py`) con `mlx-lm` y `xgrammar`; mlx-swift en iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 33-46 ms; decodificación de aproximadamente 170 tokens/s en M3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v3 | Licencia | Enfoque |
|---|---|---|---|---|---|
| Parakon Pocket | 290M | 2.000 tokens | 63,6 | Parakon Community License | Tool calling on-device, MLX 4 bits |
| LFM2.5-350M (Liquid AI) | 354M | no disponible | 66,5 | no disponible | Modelo pequeño generalista con soporte de herramientas |
| FunctionGemma 270M (Google) | 268M | no disponible | 49,2 | no disponible | Modelo pequeño especializado en function calling |
| LFM2-350M (Liquid AI) | 354M | no disponible | 46,4 | no disponible | Modelo pequeño generalista |

Pocket destaca por su equilibrio entre tamaño, licencia permisiva para organizaciones pequeñas y capacidad de detectar cuándo no procede invocar ninguna herramienta. LFM2.5-350M obtiene mejor puntuación global en BFCL, pero es ligeramente mayor y no se documenta su formato on-device ni su licencia en la información disponible. FunctionGemma y LFM2-350M quedan claramente por debajo en llamadas correctas.

## Limitaciones y advertencias

- Varias peticiones en una misma frase larga es el caso más difícil: el modelo a veces omite una de ellas (43,0 en el conjunto interno correspondiente).
- Es un modelo de acción, no una enciclopedia: las preguntas de conocimiento general deben derivarse a un modelo mayor.
- Solo soporta inglés; no se declara soporte multilingüe.
- Contexto limitado a 2.000 tokens y a unas 15 herramientas por prompt, lo que restringe su uso en entornos con catálogos amplios de herramientas.
- Riesgo de alucinación en argumentos: aunque la decodificación restringida mitiga nombres de herramientas y esquemas inválidos, no garantiza la corrección semántica de los valores generados.
- Deben confirmarse con el usuario las acciones sensibles (pagos, mensajes, borrados) antes de ejecutarlas, según recomienda el propio autor.
- Licencia restrictiva: uso comercial gratuito solo para organizaciones de menos de 100 empleados y menos de 1 millón de dólares de ingresos anuales; las mayores necesitan acuerdo comercial. Prohibida la re-hosting de pesos.
- No se documentan sesgos conocidos ni detalles del dataset de entrenamiento, lo que dificulta evaluar riesgos específicos.
- Dependencia del ecosistema Apple: el formato MLX limita su despliegue fuera de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parakon/Parakon-Pocket
- Sitio del autor: https://parakon.ai
- Licencia del modelo: https://huggingface.co/Parakon/Parakon-Pocket/blob/main/LICENSE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Parakon/Parakon-Pocket/blob/main/LICENSE-APACHE
- Runtime de ejemplo: `toolcall_mlx.py` (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponible
