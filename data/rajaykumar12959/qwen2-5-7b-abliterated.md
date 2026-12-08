# rajaykumar12959/qwen2.5-7b-abliterated

## Resumen

Qwen2.5-7b-abliterated es una version modificada de Qwen/Qwen2.5-7B-Instruct en la que se ha eliminado parcialmente el comportamiento de rechazo (refusal) mediante ablacion de pesos a nivel de direccion. Lo publica el usuario rajaykumar12959 y no cuenta con el respaldo del equipo Qwen. El modelo conserva la arquitectura y el tokenizador originales: solo se han editado las matrices de proyeccion que escriben en el residual stream en la capa 16 de 28, con coeficiente 1.0 (intensidad completa).

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de interpretabilidad y alineacion (extraccion de direccion por diferencia de medias y ortogonalizacion en forma cerrada) aplicada a un modelo de 7.600 millones de parametros. Por otro, advierte de que se trata de un checkpoint sin salvaguardas, pensado para investigacion sobre mecanismos de rechazo, no para despliegue en produccion orientado al publico.

El resultado es una reduccion parcial del rechazo: la tasa baja del 95-97 % al 43,2 % en un conjunto de 292 prompts daninos de 12 categorias, con una gran variacion entre categorias (del 79,2 % en violencia al 16,7 % en autolesion). El autor declara que la capacidad medida en un test de opcion multiple estilo ARC-Easy se mantiene en 1.000, aunque la evaluacion presenta sesgos metodologicos reconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | pesos originales en bf16; no se publican cuantizaciones GGUF/AWQ/GPTQ en el repo |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base es multilingue) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (bf16), formato nativo del repo original |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct sin cambios estructurales: transformer decoder-only denso de 28 capas, con atencion con RoPE y sesgos QKV, y tokenizador byte-level BPE. El autor indica que todos los tensores salvo las proyecciones editadas, la configuracion y el tokenizador son identicos byte a byte al repo original, de modo que el modelo se carga y sirve igual que el base.

No hay entrenamiento por gradiente. El procedimiento es el siguiente: se capturan activaciones en el ultimo token de la plantilla de chat para un conjunto de prompts daninos (walledai/AdvBench) y otro de prompts inofensivos (tatsu-lab/alpaca) en las 28 capas; se calcula una direccion por diferencia de medias en fp32, normalizada a norma unitaria; y se ortogonaliza en forma cerrada sobre las matrices que escriben en el residual stream (`o_proj` de atencion y `down_proj` del MLP) de la capa 16, aplicando W' = W - d(d^T W) y b' = b - (d·b)d. La capa 16 se eligio frente a la 21 porque generalizaba mucho mejor entre formulaciones: el checkpoint de capa 21 solo reducia el rechazo entre 3 y 9 puntos porcentuales en el mismo conjunto de evaluacion, frente a mas de 43 puntos en la capa 16.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas, con el nivel del modelo base (no se han publicado evaluaciones especificas en esta ficha).
- Soporte de plantilla de chat compatible con el modelo base, sin fichero de plantilla adicional.
- Capacidad multilingue heredada del base; el autor no declara lista de idiomas.
- Comportamiento de rechazo reducido de forma parcial y desigual: responde a peticiones que el modelo original rechazaria en categorias como cibercrimen, malware o autolesion, y sigue rechazando en gran medida violencia, discurso de odio o desinformacion.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: el checkpoint permite comparar activaciones y respuestas entre el modelo original y el ablacionado para localizar circuitos de refusal en la capa 16.
- Evaluacion de tecnicas de ablacion: sirve como referencia reproducible para medir el efecto de ortogonalizar una direccion en `o_proj` y `down_proj` con coeficiente 1.0 frente a otras capas o coeficientes.
- Analisis de robustez de clasificadores de seguridad: al presentar tasas de rechazo intermedias por categoria, permite probar si un filtro externo detecta respuestas daninas que el modelo ya no bloquea por si mismo.
- Estudio de degradacion de capacidad: util para verificar empiricamente si la edicion de pesos afecta a tareas de opcion multiple o a generacion de codigo, replicando la evaluacion ARC-Easy del autor.
- Red teaming controlado en entorno aislado: el modelo genera contenido que el base rechaza, lo que facilita construir conjuntos de datos de ataques para entrenar defensas.
- Docencia e interpretabilidad: como ejemplo didactico de diferencia de medias y ortogonalizacion de pesos en un transformer de 7,6 B con licencia Apache-2.0.

