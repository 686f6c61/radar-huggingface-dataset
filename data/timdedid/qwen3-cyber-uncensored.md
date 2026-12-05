# timdedid/qwen3-cyber-UNCENSORED

## Resumen

timdedid/qwen3-cyber-UNCENSORED es una cuantizacion en formato GGUF del modelo Qwen3-1.7B de Alibaba, publicada por el usuario timdedid. Se trata de una variante "abliterated" (sin censura), una tecnica de edicion de pesos que elimina o atenua los mecanismos de rechazo aprendidos durante el alineamiento, de modo que el modelo responde a peticiones que el modelo original declinaria. El modelo base es Qwen3-1.7B, un transformer denso de 2.031.739.904 parametros con ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 mediante YaRN segun la documentacion de Qwen3).

La relevancia de esta publicacion es limitada y muy especifica: se distribuye unicamente en GGUF para su uso con llama.cpp y Ollama, esta pensada para inferencia en CPU o GPU de gama baja, y su proposito declarado es la generacion de texto sin restricciones de contenido. No se documentan datos de entrenamiento adicionales, proceso de abliteration, ni evaluaciones de rendimiento en la model card. El repositorio acumula 148 descargas y ningun "like", lo que sugiere una adopcion marginal.

Para cualquier uso en produccion conviene tener presente que se trata de una modificacion no oficial del modelo original, sin garantias de calidad ni de comportamiento, y que la licencia Apache 2.0 del modelo base no exime al usuario de responsabilidad sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), decodificador causal con atencion por grupos de consultas (GQA) |
| Parametros totales | 2.031.739.904 (2,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-1.7B (no verificado en esta cuantizacion); extension a 131.072 con YaRN segun el modelo base |
| Tipos de cuantizacion | GGUF (el repositorio ocupa 1,4 GB, lo que sugiere cuantizaciones de 4-8 bits, aunque no se detallan los ficheros) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo base Qwen3 es multilingue, pero esta ficha solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso con decodificador causal que emplea atencion por grupos de consultas (GQA) y normalizacion RMSNorm, siguiendo la linea de la familia Qwen3 publicada por Alibaba. Qwen3-1.7B incorpora en su diseno original un modo de razonamiento explicito (etiquetas think) que puede activarse o desactivarse por peticion, y fue entrenado con un pipeline que combina preentrenamiento en gran escala, ajuste supervisado y optimizacion por preferencias. No se dispone de datos concretos sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La modificacion introducida por timdedid consiste en una abliteration: una intervencion sobre los pesos que identifica la direccion de activacion asociada al comportamiento de rechazo y la proyecta fuera de las matrices de pesos, reduciendo la tendencia del modelo a negarse a responder. No se documenta la metodologia exacta, el conjunto de datos de calibracion empleado ni si se realizo un ajuste posterior para preservar capacidades. Tampoco se especifica el proceso de cuantizacion a GGUF (herramienta, niveles, ficheros incluidos), lo que impide reproducir la build.

## Capacidades

- Generacion de texto en ingles con un modelo de 2 mil millones de parametros, adecuado para tareas ligeras de redaccion y continuacion.
- Razonamiento basico y resolucion de problemas sencillos, con soporte del modo de razonamiento del Qwen3 original (etiquetas think) segun la configuracion de inferencia.
- Generacion de codigo a nivel basico, limitada por el tamano del modelo.
- Aritmetica y matematicas elementales, sin garantias en problemas de varios pasos.
- Respuestas a peticiones que el modelo base rechazaria, como consecuencia de la abliteration.
- Sin soporte documentado de tool calling ni function calling en esta variante.
- Sin capacidades multimodales (texto unicamente).
- Capacidades multilingues no garantizadas: la ficha solo declara ingles, aunque el modelo base Qwen3 soporta varios idiomas.

## Casos de uso

- Experimentacion con tecnicas de abliteration: util para investigadores que estudian como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando respuestas con Qwen3-1.7B original en el mismo prompt.
- Inferencia en hardware de gama baja: con 2 mil millones de parametros y formato GGUF, el modelo cabe en CPU y en GPUs consumer con poca VRAM, lo que permite desplegarlo en portatiles o equipos sin acelerador dedicado.
- Prototipado rapido de aplicaciones de texto: sirve para validar pipelines de generacion (chat, resumen, continuacion) antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Generacion de ficcion y contenido creativo sin filtros: el modelo puede producir narrativa o dialogos que el modelo base declinaria, util en entornos controlados de escritura creativa.
- Pruebas de robustez y red teaming: permite evaluar como responde un modelo sin alineamiento ante prompts adversarios, como referencia para disenar filtros y salvaguardas en sistemas propios.
- Educacion sobre alineamiento: sirve como ejemplo practico de las diferencias entre un modelo alineado y uno abliterated, para cursos o talleres sobre seguridad en IA.
- Despliegue local con Ollama o llama.cpp: al ser GGUF, se integra directamente en flujos de trabajo locales sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB para cuantizacion de 4 bits; en torno a 2,5-3 GB para 8 bits; el repositorio completo ocupa 1,4 GB, lo que sugiere que las cuantizaciones incluidas son de 4-6 bits.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPUs profesionales, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF nativo), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversion.
- Latencia y throughput: no disponibles. Por el tamano, se espera una generacion de decenas de tokens por segundo en CPU moderna y de centenares en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| timdedid/qwen3-cyber-UNCENSORED | 2,03 B | 32.768 (base) | Apache 2.0 | GGUF | Abliterated, solo ingles declarado, 148 descargas |
| Qwen/Qwen3-1.7B | 2,03 B | 32.768 (base) | Apache 2.0 | safetensors | Modelo original alineado, multilingue, con modo de razonamiento |
| Llama 3.2 1B | 1,24 B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta, contexto mayor, licencia con restricciones |
| Gemma 2 2B | 2,6 B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Alternativa de Google, contexto menor, licencia con restricciones |

La comparacion directa mas relevante es con Qwen3-1.7B original: misma arquitectura y parametros, pero sin abliteration y con soporte multilingue documentado. Frente a Llama 3.2 1B y Gemma 2 2B, esta variante ofrece la ventaja de una licencia Apache 2.0 plenamente permisiva, a cambio de un contexto menor que Llama 3.2 1B y de capacidades no evaluadas.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades generales del modelo (razonamiento, coherencia, seguimiento de instrucciones) al eliminar direcciones de activacion que tambien participan en otras funciones; no hay evaluaciones que cuantifiquen este efecto.
- Riesgo elevado de alucinacion, agravado por el reducido tamano del modelo (2 mil millones de parametros) y por la falta de datos de evaluacion.
- El modelo puede generar contenido danino, ofensivo o ilegal al haberse eliminado los mecanismos de rechazo; el usuario es responsable del uso y del filtrado posterior.
- Solo se declara soporte de ingles; el comportamiento en castellano no esta verificado y probablemente sea deficiente.
- La licencia Apache 2.0 del modelo base se mantiene, pero la modificacion no esta avalada por Alibaba; no hay garantias de ningun tipo por parte del autor de la cuantizacion.
- No se documenta la metodologia de abliteration ni los ficheros GGUF incluidos, lo que impide auditar la build o reproducirla.
- Adopcion muy baja (148 descargas, 0 likes) y publicacion reciente; no hay comunidad ni soporte.
- No apta para produccion sin una evaluacion exhaustiva previa y sin capas de moderacion externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timdedid/qwen3-cyber-UNCENSORED
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Documentacion de Qwen3 (blog de Alibaba): https://qwenlm.github.io/blog/qwen3/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
