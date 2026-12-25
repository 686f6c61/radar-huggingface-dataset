# plasmova/Superintelligence-1-GGUF

## Resumen

Superintelligence-1-GGUF es la distribucion cuantizada en formato GGUF del modelo plasmova/Superintelligence-1, un modelo de generacion de texto y razonamiento de 72,9 millones de parametros desarrollado por el usuario plasmova y publicado en el Hub de Hugging Face el 25 de diciembre de 2026. El autor lo presenta como un modelo de razonamiento orientado a tareas de frontera por debajo de los 100 millones de parametros, con soporte para controlar la profundidad de razonamiento mediante el prompt de sistema.

El repositorio ofrece tres ficheros de pesos (F16, Q8_0 y Q4_K_M) que cubren desde la precision completa de 16 bits hasta una cuantizacion de 4 bits de 50,8 MB, pensada para ejecucion local en hardware modesto. La distribucion GGUF no es compatible con el binario estandar de llama.cpp: requiere una rama especifica (`superintelligence`) mantenida por el autor, que anade soporte nativo para la arquitectura homonima del modelo.

Su relevancia actual es limitada y debe evaluarse con cautela: el repositorio registra cero descargas y cero likes, el modelo base no acompania resultados de benchmarks en la informacion disponible y la adopcion de la arquitectura requiere compilar una bifurcacion no estandar de llama.cpp. Es util como caso de estudio de cuantizacion de modelos pequenos con modo de razonamiento configurable, no como sustituto de modelos generalistas consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura propietaria denominada "superintelligence", con soporte nativo en una rama de llama.cpp); detalles internos no disponibles |
| Parametros totales | 72.903.699 (aproximadamente 72,9 M) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (16 bits), Q8_0 (8 bits), Q4_K_M (4 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros F16, Q8_0 y Q4_K_M) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base mas alla de su nombre ("superintelligence") y de que esta requiere soporte nativo en llama.cpp, lo que indica que no se apoya en las arquitecturas estandar ya implementadas (Llama, Mistral, Qwen, etc.). No se especifican el tipo de atencion, el numero de capas, las dimensiones ocultas, el tamano de vocabulario ni si emplea mecanismos de atencion lineal o hibridos.

Tampoco hay informacion sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO. El unico mecanismo diferencial documentado es el control de la profundidad de razonamiento mediante el prompt de sistema, con cuatro niveles (`none`, `low`, `medium` y `high`), un diseno similar al de los modelos con modo de pensamiento explicito. La model card menciona el uso de etiquetas think, pero no detalla como se entrenaron ni como se gestionan en el proceso de generacion.

## Capacidades

- Generacion de texto conversacional en ingles, con la etiqueta `conversational` en los metadatos del Hub.
- Razonamiento configurable en cuatro niveles de esfuerzo (`none`, `low`, `medium`, `high`) a traves del prompt de sistema.
- Razonamiento de multiples pasos orientado a problemas de tipo matematico y logico, segun la descripcion del autor ("frontier reasoning model"), aunque sin benchmarks que lo respalden en la informacion disponible.
- Ejecucion local en CPU y GPU mediante llama.cpp con la rama `superintelligence`.
- Integracion con vLLM a traves de un plugin publicado por el autor.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.

## Casos de uso

