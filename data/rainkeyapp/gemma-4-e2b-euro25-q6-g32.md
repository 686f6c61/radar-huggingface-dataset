# RainKeyApp/gemma-4-e2b-euro25-q6-g32

## Resumen

RainKeyApp/gemma-4-e2b-euro25-q6-g32 es un checkpoint derivado de Gemma 4 E2B Base (Google) publicado por RainKeyApp. Se trata de una version "text-only" y "multimodal-stripped" del modelo base, cuantizada a Q6-g32 en formato MLX y con una poda de vocabulario orientada a "Euro-25", un vocabulario de 179.712 tokens. El modelo esta pensado para ejecucion en dispositivo ("on-device") dentro del stack de RainKey, concretamente para tareas de ensenanza FLEX-T y para generacion multilingue en 25 idiomas bajo el nombre RainWrite.

La relevancia de esta ficha es limitada: se trata de un checkpoint muy especifico, con 18 descargas y sin documentacion tecnica publica sobre arquitectura, datos de entrenamiento o evaluacion. La informacion disponible proviene unicamente de la model card y de los metadatos del repositorio (3,3 GB, libreria MLX, licencia Apache 2.0). Cualquier dato no presente en esa informacion se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4_text`; derivado de Gemma 4 E2B Base) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6-g32 (6 bits, group size 32) en MLX |
| Idiomas soportados | 25 idiomas (denominacion "Euro-25" / RainWrite); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`); tamano del repo 3,3 GB |

## Arquitectura y entrenamiento

La model card indica que el checkpoint deriva de Gemma 4 E2B Base de Google bajo licencia Apache 2.0, y que se ha eliminado la parte multimodal para dejar unicamente el componente de texto (`gemma4_text`). Sobre esa base se aplica una cuantizacion Q6-g32 en MLX (6 bits con group size 32) y una poda de vocabulario a un conjunto de 179.712 tokens denominado "Euro-25". No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste posterior a la cuantizacion.

Tampoco se detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones, mecanismos de decodificacion especulativa o atencion lineal) ni se especifica si la poda de vocabulario se acompano de reentrenamiento de las capas de embedding y de la cabeza de salida. Toda esta informacion queda como no disponible.

## Capacidades

- Generacion de texto en modo solo texto (componente multimodal eliminado).
- Generacion multilingue restringida al conjunto "Euro-25" de 25 idiomas (lista no disponible).
- Uso previsto en tareas de ensenanza FLEX-T segun la model card.
- Uso previsto en generacion de texto RainWrite en 25 idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles (el checkpoint es explicitamente text-only).

## Casos de uso

- Ejecucion local en dispositivos Apple: al estar en formato MLX y cuantizado a 6 bits, el checkpoint esta orientado a inferencia on-device en Mac con chip Apple Silicon mediante el runtime MLX, sin depender de GPU en la nube.
- Ensenanza FLEX-T en la app RainKey: la model card declara explicitamente este uso, de modo que el modelo se emplearia como motor de generacion de contenido didactico dentro de esa aplicacion.
- Generacion multilingue RainWrite: el vocabulario podado a 179.712 tokens y el conjunto "Euro-25" apuntan a generacion de texto en 25 idiomas europeos; el modelo serviria como backend de escritura multilingue en producto.
- Prototipado rapido de pipelines de texto en local: con 3,3 GB de pesos en disco y cuantizacion de 6 bits, es viable cargarlo en un portatil Apple Silicon para pruebas de generacion de texto sin infraestructura adicional.
- Evaluacion de efectos de poda de vocabulario: al ser un checkpoint con vocabulario reducido respecto al base, puede usarse para estudiar el impacto de la poda en calidad y cobertura linguistica frente a Gemma 4 E2B Base.
- Integracion en flujos de inferencia con MLX: el formato safetensors + `mlx` permite cargarlo directamente con la libreria MLX y `mlx-lm` para experimentos de generacion y ajuste ligero en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa 3,3 GB en disco; en MLX con cuantizacion de 6 bits se espera un consumo de memoria del orden de los pesos mas overhead, pero no se proporciona una cifra oficial (no disponible).
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Compatibilidad con GPU consumer: no confirmada para CUDA; el checkpoint esta etiquetado como `mlx`, por lo que no es directamente ejecutable en llama.cpp, vLLM o TGI sin conversion previa.
- Opciones de despliegue: libreria MLX (y, presumiblemente, `mlx-lm`); no se documentan otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RainKeyApp/gemma-4-e2b-euro25-q6-g32 | no disponible | no disponible | Apache 2.0 | MLX safetensors Q6-g32 | Derivado text-only de Gemma 4 E2B Base, vocabulario podado a 179.712 tokens |
| Gemma 4 E2B Base (Google) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base del que deriva; incluye componente multimodal |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Documentacion minima: la model card no aporta arquitectura, contexto, datos de entrenamiento ni evaluacion; no es posible validar calidad ni comportamiento en produccion.
- Vocabulario podado: la reduccion a 179.712 tokens ("Euro-25") puede degradar la cobertura en idiomas fuera de ese conjunto y en dominios con vocabulario especializado.
- Componente multimodal eliminado: no admite entrada de imagen, audio ni video.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de generacion de texto sin datos de evaluacion, debe asumirse riesgo no cuantificado.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; no obstante, el modelo base es de Google y la model card indica que deriva de Gemma 4 Base bajo Apache 2.0, por lo que conviene verificar las condiciones aplicables al modelo original.
- Formato MLX: no es portable a entornos CUDA sin conversion; el despliegue en servidores Linux con GPU NVIDIA no esta soportado de forma directa.
- Repositorio con muy baja adopcion (18 descargas, 0 likes) y sin pipeline declarado; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/gemma-4-e2b-euro25-q6-g32
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
