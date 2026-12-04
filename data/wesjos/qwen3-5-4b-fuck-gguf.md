# wesjos/Qwen3.5-4B-Fuck-GGUF

## Resumen

Qwen3.5-4B-Fuck-GGUF es la distribucion en formato GGUF del ajuste fino wesjos/Qwen3.5-4B-Fuck, un fine-tune del modelo Qwen3.5-4B de Alibaba que responde de forma tecnicamente correcta pero con insultos y lenguaje soez deliberados. Lo publica el usuario wesjos bajo licencia Apache-2.0 y esta empaquetado especificamente para su uso con llama.cpp, incluyendo un proyector visual (mmproj) que habilita entrada de imagen y video.

El modelo parte de una arquitectura transformer multimodal con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), capaz de procesar texto e imagenes (pipeline image-text-to-text) y con soporte declarado para ingles y chino. Esta disenado como experimento de investigacion y entretenimiento para mayores de 18 anos, no para uso en produccion de cara al cliente.

Su relevancia actual es doble: por un lado demuestra el flujo de cuantizacion GGUF de un modelo multimodal de 4B con contexto de 32K en tarjetas de 8 GB de VRAM; por otro, es un caso de estudio sobre como el ajuste fino puede incorporar rasgos de personalidad (en este caso, hostilidad verbal) directamente en los pesos, sin depender de prompts de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server); 8.192 en llama-cli |
| Tipos de cuantizacion | Q4_K_M (2,52 GiB), Q8_0 (4,17 GiB), F16 mmproj (641 MiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada de Qwen3.5-4B) |
| Formato de pesos | GGUF (llama.cpp); safetensors bf16 en el repo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-4B, un transformer multimodal que acepta texto e imagenes como entrada. El repositorio GGUF incluye un proyector visual F16 (mmproj) de 641 MiB que es necesario unicamente para entrada de imagen o video; para uso solo de texto puede omitirse. El modelo base incorpora un modo de razonamiento previo a la respuesta (etiquetas think), de modo que llama.cpp imprime el razonamiento antes de la contestacion final.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. La model card indica que la descortesia esta "incorporada en los pesos" y que los rechazos (refusals) se heredan del modelo base sin auditar; es decir, no se trata de un modelo "uncensored" en el sentido habitual. El repositorio de pesos originales en transformers (bf16 safetensors) esta en wesjos/Qwen3.5-4B-Fuck.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento previo a la respuesta (modo thinking, etiquetas think) activado por defecto.
- Entrada multimodal de imagen y video mediante el proyector mmproj.
- Calculo matematico y resolucion de operaciones aritmeticas (los demos muestran 8.2x9.12/2.3 resuelto correctamente).
- Respuestas tecnicamente correctas con tono insultante y soez por diseno.
- Compatibilidad con servidor OpenAI-compatible via llama-server (flag --jinja).
- Soporte de plantillas de chat Jinja en llama.cpp.
- No se documenta soporte especifico de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Investigacion sobre personalidad y estilo en LLM: permite estudiar como el ajuste fino modifica el tono sin degradar la correccion factual, comparando respuestas con el modelo base Qwen3.5-4B.
- Pruebas de robustez y red teaming: util para evaluar filtros de contenido y clasificadores de toxicidad frente a un modelo que genera insultos de forma nativa, no inducida por prompt.
- Entretenimiento y demos interactivas para publico adulto: chatbots con personalidad agresiva en entornos controlados y con consentimiento explicito de los usuarios.
- Evaluacion de cuantizacion GGUF multimodal: el par Q4_K_M + mmproj permite medir la perdida de calidad en tareas de vision al cuantizar un modelo de 4B en 8 GB de VRAM.
- Desarrollo y prueba de frontends de chat: el servidor OpenAI-compatible de llama-server facilita integrar el modelo en interfaces tipo LM Studio, Open WebUI u otras, validando plantillas Jinja y streaming.
- Benchmarking de throughput en hardware de consumo: la model card reporta 100,7 tok/s en la captura de demo, lo que sirve como referencia para comparar GPUs y configuraciones de offload (-ngl 99).
- Generacion bilingue EN/ZH con tono marcado: util para estudiar transferencia de estilo entre idiomas en modelos multilingues pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es un throughput de 100,7 tok/s observado en la captura de demo (LM Studio), sin especificar el hardware utilizado.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,52 GiB de pesos; con contexto de 32K cabe comodamente en una GPU de 8 GB. Q8_0 ocupa 4,17 GiB y requiere 16 GB o mas para contexto largo.
- Proyector visual: anade 641 MiB si se usa entrada de imagen o video; se puede omitir para uso solo de texto.
- GPU recomendadas: RTX 3060/4060 de 8 GB para Q4_K_M; RTX 4070/4080, RTX 4090 o A100/H100 para Q8_0 con contexto extendido.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M.
- Despliegue: llama.cpp (llama-server, llama-cli), y por compatibilidad de formato GGUF tambien Ollama y otros runners basados en llama.cpp. El flag --jinja es necesario para la plantilla de chat; -ngl 99 descarga todas las capas a GPU.
- Latencia y throughput: 100,7 tok/s reportados en la demo (hardware no especificado); no hay mas datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Fuck (este) | 4,2B | 32K (config. ejemplo) | Si (imagen/video) | Apache-2.0 | Fine-tune con tono soez deliberado |
| Qwen3.5-4B (base) | 4,2B | no disponible | Si | Apache-2.0 | Modelo original sin el ajuste de personalidad |
| Qwen2.5-VL-3B | aprox. 3B | no disponible | Si | Apache-2.0 | Alternativa multimodal de tamano similar de Alibaba |

La comparacion cuantitativa de rendimiento no esta disponible: no se han publicado resultados de benchmarks para este fine-tune ni datos que permitan contrastarlo numericamente con las alternativas.

## Limitaciones y advertencias

- Lenguaje soez e insultos personales por diseno, en ingles y chino; no apto para atencion al cliente ni para usuarios que no hayan dado su consentimiento. Restringido a mayores de 18 anos y a fines de investigacion y entretenimiento.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; como todo modelo de 4B, es propenso a errores en dominios especializados.
- Los rechazos (refusals) se heredan del modelo base y no han sido auditados; no debe asumirse que el modelo es "uncensored".
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el contenido generado puede violar politicas de plataformas o normativa sobre toxicidad; el uso en produccion requiere filtros adicionales.
- El repositorio GGUF no incluye los pesos en safetensors; para transformers hay que acudir al repo base.
- La longitud de contexto de 32K aparece solo como configuracion de ejemplo en llama-server, no como especificacion oficial del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/Qwen3.5-4B-Fuck-GGUF
- Repositorio base (safetensors bf16): https://huggingface.co/wesjos/Qwen3.5-4B-Fuck
- Demo en ingles (imagen completa): https://huggingface.co/wesjos/Qwen3.5-4B-Fuck-GGUF/blob/main/demo-full/demo-en-full.png
- Demo en chino (imagen completa): https://huggingface.co/wesjos/Qwen3.5-4B-Fuck-GGUF/blob/main/demo-full/demo-zh-full.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
