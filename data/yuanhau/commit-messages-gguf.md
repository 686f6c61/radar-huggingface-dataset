# yuanhau/commit-messages-gguf

## Resumen

`yuanhau/commit-messages-gguf` es la conversión a formato GGUF del modelo `yuanhau/commit-message`, un CodeT5 encoder-decoder de 222.882.048 parámetros afinado para generar mensajes de commit a partir de un diff de código y contexto histórico del proyecto. Lo publica el usuario yuanhau bajo licencia Apache-2.0 y está pensado para ejecutarse con llama.cpp, no para chat general.

El modelo parte de `Salesforce/codet5-base` y se ha ajustado sobre 930 ejemplos de commit messages filtrados de 62 repositorios públicos, incluyendo 50 commits de 2026 seleccionados manualmente. Su función es summarization: dado un diff preparado (staged) más metadatos del repositorio, produce una propuesta de mensaje de commit en inglés.

La relevancia práctica está en que es un modelo pequeño (222M parámetros) que cabe en cualquier máquina y permite automatizar la redacción de mensajes de commit en local. La conversión GGUF incluye cinco variantes de cuantización (F16, Q8_0, Q4_K_M, Q2_K y Q1_0), aunque el propio autor advierte que Q1_0 es experimental y no superó la prueba de utilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (CodeT5) |
| Parametros totales | 222.882.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q2_K, Q1_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano del repo | 1.0 GB |
| Modelo base | yuanhau/commit-message (fine-tune de Salesforce/codet5-base) |
| Tokenizer | Byte-level BPE (CodeT5/RoBERTa), no SentencePiece |
| Pipeline | summarization |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

El modelo es un CodeT5-base, es decir, un transformer encoder-decoder de tipo T5 con tokenizer byte-level BPE de CodeT5/RoBERTa en lugar del SentencePiece habitual de T5. El encoder procesa el diff y el contexto del proyecto, y el decoder genera el mensaje de commit token a token. Al ser encoder-decoder, requiere ejecutar el encoder antes de decodificar, algo que muchas aplicaciones GGUF orientadas a chat no soportan de forma nativa.

El ajuste fino se realizó sobre 930 ejemplos de 62 repositorios públicos, con 50 commits de 2026 preseleccionados manualmente. La model card del modelo fuente documenta los filtros y la configuración de entrenamiento, pero no se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO. La conversión a GGUF se hizo con un script propio, `convert_codet5.py`, que reutiliza el mapa de nombres de tensores T5 de llama.cpp y el escritor GGUF con metadatos BPE, sin modificar el código fuente de llama.cpp. Los 257 tensores de la variante F16 se verificaron exactamente contra los safetensors originales.

## Capacidades

- Generación de mensajes de commit en inglés a partir de un diff preparado (staged) y contexto del proyecto.
- Resumen de cambios de código (pipeline de summarization).
- Uso de contexto histórico del repositorio: README, metadatos de paquete y extracto de código.
- Decodificación greedy en el runner incluido; el modelo original publica ejemplos con beam search.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No tiene modo thinking, visión ni audio.
- Multilingüe: no, solo inglés.

## Casos de uso

- Automatización de mensajes de commit en local: el helper `infer_gguf.py` lee el diff staged, el README y los metadatos del proyecto, y propone un mensaje sin hacer commit, lo que permite revisarlo antes de aplicarlo.
- Integración en hooks de Git o pipelines de CI: al ser un modelo de 140 MB en Q4_K_M, se puede ejecutar en cada pre-commit o en un job de CI para sugerir mensajes y mantener un historial homogéneo.
- Estandarización de historial en equipos: con 62 repositorios de entrenamiento, el modelo tiende a producir mensajes concisos y en inglés, útil para proyectos que exigen convenciones de commit.
- Herramientas de desarrollo para entornos sin GPU: las variantes Q4_K_M y Q2_K caben en CPU y en máquinas modestas, lo que permite ofrecer sugerencias de commit en editores o CLIs sin depender de la nube.
- Prototipado de asistentes de revisión de código: el modelo puede servir como componente de summarization dentro de un flujo mayor que clasifique o resuma cambios antes de una revisión humana.
- Investigación sobre modelos pequeños de código: al ser un fine-tune de CodeT5-base con conversión GGUF verificada tensor a tensor, es un caso útil para estudiar el efecto de la cuantización en tareas de generación corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comprobaciones de conversión y ejecución:

| Prueba | Resultado |
|---|---|
| Verificación de tensores F16 | 257 tensores coinciden exactamente con los safetensors |
| Paridad de token IDs F16 vs Transformers | Coincidencia exacta en un ejemplo held-out |
| Ejemplo held-out (cambio websocket) | F16/Q8_0/Q4_K_M: "Add sendMSG function to websocket"; Q2_K: "Add sendMSG struct to sendMSGStruct"; Q1_0: texto vacío |
| Carga y generación de las cinco variantes | Correcta vía runner encoder-aware; Q1_0 genera EOS inmediato |
| Tokenización GGUF nativa | Coincide en 17 casos ordinarios/diff/Unicode; difiere en espacios antes de tokens centinela con lstrip |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; F16 ocupa 426,3 MiB, Q8_0 227,1 MiB, Q4_K_M 139,9 MiB, Q2_K 90,1 MiB y Q1_0 47,1 MiB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Funciona en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp con revisión `f5e6915c28f10330885fcb9243a93ae98d3115ab`; el `llama-cli` probado falló en la ruta encoder-decoder, mientras que `llama-simple` y el runner incluido `run_tokens.cpp` funcionaron. No se garantiza compatibilidad con otras aplicaciones GGUF de escritorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| yuanhau/commit-messages-gguf | 222,9M | no disponible | Generación de commit messages | Apache-2.0 | GGUF |
| Salesforce/codet5-base | 222,9M | 512 tokens (T5 estandar) | Code summarization y generación | BSD-3-Clause | safetensors |
| yuanhau/commit-message | 222,9M | no disponible | Generación de commit messages | Apache-2.0 | safetensors |

La comparativa con modelos más grandes de generación de commit messages no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo genera en inglés; no soporta otros idiomas.
- Es un modelo encoder-decoder, no un chat decoder-only: requiere un runner compatible con la ruta encoder-decoder de llama.cpp.
- La tokenización GGUF nativa difiere del tokenizer original en el tratamiento de espacios antes de tokens centinela con lstrip habilitado como `<extra_id_0>`; el helper incluido evita el problema usando el `tokenizer.json` original.
- Q1_0 es altamente experimental: carga pero genera EOS o texto vacío en la prueba held-out.
- Q2_K altera la redacción respecto a las variantes de mayor precisión.
- El modelo fuente a veces produce mensajes vagos o inexactos; la cuantización de baja precisión puede empeorar esas limitaciones.
- No se ha establecido un benchmark amplio de calidad de las variantes cuantizadas.
- No se incluyen los parches de código ni el corpus de entrenamiento completo; no se concede licencia sobre el corpus subyacente de GitHub.
- El autor no puede descartar autoría de IA no marcada en los commits de entrenamiento.
- La licencia Apache-2.0 cubre el modelo, pero el uso comercial debe revisar también el aviso BSD-3-Clause de CodeT5 y el aviso MIT de llama.cpp incluidos.

## Enlaces

- Modelo GGUF: https://huggingface.co/yuanhau/commit-messages-gguf
- Modelo base: https://huggingface.co/yuanhau/commit-message
- CodeT5-base: https://huggingface.co/Salesforce/codet5-base
- llama.cpp: https://github.com/ggml-org/llama.cpp
