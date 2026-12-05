# wesjos/Qwen3.8-27B-HTML-LoRA-GGUF

## Resumen

Qwen3.8-27B-HTML-LoRA-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario wesjos sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo completo, sino de un adaptador de 21 MB en precisión f16 con 128 tensores que modifica el comportamiento del modelo base para que genere contenido HTML visual (tarjetas, tablas comparativas, SVG en línea, callouts) en lugar de texto plano. El adaptador se monta en tiempo de ejecución sobre cualquier cuantización GGUF del modelo base mediante llama.cpp, sin necesidad de fusionar pesos.

La relevancia de esta ficha es acotada: se trata de un ajuste fino comunitario, con 175 descargas y 0 likes en el momento de la consulta, orientado a un caso de uso muy específico (generación de interfaces HTML renderizables). El adaptador incluye un chat template obligatorio que incorpora la frase de activación que hace entrar al modelo en modo HTML, y el autor advierte que el nivel de esfuerzo de razonamiento xhigh no funciona bien con este LoRA.

El modelo base Qwen3.8-27B pertenece a la familia Qwen, con soporte declarado de inglés y chino, licencia Apache-2.0 y arquitectura transformer con capacidad multimodal (el quickstart menciona un fichero mmproj para visión). El adaptador hereda la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B; 16 capas de atención completa con proyecciones q/k/v/o |
| Parametros totales | 10.485.760 (adaptador LoRA); el modelo base Qwen3.8-27B no reporta su recuento en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en la configuracion de ejemplo del autor (-c 131072); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Adaptador en f16; el modelo base admite GGUF (recomendado UD-Q4_K_M) y mmproj-F16 para vision |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); el modelo base en GGUF y el adaptador PEFT en bf16 estan referenciados |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo con 128 tensores que cubren las proyecciones q, k, v y o de 16 capas de atención completa del modelo base Qwen3.8-27B. El valor `adapter.lora.alpha` es 32, lo que produce una escala en tiempo de ejecución de 2.0. El adaptador pesa 21 MB en f16 y se distribuye como GGUF compatible con llama.cpp, lo que permite montarlo sobre cualquier cuantización del modelo base sin fusionar pesos y activarlo o desactivarlo en caliente mediante la API de llama-server.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO. El autor no documenta innovaciones técnicas de decodificación ni cambios en el mecanismo de atención; la única modificación relevante es el ajuste de comportamiento hacia la generación de HTML estructurado, acompañado de un chat template que inyecta la frase de activación "You are Mario-html. You are a helpful assistant who generates nice visual content.".

## Capacidades

- Generación de HTML visual estructurado: tarjetas, callouts, tablas comparativas, SVG en línea y páginas renderizables bajo clases como `.ai-view`, `.card` y `.modern-table`.
- Generación de texto conversacional multi-turno heredada del modelo base Qwen3.8-27B.
- Soporte de tool calling y function calling, demostrado en la model card con un paso `run_command` que renderiza una especificación de sandbox como rejilla de tarjetas.
- Capacidad multimodal si se carga el fichero `mmproj-F16.gguf` junto al modelo base (visión).
- Modo de razonamiento con niveles low, medium y high configurables desde la WebUI incluida; el autor advierte que xhigh no es adecuado para este LoRA.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Conmutación en caliente del adaptador (encendido/apagado) sin reiniciar el servidor.
- Integración con OpenWebUI, demostrada en la grabación incluida.

## Casos de uso

