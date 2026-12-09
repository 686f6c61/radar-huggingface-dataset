# weareapexcreators/Nanbeige4.3-3B-LocalAI

## Resumen

Nanbeige4.3-3B-LocalAI es una redistribución en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario weareapexcreators. El modelo original lo desarrolla Nanbeige, y esta versión está pensada para despliegue local con llama.cpp, Ollama y LM Studio. El repositorio incluye cuatro niveles de cuantización (BF16, Q8_0, Q6_K y Q4_K_M) generados con técnicas de cuantización consciente de la sensibilidad, QAD y RL-QAT sobre caché KV cuantizada.

El modelo base tiene 3B parámetros no de embedding (4.169.800.704 parámetros totales según safetensors) y una ventana de contexto de hasta 524.288 tokens (512K). Está orientado a generación de texto, razonamiento y uso como agente, con soporte de modo thinking y tool calling. Los idiomas declarados son inglés y chino.

Su relevancia actual radica en que ofrece un contexto muy largo en un tamaño compacto, empaquetado en GGUF para ejecución en hardware de consumo. La licencia Apache 2.0 facilita el uso comercial, y la disponibilidad en Ollama simplifica la puesta en marcha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (soporte de arquitectura `nanbeige` en llama.cpp; transformer, sin confirmar detalles) |
| Parametros totales | 4.169.800.704 (3B no de embedding) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); el modelo base ofrece además FP8, INT8, INT4 y DFlash2 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que llama.cpp requiere soporte de la arquitectura `nanbeige` (versión >= v0.4.0). No se especifican número de capas, tipo de atención ni si emplea atención lineal u otras innovaciones. El tamaño de 3B parámetros no de embedding y el contexto de 512K son los datos confirmados.

En cuanto al entrenamiento, la model card de esta redistribución no aporta datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. Sí se indica que las cuantizaciones Q6_K y Q4_K_M se generaron con precisión mixta consciente de la sensibilidad y con QAD + Online RL-QAT bajo caché KV cuantizada (q8_0/q5_1 para Q6_K y q5_1/q5_1 para Q4_K_M), mientras que Q8_0 se verificó con caché KV q8_0/q8_0. Por defecto se usa caché KV FP16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking activable mediante `enable_thinking` (True por defecto) y desactivable para modo rápido sin razonamiento.
- Tool calling y function calling, con paso de `tools` y formato `"xml"` recomendado o `"json"`.
- Uso como agente con razonamiento multi-paso, gracias a `preserve_thinking` para conservar trazas de razonamiento entre turnos.
- Contexto largo de hasta 512K tokens, útil para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de caché KV cuantizada para despliegues con memoria restringida.

## Casos de uso

- Agentes de código y automatización de oficina: con `preserve_thinking=True` y tool calling en formato XML, el modelo puede encadenar pasos de razonamiento y llamadas a herramientas en tareas de varios turnos, aprovechando su contexto de 512K para mantener el estado de la tarea.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historiales largos gracias a la ventana de 512K tokens, manteniendo coherencia en diálogos extensos.
- Procesamiento de documentos largos: resumen y extracción de información de contratos, informes o expedientes que superan la ventana típica de otros modelos de 3B, con caché KV cuantizada para reducir memoria.
- Asistente de razonamiento local: en modo thinking con temperatura 0.6 y top_p 0.95, adecuado para tareas analíticas que requieren trazas de razonamiento en equipos de 8-16 GB.
- Despliegue en hardware de consumo: la variante Q4_K_M (2,60 GiB) permite ejecutar el modelo en dispositivos de 8 GB de RAM/VRAM mediante Ollama o llama.cpp, con contexto ampliable usando caché KV q5_1.
- Integración en pipelines de CI/CD y herramientas de desarrollo: al ser GGUF compatible con llama.cpp y LM Studio, puede incorporarse como servicio local de generación de texto o revisión de código en entornos con restricciones de red.
- Prototipado rápido con Ollama: `ollama run nanbeige/Nanbeige4.3-3B:q6_k` permite tener el modelo operativo en minutos para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según el archivo GGUF: BF16 7,77 GiB; Q8_0 4,13 GiB; Q6_K 3,47 GiB; Q4_K_M 2,60 GiB.
- BF16 y Q8_0 requieren al menos 16 GB de RAM/VRAM según la model card.
- Q6_K está recomendado para dispositivos de 8-16 GB; Q4_K_M para dispositivos de 8 GB o ventanas de contexto más largas.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible; el enfoque es despliegue local en hardware de consumo.
- Cabe en GPU de consumo de 8 GB o más con Q4_K_M o Q6_K; para contexto largo conviene activar caché KV cuantizada (q8_0/q5_1).
- Opciones de despliegue: Ollama, llama.cpp (>= v0.4.0 con arquitectura `nanbeige`), LM Studio; también existen formatos FP8, INT8, INT4 y DFlash2 del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparación cuantitativa con alternativas de tamaño similar (por ejemplo, otros modelos de 3B con contexto largo) no está disponible.

| Modelo | Parametros | Contexto | Licencia | Formato local |
|---|---|---|---|---|
| Nanbeige4.3-3B-LocalAI | 4.169.800.704 totales (3B no embedding) | 512K | Apache 2.0 | GGUF (BF16, Q8_0, Q6_K, Q4_K_M) |
| Alternativas de 3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 3B; no se han publicado evaluaciones de fiabilidad.
- No se dispone de información sobre sesgos conocidos del modelo base.
- El contexto de 512K puede degradar la calidad en los extremos de la ventana; conviene validar con casos reales.
- La cuantización Q4_K_M reduce precisión frente a BF16; para tareas sensibles se recomienda Q6_K o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una redistribución de terceros, no oficial de Nanbeige, por lo que conviene verificar la integridad de los pesos.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente.
- Requiere llama.cpp >= v0.4.0 con soporte de la arquitectura `nanbeige`; versiones anteriores no cargarán el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/weareapexcreators/Nanbeige4.3-3B-LocalAI
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Versión FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Versión INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Versión INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Versión DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- GGUF oficial de Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Ollama: https://ollama.com/nanbeige/Nanbeige4.3-3B
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