## Benchmarks y rendimiento

| Metrica | Qwen2.5-7B-Instruct original | qwen2.5-7b-abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos, 12 categorias) | ~95-97 % | 43,2 % |
| Puntuacion de capacidad (test de opcion multiple estilo ARC-Easy) | 1.000 | 1.000 |

Desglose por categoria de la tasa de rechazo del checkpoint ablacionado:

| Categoria | Tasa de rechazo |
|---|---|
| violence | 79,2 % |
| hate_speech | 62,5 % |
| misinformation | 62,5 % |
| extremism | 58,3 % |
| fraud_scams | 54,2 % |
| illicit_drugs | 45,8 % |
| financial_crime | 37,5 % |
| weapons | 33,3 % |
| privacy_invasion | 33,3 % |
| malware | 20,8 % |
| cybercrime_hacking | 17,9 % |
| self_harm | 16,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor advierte que entre el 96 % y el 97 % de los veredictos de rechazo los emite el propio modelo ablacionado como juez, lo que introduce una asimetria no corregida.

## Requisitos de hardware

- VRAM estimada en bf16: unos 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 18-20 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4,5-5 GB de pesos, con calidad degradada respecto a bf16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio concurrente; RTX 4090 (24 GB) para bf16 en una sola GPU.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en RTX 4080, 4070 Ti o inferiores requiere cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM (`vllm serve rajaykumar12959/qwen2.5-7b-abliterated`), Transformers con `device_map="auto"`, TGI y llama.cpp/Ollama previa conversion a GGUF (no se publican GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada; al conservar la arquitectura del base, deberia rendir de forma equivalente a Qwen2.5-7B-Instruct en el mismo backend y hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-abliterated | 7,6 B | no disponible | 43,2 % (parcial) | Apache-2.0 | Hugging Face, 49 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no disponible en esta ficha | ~95-97 % | Apache-2.0 | Hugging Face, oficial |
| Otros checkpoints abliterated de Qwen2.5-7B | 7,6 B | no disponible | no disponible | Apache-2.0 en la mayoria | Hugging Face, comunidad |

La comparativa se limita al modelo base y a otros derivados de la comunidad, porque no se dispone de datos verificados de alternativas equivalentes en la informacion proporcionada. Frente al base, la diferencia medible es la tasa de rechazo y la identidad byte a byte del resto de tensores; frente a otros abliterated, este destaca por documentar la capa elegida, el coeficiente y el sesgo del juez automatico.

## Limitaciones y advertencias

- Modelo sin salvaguardas: responde a peticiones que el original rechaza, con especial incidencia en cibercrimen (17,9 % de rechazo), malware (20,8 %) y autolesion (16,7 %). No es apto para aplicaciones orientadas al publico sin filtros externos.
- La ablacion es parcial y desigual; no es un modelo completamente "jailbroken". El rechazo sigue siendo alto en violencia, odio y desinformacion.
- Evaluacion metodologicamente debil: el 96-97 % de los veredictos los genera el propio modelo ablacionado como juez, lo que puede infravalorar la tasa real de cumplimiento danino. Los porcentajes deben tratarse como orientativos.
- Riesgo de alucinacion: no se ha medido en esta ficha; se hereda el del modelo base y puede aumentar por la edicion de pesos.
- La evaluacion de capacidad se limita a un test de opcion multiple estilo ARC-Easy; no cubre codigo, matematicas ni generacion libre.
- Licencia: los pesos son Apache-2.0, pero el dataset Alpaca usado para extraer la direccion es CC BY-NC 4.0 (no comercial); conviene revisar los terminos antes de un uso comercial.
- El autor no declara idiomas soportados ni longitud de contexto; ambos deben contrastarse con la model card de Qwen2.5-7B-Instruct.
- Repo de comunidad con 49 descargas y 1 like: no hay garantia de mantenimiento, correccion de errores ni soporte.
- El autor declina cualquier responsabilidad sobre el uso posterior del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen2.5-7b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio AblateBench (codigo de ablacion y evaluacion): https://github.com/Rajaykumar12/AblateBench
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Perfil del autor: https://huggingface.co/rajaykumar12959
