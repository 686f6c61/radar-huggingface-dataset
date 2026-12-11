# yusufpapurcu/papurcu-Bilge-9B-base-mlx-4bit

## Resumen

Bilge-9B-base es un modelo de lenguaje de aproximadamente 9.000 millones de parametros desarrollado por BILGEM-AI (Turquia). Esta ficha cubre la version cuantizada a 4 bits en formato MLX publicada por el usuario yusufpapurcu bajo el identificador `papurcu-Bilge-9B-base-mlx-4bit`. Se trata de una conversion del modelo base original pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX de Apple, con cuantizacion de precision mixta (dwq) que reduce el peso del repositorio hasta unos 10,8 GB.

El modelo parte de la arquitectura Qwen3, segun las etiquetas del repositorio, y esta orientado a generacion de texto en turco e ingles. Al ser una variante "base" (sin ajuste de instrucciones), su funcion principal es servir como punto de partida para fine-tuning o para tareas de continuacion de texto, no como asistente conversacional listo para usar.

La relevancia de esta ficha es practica: documenta una de las pocas conversiones MLX disponibles de un modelo turco de tamano medio, lo que permite desplegar un LLM de 9B en un Mac con memoria unificada sin depender de CUDA ni de GPUs dedicadas. El acceso esta restringido en Hugging Face y requiere aceptar las condiciones de la licencia bilge-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit con precision mixta (dwq, mixed-precision) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Tamano del repositorio | 10,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, que situa el modelo en la familia de transformers densos de Qwen3. Con 9.031.693.312 parametros totales y sin etiqueta de mezcla de expertos, se asume un transformer denso convencional. No se dispone de datos sobre numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion especificos (por ejemplo, atencion lineal o decodificacion especulativa) en la informacion proporcionada.

Respecto al entrenamiento, no se han facilitado el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. El modelo es una variante "base", lo que sugiere entrenamiento de lenguaje autoregresivo sin ajuste de instrucciones. La version aqui descrita no es el modelo original, sino una cuantizacion a 4 bits realizada con la tecnica dwq (mixed-precision, probablemente data-aware weight quantization) y empaquetada para MLX; esta conversion puede introducir una ligera perdida de calidad respecto al modelo en precision completa.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles.
- Continuacion de texto y modelado de lenguaje (uso como modelo base).
- Punto de partida para fine-tuning supervisado y ajuste de instrucciones.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de cuantizacion 4-bit.
- Capacidades multilingues limitadas a turco e ingles segun los tags.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de agentes.

## Casos de uso

- Fine-tuning para dominio turco: al ser un modelo base de 9B, sirve como inicializacion para ajustar un modelo especializado (legal, sanitario, atencion al cliente) con datos propios en turco, aprovechando que ya ha sido preentrenado en ese idioma.
- Prototipado en Mac: investigadores que trabajan en un Mac con memoria unificada pueden cargar esta version MLX 4-bit (unos 10,8 GB de pesos) y experimentar con generacion de texto sin GPU dedicada.
- Generacion de texto y completado en pipelines: uso como motor de continuacion de texto en aplicaciones donde se necesita un modelo turco de tamano medio y no se requiere ajuste de instrucciones.
- Base para experimentos de cuantizacion: util para comparar la calidad del modelo base en precision completa frente a la version 4-bit dwq en tareas de perplejidad o evaluacion cualitativa.
- Investigacion academica en PLN turco: evaluacion de modelos base en tareas de comprension y generacion, dado el limitado ecosistema de LLMs turcos de este tamano.
- Despliegue local con privacidad: al ejecutarse en local via MLX, permite procesar texto sensible sin enviarlo a servicios en la nube.
- Educacion y docencia: ejemplo practico de cuantizacion y despliegue de LLMs en hardware de consumo para cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en 4-bit ocupan aproximadamente 10,8 GB; con overhead de ejecucion (KV cache, buffers) se recomienda al menos 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (serie M) con MLX; no esta pensado para CUDA.
- Cabe en Mac con 16 GB o mas de memoria unificada (M1/M2/M3/M4); en equipos de 8 GB es probable que no quepa con contexto util.
- Opciones de despliegue: framework MLX (`mlx-lm`) para generacion en macOS. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| papurcu-Bilge-9B-base-mlx-4bit | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors MLX 4-bit |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors (precision completa) |
| Qwen3 (familia, variante ~8-9B) | ~8-9B | no disponible | multilingue | Apache 2.0 (tipico en Qwen) | safetensors, GGUF, MLX |

La comparativa se limita a la relacion con el modelo base original y con la familia Qwen3 de la que deriva la arquitectura. No se dispone de datos de rendimiento para comparar resultados.

## Limitaciones y advertencias

- Modelo base: no esta ajustado para seguir instrucciones; puede producir continuaciones incoherentes o no responder adecuadamente a preguntas directas.
- Acceso restringido: el repositorio es gated y requiere aceptar la licencia bilge-community-1.0 en Hugging Face antes de descargarlo.
- Licencia "other": las condiciones de uso comercial dependen de bilge-community-1.0, que no se detalla en la informacion disponible; conviene revisarla antes de un uso en produccion.
- Cuantizacion 4-bit: la precision mixta dwq puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento o generacion larga.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin ajuste de instrucciones ni RLHF, la mitigacion es menor.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Repositorio con 0 descargas y 0 likes: ecosistema muy limitado, sin validacion comunitaria.
- Dependencia de MLX: no es portable a entornos CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-9B-base-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Framework MLX: https://github.com/ml-explore/mlx
- MLX LM (libreria de inferencia): https://github.com/ml-explore/mlx-lm
