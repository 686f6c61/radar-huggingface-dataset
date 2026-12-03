# schneewolflabs/Inkling2-26B-compact-thinking-GGUF

## Resumen

Inkling2-26B-compact-thinking-GGUF es un adaptador LoRA en formato GGUF publicado por Schneewolf Labs para el modelo Inkling 2 Mini de Thinking Machines. No se trata de un modelo completo, sino de una capa de ajuste fino que se carga sobre los pesos base de Inkling 2 Mini en llama.cpp y modifica su comportamiento de razonamiento: reduce aproximadamente a la mitad la longitud de las cadenas de pensamiento sin perder precision en matematicas, y acorta las respuestas de codigo en torno a un 70%.

El adaptador se entrena sobre el dataset schneewolflabs/Inkling2-compact-thinking-SFT y se distribuye en dos ficheros GGUF (f16 y q8_0) que contienen los 386 tensores del adaptador completo: atencion, expertos del MoE y cabeza de salida. La relevancia practica esta en que permite desplegar un modelo de razonamiento con un coste de generacion notablemente menor, manteniendo la calidad medida sobre el split de validacion del propio adaptador.

Conviene senalar una discrepancia importante en los metadatos: el identificador del repositorio indica "26B", pero el recuento real de parametros en safetensors es de 1.271.777.280 (aproximadamente 1,27 mil millones). El adaptador esta pensado para aplicarse sobre Inkling 2 Mini, cuyo tamano no se especifica en la informacion disponible. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Inkling 2 Mini); 386 tensores en el adaptador |
| Parametros totales | 1.271.777.280 (recuento real en safetensors; el nombre del repo indica "26B") |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso (`-c 32768`) |
| Tipos de cuantizacion | f16 (2,37 GiB) y q8_0 (1,26 GiB) para el adaptador; el modelo base admite las cuantizaciones GGUF de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo que cubre atencion, los 128 expertos por capa del MoE y la cabeza de salida del modelo base Inkling 2 Mini. Se entreno sobre el dataset schneewolflabs/Inkling2-compact-thinking-SFT con el objetivo de comprimir las cadenas de razonamiento (etiquetas think) sin degradar la exactitud. El resultado se distribuye como adaptador PEFT y como GGUF; la version GGUF se genera con un parche propio sobre `convert_lora_to_gguf.py` de llama.cpp (tag b12649) que apila los LoRA por experto en el layout fusionado (`ffn_gate_up_exps`, `ffn_down_exps`) que usa el GGUF de Inkling.

La validacion tecnica reportada por el autor incluye: carga completa de los 386 tensores sin rechazos por parte del loader de llama.cpp; equivalencia de pesos con el adaptador PEFT hasta redondeo f16 (error relativo ~3e-4) en atencion, cabeza de salida y tensores de expertos fusionados; y mejora de perplejidad en el split de validacion de 73 filas (6 x 1.024 tokens, plantilla de chat): 1,8536 en base frente a 1,8471 con el LoRA. Un fichero de control con las proyecciones gate y up intercambiadas obtuvo 1,8552, peor que la base, lo que sirve como comprobacion de que la direccion del ajuste es correcta.

## Capacidades

- Razonamiento con modo thinking compacto: reduce la longitud mediana de pensamiento de 261 a 108 tokens en una prueba de humo de 4 prompts, manteniendo respuestas correctas.
- Generacion de codigo con respuestas aproximadamente un 70% mas cortas, segun la model card.
- Matematicas: mantiene la precision en el split de validacion de matematicas retenido, segun el autor.
- Aplicacion escalable del adaptador mediante `--lora-scaled <fichero> <escala>` para modular la intensidad del efecto.
- Compatibilidad con el ecosistema llama.cpp (llama-server, `--jinja`), incluyendo plantillas de chat.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de razonamiento con coste reducido: aplicar el LoRA sobre Inkling 2 Mini en llama-server para tareas de matematicas donde interesa recortar tokens de pensamiento y, con ello, latencia y coste por consulta.
- Generacion de codigo en pipelines de integracion: usar el adaptador para obtener respuestas de codigo mucho mas concisas, adecuadas para autocompletado o sugerencias en herramientas de desarrollo donde la verbosidad penaliza.
- Servicio de chat multi-turno con contexto de hasta 32.768 tokens: el ejemplo oficial de llama-server con `-c 32768` permite conversaciones largas manteniendo el modo thinking compacto.
- Evaluacion comparativa de estrategias de razonamiento: emplear el LoRA como referencia frente al modo de bajo esfuerzo nativo de Inkling para decidir que configuracion conviene en produccion.
- Prototipado en hardware modesto: al ser un adaptador de 1,26-2,37 GiB sobre un GGUF cuantizado, permite experimentar con el comportamiento de razonamiento sin reentrenar el modelo base.
- Investigacion sobre compresion de cadenas de pensamiento: el adaptador y su receta publicada sirven como punto de partida reproducible para estudiar como afecta la longitud del razonamiento a la exactitud en dominios especificos.
- Ajuste de estilo en asistentes tecnicos: aplicar el LoRA con escala distinta de 1,0 para calibrar cuanto se acorta la respuesta segun el producto.

