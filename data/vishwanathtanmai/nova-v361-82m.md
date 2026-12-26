# vishwanathtanmai/nova-v361-82m

## Resumen

Nova v361 (361.82M) es un modelo de lenguaje causal de tipo transformer, derivado de HuggingFaceTB/SmolLM2-360M-Instruct mediante el pipeline nova-llm v0.7.2 ECAL (Energy-Constrained Adaptive Learning) con ajuste LoRA y condicionamiento para generacion de texto largo. Lo publica el usuario vishwanathtanmai en Hugging Face y esta pensado para generar respuestas detalladas de forma adaptativa: desde explicaciones de un parrafo hasta monografias tecnicas de hasta diez paginas. Su problema objetivo es el de los modelos pequenos que responden de forma demasiado escueta o pierden coherencia en generaciones largas.

El modelo conserva los 361.821.120 parametros del checkpoint base, por lo que el "82m" del identificador no corresponde a un recorte de parametros sino a una etiqueta del proyecto. El entrenamiento se realizo en unicamente dos rondas de reparacion ("gentle repair rounds") sobre 26 tareas procedimentales y de formato, lo que explica su enfoque muy especializado. Es relevante ahora por su baja huella de memoria, su licencia Apache-2.0 y su capacidad de ejecutarse en CPU o GPU de gama baja, ademas de ofrecer formatos safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de SmolLM2-360M-Instruct), adaptado con LoRA |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una variante cuantizada del base_model en los tags; no se detalla el esquema) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer causal decoder-only de 361,8 millones de parametros, y se adapta con nova-llm v0.7.2 ECAL: un ajuste LoRA "gentle" (baja perturbacion para preservar la generalizacion del checkpoint original) combinado con condicionamiento para monografias abiertas de texto largo. El entrenamiento cubre 26 tareas procedimentales y de formato, con dos rondas de reparacion. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en esta adaptacion. La model card indica que el ajuste no incorpora plantillas de chat nuevas: el uso recomendado es un prompt manual con el formato `### Question:` / `### Answer:` y decodificacion greedy con `repetition_penalty` de 1.06.

Ademas de los pesos `transformers`, la ficha presenta un modulo auxiliar `nova_longform.py` con las funciones `load_nova_model` y `generate_adaptive`, que controla la escala de la respuesta por peticion del usuario (un parrafo, varios capitulos o hasta diez paginas de unas 4.500 a 6.500 palabras). No se documentan innovaciones de atencion ni decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con orientacion a explicaciones tecnicas detalladas y estructuradas en Markdown.
- Generacion adaptativa de longitud: de respuestas breves a monografias de hasta 10 paginas (aproximadamente 4.500 a 6.500 palabras) por capitulos.
- Cumplimiento de formatos estrictos: JSON, CSV, SQL y directivas concisas sin texto adicional.
- Cobertura multi-dominio segun el autor: conceptos de machine learning, redes y APIs (REST), ciencias naturales, contenedores y virtualizacion y programacion.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento extendido.
- No se documenta capacidad multilingue: solo ingles.

## Casos de uso

- Documentacion tecnica extensa: usando `generate_adaptive` con una peticion del tipo "explica X en 10 paginas", el modelo produce capitulos estructurados en Markdown; es adecuado porque se ha condicionado explicitamente para generacion larga y su ventana de pesos cabe en un equipo modesto.
- Generacion de articulos y notas para blogs tecnicos: a partir de un tema concreto, el modelo redacta secciones con conceptos, ejemplos de codigo y conclusiones en una sola pasada, lo que reduce la latencia frente a encadenar varios modelos.
- Respuestas estructuradas para pipelines: al pedir JSON, CSV o consultas SQL, obedece restricciones de formato sin anadir prosa, por lo que puede integrarse en extraccion de datos o generacion de consultas simples.
- Prototipado y pruebas locales de aplicaciones de lenguaje: con 361,8 millones de parametros y formatos safetensors/ONNX se puede desplegar en portatiles o CI sin GPU, util para validar prompts y formatos antes de migrar a modelos mayores.
- Asistente educativo y explicaciones introductorias: los resultados de la bateria de Q&A no vistas (4/4) cubren temas como machine learning, REST, fotosintesis y Docker; encaja en material de estudio o resumenes de conceptos.
- Generacion de guiones o monografias de refuerzo para estudiantes: el modo largo permite generar material de lectura de varias paginas a partir de una pregunta, aunque su fiabilidad en temas fuera de dominio no esta medida.

