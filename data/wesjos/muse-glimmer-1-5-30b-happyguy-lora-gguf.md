# wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF

## Resumen

Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF es un adaptador LoRA en formato GGUF (precisión f16) publicado por el usuario wesjos para el modelo base unsloth/Muse-Glimmer-1.5-30B. No se trata de un modelo independiente, sino de un adaptador de 235 MB que se monta en tiempo de ejecución sobre los pesos cuantizados del modelo base (unsloth/Muse-Glimmer-1.5-30B-GGUF) mediante la opción `--lora` de llama.cpp, sin necesidad de fusionar pesos, lo que permite ajustar la escala del adaptador en ejecución.

El adaptador modifica 52 capas en las proyecciones de atención q/k/v/o (416 tensores lora_a/lora_b, 208 pares) y añade 104 tensores sintéticos de normalización de q/k (attn_q_norm y attn_k_norm). Por el nombre y la documentación, "HappyGuy" es un ajuste de estilo o comportamiento sobre el modelo base. El modelo base es multimodal (la model card menciona mmproj, es decir, proyector de visión), soporta chino e inglés y se ha probado en una única GPU de 24 GB con cuantización UD-Q4_K_XL, ventana de 32 768 tokens y caché KV en q8_0.

Su relevancia actual es práctica: demuestra un flujo de trabajo completo de ajuste LoRA sobre un modelo de 30B multimodal, conversión a GGUF con el script oficial de llama.cpp y despliegue local en hardware de consumo (una sola GPU de 24 GB). El repositorio tiene 421 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, convertible a GGUF) sobre transformer del modelo base Muse-Glimmer-1.5-30B; el modelo base incluye proyector multimodal (mmproj) |
| Parametros totales | Modelo base de 30B (etiqueta del nombre); el adaptador LoRA ocupa 235 MB en f16, con 520 tensores |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32 768 tokens (configuracion de prueba documentada en la model card) |
| Tipos de cuantizacion | El adaptador se distribuye en f16; el modelo base se usa en UD-Q4_K_XL y el proyector mmproj en Q8_0 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA en GGUF; el base en GGUF) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT originalmente entrenado sobre unsloth/Muse-Glimmer-1.5-30B y convertido a GGUF con `llama.cpp/convert_lora_to_gguf.py --outtype f16`. Contiene 520 tensores: 416 tensores `lora_a`/`lora_b` que cubren 52 capas en las proyecciones q/k/v/o (208 pares) y 104 tensores sintéticos `blk.*.attn_q_norm/attn_k_norm.weight` (llama-adapter omite los `*_norm.weight`, sin efecto funcional). El convertidor oficial de Glimmer 1.5 gestiona la reordenacion RoPE de Q/K y la síntesis de qk_norm; las entradas perezosas `vision_tower` del adaptador de entrenamiento se descartan automaticamente por la arquitectura de texto.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card solo indica que se trata del adaptador "HappyGuy" para el modelo base, con una nota informal del autor ("i think this model looks happier when it work"). El modelo base es multimodal segun la referencia al proyector mmproj y a la torre de vision, pero no se especifica la arquitectura interna del transformer base (atencion, capas, dimensiones) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Capacidades multimodales heredadas del modelo base (proyector mmproj, torre de vision), segun la model card.
- Modo de razonamiento: la model card menciona sesiones de agente en opencode con "thinking / write / shell", lo que sugiere soporte de etiquetas think y uso como agente.
- Uso en modo agente con herramientas: la demo muestra sesiones en opencode ejecutando escritura de archivos y comandos de shell.
- Generacion de codigo y artefactos tecnicos: la demo incluye una animacion SVG de un pelicano en bicicleta y una pagina web UI.
- Consulta de estado del sistema: la demo en chino pregunta "我的电脑运行怎么样" (como funciona mi ordenador), lo que indica uso de tool calling o ejecucion de comandos para obtener informacion del sistema.
- Ajuste de comportamiento mediante escala del LoRA en tiempo de ejecucion (`--lora` con escala ajustable), sin fusionar pesos.
- Contexto de hasta 32 768 tokens en la configuracion probada.