- Generación de dashboards HTML en tiempo real: el adaptador produce páginas con tarjetas, tablas y SVG que la WebUI incluida renderiza en el panel derecho, adecuado para prototipado rápido de interfaces de datos.
- Asistentes conversacionales con salida visual: en lugar de devolver texto plano, el modelo responde con páginas renderizables, útil en chats internos donde se quiere mostrar información estructurada (comparativas, timelines, avisos).
- Explicaciones técnicas ilustradas: la model card muestra el caso "what does sigmoid look like", donde el modelo genera un bloque de fórmula, una gráfica SVG con asíntotas y punto de inflexión, tres tarjetas de propiedades y una tabla de referencia.
- Integración en OpenWebUI como modelo con chip propio (`qwen-3.8-27b`): permite a equipos que ya usan OpenWebUI disponer de respuestas visuales sin cambiar de interfaz.
- Generación de especificaciones de sandbox y documentación técnica renderizable: el ejemplo con `run_command` muestra cómo el modelo transforma una especificación en una rejilla de tarjetas `.ai-view`.
- Prototipado de componentes UI: el adaptador puede producir fragmentos HTML con clases predefinidas que luego se integran en un frontend, reduciendo el trabajo manual de maquetación.
- Evaluación de técnicas de adaptación LoRA en producción: al poder activarse y desactivarse en caliente vía `/lora-adapters`, sirve para comparar el comportamiento con y sin adaptador sobre el mismo servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta una métrica operativa en la grabación de demostración: 2.448 tokens generados a aproximadamente 42 tokens por segundo en su entorno de prueba. No se especifica el hardware utilizado.

## Requisitos de hardware

- El adaptador en sí ocupa 21 MB en f16, por lo que su huella de VRAM es despreciable frente al modelo base.
- El requisito real lo marca Qwen3.8-27B: con cuantización UD-Q4_K_M se estima un uso de VRAM en el rango de 16-18 GB, aunque no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible de forma explícita; por tamaño del modelo base, cabría esperar A100, H100 o RTX 4090 para cuantizaciones altas, y GPUs consumer de 24 GB para Q4.
- Cabe en GPU consumer con cuantizaciones Q4 si el modelo base tiene 27B parámetros y se dispone de 24 GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-server) es el soporte principal, con `--lora`, `--chat-template-file`, `--mmproj`, `-ngl 99`, `-fa on` y `--jinja`. También se documenta integración con OpenWebUI.
- Throughput reportado: aproximadamente 42 tokens por segundo con 2.448 tokens generados en la demo; latencia no disponible.
- El chat template (`chat_template.jinja`) es obligatorio: sin él, llama.cpp usa el template del GGUF base y el modelo nunca entra en modo HTML.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen3.8-27B-HTML-LoRA-GGUF | LoRA GGUF sobre Qwen3.8-27B | 10,5 M (adaptador) | 131.072 (config. ejemplo) | Apache-2.0 | Hugging Face, 175 descargas |
| Qwen/Qwen3.8-27B (base) | Modelo completo | no disponible | no disponible | Apache-2.0 | Hugging Face |
| wesjos/Qwen3.8-27B-HTML-LoRA | Adaptador PEFT bf16 | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de información sobre benchmarks comparativos con otras alternativas de la misma categoría (adaptadores LoRA para generación de HTML). La comparación se limita a variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar por separado un GGUF de Qwen3.8-27B y montarlo con `--lora`.
- El chat template es obligatorio y no viene embebido en el GGUF del adaptador (10 claves de metadatos, sin `tokenizer.chat_template`); sin `--chat-template-file chat_template.jinja` el modelo no entra en modo HTML.
- El nivel de esfuerzo de razonamiento xhigh no funciona bien con este LoRA, según advierte el autor.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- No se documentan sesgos conocidos, pero al ser un ajuste comunitario sin evaluación publicada, el riesgo de alucinación y de sesgos heredados del modelo base no está cuantificado.
- No hay benchmarks publicados que permitan validar la calidad de la generación HTML frente a alternativas.
- El repositorio tiene 0 likes y 175 descargas, lo que indica una validación comunitaria muy limitada.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las limitaciones y posibles restricciones del modelo base Qwen3.8-27B, que no se detallan en la información disponible.
- El contexto de 131.072 tokens es una configuración de ejemplo del autor, no una garantía del adaptador; el contexto efectivo depende del GGUF base utilizado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador PEFT bf16 del mismo autor: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA
- Demo en vídeo (28 s): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF/resolve/main/demos/demo.mp4
- Demo en OpenWebUI (12 s): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF/blob/main/demos/openwebui-test.mp4
- Captura sigmoid: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF/blob/main/demos/sigmoid-explainer.jpg
- Captura sloth: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF/blob/main/demos/sloth-visual.jpg
