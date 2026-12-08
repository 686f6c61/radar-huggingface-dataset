# richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code-GGUF

## Resumen

Qwen2.5-Coder-7B-Instruct-heretic1x-code-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code, una variante "abliterated" (sin censura, tambien etiquetada como "heretic" y "uncensored") del Qwen2.5-Coder-7B-Instruct de Alibaba. El autor de la publicacion es richardyoung, que distribuye los pesos cuantizados para su uso con llama.cpp y Ollama, con foco declarado en investigacion ("research"). El modelo parte de la arquitectura transformer densa de Qwen2.5-Coder y conserva sus 7.615.616.512 parametros.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion GGUF practica de un modelo de codigo de 7B, y por otro advierte de que se trata de un derivado modificado para eliminar los mecanismos de rechazo del modelo original, lo que tiene implicaciones directas en seguridad, sesgos y adecuacion para produccion. La licencia declarada es Apache 2.0, pero el acceso al repositorio esta restringido (gated) y exige aceptar condiciones en Hugging Face.

La informacion disponible en la ficha de Hugging Face es limitada: no se detallan composicion del dataset de la variante heretic, hiperparametros de cuantizacion por archivo ni resultados de evaluacion. Los datos que se ofrecen a continuacion proceden de los metadatos del repositorio y de las caracteristicas conocidas del modelo base Qwen2.5-Coder-7B-Instruct; cuando un dato no esta confirmado se indica explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder soporta 32.768 tokens nativos, ampliables; confirmar en la model card del derivado) |
| Tipos de cuantizacion | GGUF (multiples niveles habituales en llama.cpp; los archivos concretos no se detallan en la informacion proporcionada); se menciona el uso de imatrix |
| Idiomas soportados | en (segun metadatos); el modelo base es multilingue, pero el derivado solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp / Ollama); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings de tipo rotary (RoPE). Sobre esa base, el autor ha aplicado una tecnica de "abliteration" (etiquetas heretic y uncensored) cuyo objetivo es reducir o eliminar las respuestas de rechazo del modelo alineado original; la informacion proporcionada no detalla el metodo exacto, el volumen de datos usado en ese proceso ni si hubo ajuste fino adicional o intervencion directa sobre pesos.

La cuantizacion a GGUF se ha realizado con llama.cpp y, segun las etiquetas, empleando matrices de importancia (imatrix) para mejorar la calidad de los niveles bajos de cuantizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset de codigo, ni si la variante heretic incluyo RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo: el modelo base Qwen2.5-Coder esta especializado en generacion, completado y explicacion de codigo en multiples lenguajes de programacion.
- Razonamiento y matematicas: capacidades heredadas del modelo base, orientadas a tareas de programacion y resolucion de problemas.
- Conversacion multi-turno: formato instruct con plantilla de chat de Qwen2.5.
- Tool calling / function calling: el modelo base Qwen2.5-Coder-Instruct soporta llamadas a funciones; el derivado no lo documenta explicitamente en la informacion proporcionada.
- Modo "sin censura": el ajuste heretic/abliterated busca reducir rechazos, lo que puede aumentar la obediencia a peticiones que el modelo original declinaria.
- Capacidades multilingues: el modelo base es multilingue, pero el derivado declara unicamente ingles en sus metadatos.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia la tasa de rechazo y la calidad de respuesta tras aplicar abliteration sobre un modelo de codigo alineado, comparando con el original.
- Generacion de codigo en entornos controlados: uso en pipelines internos de generacion de snippets y tests donde se acepta un modelo sin filtros y se revisa manualmente la salida.
- Autocompletado y asistencia en editores: integracion via Ollama o llama.cpp en IDE para sugerencias de codigo, con contexto limitado al tamano de ventana que soporte la cuantizacion.
- Analisis de codigo y explicacion de fragmentos: resumir funciones, generar documentacion o traducir entre lenguajes en tareas de mantenimiento.
- Experimentacion con cuantizaciones GGUF: evaluar la perdida de calidad entre niveles de cuantizacion e imatrix sobre un modelo de 7B en hardware de consumo.
- Red teaming y evaluacion de riesgos: generar respuestas potencialmente inseguras en un entorno aislado para calibrar filtros y clasificadores de salida.
- Prototipado rapido en local: desplegar un asistente de codigo en una estacion de trabajo sin GPU de datacenter, dado el tamano de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 7,6 B en GGUF ocupa aproximadamente 4-5 GB en cuantizacion Q4, 6-7 GB en Q5 y 8-9 GB en Q8; los tamanos exactos por archivo no se detallan en la informacion proporcionada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso en consumo; A100 o H100 para despliegues concurrentes de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas segun el nivel de cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code-GGUF | 7,6 B | no disponible | apache-2.0 | GGUF, acceso gated | Variante abliterated, solo ingles declarado |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6 B | 32.768 tokens (ampliable) | apache-2.0 | safetensors y GGUF, abierto | Modelo alineado de referencia |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (2,4 B activos, MoE) | 128.000 tokens | licencia propia con restricciones | abierto | Mayor contexto y capacidad, requiere mas VRAM |
| CodeLlama-7B-Instruct | 7 B | 16.384 tokens | llama2 con restricciones | abierto | Alternativa clasica, menor rendimiento en codigo moderno |

## Limitaciones y advertencias

- El ajuste heretic/abliterated elimina o reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, codigo malicioso o instrucciones peligrosas; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar APIs, funciones o dependencias inexistentes; en codigo esto se traduce en errores de compilacion o vulnerabilidades.
- Idiomas: los metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se confirma en la informacion proporcionada la ventana efectiva tras la cuantizacion; verificar antes de usos con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y el modelo base y sus derivados pueden arrastrar condiciones adicionales; revisar terminos antes de desplegar.
- Ausencia de benchmarks: no hay datos publicados de calidad tras la abliteration ni de la perdida por cuantizacion, por lo que la evaluacion debe hacerse in situ.
- Trazabilidad limitada: el repositorio no documenta el proceso de modificacion, lo que dificulta auditar que se ha cambiado respecto al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code-GGUF
- Modelo base del derivado: https://huggingface.co/richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code
- Modelo original Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Referencia arXiv citada en los tags (arxiv:2612.06691): https://arxiv.org/abs/2612.06691
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
