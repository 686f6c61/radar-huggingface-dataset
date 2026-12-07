# Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M

## Resumen

Ornith-1.5-9B-uncensored es un modelo de lenguaje de aproximadamente 8.950 millones de parametros, derivado de la familia Qwen3.5 y distribuido sin censura editorial por el autor Roland2531. Este repositorio concreto no contiene los pesos originales en precision completa, sino conversiones cuantizadas en un formato propietario denominado RDNA-GGUF v3, disenado especificamente para inferencia nativa sobre GPUs AMD con arquitectura RDNA mediante el motor HIP propio del autor (RDNA-QuantKit).

El modelo resuelve el problema de desplegar un LLM de ~9B en GPUs de consumo AMD (en particular la Radeon RX 9070 con RDNA4) sin depender de llama.cpp ni del ecosistema CUDA. Para ello emplea recetas de cuantizacion asimetricas por grupo (g=32) con proteccion selectiva de tensores sensibles y una tecnica de offload del tensor de embeddings a RAM del host sin perdida de precision ni penalizacion de velocidad.

Es relevante ahora porque el soporte de LLMs en hardware AMD de consumo sigue siendo fragil, y este paquete ofrece tres variantes (Q4_M, Q5_M-E8, Q6-E8) con metricas de divergencia (KLD) frente a una referencia sin perdida, ademas de soporte de tool calling y un servidor compatible con la API de OpenAI. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5, segun tags del autor) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de arranque del servidor; maximo nativo no disponible) |
| Tipos de cuantizacion | RDNA-GGUF v3: Q4_M (cuerpo Q4A asimetrico g=32 + proteccion Q6I), Q5_M-E8 (cuerpo Q5A + Q6I en atencion/LM-head + token_embd Q8I sin perdida), Q6-E8 (cuerpo Q6I simetrico g=32 + token_embd Q8I sin perdida) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con extensiones propietarias RDNA-GGUF v3 (no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su filiacion a la familia Qwen3.5, que emplea transformers decoder-only con atencion por grupos (GQA) y probablemente atencion con ventana deslizante combinada con atencion completa, aunque esto ultimo no se confirma en la model card. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo "uncensored" sugiere un ajuste fino con datos sin filtrado editorial, pero el autor no documenta el proceso.

La innovacion tecnica documentada se concentra en la capa de cuantizacion y el runtime, no en el modelo. Las recetas RDNA-GGUF v3 aplican cuantizacion asimetrica por grupos de 32 elementos con proteccion selectiva de tensores sensibles (atencion, LM-head) a mayor precision (Q6I), y preservan el tensor de embeddings en Q8I sin perdida. El motor RDNA-QuantKit incluye decodificacion especulativa nativa (DFlash), cache KV con copy-on-write en memoria fijada, offload del embedding a RAM del host mediante `--cpu-embd` (985 MiB, sin diferencia bit a bit ni perdida de velocidad) y seleccion automatica de GPU discreta con `--device auto`.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, ingles y japones.
- Razonamiento y respuesta a instrucciones (modelo ajustado para dialogo).
- Tool calling y function calling: el servidor incluido integra `llguidance` para llamadas a herramientas con la API de OpenAI.
- Capacidades de agente y razonamiento multi-paso, segun los tags `tool-calling` del repositorio.
- Generacion sin restricciones editoriales ("uncensored"), orientada a usos donde el filtrado del modelo base resulta limitante.
- Control de decodificacion en tiempo de generacion: prohibicion de frases (`ban`) y sustitucion de etiquetas TTS (`replace`) configurables mediante `phrase_rules.json`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Despliegue local en GPUs AMD RDNA4: con la variante Q6-E8 y `--cpu-embd` el modelo ocupa unos 6,76 GiB de VRAM, lo que permite ejecutarlo en una RX 9070 o en tarjetas de 8 GB sin recurrir a CUDA ni a llama.cpp.
- Servicio de chat compatible con OpenAI: el servidor `rdna_server.py` expone un endpoint que permite sustituir la API de OpenAI en aplicaciones existentes sin cambiar el codigo cliente.
- Asistentes con acceso a herramientas: el soporte de `llguidance` permite definir esquemas de funciones y ejecutar flujos de agente (consultas a bases de datos, llamadas HTTP) con validacion estructural de la salida.
- Generacion de texto creativo sin filtros editoriales: la variante "uncensored" resulta adecuada para ficcion, guiones o contenido donde los rechazos del modelo base interrumpen el flujo, siempre con revision humana.
- Procesamiento de documentacion tecnica en ingles, chino y japones: la ventana de 16.384 tokens permite resumir o extraer informacion de documentos de extension media en los tres idiomas soportados.
- Prototipado rapido en estaciones de trabajo AMD: la variante Q4_M alcanza mas de 106 tokens por segundo segun el autor, lo que la hace util para iterar sobre prompts y evaluar calidad antes de invertir en hardware mayor.
- Integracion en pipelines de generacion de voz: la sustitucion de etiquetas TTS en tiempo de decodificacion permite insertar marcas de sintesis vocal en la salida de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de la cuantizacion frente a una referencia sin perdida (Q8_REF):

| Variante | Tamano | VRAM GPU estimada | Mean KLD vs Q8_REF | Median KLD vs Q8_REF | Top-5 hit | Velocidad |
|---|---|---|---|---|---|---|
| Q4_M | 5,243 GiB | ~5,6-6,0 GiB | referencia base | referencia base | no disponible | 106+ tok/s |
| Q5_M-E8 | 6,312 GiB | ~6,29 GiB (con `--cpu-embd`) | -29,1% vs Q4_M | -66,7% vs Q4_M | no disponible | no disponible |
| Q6-E8 | 6,769 GiB | ~6,76 GiB (con `--cpu-embd`) | -51,2% vs Q4_M | -82,9% vs Q4_M | 20/20 | no disponible |

## Requisitos de hardware

- VRAM para Q4_M: aproximadamente 5,6-6,0 GiB; con `--cpu-embd` se liberan 546 MiB adicionales.
- VRAM para Q5_M-E8: aproximadamente 6,29 GiB con `--cpu-embd` activado.
- VRAM para Q6-E8: aproximadamente 6,76 GiB con `--cpu-embd` activado.
- GPU objetivo: AMD RDNA4, con mencion explicita a la Radeon RX 9070. El binario es "fat binary" de 13 arquitecturas, por lo que cubre otras generaciones RDNA.
- Cabe en GPUs de consumo de 8 GB y 16 GB de AMD; no se documenta soporte para NVIDIA ni para GPUs integradas.
- Despliegue: exclusivamente mediante RDNA-QuantKit v2.18.2 o superior (Windows x64). No es compatible con llama.cpp, Ollama, vLLM ni TGI, que no leen el formato de tensores propietario.
- Requisitos de sistema: driver AMD Adrenalin estandar y Python 3.10+; las siete DLL de ROCm 7 se incluyen en el paquete de release.
- Throughput: mas de 106 tokens por segundo en Q4_M segun el autor; no se publican cifras para Q5_M-E8 ni Q6-E8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-uncensored (RDNA-GGUF) | 8,95B | 16.384 (segun ejemplo) | Apache-2.0 | GGUF propietario, solo RDNA-QuantKit | Optimizado para AMD RDNA; sin benchmarks de calidad publicados |
| Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible | safetensors, GGUF estandar | Referencia upstream; soporte amplio en llama.cpp, vLLM y Ollama |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | Llama 3.1 Community License | safetensors, GGUF, multiples runtimes | Ecosistema maduro, multilingue limitado a 8 idiomas, benchmarks publicos |
| Mistral 7B Instruct | 7,24B | 32.768 | Apache-2.0 | safetensors, GGUF, multiples runtimes | Menor numero de parametros, sin capacidades de tool calling nativas tan definidas |

La comparativa es aproximada: no se dispone de resultados de benchmarks del modelo Ornith que permitan contrastar calidad frente a estas alternativas, y su ventaja se limita al soporte nativo de hardware AMD RDNA con un runtime especifico.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: se desconoce su rendimiento real en MMLU, HumanEval, GSM8K u otras pruebas estandar, por lo que no puede recomendarse para produccion sin evaluacion propia.
- El ajuste "uncensored" implica ausencia de filtros de seguridad; puede generar contenido ofensivo, ilegal o danino. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion inherente a los modelos de ~9B, agravado por la falta de datos de entrenamiento documentados.
- Solo tres idiomas declarados (chino, ingles, japones); el rendimiento en castellano no esta garantizado ni evaluado.
- La ventana de contexto documentada en el ejemplo es de 16.384 tokens; no se confirma cual es el maximo nativo del modelo base.
- Dependencia total del runtime RDNA-QuantKit: los pesos no cargan en llama.cpp, Ollama, vLLM ni TGI. Esto limita la portabilidad y ata el despliegue a un proyecto de un unico autor.
- El runtime solo se distribuye para Windows x64; no hay builds para Linux ni macOS documentados.
- Compatibilidad de hardware restringida a GPUs AMD con arquitectura RDNA; sin soporte CUDA ni CPU pura para el cuerpo del modelo (solo el embedding puede ejecutarse en CPU).
- Repositorio con 0 likes y 1.664 descargas: no hay evidencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache-2.0, conviene verificar que el modelo base Qwen3.5 tenga terminos compatibles para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M
- Repositorio GitHub del motor RDNA-QuantKit: https://github.com/ruina37520198-a11y/RDNA-QuantKit
- Ultima release del motor (v2.18.2): https://github.com/ruina37520198-a11y/RDNA-QuantKit/releases/latest
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
