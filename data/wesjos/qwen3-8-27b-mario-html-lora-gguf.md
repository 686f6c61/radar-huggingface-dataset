# wesjos/Qwen3.8-27B-Mario-HTML-LoRA-GGUF

## Resumen

Qwen3.8-27B-Mario-HTML-LoRA-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario wesjos sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo completo, sino de un ajuste fino de 21 MB con 128 tensores que se monta en tiempo de ejecucion sobre cualquier cuantizacion GGUF del modelo base mediante llama.cpp, sin necesidad de fusionar pesos. Su proposito es especializar al modelo en la generacion de contenido HTML visual: tarjetas, tablas comparativas, SVG en linea, callouts y paginas estructuradas que se renderizan directamente en el navegador.

El adaptador emplea un rango LoRA con alpha 32, lo que se traduce en una escala de runtime de 2.0. El repositorio incluye tambien una plantilla de chat obligatoria (chat_template.jinja) que incorpora la frase de activacion del modo HTML, un frontend FastAPI de una sola pagina y grabaciones de demostracion. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

Es relevante porque demuestra un patron de despliegue muy practico: especializacion de comportamiento mediante adaptadores intercambiables en caliente, sin duplicar el coste de almacenamiento del modelo base de 27B y permitiendo activar o desactivar la personalidad HTML con una simple llamada HTTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B |
| Parametros totales | 10.485.760 (adaptador); modelo base de 27B |
| Parametros activos | no disponible (el base no se declara como MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo con `-c 131072`) |
| Tipos de cuantizacion | Adaptador en f16; el base admite cuantizaciones GGUF (se recomienda UD-Q4_K_M) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo con 128 tensores que cubren las proyecciones q, k, v y o de 16 capas de atencion completa, cada una con sus matrices a y b. El valor `adapter.lora.alpha` es 32, lo que produce una escala de runtime de 2.0. El fichero pesa 21 MB en f16 y no incluye plantilla de chat en sus metadatos (10 claves, sin `tokenizer.chat_template`), por lo que es imprescindible cargar `chat_template.jinja` de forma explicita para que el modelo entre en modo HTML.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla el proceso de ajuste mas alla de las caracteristicas del adaptador. La innovacion tecnica destacable es el propio mecanismo de despliegue: montaje en caliente del adaptador sobre el modelo base cuantizado, con activacion y desactivacion mediante peticiones HTTP a `/lora-adapters`, y una plantilla de chat que actua como disparador del comportamiento especializado.

## Capacidades

- Generacion de HTML visual estructurado: tarjetas, tablas comparativas, callouts, lineas de tiempo y bloques de formula.
- Generacion de SVG en linea para ilustraciones y graficos (por ejemplo, una curva sigmoide con asintotas y punto de inflexion).
- Renderizado de paginas completas con clases propias (`.ai-view`, `.card`, `.modern-table`, `.html-canvas`).
- Conversacion multi-turno con contexto largo gracias a la ventana de 131.072 tokens del base.
- Soporte de tool calling a traves del formato Jinja de llama.cpp (se muestra un paso `run_command` en la demo de OpenWebUI).
- Modo de razonamiento con niveles ajustables (low, medium, high) desde el frontend; el autor advierte que el esfuerzo `xhigh` no funciona bien con este LoRA.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Vision opcional si se carga el proyector multimodal `mmproj-F16.gguf` junto al base.

## Casos de uso

- Generacion de documentacion tecnica visual: el modelo produce paginas HTML con tablas, callouts y diagramas SVG a partir de una pregunta, lo que permite publicar explicaciones autocontenidas sin maquetar a mano.
- Asistentes integrados en OpenWebUI: el adaptador se monta sobre el base y responde con paginas renderizadas dentro de la interfaz, como se demuestra en la grabacion incluida.
- Prototipado rapido de interfaces: dado un requisito en lenguaje natural, el modelo emite tarjetas y tablas con clases reutilizables que sirven como borrador de UI para iterar.
- Educacion y divulgacion: explicaciones de conceptos matematicos con formula, grafico SVG y tarjetas de propiedades, utiles en plataformas de aprendizaje.
- Generacion de informes comparativos: tablas y callouts con jerarquia visual para resumir alternativas o resultados, aprovechando el contexto largo para ingerir documentos extensos.
- Automatizacion de respuestas en soporte tecnico: el modelo puede devolver una pagina estructurada con pasos, advertencias y linea final en lugar de texto plano, mejorando la legibilidad.
- Demos y presentaciones interactivas: el frontend FastAPI incluido renderiza en vivo la salida, lo que facilita crear prototipos de producto o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una medicion de velocidad en la demo: 2.448 tokens a aproximadamente 42 tokens por segundo durante la grabacion de 28 segundos.

## Requisitos de hardware

- El adaptador en si ocupa 21 MB, por lo que el requisito real lo determina el modelo base de 27B.
- VRAM estimada para el base: aproximadamente 16-18 GB en cuantizacion Q4_K_M, en torno a 24 GB en Q5/Q6 y mas de 54 GB en f16, sin contar el proyector de vision.
- GPU recomendadas: A100 40/80 GB o H100 para f16 y contextos muy largos; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; RTX 3090 o 4080 como minimo practico en cuantizaciones bajas.
- Cabe en GPU de consumo con cuantizaciones Q4 o inferiores, a costa de reducir la ventana de contexto efectiva.
- Despliegue mediante `llama-server` de llama.cpp con `--lora`, `--chat-template-file`, `--jinja` y `-fa on`; compatible con OpenWebUI como cliente.
- Throughput observado de referencia: unos 42 tok/s en la configuracion de la demo; la latencia dependera de la GPU y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Mario-HTML-LoRA-GGUF | 10,5 M (adaptador) sobre 27B | 131.072 | HTML/UI visual | Apache-2.0 | GGUF LoRA |
| Qwen3.8-27B (base) | 27B | 131.072 | Generacion general | Apache-2.0 | safetensors/GGUF |
| wesjos/Qwen3.8-27B-HTML-LoRA | 10,5 M (adaptador) sobre 27B | 131.072 | HTML/UI visual | Apache-2.0 | PEFT bf16 |

La alternativa directa es el adaptador PEFT en bf16 del mismo autor, que requiere fusion o carga con PEFT en lugar de llama.cpp. Frente al base sin ajustar, este LoRA anade el comportamiento HTML a cambio de un fichero de 21 MB y de la plantilla de chat obligatoria.

## Limitaciones y advertencias

- La plantilla `chat_template.jinja` es obligatoria: sin ella el modelo nunca entra en modo HTML porque el GGUF del adaptador no la incluye.
- El nivel de razonamiento `xhigh` no funciona bien con este LoRA, segun advierte el autor.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base, especialmente en contenido factual dentro de las paginas generadas.
- No se documentan sesgos especificos ni evaluaciones de seguridad del adaptador.
- El adaptador depende de la arquitectura exacta del base Qwen3.8-27B; no es portable a otros modelos.
- El repositorio declara un tamano de 0.0 GB pese a contener el adaptador y las demos, lo que puede indicar metadatos incompletos.
- Uso comercial permitido por Apache-2.0, sujeto a las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-Mario-HTML-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador PEFT bf16 del mismo autor: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA
- Demo principal: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF/resolve/main/demos/demo.mp4
- Demo en OpenWebUI: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF/blob/main/demos/openwebui-test.mp4
