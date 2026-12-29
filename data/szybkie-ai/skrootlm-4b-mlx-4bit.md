# szybkie-ai/SkrootLM-4B-MLX-4bit

## Resumen

SkrootLM-4B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo SkrootLM-4B, un fine-tune experimental de Qwen3.5-4B desarrollado por szybkie-ai. El modelo esta disenado para razonar mediante una "notacion compacta" antes de responder, lo que en la practica se traduce en una fase de razonamiento interna (etiquetas think) previa a la generacion de la respuesta final. La cuantizacion a 4 bits reduce el peso del repositorio hasta aproximadamente 3,1 GB, lo que permite ejecutarlo en Apple silicon con unos 3 GB de memoria.

La relevancia de esta ficha radica en que se trata de un fine-tune muy reciente (diciembre de 2026) con cero descargas y cero likes en el momento de redactarla, orientado especificamente al ecosistema MLX de Apple. Requiere mlx-lm 0.31 o superior y una configuracion de muestreo concreta (temperatura 1.0, top-p 0.95, top-k 20 y presence penalty de 1.5) que el autor recomienda activar junto al modo de razonamiento.

Al ser una cuantizacion MLX del modelo base, el interes principal para desarrolladores es disponer de un checkpoint de ~4B con licencia Apache 2.0 ejecutable localmente en Macs con chip Apple, sin necesidad de GPU NVIDIA ni de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivada de Qwen3.5; detalles de capas y mecanismos de atencion no disponibles) |
| Parametros totales | aproximadamente 4B (segun el identificador y el modelo base; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card sugiere `--max-tokens 8192` como referencia de generacion) |
| Tipos de cuantizacion | 4-bit MLX (safetensors cuantizados); no se detallan otros formatos en esta version |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits realizada con la libreria MLX sobre el checkpoint SkrootLM-4B, que a su vez es un fine-tune experimental de Qwen3.5-4B. La arquitectura subyacente corresponde a la familia Qwen3.5, de tipo transformer, aunque la informacion disponible no detalla numero de capas, dimensiones de atencion, mecanismos de atencion lineal o hibridaciones concretas.

El entrenamiento del modelo base SkrootLM-4B se presenta como un fine-tune orientado a razonamiento con una "notacion compacta" previa a la respuesta. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni hiperparametros de ajuste. La innovacion destacable es, por tanto, el propio proceso de ajuste para razonar en forma compacta, junto con la receta de muestreo recomendada por el autor (temperatura 1.0, top-p 0.95, top-k 20 y presence penalty 1.5) para explotar correctamente ese comportamiento. Este repositorio concreto no anade entrenamiento adicional: solo aplica la cuantizacion 4-bit MLX al modelo base ya ajustado.

## Capacidades

- Generacion de texto conversacional en modo chat (`conversational`, `text-generation`).
- Razonamiento previo a la respuesta mediante una notacion compacta (etiquetas think), segun el autor.
- Aritmetica basica y resolución de operaciones, ejemplificada en la model card con "What is 17 * 23?".
- Generacion de codigo: no confirmada explicitamente en la informacion disponible; asumible por herencia de Qwen3.5 pero no documentada en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por el modo de razonamiento, pero no documentado.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente local en Mac con Apple silicon: con ~3 GB de memoria y la libreria MLX, el modelo se puede ejecutar en MacBook o Mac mini para tareas de chat y consultas de razonamiento sin depender de servicios en la nube ni de GPUs dedicadas.
- Prototipado rapido de razonamiento con notacion compacta: el modo think experimental permite investigar hasta que punto una notacion intermedia compacta mejora la precision de respuestas en modelos de ~4B, comparandolo con el base en el playground del autor.
- Calculos y matematicas basicas en linea de comandos: la model card usa como ejemplo "What is 17 * 23?", de modo que encaja en utilidades CLI de calculo rutinario y verificacion de operaciones sencillas.
- Evaluacion comparativa de cuantizacion: al existir el modelo base sin cuantizar y esta version 4-bit MLX, sirve para medir la perdida de calidad por cuantizacion en el ecosistema Apple.
- Aplicaciones offline en entornos con privacidad: al ejecutarse localmente en Apple silicon, puede integrarse en herramientas internas que procesan texto que no debe salir del dispositivo.
- Desarrollo con mlx-lm: el modelo requiere mlx-lm 0.31 o superior, por lo que es util como caso de prueba de integracion de modelos Qwen3.5 cuantizados en pipelines de MLX y en scripts de `mlx_lm.generate`.
- Generacion con parametros de muestreo especificos: para experimentos que necesitan control fino de temperatura, top-p, top-k y presence penalty en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: ~3 GB en Apple silicon segun el autor (coherente con un repositorio de 3,1 GB en 4-bit).
- GPUs recomendadas: Apple silicon (formato MLX); no se indica soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Compatibilidad con consumer GPU: si, en Macs con chip Apple; no se confirma en GPUs consumer de NVIDIA u AMD en esta version.
- Opciones de despliegue: libreria MLX / mlx-lm 0.31 o superior; no se menciona vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SkrootLM-4B-MLX-4bit | ~4B (no verificado) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Fine-tune experimental con razonamiento en notacion compacta |
| SkrootLM-4B (base) | ~4B (no verificado) | no disponible | safetensors | Apache 2.0 | Version sin cuantizar del mismo fine-tune |
| Qwen3.5-4B | ~4B | no disponible | safetensors | Apache 2.0 | Modelo original sobre el que se hace el fine-tune; sin modo de razonamiento compacto documentado |

No se dispone de comparaciones de rendimiento ni de contexto con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo describe como fine-tune experimental; no cuenta con benchmarks publicados ni historial de uso.
- Cero descargas y cero likes en el momento de la ficha: ausencia total de validacion por parte de la comunidad.
- Riesgo de alucinacion: propio de modelos de 4B y agravado por un modo de razonamiento interno no auditable; no hay datos de tasas de error.
- Contexto e idiomas no especificados: no se publican longitud de contexto real ni idiomas soportados, por lo que no se debe asumir cobertura multilingue.
- Receta de muestreo dependiente del runner: el autor fija temperatura 1.0, top-p 0.95, top-k 20 y presence penalty 1.5; no aplicarla puede degradar el comportamiento del modo think.
- Dependencia del ecosistema MLX: requiere mlx-lm 0.31 o superior y Apple silicon; no es directamente ejecutable con vLLM o llama.cpp sin conversion adicional.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es un fine-tune de Qwen3.5-4B, por lo que conviene revisar tambien la licencia y condiciones del modelo original (license_link apunta al fichero LICENSE de Qwen3.5-4B).
- Etiquetas think: el control del modo de razonamiento depende de que el runner las gestione correctamente; algunos runners pueden mezclarlas con la salida final.

## Enlaces

- Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B-MLX-4bit
- Modelo base: https://huggingface.co/szybkie-ai/SkrootLM-4B
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Demo en navegador / comparativa con el base: https://www.szybkie.ai/en/skrootlm/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
