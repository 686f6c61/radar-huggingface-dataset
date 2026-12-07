# TheHappyDrone/SWOCB-3E-Mix-4bit

## Resumen

SWOCB 3E Mix es un modelo de lenguaje conversacional de tipo "toy" derivado de Qwen3.5-0.8B, publicado por el usuario TheHappyDrone en Hugging Face. Se distribuye exclusivamente como un archivo GGUF cuantizado en Q4_K_M, generado a partir del modelo base con un adaptador LoRA fusionado. El adaptador se entrenó con actividad comunitaria pública y un pequeno conjunto de ejemplos escritos por el autor, y el resultado se ha ajustado con una fuerza del 112,5 % respecto al adaptador "3E" original, conservando nueve canales feedforward modificados.

El objetivo declarado es servir como chatbot experimental de comunidad para respuestas cortas y juguetonas, no como asistente general. El modelo base Qwen3.5-0.8B aporta la arquitectura transformer subyacente, mientras que el ajuste LoRA desplaza el comportamiento hacia un registro conversacional informal. El autor lo califica explicitamente de "toy model" y advierte de que puede repetirse, inventar hechos, generar texto ofensivo o reproducir fragmentos de sus datos de entrenamiento.

Por su tamano (772.845.888 parametros en el modelo base segun safetensors, 541.903.264 bytes el archivo GGUF) y su naturaleza experimental, es relevante para quienes quieran probar pipelines de inferencia GGUF muy ligeros o estudiar el efecto de fusiones LoRA agresivas sobre un modelo pequeno. No es un modelo apto para produccion ni para tareas que requieran fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) con adaptador LoRA fusionado |
| Parametros totales | 772.845.888 (modelo base en safetensors); archivo GGUF de 541.903.264 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parametros. Sobre esa base se aplico un adaptador LoRA entrenado con actividad comunitaria publica y un conjunto reducido de ejemplos redactados por el autor. El adaptador resultante se fusiono en los pesos del modelo base y se exporto a GGUF en cuantizacion Q4_K_M. La model card indica que la mezcla usa el 112,5 % de la fuerza del adaptador "3E" y conserva sus nueve canales feedforward ajustados, lo que sugiere una fusion con sobrescritura de fuerza superior al 100 % y una seleccion parcial de modulos afectados.

No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifica la longitud de contexto del modelo base ni la del GGUF exportado. El prompt de chat definido es literalmente "reply to the person you're chatting with", y la configuracion de muestreo recomendada para la vista previa es temperatura 0,88, top-p 0,92, penalizacion de frecuencia 0,12 y un presupuesto de razonamiento de 32 tokens por defecto. La aplicacion de navegador asociada gestiona por separado la retroalimentacion, la correccion de alias y las respuestas repetidas.

## Capacidades

- Generacion de texto conversacional breve y de tono informal, orientada a interacciones de comunidad.
- Respuestas de tipo "chat" con prompt fijo de sistema, sin soporte documentado de instrucciones complejas.
- Razonamiento limitado: la model card menciona un presupuesto de razonamiento de 32 tokens por defecto, lo que restringe cadenas de pensamiento largas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales: ninguna documentada mas alla del ajuste conversacional; no hay vision ni audio.
- Compatibilidad con runtimes llama.cpp y wllama.

## Casos de uso

- Prototipado de chatbots de comunidad: el modelo puede gestionar respuestas cortas en un canal de chat informal, con el prompt fijo y los parametros de muestreo recomendados, para validar la integracion de un runtime GGUF antes de invertir en un modelo mayor.
- Pruebas de inferencia en entornos con recursos minimos: con un archivo de ~542 MB en Q4_K_M, cabe en dispositivos de baja memoria y sirve para verificar pipelines de llama.cpp o wllama en navegador o en hardware embebido.
- Demostraciones educativas de fusion LoRA: util para estudiar como una fusion con fuerza superior al 100 % y canales feedforward seleccionados altera el comportamiento de un modelo base pequeno.
- Experimentos de muestreo y decodificacion: su configuracion concreta (temperatura 0,88, top-p 0,92, penalizacion de frecuencia 0,12) permite comparar estrategias de generacion en un modelo de bajo coste.
- Juguete conversacional para entornos controlados: puede desplegarse en demos internas donde el publico conoce las limitaciones y no se toman decisiones a partir de sus salidas.
- Pruebas de integracion con aplicaciones de navegador: la model card menciona una app web que gestiona retroalimentacion y correccion de alias, lo que lo hace util como banco de pruebas de interfaces de chat con logica de post-procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB con Q4_K_M, incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp y wllama (los unicos mencionados en la model card); Ollama y otros runtimes compatibles con GGUF no estan confirmados explicitamente.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SWOCB 3E Mix (este) | ~773 M (base) | no disponible | GGUF Q4_K_M | Apache 2.0 | Toy model conversacional, sin benchmarks |
| Qwen3.5-0.8B (base) | ~773 M | no disponible | safetensors y otros | Apache 2.0 (presumible, segun base) | Modelo generalista del que deriva |
| Alternativas de ~1B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor lo califica explicitamente de "toy model": no es apto para produccion ni para tomar decisiones.
- Puede repetirse, generar texto ofensivo, inventar hechos, identificarse erroneamente y reproducir fragmentos de sus datos de entrenamiento.
- No debe usarse para dar consejos ni para fundamentar decisiones.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No se documenta la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- El presupuesto de razonamiento de 32 tokens por defecto limita tareas que requieran cadenas de pensamiento extensas.
- La fusion LoRA con fuerza del 112,5 % es un ajuste no estandar que puede producir comportamientos impredecibles.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre calidad y seguridad desaconsejan ese uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/TheHappyDrone/SWOCB-3E-Mix-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