- Prototipado de modos de razonamiento: el modelo permite comparar el efecto de los niveles `none`, `low`, `medium` y `high` sobre la calidad y la longitud de la respuesta, lo que resulta util para investigar tecnicas de "esfuerzo de razonamiento" en modelos pequenos.
- Inferencia en dispositivos con recursos muy limitados: la variante Q4_K_M ocupa 50,8 MB y cabe en Raspberry Pi, moviles o contenedores sin GPU, lo que facilita pruebas de concepto de generacion de texto totalmente local.
- Educacion e investigacion sobre cuantizacion: al ofrecer F16, Q8_0 y Q4_K_M del mismo modelo, sirve para medir la degradacion de calidad entre precisiones en un modelo de 72,9 M de parametros.
- Evaluacion de arquitecturas no estandar en llama.cpp: es un caso practico para estudiar como se integra una arquitectura nueva en el ecosistema GGUF y que coste de mantenimiento implica mantener una bifurcacion.
- Generacion de texto en entornos air-gapped: al ser un modelo pequeno con licencia Apache 2.0, puede desplegarse en redes aisladas para tareas simples de continuacion o conversacion en ingles sin dependencias de API externas.
- Base para ajuste fino experimental: los 72,9 M de parametros permiten fine-tuning completo en una unica GPU de consumo, algo inviable en modelos de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor describe el modelo como "SOTA sub-100M frontier reasoning model", pero no acompana tablas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion que permita verificar esa afirmacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes. El fichero F16 ocupa 146,6 MB en disco, Q8_0 78,3 MB y Q4_K_M 50,8 MB; con la sobrecarga de la cache KV y del runtime de llama.cpp, el consumo real sera algo superior, pero sigue siendo minimo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; el modelo no aprovecha aceleradores de gran escala (A100, H100) de forma significativa por su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de la ultima decada, y tambien en CPU pura.
- Opciones de despliegue: llama.cpp con la rama `superintelligence` del repositorio del autor; plugin de vLLM publicado en `CyberTofue/superintelligence-vllm`. No se documenta compatibilidad con Ollama, TGI ni con el binario estandar de llama.cpp.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una generacion muy rapida en CPU y GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo que permitan una comparacion de rendimiento fiable. La comparativa se limita a caracteristicas estructurales frente a modelos pequenos de proposito general ampliamente disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato GGUF estandar |
|---|---|---|---|---|---|
| Superintelligence-1-GGUF | 72,9 M | No disponible | Ingles | Apache 2.0 | No (requiere rama propia de llama.cpp) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Multilingue (29 idiomas) | Apache 2.0 | Si |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Ingles | Apache 2.0 | Si |
| Llama-3.2-1B-Instruct | 1.240 M | 131.072 tokens | Multilingue (8 idiomas) | Llama 3.2 Community License | Si |

La ventaja de Superintelligence-1 es su huella minima (72,9 M de parametros) y el control explicito del esfuerzo de razonamiento. Sus desventajas frente a las alternativas son la falta de benchmarks publicados, el soporte exclusivo en ingles y la necesidad de una bifurcacion de llama.cpp para ejecutarlo.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: la afirmacion de "SOTA sub-100M" no esta respaldada por datos verificables en la informacion disponible.
- Soporte exclusivo de ingles: no hay capacidades multilingues declaradas.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Compatibilidad restringida: no funciona con el llama.cpp estandar ni con Ollama; obliga a compilar la rama `superintelligence` o a usar el plugin de vLLM del autor, lo que anade riesgo de mantenimiento y de seguridad de la cadena de suministro.
- Riesgo de alucinacion alto por su escala: con 72,9 M de parametros, la fiabilidad factual sera limitada y no es adecuado para tareas de recuperacion de conocimiento sin verificacion.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta; no existe comunidad ni validacion independiente.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar los terminos de la rama de llama.cpp y del plugin de vLLM, que pueden tener licencias distintas.
- Fecha de creacion muy reciente (25 de diciembre de 2026): el modelo apenas ha tenido tiempo de ser auditado.
- No se documentan sesgos especificos, pero al no haber informacion sobre el dataset de entrenamiento no es posible evaluar sesgos sistematicos.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/plasmova/Superintelligence-1-GGUF
- Pesos completos y benchmarks (modelo base): https://huggingface.co/plasmova/Superintelligence-1
- Codigo fuente y release: https://github.com/CyberTofue/Superintelligence-1
- Rama de llama.cpp con soporte nativo: https://github.com/CyberTofue/llama.cpp/tree/superintelligence
- Plugin de vLLM: https://github.com/CyberTofue/superintelligence-vllm
