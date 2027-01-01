# zooai/zen6-gguf

## Resumen

Zen 6 Mini 27B es una distribucion GGUF en formato ternario (`PTQ1_0`, 1,75 bits por peso) del modelo multimodal Zen 6 27B, publicada por Zoo Labs Foundation como edicion de investigacion abierta derivada del maestro canonico `zenlm/zen6-gguf`. El modelo combina un backbone de lenguaje de ~27.000 millones de parametros (los metadatos del Hub registran 1.924.404.480 parametros en el checkpoint) con proyectores de vision opcionales, lo que permite tareas de imagen-a-texto junto con generacion de texto conversacional.

Su propuesta principal es la eficiencia extrema: al almacenar 402 de sus 851 tensores en ternario `PTQ1_0`, el archivo del modelo de lenguaje ocupa 5,95 GB, de modo que el conjunto completo cabe en GPUs de consumo con menos de 8 GB de VRAM cuando se ejecuta con el motor hanzo-engine. Incluye ademas un drafter especulativo DFlash2 en `Q8_0` (2,06 GB) y dos variantes del proyector multimodal (`BF16` de 931 MB y `Q8_0` de 629 MB).

Es relevante ahora porque demuestra que un modelo de ~27B con capacidades multimodales, tool calling y flujos agenticos (MCP) puede desplegarse en hardware de consumo, algo que normalmente exige cuantizaciones de 4 bits o inferiores con perdidas notables o servidores dedicados. La licencia Apache 2.0 facilita su uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + proyector de vision), con drafter especulativo DFlash2 |
| Parametros totales | ~27B (denominacion del modelo); 1.924.404.480 parametros registrados en los metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) para el LM; Q8_0 y BF16 para el proyector de vision; Q8_0 para el drafter especulativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 archivos, 9.563.457.696 bytes en total) |

## Arquitectura y entrenamiento

El checkpoint principal `zen6-27b-PTQ1_0.gguf` (5.946.649.120 bytes) almacena 402 de sus 851 tensores en ternario `PTQ1_0`, mientras que los 353 restantes quedan en FP32 y 96 en BF16, lo que da lugar a una cuantizacion nominal de 1,75 bits por peso. Los runtimes deben soportar `PTQ1_0` de forma nativa; segun la model card, hanzo-engine lo hace en CUDA, ROCm, Metal y CPU SIMD.

Junto al modelo de lenguaje se distribuyen tres componentes auxiliares: un drafter especulativo DFlash2 en `Q8_0` (2.056.415.360 bytes) para decodificacion especulativa, y dos proyectores multimodales, `zen6-27b-mmproj-BF16.gguf` (931.146.048 bytes) y `zen6-27b-mmproj-Q8_0.gguf` (629.247.168 bytes), que habilitan la entrada de imagenes. El modelo deriva del maestro `zenlm/zen6-gguf` mediante un finetune (`base_model_relation: finetune`). No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de atencion.

## Capacidades

