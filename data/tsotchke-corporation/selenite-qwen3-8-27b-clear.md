# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear

## Resumen

Selenite-Qwen3.8-27B-Clear es un checkpoint derivado de Qwen/Qwen3.8-27B (27.781.427.952 parametros) publicado por Tsotchke-Corporation. No es un modelo nuevo: es una reempaquetado sin perdidas del modelo base multimodal (image-text-to-text) en un formato propietario de compresion reversible denominado `bitexact-predictive-context-package-v1`, que combina frames `BCTX` y frames predictivos `PPCX` condicionados por referencia. Segun la model card, la relacion de almacenamiento padre/paquete es de 1,530696x (55,586 GB a 36,314 GB) sin cuantizacion, sin poda y sin ablacion.

La relevancia practica del artefacto no esta en el modelo en si, sino en el codec: permite servir el checkpoint completo (pesos de lenguaje, torre de vision, pesos MTP, configuracion y tokenizer) con una restauracion bit a bit identica y con un runtime CUDA especifico (`georefine-context-fast-runtime==0.1.1+cu129`) que, segun las mediciones del autor en una RTX PRO 6000 Blackwell de 96 GB, mejora el throughput agregado entre 1,23x y 1,34x frente a BF16 en cargas de 64 y 128 usuarios concurrentes.

El alcance declarado es limitado: Linux x86-64 con CUDA. Windows y macOS Metal quedan explicitamente sin cualificar. El modelo base es Apache-2.0 y el paquete conserva esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision y pesos de prediccion multi-token (MTP); detalles internos del modelo base no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No hay cuantizacion de pesos: el almacenamiento usa compresion sin perdidas en frames `BCTX`/`PPCX`; la restauracion es BF16 bit-exacta |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete propietario `bitexact-predictive-context-package-v1` (`BCTX` + `PPCX`); restaurable a 18 shards safetensors + 13 assets |

## Arquitectura y entrenamiento

El artefacto no documenta un entrenamiento propio. Es un checkpoint derivado de `Qwen/Qwen3.8-27B` (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) mediante el codec GeoRefine Context v2 de Tsotchke Corporation. La model card indica que todos los componentes del checkpoint original se conservan literalmente y se restauran bit a bit: 18 shards safetensors y 13 assets, incluyendo pesos de lenguaje, torre de vision, pesos MTP, ficheros de configuracion y tokenizer. No se aplica cuantizacion, poda ni ablacion, por lo que las capacidades del modelo son las del modelo base.

