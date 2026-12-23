# peelsa/phi-4-reasoning-plus-ablit-GGUF

## Resumen

`peelsa/phi-4-reasoning-plus-ablit-GGUF` es una cuantizacion en formato GGUF del modelo `peelsa/phi-4-reasoning-plus-ablit`, una version del `microsoft/Phi-4-reasoning-plus` a la que el autor ha aplicado una ablacion de rechazo (projection de una direccion de rechazo fuera de los pesos) sin reentrenamiento ni adaptadores. El resultado es un modelo de texto de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) con arquitectura `phi3` y una ventana de contexto de 32.768 tokens, distribuido en un unico archivo Q4_K_M de 9,06 GB.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de razonamiento de ~14,7B en llama.cpp y otros runtimes GGUF con requisitos de memoria moderados, manteniendo la plantilla de chat Phi con secciones think y solution embebida en el archivo. El repositorio tiene 128 descargas y 0 likes, y el modelo se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `phi3` (familia Phi-4, segun el modelo base) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (4,94 bits por peso; `output.weight` en Q6_K, embeddings de tokens en Q4_K) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `phi-4-reasoning-plus-ablit-Q4_K_M.gguf`, 9,06 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `microsoft/Phi-4-reasoning-plus`, un modelo de la familia Phi-4 orientado a razonamiento, y la arquitectura declarada en el GGUF es `phi3`. Segun la model card, el modelo base `peelsa/phi-4-reasoning-plus-ablit` se obtuvo proyectando una direccion de rechazo fuera de los pesos del modelo original, sin entrenamiento, fine-tuning, adaptadores ni codigo adicional. La cuantizacion GGUF Q4_K_M se genero con una importance matrix calculada sobre WikiText-2.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original uso RLHF o DPO. La model card indica que la plantilla de chat (tokens de chat Phi con secciones think y solution) esta embebida en el archivo y se conserva sin modificar respecto al modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento en modo think: la plantilla de chat incluye secciones think y solution, propias de los modelos de razonamiento de la familia Phi-4.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible, aunque es esperable por la familia Phi-4-reasoning-plus; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidad especial: ablacion de rechazo aplicada sobre los pesos del modelo base.

## Casos de uso

- Inferencia local en equipos con GPU de consumo: al estar en GGUF Q4_K_M (9,06 GB) y con arquitectura `phi3`, se puede ejecutar con llama.cpp u Ollama en una RTX 4090 o similar, usando `-ngl 99` para descargar todas las capas a GPU.
- Despliegue en servidor con llama-server: el comando documentado `llama-server -m phi-4-reasoning-plus-ablit-Q4_K_M.gguf -ngl 99 -c 32768` permite exponer una API compatible con endpoints de chat para integrarla en aplicaciones existentes.
- Razonamiento sobre documentos largos: la ventana de 32.768 tokens permite procesar contratos, informes o articulos completos en una sola pasada para resumen o analisis.
- Asistentes conversacionales de proposito general: el formato conversacional y la plantilla Phi embebida facilitan integrarlo en chatbots multi-turno sin configuracion adicional de plantilla.
- Evaluacion de tecnicas de ablacion de rechazo: investigadores interesados en estudiar el efecto de eliminar una direccion de rechazo en los pesos pueden usar este modelo como caso de estudio reproducible (metodo documentado, sin entrenamiento).
- Prototipado de pipelines de generacion de texto en entornos sin acceso a GPUs de datacenter: la cuantizacion Q4_K_M reduce el requisito de VRAM a un rango manejable para hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para Q4_K_M (el archivo pesa 9,06 GB) mas el overhead del contexto de 32.768 tokens, que puede anadir varios GB segun el runtime.
- GPU recomendadas: RTX 4090 (24 GB) o superiores permiten cargar el modelo completo con `-ngl 99` y contexto largo; A100 y H100 tambien son compatibles pero sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para contexto moderado; con 32.768 tokens de contexto completo se recomienda 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y otros runtimes compatibles con GGUF y arquitectura `phi3`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| `peelsa/phi-4-reasoning-plus-ablit-GGUF` | 14,66B | 32.768 | GGUF Q4_K_M | MIT |
| `peelsa/phi-4-reasoning-plus-ablit` | 14,66B | No disponible | Pesos originales (no GGUF) | MIT |
| `microsoft/Phi-4-reasoning-plus` | No disponible en la informacion | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparado (benchmarks) en la informacion proporcionada para contrastar estos modelos.

## Limitaciones y advertencias

- La ablacion de rechazo modifica el comportamiento del modelo respecto al original: puede eliminar negativas a peticiones que el modelo base rechazaria, lo que incrementa el riesgo de generar contenido inapropiado o danino si no se aplican filtros externos.
- No se han publicado benchmarks; no hay evidencia cuantitativa del impacto de la ablacion en calidad, seguridad o alucinacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para este modelo.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue mas alla del ingles sin verificacion.
- Sesgos conocidos: no disponible.
- Licencia MIT: permite uso comercial, pero el autor del modelo base es Microsoft y la model card no detalla condiciones adicionales mas alla de indicar que la licencia MIT es la misma que la del modelo base y la del modelo intermedio.
- El repositorio tiene un uso muy bajo (128 descargas, 0 likes) y no hay validacion de la comunidad; conviene verificar el SHA-256 publicado (`a9f3616197161a0e8d36ace3f203ef6aa7245c52902d60d359c2b19b856cd21a`) antes de usarlo en produccion.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; para tareas sensibles a precision se recomienda evaluar contra el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/peelsa/phi-4-reasoning-plus-ablit-GGUF
- Modelo base intermedio: https://huggingface.co/peelsa/phi-4-reasoning-plus-ablit
- Modelo original: https://huggingface.co/microsoft/Phi-4-reasoning-plus
