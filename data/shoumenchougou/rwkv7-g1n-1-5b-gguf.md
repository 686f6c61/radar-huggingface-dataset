# shoumenchougou/RWKV7-G1n-1.5B-GGUF

## Resumen
RWKV7-G1n-1.5B-GGUF es la version cuantizada en formato GGUF del modelo base RWKV-7 "Goose" de 1.5B parametros, publicado por el usuario shoumenchougou a partir del checkpoint original de BlinkDL (rwkv7-g1). RWKV-7 es una arquitectura de lenguaje causal sin atencion (attention-free), de tipo recurrente, que mantiene un estado recurrente de tamano constante en lugar de una cache KV que crece con la secuencia. Esto implica un coste de inferencia constante por token generado y un uso de memoria acotado para el estado de secuencia, mientras el entrenamiento sigue siendo paralelizable.

El modelo esta pensado para inferencia local con llama.cpp y Ollama, con archivos que van desde 0,92 GiB (Q4_K_M) hasta 2,87 GiB (FP16). Soporta 12 idiomas (en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar) y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores que quieren desplegar un LM de 1.5B en hardware modesto con contexto configurable de hasta 65536 tokens, aunque conviene tener en cuenta que es un modelo base, no un asistente alineado para instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), recurrente causal sin atencion (attention-free) |
| Parametros totales | 1.527.799.808 (~1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65536 tokens (segun nombre de fichero FP16 y `num_ctx` del Modelfile) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 (casi-F16) |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento
RWKV-7, tambien llamado "Goose", es un modelo de lenguaje causal recurrente que prescinde del mecanismo de atencion. En lugar de mantener una cache KV que crece con la longitud de la secuencia, conserva un estado recurrente de tamano fijo, lo que da un coste de computo constante por token generado y un estado de secuencia acotado. Segun la model card, el entrenamiento sigue siendo paralelizable pese a la naturaleza recurrente de la inferencia.

El checkpoint G1n corresponde a una revision concreta del modelo base BlinkDL/rwkv7-g1 (fichero original `rwkv7-g1n-1.5b-20261212-ctx65536.pth`, 3.055.444.605 bytes). Las cuantizaciones Q4_K_M actualizadas emplean calibracion activation-aware de RWKV-7 con 33 secuencias y 24.576 posiciones, con embeddings de token en Q6_K y la cabeza de salida a la misma precision que el cuerpo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva en modo causal, con interfaz conversacional mediante plantilla de chat Jinja embebida en GGUF (`tokenizer.chat_template`).
- Soporte multilingue en 12 idiomas: ingles, chino, frances, espanol, aleman, portugues, ruso, italiano, japones, coreano, vietnamita y arabe.
- Contexto largo configurable (hasta 65536 tokens segun `num_ctx`), con estado recurrente de tamano constante.
- Compatible con llama.cpp y Ollama (requiere Ollama 0.33.2 o posterior con soporte RWKV-7).
- Etiquetas think mencionadas en la model card: el autor indica que la importacion y la generacion deben comprobarse en ambos modos de pensamiento sobre los artefactos G1n.
- No es un modelo alineado para instrucciones: la model card advierte explicitamente que es un modelo base y que puede no seguir instrucciones de forma consistente.
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Generacion de texto local en equipos modestos: con cuantizaciones Q4_K_M (0,92 GiB) o Q6_K (1,24 GiB) el modelo cabe en GPUs de consumo y en CPU, permitiendo generar texto sin depender de la nube.
- Prototipado de asistentes conversacionales: la plantilla de chat incluida (Go Bot) y los parametros de muestreo del Modelfile (temperature 0.96, top_p 0.9, frequency_penalty 0.09, presence_penalty 1.0) permiten montar un chatbot basico con Ollama, asumiendo que el modelo es base y no esta alineado.
- Procesamiento de documentos largos: el contexto de 65536 tokens y el estado recurrente de tamano constante lo hacen adecuado para resumir o continuar textos extensos sin que la memoria crezca linealmente con la longitud.
- Aplicaciones multilingues: al cubrir 12 idiomas, sirve para tareas de generacion y continuacion de texto en espanol, chino, arabe, etc., en entornos donde no se requiere un modelo grande.
- Educacion e investigacion sobre arquitecturas recurrentes: util para experimentar con RWKV-7 en llama.cpp/Ollama y comparar su comportamiento frente a transformers con atencion.
- Despliegue embebido o en edge: el bajo peso (menos de 1 GiB en Q4_K_M) y el coste constante por token facilitan su integracion en dispositivos con recursos limitados.
- Generacion de codigo o matematicas: no hay evidencia en la informacion disponible de un rendimiento especifico en estas tareas; solo es viable como continuacion de texto generica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantizacion; los ficheros van de 0,92 GiB (Q4_K_M) a 2,87 GiB (FP16), a lo que hay que sumar el estado recurrente y el contexto configurado. La model card advierte que el tamano del fichero no garantiza el uso total de RAM o VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, cabe en GPUs de consumo (por ejemplo, RTX 3060/4060/4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, con las cuantizaciones Q4_K_M a Q8_0; la FP16 (2,87 GiB) tambien cabe en GPUs con 4 GB o mas de VRAM.
- Opciones de despliegue: Ollama (0.33.2 o posterior, con `Modelfile.ollama` y `num_ctx 65536`) y llama.cpp; la libreria declarada en el Hub es `rwkv`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, los modelos comparables de tamano similar (1.5B) en formato GGUF para llama.cpp/Ollama suelen ser transformers con atencion y cache KV creciente; RWKV-7 se diferencia por su estado recurrente de tamano constante y coste por token constante. No se ofrecen cifras comparativas porque no estan disponibles.

## Limitaciones y advertencias
- Es un modelo base, no un asistente alineado para instrucciones; la model card advierte que puede no seguir instrucciones de forma consistente.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo base de 1.5B, la fiabilidad factuaria es limitada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 65536 tokens; el soporte de los 12 idiomas no implica calidad uniforme entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveats para produccion: el autor indica que la importacion y la generacion deben verificarse en ambos modos de pensamiento sobre los artefactos G1n antes de publicar; el Modelfile abreviado no sustituye al bloque `TEMPLATE` completo; se requiere Ollama 0.33.2 o posterior.
- El estado recurrente fijo describe el estado de secuencia, pero el uso total de memoria depende de los pesos, el runtime, la configuracion de contexto, el batch y el backend de hardware.

## Enlaces
- Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-1.5B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/e2703625592aac50693ba6fa95d07f03f6ae067d/rwkv7-g1n-1.5b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Web oficial RWKV: https://www.rwkv.com/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