- Generacion de texto conversacional multi-turno (`conversational`).
- Comprension de imagenes y generacion de texto a partir de ellas (`image-text-to-text`), mediante los proyectores multimodales opcionales.
- Tool calling y function calling, segun las etiquetas `tool-calling` y `mcp`.
- Flujos agenticos y razonamiento multi-paso, segun la etiqueta `agentic`.
- Integracion con el protocolo MCP (Model Context Protocol).
- Decodificacion especulativa mediante el drafter DFlash2, orientada a reducir la latencia de generacion.
- No se especifican capacidades de codigo, matematicas ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede gestionar dialogos multi-turno directamente en una GPU de consumo, sin depender de APIs externas, gracias a su empaquetado ternario de 5,95 GB para el LM.
- Analisis de documentos escaneados y capturas: con el proyector multimodal (`Q8_0` o `BF16`) se puede extraer texto estructurado de imagenes en pipelines de digitalizacion.
- Agentes con acceso a herramientas: la compatibilidad con tool calling y MCP permite construir agentes que consulten APIs, bases de datos o servicios internos en entornos con requisitos de privacidad, donde no se puede enviar trafico a la nube.
- Investigacion federada y DeAI: la distribucion esta pensada para investigacion colectiva y evolucion federada en zoo.network, lo que la hace adecuada como base para experimentos reproductibles de cuantizacion ternaria.
- Despliegue en estaciones de trabajo con GPU limitada: el requisito de menos de 8 GB de VRAM lo hace viable en portatiles con GPU discreta o en nodos edge, usando `hanzo-engine serve`.
- Evaluacion de cuantizacion extrema: investigadores que comparen la calidad de `PTQ1_0` frente a cuantizaciones de 2, 4 y 8 bits pueden usar este checkpoint como referencia reproducible con digests SHA256 publicados.
- Servidores de inferencia con baja latencia: el drafter especulativo DFlash2 en `Q8_0` esta orientado a incrementar el throughput en escenarios de generacion larga, como resumen de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 8 GB para el modelo de lenguaje en `PTQ1_0`, segun la model card, ejecutado con hanzo-engine. El conjunto completo con drafter y proyector asciende a 9,56 GB en disco, por lo que en memoria sumando todos los componentes se superarian los 8 GB; el proyector `Q8_0` (629 MB) es la opcion mas ligera frente al `BF16` (931 MB).
- GPU recomendadas: no se enumeran modelos especificos en la informacion disponible. El motor soporta CUDA, ROCm, Metal y CPU SIMD.
- GPU de consumo: si, el modelo esta disenado explicitamente para GPUs de consumo con menos de 8 GB de VRAM.
- Opciones de despliegue: hanzo-engine (`hanzo-engine serve -m ./zen6-gguf/zen6-27b-PTQ1_0.gguf --port 36900`). El soporte en otros runtimes GGUF como llama.cpp, Ollama, vLLM o TGI no esta confirmado, ya que exigen soporte nativo de `PTQ1_0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen6-gguf (este) | ~27B (1.924.404.480 en metadatos) | no disponible | PTQ1_0 ternario, 1,75 bpw | Apache 2.0 | HF, GGUF |
| zenlm/zen6 | ~27B | no disponible | NVFP4 / FP8 (NVIDIA) | no disponible | HF |
| zenlm/zen6-mlx | ~27B | no disponible | MLX (Apple Silicon) | no disponible | HF |

Las dos alternativas son ediciones del mismo modelo para plataformas distintas (NVIDIA y Apple Silicon), no modelos independientes. No se dispone de datos de rendimiento comparado ni de modelos de terceros equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria a 1,75 bpw implica una perdida de precision potencialmente significativa frente a las ediciones NVFP4/FP8 o MLX del mismo modelo; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan tasas de error ni evaluaciones de fiabilidad.
- La longitud de contexto e idiomas soportados no estan documentados, lo que impide garantizar el comportamiento en conversaciones largas o en idiomas distintos del ingles.
- Compatibilidad de runtimes restringida: los archivos requieren soporte nativo de `PTQ1_0`; fuera de hanzo-engine el modelo puede no cargar.
- Los parametros registrados en el Hub (1.924.404.480) no coinciden con la denominacion comercial "27B"; conviene verificar el recuento real antes de dimensionar hardware.
- Es una edicion de investigacion de Zoo Labs Foundation derivada de un maestro ajeno; para produccion conviene revisar el archivo NOTICE y fijar una revision concreta (`--revision <full-commit-sha>`) junto con la verificacion SHA256.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen6-gguf
- Modelo base: https://huggingface.co/zenlm/zen6-gguf
- Edicion NVFP4/FP8: https://huggingface.co/zenlm/zen6
- Edicion Apple Silicon MLX: https://huggingface.co/zenlm/zen6-mlx
- Digests SHA256: https://huggingface.co/zenlm/zen6-gguf/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-gguf/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-gguf/raw/main/NOTICE
- Sitio del proyecto: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red comunitaria: https://zoo.network
