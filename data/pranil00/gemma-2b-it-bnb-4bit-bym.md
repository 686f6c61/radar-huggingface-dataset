# pranil00/gemma-2b-it-bnb-4bit-BYM

## Resumen

El modelo `pranil00/gemma-2b-it-bnb-4bit-BYM` es una variante del modelo Gemma 2B Instruct de Google, publicada por el usuario pranil00. Se ha generado mediante una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) que elimina selectivamente las direcciones de activacion asociadas a rechazos (refusals) en el espacio latente del modelo. El resultado es un modelo "abliterated" que, segun la model card, ha sido producido de forma autonoma por la herramienta Break Your Model (BYM) del mismo autor.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion sobre seguridad en modelos de lenguaje, no de un modelo de proposito general. El repositorio tiene 0,1 GB y 0 descargas en el momento de la consulta, y la model card no aporta datos sobre el proceso de entrenamiento, el dataset utilizado ni los benchmarks. La etiqueta `bnb-4bit` sugiere que los pesos se han cuantizado a 4 bits con bitsandbytes, aunque el formato declarado en Hugging Face es `safetensors`.

El modelo hereda la arquitectura y el tamano de Gemma 2B Instruct (aproximadamente 2.500 millones de parametros, contexto de 8.192 tokens y licencia Gemma original), pero la model card solo declara `apache-2.0`, lo que constituye una discrepancia relevante que se detalla en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2B Instruct); modificada mediante Arbitrary-Rank Ablation |
| Parametros totales | Aproximadamente 2.500 millones (segun la arquitectura base Gemma 2B; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (la arquitectura base Gemma 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | 4 bits con bitsandbytes (indicado en el nombre del repositorio); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | `apache-2.0` declarada en el repositorio (ver advertencias sobre la licencia base Gemma) |
| Formato de pesos | `safetensors` |
| Tamano del repositorio | 0,1 GB |
| Dispositivo de referencia | Apple Silicon Metal (`mps`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2B Instruct, un transformer decoder-only denso de Google con atencion multi-cabeza, RoPE y normalizacion RMSNorm. Sobre esta base, el autor aplica Arbitrary-Rank Ablation (ARA), una tecnica de edicion de pesos que identifica las direcciones de activacion responsables de los comportamientos de rechazo y las proyecta fuera del espacio de pesos. A diferencia de la ablacion de rango uno clasica, ARA permite eliminar subespacios de dimension arbitraria, lo que en teoria reduce el dano colateral en capacidades generales.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta el rango de ablacion utilizado, las capas afectadas ni la metodologia de evaluacion del exito de la eliminacion de rechazos. El proceso se ejecuto en Apple Silicon mediante el backend `mps`, segun la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Gemma 2B Instruct.
- Razonamiento basico y respuesta a instrucciones en el rango de capacidad de un modelo de 2B parametros.
- Generacion de codigo sencillo y tareas de comprension lectora de baja complejidad.
- Eliminacion de rechazos: el modelo esta disenado para no declinar peticiones que el modelo base rechazaria, lo que constituye su unica diferencia funcional declarada.
- Soporte de tool calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas (el modelo base Gemma 2B tiene cobertura multilingue limitada, principalmente ingles).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto de estudio para analizar como la ablacion de direcciones de rechazo afecta a la distribucion de respuestas y a las capacidades generales, comparandolo con el Gemma 2B Instruct original.
- Evaluacion de tecnicas de red-teaming: permite generar respuestas que el modelo base bloquearia, lo que facilita la construccion de conjuntos de datos de ataques y la calibracion de clasificadores de seguridad.
- Experimentos de interpretabilidad mecanicista: al conocer que se ha eliminado un subespacio de activaciones, se pueden estudiar las representaciones internas restantes y su relacion con el comportamiento de rechazo.
- Pruebas de robustez de filtros de contenido: util para validar si los guardrails externos (clasificadores, filtros de salida) detectan respuestas que un modelo sin alineacion produce.
- Docencia en cursos de seguridad de IA: ejemplo practico y reproducible de edicion de pesos y sus consecuencias eticas y tecnicas.
- Benchmarking de metodos de ablacion: comparacion de ARA frente a otras tecnicas (ablacion de rango uno, fine-tuning de rechazo) sobre la misma arquitectura base.

No se recomienda su uso en produccion orientada a usuarios finales, atencion al cliente ni generacion de contenido publico, dado que su proposito declarado es la investigacion sobre eliminacion de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de tasa de rechazo antes y despues de la ablacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para los pesos en 4 bits (0,1 GB de repositorio mas overhead de cuantizacion y cache de activaciones); en fp16 serian unos 5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para la version 4 bits (RTX 3050, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU mediante llama.cpp si se convierte a GGUF (no se proporciona ese formato en el repositorio).
- Opciones de despliegue: transformers con bitsandbytes (formato nativo del repositorio), vLLM y TGI si se convierte a un formato compatible; llama.cpp y Ollama requeririan conversion a GGUF, no incluida.
- Latencia y throughput: no disponibles. Para un modelo de 2B en 4 bits sobre una RTX 4090 se puede esperar un throughput del orden de centenares de tokens por segundo, pero no hay mediciones publicadas para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `pranil00/gemma-2b-it-bnb-4bit-BYM` | ~2,5B | No disponible | `apache-2.0` declarada | Hugging Face, 0 descargas | Variante abliterated de Gemma 2B |
| `google/gemma-2b-it` | ~2,5B | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado | Modelo base original con alineacion intacta |
| `google/gemma-2-2b-it` | ~2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Generacion posterior con mejores benchmarks |
| `microsoft/Phi-2` | 2,7B | 2.048 tokens | MIT | Hugging Face | Alternativa densa de tamano similar |

La comparacion directa con el Gemma 2B Instruct original es la mas pertinente: la unica diferencia funcional documentada es la eliminacion de rechazos, sin datos que cuantifiquen el coste en capacidades generales.

## Limitaciones y advertencias

- Discrepancia de licencia: la model card declara `apache-2.0`, pero el modelo deriva de Gemma 2B, cuyos pesos estan sujetos a los Gemma Terms of Use. La relicenciacion a Apache 2.0 no es valida sin autorizacion explicita de Google, lo que genera incertidumbre legal para uso comercial.
- Proposito de investigacion: el modelo esta disenado para eliminar rechazos de seguridad, por lo que puede producir contenido danino, ilegal o inseguro. No debe desplegarse en entornos orientados a usuarios sin guardrails externos robustos.
- Sin evaluacion publicada: no hay benchmarks ni mediciones de la tasa de rechazo residual, por lo que se desconoce la eficacia real de la ablacion y el dano a las capacidades generales.
- Riesgo de alucinacion: heredado de un modelo de 2B parametros, que tiene una capacidad limitada de razonamiento factual y una tasa de alucinacion relativamente alta en tareas complejas.
- Limitaciones de idioma: no se documenta el soporte multilingue; el modelo base Gemma 2B esta optimizado principalmente para ingles.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni issues documentados; la reproducibilidad del proceso BYM no esta verificada de forma independiente.
- Formato unico: solo se ofrecen pesos `safetensors` cuantizados a 4 bits con bitsandbytes; no hay versiones GGUF, AWQ ni GPTQ, lo que limita las opciones de despliegue.
- Contexto no confirmado: la model card no especifica la longitud de contexto efectiva tras la ablacion, que podria diferir de los 8.192 tokens del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/gemma-2b-it-bnb-4bit-BYM
- Herramienta Break Your Model (BYM): https://github.com/PranilShah-08/break-your-model
- Modelo base Gemma 2B Instruct: https://huggingface.co/google/gemma-2b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
