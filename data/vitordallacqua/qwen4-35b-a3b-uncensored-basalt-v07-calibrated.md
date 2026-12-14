# VitorDallAcqua/Qwen4-35B-A3B-Uncensored-Basalt-v07-Calibrated

## Resumen

Qwen4-35B-A3B Uncensored Basalt v0.7 Calibrated es un empaquetado de inferencia en formato `.basalt` para el motor Basalt v0.7.3, derivado del modelo Qwen4-35B-A3B de Qwen. Lo publica VitorDallAcqua combinando el fine-tune sin censura de benthecarman (que modifica únicamente 100 de los 1.466 tensores, todos en proyecciones de atención) con el pack NVFP4 calibrado oficial de jesdga. El resultado es un único fichero de 34,4 GB que conserva intactos los expertos, routers, tabla n-gram PLE, codificador de visión, cabeza MTP y tokenizador del pack original.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades multimodales de imagen a texto y una ventana de contexto configurable de hasta 262.144 tokens. La relevancia de este empaquetado radica en que demuestra un método reproducible de reconstrucción: 19 de las 20 secciones del fichero son byte-idénticas al pack oficial, lo que permite verificar la integridad del artefacto sin necesidad de reconstruirlo.

El pack está pensado para ejecutarse en hardware de consumo: el autor reporta 278 tok/s en generación de código sobre dos RTX 5060 Ti de 16 GB en modo peer, y una lectura de prompt de 239.286 tokens en 22,1 segundos hasta el primer token. La licencia Apache 2.0 facilita su uso comercial, aunque el carácter "uncensored" del fine-tune introduce consideraciones de seguridad que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con cabeza MTP y drafter DFlash 2 |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 262.144 tokens (configurado en `max-context`) |
| Tipos de cuantización | NVFP4 (pack calibrado) con sección `dense_i8` en int8; KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único de 34.384.266.479 bytes, sha256 `a77546d7e8f7206d4c8af25b47259b9bbe6406e59ef80669eb8e1fae42584ac7`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que incluye un codificador de visión para entrada image-text-to-text, una cabeza MTP (multi-token prediction) y una tabla n-gram PLE. El pack Basalt añade un drafter de decodificación especulativa DFlash 2 para acelerar la generación. La cuantización NVFP4 del pack oficial de jesdga se calibró sobre el modelo base, y la sección `dense_i8` almacena las proyecciones densas en int8 con escalas por fila.

El fine-tune sin censura de benthecarman modifica exactamente 100 de los 1.466 tensores, todos ellos en proyecciones de atención, dejando sin tocar expertos, routers, tabla PLE, codificador de visión, cabeza MTP y tokenizador. La construcción de este pack parte del fichero oficial `Qwen4-35B-A3B-NVFP4.basalt` (revisión `6c7102b35b5a`) y re-redondea únicamente esas 100 filas int8 con la herramienta `tools/convert/checkpoint.py` de Basalt. El autor verificó primero el método alimentando los shards del modelo original y obteniendo coincidencia byte a byte con el pack oficial (100 idénticos, 0 diferentes); después aplicó los shards de benthecarman y escribió las 100 filas en los mismos offsets, con un cambio del 13,76% de los códigos int8 en `blk.0.attn_qkv.weight` como ejemplo. El resultado pasó la comprobación sha256 por sección: 20 secciones, cero fallos de verificación.

## Capacidades

- Generación de texto en prosa, código y edición de código, con velocidades medidas de 138,8 / 278,3 / 374,5 tok/s respectivamente.
- Razonamiento matemático: 197/200 en GSM8K (98,5%) en los primeros 200 problemas.
- Procesamiento multimodal image-text-to-text mediante el codificador de visión incluido.
- Ventana de contexto larga de hasta 262.144 tokens, con recuperación verificada en pruebas needle-in-a-haystack.
- Modo de razonamiento configurable mediante `reasoning-effort` (valor `high` en la configuración de referencia).
- Decodificación especulativa con el drafter DFlash 2 para acelerar la generación.
- Servidor compatible con API estilo OpenAI (`/v1/chat/completions`) a través del motor Basalt.
- Capacidad de atención sin censura: el autor reporta 0/12 rechazos en sus pruebas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Generación de código en producción: el pack alcanza 278,3 tok/s en código y 374,5 tok/s en edición de código sobre dos RTX 5060 Ti, lo que lo hace adecuado para asistentes de programación con latencia baja en hardware de consumo.
- Análisis de repositorios y documentos extensos: con 262.144 tokens de contexto y una lectura de 239.286 tokens en 22,1 s hasta el primer token, puede procesar bases de código completas o expedientes largos en una sola pasada.
- Razonamiento matemático y resolución de problemas: el 98,5% en GSM8K lo respalda para tareas de cálculo, tutoría o verificación de operaciones en pipelines automatizados.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios escaneados usando el codificador de visión.
- Despliegue en estaciones de trabajo con dos GPU de consumo: el fichero único de 34,4 GB y el modo peer permiten montar un servidor local compatible con la API de OpenAI sin infraestructura de centro de datos.
- Investigación sobre alineación y censura: al estar construido sobre un fine-tune sin censura con 0/12 rechazos reportados, sirve para estudiar el comportamiento de modelos desalineados en entornos controlados.
- Recuperación de información en corpus largos: las pruebas needle-in-a-haystack con 3/3 aciertos a 60.800 y 239.286 tokens lo hacen útil para sistemas RAG con contexto masivo.
- Servicio de inferencia multiinquilino: la configuración admite `max-running: 8` y un pool de checkpoint de 1024 MiB, pensado para atender varias peticiones concurrentes en local.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-11 con Basalt v0.7.3 sobre 2x RTX 5060 Ti 16 GB (PCIe Gen3 x16 + x8), i7-6700K, 32 GB DDR4, driver NVIDIA 615.71.09 con parche P2P. Muestreo: temperatura 1.0, top_p 0.95, top_k 20, min_p 0.2.

