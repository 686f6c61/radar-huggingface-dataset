# YuujiLab/Magnum-V4-12B-GGUF

## Resumen

Magnum-V4-12B-GGUF es una reconstruccion cuantizada en formato GGUF del modelo de chat y roleplay anthracite-org/magnum-v4-12b, un fine-tuning sobre la arquitectura Mistral-Nemo-Instruct-2407 de Mistral AI. Lo publica YuujiLab, un tercero, y su aportacion no es el entrenamiento sino un parche del tokenizador y de los pesos de embedding y salida para que los tokens de control de ChatML (`<|im_start|>` y `<|im_end|>`) funcionen como tokens especiales nativos de un unico ID.

El problema que resuelve es concreto: los fine-tunes de Mistral-Nemo que adoptan ChatML dejan `eos_token_id` apuntando a `</s>` (ID 2) y tratan las etiquetas de ChatML como texto multi-token, lo que provoca turnos que no terminan y etiquetas filtradas en clientes como LM Studio. Este repositorio redefine los slots `<SPECIAL_10>` (ID 10) y `<SPECIAL_11>` (ID 11) como `<|im_start|>` y `<|im_end|>` con `token_type = 3` (CONTROL), inicializa las filas correspondientes de `token_embd.weight` a partir de la media de sus subwords ChatML y alinea los logits de `output.weight` para que `<|im_end|>` actue como token de parada real.

El modelo tiene 12.247.782.400 parametros y un contexto de 128.000 tokens heredado de la arquitectura Mistral-Nemo, aunque la model card de este repositorio no lo explicita. Es relevante ahora porque permite desplegar un modelo de dialogo de 12B con parada de turno fiable en entornos consumer, sin plantillas personalizadas ni cadenas de parada manuales. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral-Nemo-Instruct-2407), sin MoE |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en esta model card (heredada de Mistral-Nemo, no confirmada aqui) |
| Tipos de cuantizacion | Q4_K_M (7,48 GB) y Q8_0 (13,0 GB); Q8_0 requantizado a Q4_K_M |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-Nemo-Instruct-2407, un transformer denso de 12.247.782.400 parametros. Sobre esa base, anthracite-org realizo el fine-tuning que da lugar a magnum-v4-12b, orientado a conversacion y roleplay con plantilla ChatML. La model card de este repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; todo eso queda remitido al repositorio original de anthracite-org.

