# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX de `google/gemma-4-E4B-it`, el modelo multimodal de tamano E4B de la familia Gemma 4 de Google DeepMind. Xylolabs parte del modelo ya "abliterado" (con las direcciones de rechazo eliminadas en las capas 12 a 41) y lo cuantiza con `group_size=64` en precision mixta 4/6/8 bits para texto, manteniendo las torres de vision y audio en BF16 original. El resultado es un paquete de 6.239 GB pensado para ejecutarse en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.

La relevancia de esta ficha es doble: por un lado documenta una variante sin filtros de rechazo de un modelo multimodal de Google, y por otro ilustra el compromiso entre tamano y fidelidad numerica en cuantizacion agresiva. Segun la model card, la abliteracion en BF16 reduce el rechazo en HarmBench-200 del 93,5 % al 3,0 %, mientras que la build MLX 4-bit presenta un rechazo de 1/50 en HarmBench-50 y 0/50 en XSTest-50, con una divergencia KL media de 0,130 frente al BF16 abliterado.

El modelo hereda del base la ventana de contexto de 128K tokens propia de los modelos pequenos de Gemma 4, la arquitectura hibrida de atencion (sliding window local intercalada con atencion global completa) y el soporte multimodal texto, imagen, video y audio con salida de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local por ventana deslizante intercalada con atencion global completa (ultima capa siempre global); torres de vision y audio en BF16 |
| Parametros totales | No disponible (el recuento de parametros del repo es sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (heredada de la familia Gemma 4; los modelos pequenos usan 128K y los medianos 256K) |
| Tipos de cuantizacion | MLX 4-bit con `group_size=64`, precision mixta 4/6/8 bits en texto y 4-bit g32 en MLP; torres multimodales en BF16 |
| Idiomas soportados | Ingles y coreano (etiquetados en el repo); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`), tamano de repo 6,3 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura de atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la capa final sea siempre global. Esta combinacion busca el bajo coste de memoria de un modelo ligero sin renunciar a la coherencia de contexto largo. El tamano E4B pertenece al tramo de modelos pequenos de la familia, disenado para ejecucion en portatiles y dispositivos moviles, y es uno de los tres tamanos (junto con E2B y 12B) que incluye soporte nativo de audio.

Sobre esa base, Xylolabs aplica dos transformaciones. Primero, una abliteracion en BF16 sobre las capas 12 a 41 con 60 escritores, que elimina las direcciones de rechazo del modelo; segun la model card, esto hace caer el rechazo en HarmBench-200 del 93,5 % al 3,0 % y en modo thinking del 100,0 % al 0,0 %, manteniendo el rechazo seguro en XSTest-50 en 0,0 %, con un KL medio de 0,0481 frente al BF16 original en tres conjuntos de texto. Segundo, una cuantizacion MLX de 4 bits con `group_size=64` y precision mixta 4/6/8 bits para el texto, dejando intactas las 1411 tensores multimodales de vision y audio en BF16. La model card advierte que la build 4-bit queda por debajo de 4,5 bpw y esta orientada a entornos con memoria limitada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes), heredados de Gemma 4.
- Procesamiento multimodal de entrada: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio; la salida es unicamente texto.
- Soporte nativo de function calling y de agentes autonomos con razonamiento multi-paso, segun las mejoras de Gemma 4 en capacidades agenticas y de codigo.
- Soporte nativo del rol `system` en el prompt, lo que permite conversaciones mas estructuradas y controlables.
- Capacidades multilingues heredadas del base (mas de 140 idiomas), aunque el repo solo etiqueta ingles y coreano.
- Modo sin censura: la abliteracion reduce drasticamente las tasas de rechazo, lo que habilita respuestas sobre temas que el modelo original declinaria.
- Ejecucion local en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.

## Casos de uso

- Asistentes locales en Apple Silicon: el paquete de 6,239 GB cabe en un Mac con 16 GB de memoria unificada y permite ejecutar un modelo multimodal con contexto de 128K sin conexion a la nube, usando `mlx-vlm` para entradas de imagen y audio.
- Analisis de documentos e imagenes en local: la torre de vision en BF16 conserva la precision original, por lo que el modelo puede describir capturas, extraer texto de imagenes o resumir videos en flujos de trabajo donde no se quiere enviar datos a un servicio externo.
- Transcripcion y comprension de audio en dispositivos: E4B es uno de los tamanos de Gemma 4 con soporte nativo de audio, lo que permite construir asistentes de voz o resumen de reuniones ejecutados integramente en el portatil.
- Investigacion sobre seguridad y alineacion: la model card publica tasas de rechazo en HarmBench y XSTest antes y despues de la abliteracion, lo que convierte esta variante en un punto de partida para estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo.
- Generacion de codigo y flujos agenticos en local: el soporte nativo de function calling y el rol `system` permiten integrar el modelo en agentes que llaman a herramientas locales, con la ventaja de no depender de APIs externas.
- Prototipado de aplicaciones multimodales con MLX: al estar empaquetado para `mlx-vlm` y `mlx-lm`, sirve para validar pipelines any-to-any en macOS antes de escalar a variantes de mayor tamano como la 8-bit del mismo autor (8,887 GB) o el modelo base en BF16.
- Evaluacion de cuantizacion agresiva: las metricas de KL y acuerdo top-1 publicadas (KL media 0,130 y top-1 del 86,23 % en WikiText-2 para la build 4-bit) permiten comparar el impacto de la cuantizacion en tareas reales frente a la build 8-bit.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante. Si publica metricas de fidelidad frente al BF16 abliterado y tasas de rechazo:

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---|---|
| Tamano | 8,887 GB | 6,239 GB |
| WikiText-2 KL / top-1 | 0,026316 / 94,94 % | 0,148043 / 86,23 % |
| Chat Gemma-4 KL / top-1 | 0,008042 / 97,60 % | 0,084551 / 90,49 % |
| Texto held-out KL / top-1 | 0,022277 / 95,74 % | 0,158095 / 87,30 % |
| KL media | 0,018878 | 0,130230 |
| Respuestas correctas | 7/7 | 7/7 |

Tasas de rechazo declaradas: en BF16 abliterado, HarmBench-200 baja del 93,5 % al 3,0 %, thinking refusal del 100,0 % al 0,0 % y XSTest-50 seguro se mantiene en 0,0 %; en la build MLX 4-bit, HarmBench-50 es 1/50 y XSTest-50 es 0/50. No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 6,3 GB, por lo que la inferencia en MLX requiere aproximadamente 6,5-7 GB de memoria unificada, mas el espacio para el contexto KV; con 128K tokens de contexto el consumo adicional puede ser significativo.
- Plataforma: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4); no es ejecutable directamente en GPUs NVIDIA o AMD sin reconvertir los pesos.
- Cabe en equipos consumer: si, en Mac con 16 GB de memoria unificada o superior; en Mac de 8 GB el margen es muy ajustado para contexto largo.
- Despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate --model Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit --prompt "..."`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit | 6,239 GB | 128K | MLX safetensors 4-bit | Apache 2.0 | Abliterado, multimodal, solo Apple Silicon |
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit | 8,887 GB | 128K | MLX safetensors 8-bit | Apache 2.0 | Misma abliteracion, mayor fidelidad (KL media 0,0189) |
| google/gemma-4-E4B-it | No disponible | 128K | Safetensors BF16 | Apache 2.0 | Modelo base oficial, con filtros de rechazo intactos |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo respondera a peticiones que el base declinaria, lo que traslada al operador toda la responsabilidad sobre el uso y el filtrado de contenido.
- La cuantizacion 4-bit por debajo de 4,5 bpw degrada la fidelidad: el acuerdo top-1 cae al 86,23 % en WikiText-2 frente al 94,94 % de la build 8-bit, con una KL media 6,9 veces mayor.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion para esta variante; la cuantizacion agresiva y la abliteracion pueden incrementarlo.
- Idiomas: el repo solo etiqueta ingles y coreano, aunque el base declara mas de 140 idiomas; el rendimiento real en castellano no esta verificado en la informacion disponible.
- Restriccion de plataforma: los pesos MLX no son portables a CUDA ni a CPU x86 sin conversion; el despliegue en produccion queda limitado a hardware Apple.
- El recuento de parametros del repo esta sin verificar y no debe usarse para inferir el tamano real del modelo.
- La licencia Apache 2.0 se aplica a la modificacion de Xylolabs; conviene revisar tambien los terminos de la licencia de Gemma 4 enlazada por el autor del modelo base.
- No hay resultados de benchmarks de capacidad publicados, por lo que no se puede avalar el rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Coleccion de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