## Benchmarks y rendimiento

| Metrica | Checkpoint base | Nova v361 (final) |
|---|---:|---:|
| Precision de token en multi-dominio y texto largo | 57,40% | 75,63% |
| Perdida de evaluacion / perplejidad | 2,2719 / 9,70 | 1,1457 / 3,14 |
| Suite de verificacion ejecutable en vivo | no disponible | 8/20 (40,00%) |
| Q&A detalladas en conjunto no visto | no disponible | 4/4 (100,00%) |
| Escala de monografia multipagina (hasta 10 paginas) | no disponible | PASS (534 palabras / 2 capitulos) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores son las del propio autor en su model card y conviene contrastarlas con evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 o float16, alrededor de 0,7 GB solo como pesos (0,72 GB), mas la cache KV; en float32 unos 1,45 GB. En CPU con float32 tambien es viable.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); para procesar lotes o contexto largo conviene RTX 3060/4090. No necesita A100 ni H100.
- CPU: puede ejecutarse en CPU sin GPU, segun el ejemplo de uso con `torch.float32`; el cuello de botella sera la velocidad, no la memoria.
- Opciones de despliegue: `transformers` (ejemplo oficial), `text-generation-inference` (etiqueta de inferencia de texto en el repo), `endpoints_compatible`, y ONNX para servidores compatibles. No se mencionan recetas de vLLM, llama.cpp ni Ollama; podrian ser aplicables solo si se genera un GGUF, lo que no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Nova v361 82m | 361,8 M | no disponible | Precisión 75,63% en suite propia; pérdida 1,1457 | Apache-2.0 | safetensors, ONNX |
| SmolLM2-360M-Instruct (base) | 361,8 M | no disponible | Pérdida 2,2719 sobre la misma suite | Apache-2.0 | safetensors |
| Otros modelos de ~360 M en la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es SmolLM2-360M-Instruct, del que depende. Frente a el, la ficha del autor reporta una perdida de 2,2719 a 1,1457 y una precision de 57,40% a 75,63% en su suite propuesta, aunque con una exactitud del 40% en la suite ejecutable y sin datos de benchmarks estandar que permitan comparaciones independientes.

## Limitaciones y advertencias

- Modelo muy pequeno (361,8 M): la calidad se degrada en temas especializados, matematicas complejas y codigo no trivial; la suite ejecutable propia solo alcanza 8/20.
- Riesgo alto de alucinacion y de afirmaciones incorrectas con apariencia segura, especialmente en generaciones muy largas de hasta 10 paginas.
- Solo ingles: no se garantiza calidad en castellano ni otros idiomas.
- No se documenta longitud de contexto real; el modo de 10 paginas exige un contexto muy alto que no se especifica, por lo que la generacion larga depende del script `nova_longform.py`.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de SmolLM2-360M-Instruct conviene verificar el cumplimiento de las obligaciones de atribucion y de la licencia del modelo base.
- El identificador "82m" no coincide con los 361,8 M de parametros reales; verifique siempre los metadatos del Hub al desplegarlo.
- Los datos de verificacion proceden exclusivamente de la model card del autor; no hay evaluacion independiente.
- Con 370 descargas y 1 like, el modelo tiene poca validacion por la comunidad y no es recomendable en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-v361-82m
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
