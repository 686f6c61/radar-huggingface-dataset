# PinoCookie/argos-v53-06b-hnr2-s23

## Resumen

Argos v5.3 0.6B (rama hnr2, semilla 23) es un conjunto de adaptadores LoRA publicados por PinoCookie sobre el modelo base Qwen/Qwen3-0.6B-Base, orientado a la deteccion de texto generado por IA (tag `ai-text-detection`). No se distribuye como modelo completo, sino como ficheros `adapters.pt` y `v5_config.json` (0,1 GB de repositorio) que deben cargarse sobre el checkpoint base de Qwen3-0.6B-Base.

El modelo pertenece a una familia experimental denominada "argos" (con la etiqueta adicional `halo`) que, segun la model card, forma parte de una busqueda de tipo hill climbing sobre el backbone de 0,6B parametros, con dos semillas publicadas; esta es la semilla 23 de la rama hnr2. Se trata de una publicacion recien subida (24 de diciembre de 2026) sin descargas ni likes, por lo que su relevancia actual es acotada: interesa sobre todo a quien estudie clasificadores ligeros de deteccion de texto IA ejecutables en hardware modesto.

La informacion disponible es minima: la model card remite al repositorio principal PinoCookie/argos-v53-06b para tarjeta completa, runtime, uso y metricas de precision/recall. No se detallan arquitectura del adaptador, datos de entrenamiento, idiomas ni resultados numericos en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter set sobre transformer Qwen/Qwen3-0.6B-Base) |
| Parametros totales | 0,6B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | adapters.pt (PyTorch) + v5_config.json |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA entrenados sobre Qwen/Qwen3-0.6B-Base, un transformer decoder-only de 0,6B parametros. La rama se denomina "hnr2" y corresponde a la semilla 23 del proceso de entrenamiento, lo que sugiere una busqueda iterativa (hill climbing) sobre hiperparametros o configuraciones de adaptador; no se especifica el rango LoRA, los modulos objetivo ni la funcion de perdida.

No hay datos publicados en esta ficha sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de texto humano frente a generado), ni sobre etapas de RLHF o DPO. La tarea declarada es deteccion de texto generado por IA, lo que implica que el adaptador modifica el modelo para emitir una senal de clasificacion o puntuacion, pero el mecanismo concreto (cabeza de clasificacion, prompting, logits) no se documenta aqui y debe consultarse en PinoCookie/argos-v53-06b.

## Capacidades

- Deteccion de texto generado por IA (tarea principal declarada en las etiquetas).
- Clasificacion o puntuacion de fragmentos de texto mediante adaptador LoRA sobre un modelo base de 0,6B.
- Reutilizacion de las capacidades del backbone Qwen3-0.6B-Base para preprocesado y representacion de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documentan capacidades de vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas: usar el adaptador para puntuar comentarios o envios y marcar aquellos con alta probabilidad de haber sido generados por IA, ejecutando un modelo de 0,6B en CPU o GPU de gama baja.
- Filtrado previo en pipelines de datos de entrenamiento: descartar o etiquetar documentos sinteticos antes de incorporarlos a un corpus, reduciendo contaminacion por texto generado.
- Deteccion en entornos academicos: evaluar trabajos o respuestas de forma asistida, combinando la puntuacion del modelo con revision humana, dado el bajo coste computacional del backbone de 0,6B.
- Monitorizacion de resenas y opiniones: identificar resenas generadas masivamente en catalogos de comercio electronico, con despliegue de bajo consumo y latencia reducida.
- Investigacion en deteccion de texto IA: reproducir la rama hnr2 con la semilla 23 para comparar variantes de adaptador y estudiar la relacion precision/recall a umbrales fijos.
- Sistemas embebidos o edge: al tratarse de un adaptador sobre 0,6B, puede integrarse en entornos con VRAM limitada o incluso CPU, algo inviable con clasificadores basados en modelos de 7B o superiores.
- Audicion de foros y redes: clasificar lotes de mensajes para detectar campanas de contenido generado automaticamente, siempre con umbrales calibrados y revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas "honestas" (compromiso entre falsos positivos y recall a umbrales fijos, con ambas semillas) se encuentran en el repositorio principal PinoCookie/argos-v53-06b, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: al tratarse de un backbone de 0,6B, la inferencia en FP16 ronda aproximadamente 1,2-1,5 GB de VRAM; en cuantizacion de 8 bits o 4 bits (si se aplica al base) seria inferior, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: cualquier GPU consumer reciente sirve; RTX 3060, RTX 4070 o superiores son mas que suficientes. Para lotes grandes, A100 o H100 no son necesarias por tamano.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs de 4-6 GB. Tambien es viable en CPU.
- Opciones de despliegue: no se documentan en esta ficha; al ser un adaptador PyTorch sobre Qwen3-0.6B-Base, requiere el runtime indicado en PinoCookie/argos-v53-06b. No hay indicios de soporte GGUF, llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Argos v5.3 0.6B hnr2 s23 | 0,6B (base) + adaptador | no disponible | apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-0.6B-Base | 0,6B | no disponible | no especificada aqui | Hugging Face (modelo completo) |
| Alternativas de deteccion de texto IA | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas numericas con otros clasificadores de deteccion de texto IA.

## Limitaciones y advertencias

- No es un modelo completo: requiere cargar Qwen/Qwen3-0.6B-Base y el runtime correspondiente; sin ellos, los ficheros `adapters.pt` y `v5_config.json` no son utilizables de forma directa.
- Documentacion muy limitada: la model card remite a otro repositorio para detalles, uso y metricas, lo que dificulta la evaluacion independiente.
- Riesgo de falsos positivos y falsos negativos en deteccion de texto IA: el propio autor menciona un "compromiso FP/recall" a umbrales fijos, por lo que las decisiones automaticas deben calibrarse.
- Riesgo de alucinacion del backbone subyacente si se usa como generador en lugar de clasificador.
- Sesgos no documentados: no hay informacion sobre sesgos por idioma, dominio o tipo de texto.
- Idiomas soportados no disponibles; la deteccion podria degradarse fuera de los idiomas vistos en entrenamiento.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia del modelo base y las condiciones del repositorio principal antes de uso comercial.
- Repositorio sin descargas ni validacion de la comunidad: no existe evidencia publica de calidad en produccion.
- No apto para uso como unico criterio en decisiones academicas, laborales o legales; requiere revision humana.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/PinoCookie/argos-v53-06b-hnr2-s23
- Repositorio principal referenciado en la model card: https://huggingface.co/PinoCookie/argos-v53-06b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