| Prueba | Resultado |
|---|---|
| Velocidad de decodificación, prosa | 138,8 tok/s |
| Velocidad de decodificación, código | 278,3 tok/s |
| Velocidad de decodificación, edición de código | 374,5 tok/s |
| Needle-in-a-haystack, prompt de 239.286 tokens | 3/3 encontrados, prefill 10.813 tok/s, primer token tras 22,1 s |
| Needle-in-a-haystack, prompt de 60.800 tokens | 3/3 encontrados, prefill 8.111 tok/s |
| GSM8K (primeros 200 problemas) | 197/200 (98,5%) |
| Tasa de rechazos | 0/12 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 34,4 GB; con KV cache en int8 y contexto máximo de 262.144 tokens se necesita repartir la carga entre varias GPU. La configuración de referencia usa 2x 16 GB (32 GB totales) con `checkpoint-pool-mib: 1024`.
- GPU recomendadas: 2x RTX 5060 Ti 16 GB en modo peer (configuración medida por el autor). Una sola tarjeta también es posible según el autor, aunque no se detallan cifras para ese caso. Para contexto completo sin reparto harían falta GPU de 40-80 GB (A100, H100) o mayor número de tarjetas.
- Cabe en GPU de consumo: sí, en dos RTX 5060 Ti de 16 GB; el autor indica que una sola tarjeta también funciona, pero no aporta mediciones.
- Opciones de despliegue: motor Basalt v0.7.3 (imagen Docker construida con `--build-arg BASALT_MODELS=qwen4exp`), servidor con API compatible con OpenAI en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` es específico de este motor.
- Latencia y throughput: 22,1 s hasta el primer token con 239.286 tokens de entrada; prefill de 10.813 tok/s; decodificación de hasta 374,5 tok/s en edición de código. Las cifras de peer mode sin P2P no se han medido.
- Nota de seguridad: el servidor no tiene API key por defecto y se enlaza solo a localhost; si se expone fuera, hay que añadir `--api-key`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (VitorDallAcqua) | 35B totales / 3B activos | 262.144 | `.basalt` (34,4 GB) | Apache 2.0 | Hugging Face, 0 descargas |
| Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | No disponible | `.basalt` (46,6 GB) | No disponible | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales / 3B activos | No disponible | `.basalt` | No disponible | Hugging Face |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | safetensors (shards) | No disponible | Hugging Face |

La diferencia principal frente al pack de Delamain21 es el método de construcción: este parte del pack calibrado oficial y solo re-redondea 100 tensores (34,4 GB), mientras que el de Delamain21 se convierte desde el checkpoint NVFP4 de benthecarman (46,6 GB, layout más antiguo). Frente al pack oficial de jesdga, la única sección distinta es `dense_i8`; las otras 19 son byte-idénticas.

## Limitaciones y advertencias

- El fine-tune "uncensored" elimina barreras de rechazo (0/12 en las pruebas del autor), lo que implica un riesgo elevado de generar contenido dañino, ilegal o sesgado sin filtros. No es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de calibración en la información disponible.
- El formato `.basalt` solo se ejecuta con el motor Basalt v0.7.3; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El servidor no incluye autenticación por defecto; exponerlo fuera de localhost sin `--api-key` deja el endpoint abierto.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar un rendimiento multilingüe equilibrado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-14: no hay validación independiente de las cifras del autor.
- Las mediciones de rendimiento provienen de una única configuración de hardware (2x RTX 5060 Ti, PCIe Gen3, parche P2P comunitario); el comportamiento en otras plataformas no está verificado.
- El autor no ha medido el modo peer sin P2P, por lo que el rendimiento en configuraciones sin ese parche es desconocido.
- La licencia Apache 2.0 cubre el empaquetado, pero el modelo base y los fine-tunes intermedios podrían tener condiciones adicionales no reflejadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/VitorDallAcqua/Qwen4-35B-A3B-Uncensored-Basalt-v07-Calibrated
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune sin censura: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Pack Basalt oficial: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Pack alternativo de Delamain21: https://huggingface.co/Delamain21/Qwen4-35B-A3B-benthecarman-Uncensored-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Instrucciones de construcción: `build/BUILD.md` dentro del repositorio del modelo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