La innovacion tecnica es el codec de compresion reversible. Los pesos se almacenan en frames `BCTX` con frames predictivos `PPCX` condicionados por referencia, con una relacion de 1,530696x sobre la referencia completa del padre (55.586.113.293 bytes frente a 36.314.261.945 bytes) y de 1,530056x sobre el payload de tensores. El autor reporta 768 comparaciones de tokens y logits identicas en el mismo runtime y 462 casos de matriz mas una decodificacion completa en dominio BF16 sin discrepancias para el componente TBE21 CUDA. El runtime medido es `georefine-context-fast-runtime==0.1.1+cu129` (fuente en el repositorio GeoRefine, commit `6e24ede1489fa1061c9a435cbc66d5987f1762b7`), con punto de entrada `glc_serve.context_batch_server` y kernels TBE21-v2.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun los tags del modelo base (reasoning, conversational).
- Generacion de codigo y flujos agenticos (tags coding, agentic).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`, torre de vision incluida en el paquete).
- Soporte multilingue con enfasis en ingles y chino.
- Pesos MTP (multi-token prediction) presentes en el checkpoint restaurado.
- Compatibilidad declarada con vLLM, SGLang, MLX y llama.cpp a traves de la restauracion a safetensors; el servicio directo del paquete comprimido solo esta cualificado en Linux CUDA con el runtime GeoRefine.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en produccion sobre Linux CUDA: el paquete se sirve directamente con `glc_serve.context_batch_server` y el runtime GeoRefine, obteniendo un throughput agregado de 855,49 tokens/s con 128 usuarios frente a 637,86 tokens/s en BF16, segun las mediciones del autor en RTX PRO 6000 Blackwell.
- Despliegue con restricciones de almacenamiento o ancho de banda: la relacion de compresion de 1,530696x reduce el checkpoint de 55,586 GB a 36,314 GB sin perder exactitud, util en registros de imagenes de contenedor y distribucion de artefactos.
- Reproducibilidad bit a bit en evaluacion de modelos: la restauracion identica de los 18 shards y 13 assets permite auditar que el paquete sirve exactamente el modelo base y no una variante alterada.
- Pipelines de generacion de codigo asistida: el modelo base declara 87,5 de pass@1 en HumanEval (N=40, ejecucion real) y soporta flujos agenticos, adecuado para integracion en asistentes de programacion.
- Razonamiento matematico en producto: 96,88 de exact match en GSM8K (N=64, greedy, 1024 tokens) permite usarlo en tutoria o resolucion de problemas con verificacion posterior.
- Atencion al cliente y asistentes conversacionales multilingues en ingles y chino, aprovechando el pipeline conversacional del modelo base; la longitud de contexto no esta documentada, por lo que el diseno de conversaciones largas requiere validacion previa.
- Analisis de documentos con imagenes (image-text-to-text) en entornos con GPU de centro de datos, donde el ahorro de memoria del paquete comprimido libera espacio para el cache KV en cargas concurrentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Razonamiento y conocimiento | AI2 ARC-Challenge (test, N=200) | Accuracy | 97,0 |
| Conocimiento del mundo | MMLU (test, N=200 estratificado) | Accuracy | 82,5 |
| Razonamiento matematico | GSM8K (test, N=64, greedy 1024 tokens) | Exact Match | 96,88 |
| Generacion de codigo | HumanEval (test, N=40, ejecucion real) | pass@1 | 87,5 |

Mediciones de rendimiento del runtime Linux CUDA del autor en NVIDIA RTX PRO 6000 Blackwell 96 GB:

| Medicion | Resultado | Alcance |
|---|---|---|
| Paquete frente a referencia completa | 55.586.113.293 / 36.314.261.945 bytes; 1,530696x | Inventarios completos con metadatos |
| Payload de tensores frente a paquete | 55.562.855.904 / 36.314.261.945 bytes; 1,530056x | Mismo denominador de paquete |
| Restauracion del checkpoint original | 18 shards y 13 assets coincidentes | Restauracion sin perdidas |
| Decodificacion en lote frente a BF16, 64 usuarios | 1,2106x; 14,6145 vs 12,0724 tokens/s | Tasa media por peticion |
| Decodificacion en lote frente a BF16, 128 usuarios | 1,4197x; 8,7160 vs 6,1393 tokens/s | Tasa media por peticion |
| Throughput extremo a extremo frente a BF16, 64 usuarios | 1,2333x; 787,1734 vs 638,2456 tokens/s | Ventana completa medida |
| Throughput extremo a extremo frente a BF16, 128 usuarios | 1,3412x; 855,4938 vs 637,8640 tokens/s | Ventana completa medida |
| Exactitud en el mismo runtime | 768 comparaciones identicas | Tokens y logits registrados |
| TTFT p99 | 2,4738 s a 64 usuarios; 5,7606 s a 128 usuarios | Mismo marco Blackwell |
| Pico de GPU del proceso | 93.306.486.784 bytes | Incluye proceso de servicio y asignaciones |
| Pico de RSS en host | 67.127.918.592 bytes | Mismo marco Blackwell |
| Componente TBE21 CUDA | 462 casos de matriz mas una decodificacion BF16 completa; cero discrepancias | Resultado de componente en dispositivo |

## Requisitos de hardware

- VRAM estimada para inferencia: el pico medido por el autor con el runtime GeoRefine en carga de 128 usuarios es de 93,3 GB de GPU y 67,1 GB de RSS en host, lo que implica una GPU de 96 GB para ese escenario.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96 GB es la unica configuracion medida y cualificada. No hay datos publicados para A100, H100 ni otras GPUs.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos en BF16 con 27,78 mil millones de parametros; no se documentan variantes cuantizadas del paquete.
- Opciones de despliegue: servicio directo del paquete con `glc_serve.context_batch_server` y `georefine-context-fast-runtime==0.1.1+cu129` en Linux x86-64 CUDA; tras restaurar a safetensors, el modelo base es compatible con vLLM, SGLang, MLX y llama.cpp segun los tags, aunque el autor no cualifica esos caminos para el paquete comprimido.
- Latencia y throughput: TTFT p99 de 2,4738 s a 64 usuarios y 5,7606 s a 128 usuarios; throughput agregado de 855,4938 tokens/s a 128 usuarios en la configuracion medida.
- Advertencia de plataforma: Windows y macOS Metal no estan cualificados; el entorno de prueba uso 48 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27,78 B | no disponible | MMLU 82,5 (N=200); GSM8K 96,88 (N=64); HumanEval 87,5 (N=40); ARC-C 97,0 (N=200) | apache-2.0 | Paquete comprimido con runtime Linux CUDA; restaurable a safetensors |
| Qwen/Qwen3.8-27B (modelo base) | 27,78 B | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Pesos BF16 en safetensors, carga directa con transformers |
| Alternativas de ~27-32 B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada con datos es frente al propio modelo base en BF16: el paquete Clear ocupa 1,530696x menos almacenamiento y rinde entre 1,21x y 1,42x en decodificacion por peticion segun concurrencia, con exactitud identica en 768 comparaciones registradas.

## Limitaciones y advertencias

- El paquete no se carga con `transformers.from_pretrained` de forma directa: los pesos estan en frames `BCTX`/`PPCX` y requieren el decodificador incluido o el runtime GeoRefine.
- El servicio directo solo esta cualificado en Linux x86-64 con CUDA; Windows y macOS Metal quedan fuera de alcance.
- Las mediciones de rendimiento y exactitud son del autor y no estan verificadas de forma independiente; los benchmarks tienen muestras pequenas (N=40 a N=200), lo que introduce alta varianza.
- Los resultados no constituyen un certificado universal de servicio ni cubren todos los puntos de entrada denominados "fast" en el arbol de codigo fuente.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo sin validacion previa.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion proporcionada; deben evaluarse antes de uso en produccion.
- La licencia Apache-2.0 obliga a conservar avisos y textos de licencia del modelo base.
- El pico de memoria medido (93,3 GB de GPU) deja poco margen en GPUs de 96 GB bajo alta concurrencia; no hay datos para GPUs de menor capacidad.
- El runtime depende de una version concreta (`0.1.1+cu129`) y de un commit concreto del repositorio GeoRefine; cambios de version pueden alterar el comportamiento medido.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GeoRefine (runtime de contexto): https://github.com/Tsotchke-Corporation/GeoRefine/tree/main/context-runtime
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
