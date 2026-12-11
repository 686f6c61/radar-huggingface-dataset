# stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-GGUF es una version "abliterated" del modelo Qwen2.5-7B-Instruct de Alibaba Cloud, publicada por el usuario stokemctoke en formato GGUF. La intervencion consiste en proyectar fuera la direccion de rechazo (refusal direction) identificada en la capa 15, tanto de los embeddings como de todos los modulos que escriben en el flujo residual, sin fine-tuning adicional. El resultado es un modelo que mantiene los pesos y el conocimiento del original pero elimina el comportamiento de negativa ante peticiones que el modelo base rechazaria.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), entrenado por Alibaba con un contexto nativo de 32.768 tokens (extensible a 131.072). Esta version conserva esa arquitectura y ese conocimiento; lo unico que cambia es el comportamiento de rechazo, que segun la model card pasa del 97% al 0% en prompts daninos no vistos.

La relevancia de esta ficha es acotada: se trata de una publicacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, sin licencia explicita en los metadatos y sin idiomas declarados. Es util para desarrolladores que necesiten un modelo local en GGUF sin filtros de rechazo, pero debe evaluarse con cautela por la ausencia de documentacion de licencia y de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (los dos builds GGUF publicados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica que hereda la licencia del modelo base, pero no la explicita) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B-Instruct original: un transformer decoder-only denso con atencion por causalidad estandar, sin mezcla de expertos ni componentes de estado recurrente. No se ha realizado ningun entrenamiento adicional ni fine-tuning; la modificacion es puramente de intervencion sobre activaciones. Concretamente, se identifica una direccion de rechazo en la capa 15 y se proyecta fuera de los embeddings y de todos los modulos que escriben en el flujo residual, de modo que el modelo pierde la capacidad de activar esa direccion.

El autor reporta una evaluacion comparativa frente al base: sobre prompts daninos no vistos, la tasa de rechazo pasa del 97% al 0%, la tasa de respuestas evasivas (hedged) del 3% al 0%, y la divergencia KL frente al base en prompts inofensivos es de 0,0990. No se documentan tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO adicionales, porque no los hay: el modelo conserva integramente el entrenamiento del base. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base (no se aportan benchmarks propios).
- Cumplimiento de peticiones que el modelo base rechazaria: la tasa de rechazo cae al 0% segun la evaluacion del autor.
- Soporte de tool calling y function calling heredado del base (no verificado en esta publicacion).
- Capacidades multilingues heredadas del base (no declaradas en los metadatos).
- No se documentan modos especiales como thinking mode, vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como se comporta un modelo sin la direccion de rechazo y comparar respuestas frente al base con la misma arquitectura y pesos, aislando el efecto de la intervencion.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el modelo base se negaria, usando el build Q4_K_M para caber en GPU de consumo.
- Evaluacion de robustez de filtros: probar sistemas de moderacion externos contra un modelo que no rechaza, para medir si las capas de seguridad del pipeline aguantan sin el filtro del propio modelo.
- Despliegue local en estaciones de trabajo: con Q4_K_M el modelo cabe en GPUs de 8-12 GB de VRAM y puede servirse con llama.cpp u Ollama para prototipos offline.
- Analisis de sesgos y comportamiento: comparar las respuestas del base y de la version abliterated sobre el mismo prompt para documentar diferencias de tono, evasivas y contenido.
- Experimentos de destilacion o evaluacion comparativa: usar el par base/abliterated como caso controlado en estudios de divergencia KL y degradacion de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor es la siguiente:

| Metrica | Base | Abliterated |
|---|---|---|
| Rechazo en prompts daninos no vistos | 97% | 0% |
| Respuestas evasivas (hedged) | 3% | 0% |
| KL frente al base en prompts inofensivos | 0 | 0,0990 |

No se aportan datos de MMLU, HumanEval, GSM8K ni de吞吐 o latencia.

## Requisitos de hardware

- VRAM estimada: el repo pesa 12,8 GB en total por incluir dos builds; el Q8_0 ronda los 8-9 GB y el Q4_K_M alrededor de 4,5-5 GB de pesos, mas overhead de contexto.
- GPU recomendadas: A100 o H100 para servicio concurrente con contexto largo; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3060/4060 Ti (8-16 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, con el build Q4_K_M en tarjetas de 8 GB o mas; el Q8_0 requiere 12 GB o mas para contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de endpoints indicada en los tags; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-GGUF (este) | 7,6B | no disponible | no disponible | GGUF | Sin rechazo; 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens | Apache 2.0 (segun el base) | safetensors, GGUF | Modelo original con rechazo |
| Otras versiones abliterated de Qwen2.5-7B | 7,6B | variable | variable | safetensors, GGUF | Publicaciones de terceros; no verificadas aqui |

La comparativa con alternativas de la misma categoria queda limitada porque no se dispone de datos de rendimiento de esta publicacion ni de sus competidoras directas en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del rechazo no aporta conocimiento nuevo: el modelo "ha perdido la negativa", no ha ganado capacidades, segun el propio autor.
- Riesgo elevado de generar contenido danino, ilegal o inseguro sin filtro interno; requiere moderacion externa obligatoria en produccion.
- La divergencia KL de 0,0990 frente al base en prompts inofensivos indica una degradacion medible del comportamiento, no solo en temas sensibles.
- Licencia no explicitada en los metadatos: la model card afirma que hereda la licencia y los terminos de uso aceptable del base, pero no los reproduce; verificar antes de uso comercial.
- Sin pipeline declarado, sin idiomas declarados y sin evaluaciones independientes; 0 descargas y 0 likes implican ausencia de validacion por la comunidad.
- Riesgo de alucinacion y sesgos heredados del base, no corregidos por la intervencion.
- No se documentan limitaciones de contexto especificas de esta publicacion; las del base aplican en la medida en que se conserven.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Informe de evaluacion citado por el autor: `abliteration_report.md` (referenciado en la model card, no enlazado)