## Casos de uso

- Asistente de programacion en local: montar el LoRA sobre el GGUF UD-Q4_K_XL con llama-server permite asistir en tareas de escritura de codigo y generacion de archivos (SVG, HTML) en una sola GPU de 24 GB, util para desarrollo sin conexion.
- Agente de automatizacion de shell: la demo con opencode y acciones write/shell demuestra que el modelo puede ejecutar comandos y escribir archivos; el LoRA ajusta el estilo de respuesta del agente.
- Chat multilingue chino-ingles: el modelo base soporta zh y en, por lo que sirve para atencion al cliente o soporte tecnico bilingue con contexto de hasta 32 768 tokens.
- Generacion de interfaces web: la demo "write an good webui page to introduce yourself" indica capacidad para producir HTML/CSS/JS autocontenido, aplicable a prototipado rapido de paginas.
- Monitorizacion y diagnostico de sistemas: la demo consulta el estado del ordenador mediante herramientas, lo que permite construir un asistente que lea metricas del entorno y responda en lenguaje natural.
- Personalizacion de tono y estilo: al ser un LoRA de comportamiento ("HappyGuy"), se puede usar para ajustar el registro de un asistente sin reentrenar ni redistribuir el modelo base, aprovechando la escala ajustable en tiempo de ejecucion.
- Prototipado multimodal en local: con el mmproj Q8_0 se pueden hacer consultas sobre imagenes junto con el texto, en entornos con una GPU de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en la model card se indica que base + mmproj + draft dflash ocuparon aproximadamente 21 GB, y con el LoRA aproximadamente 21,2 GB, con contexto de 32 768 tokens y cache KV en q8_0.
- GPU recomendadas: una GPU de 24 GB es suficiente segun la prueba documentada (por ejemplo, RTX 3090, RTX 4090 o RTX 4090D de 24 GB).
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizacion UD-Q4_K_XL.
- Opciones de despliegue: llama.cpp (llama-server con `--model`, `--mmproj`, `--lora`, `-ngl 999`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `--ctx-size 32768`, `--jinja`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF (este) | Modelo base de 30B; adaptador LoRA de 235 MB | 32 768 tokens (prueba documentada) | Sin benchmarks publicados | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | No disponible | No disponible | No disponible en esta informacion | Hugging Face, GGUF |
| wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA (PEFT) | Modelo base de 30B; adaptador PEFT | No disponible | No disponible | Apache-2.0 | Hugging Face, formato PEFT |

No se dispone de datos de benchmarks ni de modelos comparables de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y montar el GGUF base de unsloth/Muse-Glimmer-1.5-30B-GGUF y el mmproj, no basta con el archivo de 235 MB.
- Solo cubre la torre de texto: las entradas `vision_tower` del adaptador de entrenamiento se descartan al convertirlo a GGUF para arquitectura de texto.
- Idiomas limitados a chino e ingles; no hay soporte documentado de castellano.
- Riesgo de alucinacion del modelo base no cuantificado; no hay benchmarks publicados que permitan evaluar la calidad tras aplicar el LoRA.
- Los tensores sinteticos `attn_q_norm`/`attn_k_norm` se omiten en llama-adapter segun la model card; el autor lo califica de "harmless", pero no hay verificacion independiente.
- El comportamiento "HappyGuy" no esta documentado de forma tecnica (dataset, objetivo de entrenamiento, metricas); el efecto real del LoRA sobre el tono no esta medido.
- El recuento de parametros de 30B proviene del nombre del modelo base y no esta verificado en la informacion disponible.
- Licencia Apache-2.0 declarada en el repositorio, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El repositorio tiene 421 descargas y 0 likes; existe poca validacion de la comunidad sobre el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF
- Adaptador PEFT original: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B
- Demo 1 (SVG de pelicano): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF/resolve/main/demo/pelican-svg.png
- Demo 2 (web UI): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF/resolve/main/demo/glimmer-webui.png
- Demo 3 (estado del sistema en chino): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF/resolve/main/demo/system-status-zh.png