## Benchmarks y rendimiento

| Metrica | Base | Con LoRA | Control (gate/up intercambiados) |
|---|---|---|---|
| Perplejidad (split validacion, 73 filas, 6 x 1.024 tokens) | 1,8536 | 1,8471 | 1,8552 |
| Longitud mediana de pensamiento (prueba de humo, 4 prompts) | 261 tokens | 108 tokens | no disponible |
| Exactitud en prueba de humo | correcta | correcta | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la prueba de generacion es un chequeo de sanidad y no un benchmark, y que las cifras de exactitud y longitud de la model card principal se midieron sobre el adaptador PEFT, no sobre estos ficheros GGUF.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 2,37 GiB en f16 o 1,26 GiB en q8_0, adicionales a la VRAM del modelo base cuantizado (Inkling 2 Mini en GGUF; el ejemplo usa Unsloth `Inkling-2-Mini-UD-Q8_K_XL.gguf`).
- GPU recomendadas: no disponible de forma especifica; depende del modelo base. Para el base cuantizado conviene consultar los requisitos de Inkling 2 Mini.
- GPU de consumo: no disponible; la viabilidad depende del tamano del modelo base y de la cuantizacion elegida.
- Despliegue: llama.cpp con soporte de Inkling (tag mainline b12649 en las pruebas), mediante `llama-server` con `--lora` o `--lora-scaled` y `--jinja`. Se requiere un runtime que aplique adaptadores LoRA en tiempo de carga; los que no lo soportan no pueden usarlo.
- Latencia y throughput: no se publican cifras; la reduccion de tokens de pensamiento (mediana 108 frente a 261) sugiere un ahorro proporcional en generacion, pero no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling2-26B-compact-thinking-GGUF (este) | Adaptador sobre Inkling 2 Mini (1,27 mil millones en safetensors del adaptador) | 32.768 en el ejemplo | GGUF LoRA | Apache 2.0 | Razonamiento compacto; requiere llama.cpp con LoRA |
| Inkling 2 Mini (base) | no disponible | no disponible | GGUF, safetensors | no disponible | Modelo base de Thinking Machines; modo de bajo esfuerzo nativo como alternativa |
| Adaptador PEFT Inkling2-26B-compact-thinking | mismo adaptador | no disponible | PEFT | Apache 2.0 | Version de referencia usada para medir exactitud y longitud |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse como LoRA sobre un GGUF de Inkling 2 Mini y un runtime con soporte de adaptadores en carga; sin ello no funciona.
- Discrepancia de nomenclatura: el nombre indica 26B pero el recuento real de parametros del adaptador es de aproximadamente 1,27 mil millones; conviene no interpretar el nombre como el tamano del modelo efectivo.
- Las cifras de exactitud y reduccion de longitud citadas en la model card principal se midieron sobre el adaptador PEFT, no sobre los ficheros GGUF; la validacion en GGUF se limita a perplejidad y una prueba de humo de 4 prompts.
- La prueba de generacion es un chequeo de sanidad, no un benchmark; no hay evidencia publicada en MMLU, HumanEval, GSM8K ni similares.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un ajuste que acorta el razonamiento, existe riesgo de perder matices en tareas que requieren cadenas de pensamiento largas.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Requiere aplicar un parche a `convert_lora_to_gguf.py` para reproducir la conversion; el procedimiento esta atado al tag b12649 de llama.cpp y puede romperse en versiones posteriores.
- La licencia Apache 2.0 se aplica al adaptador; el uso comercial del modelo base queda sujeto a la licencia de Inkling 2 Mini, que no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/schneewolflabs/Inkling2-26B-compact-thinking-GGUF
- Modelo base (PEFT): https://huggingface.co/schneewolflabs/Inkling2-26B-compact-thinking
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Inkling 2 Mini (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Inkling2-compact-thinking-SFT
- Articulo tecnico: https://blog.swl.ai/inkling-compact-thinking/
- llama.cpp: https://github.com/ggml-org/llama.cpp