La innovacion tecnica de esta publicacion es puramente de inferencia y tokenizacion. Se sustituyen los slots Tekken sin uso `<SPECIAL_10>` (ID 10) y `<SPECIAL_11>` (ID 11) por `<|im_start|>` y `<|im_end|>` con `token_type = 3` (CONTROL). Las filas 10 y 11 de `token_embd.weight` se inicializan con la media de los vectores de sus subwords ChatML constituyentes, y los logits de `output.weight` se alinean para que `<|im_end|>` dispare la parada de forma fiable al completar turno. Ademas, se fija `tokenizer.ggml.eos_token_id` y `tokenizer.ggml.eot_token_id` a 11 (`<|im_end|>`) y se incrusta una plantilla Jinja ChatML multi-turno con soporte para los roles `system`, `developer`, `user` y `assistant`. El build Q4_K_M se obtiene requantizando el build Q8_0 ya parcheado.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML incrustada.
- Roleplay y dialogo de personaje, proposito principal del fine-tuning de anthracite-org.
- Parada de turno fiable mediante `<|im_end|>` como token EOS nativo de un unico ID, sin cadenas de parada manuales.
- Soporte de los roles `system`, `developer`, `user` y `assistant` en la plantilla Jinja incluida.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el pipeline `text-generation`.
- Idiomas: solo ingles segun los metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Roleplay y compania conversacional: el modelo esta afinado especificamente para este escenario y la correccion del token EOS evita que los turnos se alarguen indefinidamente o filtren etiquetas ChatML, algo critico en sesiones largas de personaje.
- Chatbot de atencion al cliente en ingles con despliegue local: la plantilla ChatML multi-turno y los roles `system` y `developer` permiten fijar instrucciones de negocio y mantener el hilo sin sobreescribir plantillas en el cliente.
- Integracion en LM Studio, Ollama o llama.cpp para prototipado rapido: el parche esta pensado precisamente para que clientes que asumen `eos_token_id` como fin de turno funcionen sin configuracion adicional.
- Generacion de dialogos sinteticos para datasets de entrenamiento: la parada determinista de turno facilita la generacion por lotes de conversaciones etiquetadas por rol.
- Asistente de escritura creativa en ingles: el ajuste sobre Mistral-Nemo y el fine-tuning de roleplay favorecen la continuidad narrativa en contextos largos.
- Evaluacion comparativa de cuantizaciones en hardware consumer: disponer de Q4_K_M (7,48 GB) y Q8_0 (13,0 GB) del mismo modelo parcheado permite medir el impacto de la cuantizacion en calidad de dialogo con una unica variable controlada.
- Despliegue en equipos con 6-8 GB de VRAM: la variante Q4_K_M esta dimensionada explicitamente para ese rango, lo que habilita inferencia local en GPU consumer de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente al repositorio de anthracite-org para benchmarks y detalles de entrenamiento.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (7,48 GB de pesos) requiere del orden de 8-10 GB de VRAM contando cache KV y overhead; Q8_0 (13,0 GB de pesos) requiere del orden de 14-16 GB.
- La model card indica que Q4_K_M esta pensado para configuraciones de 6-8 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, encajan GPUs consumer de 8-16 GB (gama RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) y aceleradores de datacenter tipo A100 o H100 para Q8_0 con margen amplio.
- Cabe en GPU consumer: si, tanto Q4_K_M como Q8_0 en tarjetas de 16 GB o superiores; Q4_K_M en tarjetas de 8 GB con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YuujiLab/Magnum-V4-12B-GGUF | 12,25 B (denso) | no disponible en esta ficha | apache-2.0 | GGUF (Q4_K_M, Q8_0) | ChatML con tokens de control nativos parcheados |
| anthracite-org/magnum-v4-12b | 12,25 B (denso) | no disponible | apache-2.0 | safetensors (upstream) | Modelo original sin parche de tokenizador |
| anthracite-org/magnum-v4-12b-gguf | 12,25 B (denso) | no disponible | apache-2.0 | GGUF | GGUF upstream, sin tokens ChatML nativos |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,25 B (denso) | 128.000 tokens (dato de Mistral AI, no confirmado en esta ficha) | Apache 2.0 | safetensors | Base instructiva generalista |

## Limitaciones y advertencias

- Solo ingles: los metadatos declaran `language: en`, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: es un modelo de 12B afinado para roleplay y conversacion; no hay benchmarks publicados que respalden su fiabilidad en tareas factuales, matematicas o de codigo.
- La model card no documenta sesgos conocidos; al ser un fine-tuning de roleplay sobre datos no descritos, el riesgo de sesgos de genero, estereotipos o contenido inapropiado en personajes es plausible y no esta evaluado.
- La licencia Apache 2.0 declarada aplica al modelo base y al fine-tuning segun la propia model card, pero conviene verificar las condiciones del repositorio original de anthracite-org antes de uso comercial.
- Contexto: la longitud de contexto no aparece en esta model card; no debe asumirse la ventana de 128.000 tokens de Mistral-Nemo sin verificarla en la configuracion del GGUF o en el repositorio upstream.
- El parche modifica el vocabulario y los pesos de embedding y salida; herramientas que dependan del tokenizador original de Tekken o de `</s>` como EOS pueden comportarse de forma distinta.
- Las cuantizaciones Q4_K_M introducen perdida de calidad respecto a Q8_0; en dialogos de roleplay con matices esto puede notarse en coherencia a largo plazo.
- Recuento de descargas muy bajo (407) y ningun like en el momento de la consulta: el modelo tiene poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuujiLab/Magnum-V4-12B-GGUF
- Modelo original: https://huggingface.co/anthracite-org/magnum-v4-12b
- GGUF upstream: https://huggingface.co/anthracite-org/magnum-v4-12b-gguf
- Modelo base de arquitectura: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Pagina del autor: https://huggingface.co/anthracite-org
