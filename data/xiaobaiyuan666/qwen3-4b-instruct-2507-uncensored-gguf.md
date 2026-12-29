# xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

XBY · Qwen3-4B-Instruct-2507 Uncensored GGUF es una cuantizacion en formato GGUF Q4_K_M de un ajuste "sin censura" derivado de Qwen3-4B-Instruct-2507, publicado por el usuario Xiaobaiyuan666 (XBY) en Hugging Face. El modelo original Qwen3-4B-Instruct-2507 lo desarrolla Alibaba (familia Qwen3) y el ajuste XBY se apoya en una cadena de conversiones: un checkpoint MLX de 8 bits etiquetado como "Uncensored", dequantizado a F16 y posteriormente requantizado a Q4_K_M para su uso en llama.cpp.

En terminos tecnicos, el paquete corresponde a un transformer denso de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) empaquetado en un repositorio de 2,5 GB con un unico archivo GGUF. Su interes practico radica en la ejecucion local en equipos Apple Silicon (el autor reporta pruebas en Apple M5 Max con 128 GiB de RAM) y en GPU de consumo, con velocidades del orden de 80 tokens/s end-to-end y 104 ms hasta el primer token en llama.cpp con backend Metal.

Conviene subrayar una advertencia: el propio autor documenta que la requantizacion en doble paso puede alterar las respuestas y que la etiqueta "Uncensored" es el nombre de la serie, no una garantia de que el modelo responda a cualquier peticion. Los resultados locales publicados son discretos (147 de 576 casos superados y 1 de 9 tareas de reparacion de Python en modo estricto), muy por debajo de lo esperable en el Qwen3-4B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 4096` (4.096 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (requantizado desde MLX 8 bits -> F16 -> Q4_K_M) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3 en su variante Instruct de 2507, un transformer denso de aproximadamente 4,02 mil millones de parametros. No se han publicado en la informacion disponible detalles sobre el numero de capas, dimensiones del modelo, mecanismo de atencion o si emplea innovaciones como decodificacion especulativa o atencion lineal; tales datos corresponderian a la model card del Qwen3-4B-Instruct-2507 original, que no se ha incluido en esta ficha.

El proceso de produccion documentado por XBY es exclusivamente de conversion y cuantizacion, no de entrenamiento adicional: parte del articulo publicado "XBY MLX 8-bit" (a su vez derivado del checkpoint de mlx-community y del Qwen original), lo dequantiza a F16 y lo vuelve a cuantizar a Q4_K_M con llama.cpp. El autor advierte explicitamente que el paso intermedio en F16 conserva el error de la primera cuantizacion y que la segunda puede modificar las respuestas generadas. No se documenta en la informacion proporcionada si existio un ajuste fino o RLHF/DPO para materializar el comportamiento "uncensored", ni que dataset se uso.

## Capacidades

- Generacion de texto conversacional en formato de chat, con estructura compatible con `llama-server --jinja` y endpoints tipo OpenAI.
- Razonamiento opcional controlado por bandera (`--reasoning off`), lo que permite desactivar el modo de pensamiento (las etiquetas think que emplea Qwen3).
- Generacion de codigo: el autor evaluo tareas de reparacion de Python en modo estricto (1 de 9 superadas), lo que indica capacidad funcional pero con margen de mejora.
- Resolucion de problemas generales: el autor reporta 12/12 en un conjunto de "palabras clave de preguntas cotidianas" y 147/576 casos aprobados en su bateria de pruebas.
- Soporte multilingue: no documentado en la informacion disponible; Qwen3 original es multilingue pero esta variante no detalla idiomas.
- Etiqueta "uncensored": nombre de la serie; el autor aclara que las respuestas pueden contener rechazos.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Ejecucion local en portatiles Apple Silicon: el repositorio ofrece un GGUF Q4_K_M de 2,5 GB que cabe en memoria unificada de Macs con 16 GiB o mas; el autor reporta 79,90 tokens/s end-to-end y 104,4 ms hasta primer token en un M5 Max con 128 GiB usando llama.cpp con Metal.
- Despliegue en GPU de consumo para prototipado: al ocupar unos 2,5 GB de pesos en Q4_K_M, el modelo se puede cargar en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 4070) o incluso en iGPU modernas, permitiendo pruebas de chat local sin coste de API.
- Servidor de chat personal con API compatible OpenAI: `llama-server -m ... --host 127.0.0.1 -np 1 --jinja --reasoning off` expone endpoints compatibles que consumen clientes existentes (interfaces tipo Open WebUI, extensiones de editor, scripts propios).
- Generacion de codigo y reparacion de scripts en un flujo de trabajo local: aunque el modelo solo reprodujo 1 de 9 reparaciones estrictas de Python en las pruebas del autor, sirve para asistencia de edicion y snippets que se validen con tests propios; por su tamano es adecuado cuando no se puede enviar codigo a la nube.
- Experimentacion con modelos "sin censura": util para investigadores que quieren comparar comportamientos de rechazo con y sin ajuste, partiendo del Qwen3-4B-Instruct-2507 original como linea base.
- Educacion y demos sin conexion: un unico archivo GGUF facilita talleres sobre cuantizacion (Q4_K_M, Q8, F16) e inferencia local con llama.cpp, mostrando empíricamente el efecto de la doble cuantizacion en las respuestas.

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones locales publicadas por el autor en su model card (llama.cpp Metal, Apple M5 Max, 128 GiB, 2026-12-29):

| Metrica | Resultado |
|---|---|
| Formato (format check) | 4/5 |
| Palabras clave en preguntas cotidianas | 12/12 |
| Reparaciones estrictas de Python | 1/9 |
| Casos aprobados (total) | 147/576 |
| End-to-end (single stream) | 79,90 tokens/s |
| Decode | 86,62 tokens/s |
| Time to first token | 104,4 ms |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas con el Qwen3-4B-Instruct-2507 original.

## Requisitos de hardware

- VRAM estimada: ~2,5 GB para los pesos Q4_K_M; con cache KV a 4.096 tokens y overhead de llama.cpp, el total rondaria los 3-4 GB, no disponible cifra exacta publicada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060, RTX 4070 y superiores; A100/H100 innecesarias por el tamano. Equipos Apple Silicon con Metal: rendimiento reportado en un M5 Max con 128 GiB (79,90 tokens/s).
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas de VRAM; tambien en iGPUs recientes e incluso en Apple Silicon con 16 GiB de memoria unificada.
- Opciones de despliegue: llama.cpp (principal, documentado), `llama-server` con interfaz compatible OpenAI; sirve tambien para entornos tipo Ollama o LM Studio por ser GGUF, aunque no se documenta en la informacion proporcionada; vLLM y TGI no estan verificados para este archivo.
- Latencia y throughput: hasta 104,4 ms hasta el primer token, 79,90 tokens/s end-to-end y 86,62 tokens/s en decodificacion, medidos en Apple M5 Max con llama.cpp Metal, concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (XBY Qwen3-4B-Instruct-2507 Uncensored GGUF) | 4,02 B | No disponible (ejemplo a 4.096) | 147/576 en pruebas locales; 1/9 reparaciones Python | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 original | 4,02 B | No disponible en la informacion | No disponible; referencia del ajuste | Apache 2.0 | Hugging Face (Qwen) |
| xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4,02 B (8 bits) | No disponible | No disponible | Apache 2.0 | MLX, checkpoint intermedio |
| mlx-community/Qwen3-4B-Instruct-2507-8bit | 4,02 B (8 bits) | No disponible | No disponible | Apache 2.0 | MLX, ceckpoint de partida |

No se dispone de comparativas con modelos de otros fabricantes de tamano similar en la informacion proporcionada; los modelos listados son la cadena de derivacion de este mismo archivo.

## Limitaciones y advertencias

- Doble cuantizacion: el autor admite que el checkpoint 8-bit se dequantizo a F16 y se requantizo a Q4_K_M; el error de la primera cuantizacion persiste y la segunda puede alterar respuestas. La calidad final puede ser inferior al Qwen3-4B original en Q4_K_M directo.
- Etiqueta "Uncensored" no fiable: el propio autor aclara que es el nombre de la serie y que el modelo puede rechazar peticiones.
- Rendimiento discreto: 147/576 casos aprobados y 1/9 reparaciones estrictas de Python indican capacidad limitada para tareas de codigo y razonamiento complejos; no debe usarse como modelo de produccion para codigo sin validacion.
- Riesgo de alucinacion: inherente a un modelo de ~4 B parametros; no hay datos publicados de evaluacion de alucinacion.
- Idiomas y contexto: no disponibles en la informacion proporcionada; el ejemplo de despliegue usa 4.096 tokens, menor que el contexto del Qwen3 original.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero el ajuste "Uncensored" puede generar contenido sensible o inapropiado; sin filtros de seguridad adicionales, la responsabilidad de moderacion recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente (creado el 2026-12-29), sin comunidad que valide su calidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Checkpoint MLX 8 bits XBY: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit/tree/f45614f55af70bf01ee9b7ed20fa4ca7dd833049
- Qwen3-4B-Instruct-2507 original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Conversion MLX de mlx-community: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-8bit/tree/0e42af58449718de7931ee04f28191fbe6c43a56
- Catalogo de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Licencia Apache 2.0: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-GGUF/blob/main/LICENSE
- Informe de benchmarks (referenciado en la model card): benchmarks/README.md
- Resultados detallados (referenciado en la model card): benchmarks/results.json
- Registro de construccion (referenciado en la model card): CHANGES.md
- Checksums SHA-256 (referenciado en la model card): SHA256SUMS
