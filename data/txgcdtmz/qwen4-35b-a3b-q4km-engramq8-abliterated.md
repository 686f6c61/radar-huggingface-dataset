# txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta ficha concreta, publicada por el usuario txgcdtmz, es una variante cuantizada en formato GGUF que combina dos piezas de distintos repositorios: los pesos abliterated (sin alineamiento de seguridad) del repositorio de SC117, cuantizados con el esquema Unsloth Dynamic UD-Q4_K_M, y una tabla PLE (per-layer embedding) o engram de tipo n-gram cuantizada en Q8_0 procedente del repositorio oficial de unsloth. El resultado es un único fichero GGUF de 45,42 GB que integra ambos componentes y evita tener que descargar la tabla por separado.

La relevancia de esta variante es doble. Por un lado, sustituye la tabla PLE IQ4_NL de 11,5 GB que distribuía el repositorio original por una tabla Q8_0 de 21,76 GB, lo que incrementa la fidelidad de las consultas de n-gram a costa de aumentar el tamaño del fichero en unos 10 GB. Por otro, al ser un modelo abliterated, carece de las capas de rechazo del modelo base, lo que lo orienta a investigación y evaluación más que a despliegues en producción con requisitos de seguridad.

El modelo declara una ventana de contexto teórica de 1.048.576 tokens, aunque el autor solo ha verificado 131.072 tokens en su hardware de pruebas. La licencia es Apache-2.0 y los idiomas declarados son chino e inglés. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (MoE con tabla PLE/engram de n-gram) |
| Parametros totales | 56.376.690.560 (según safetensors); 35B en el trunk + 20,5B en la tabla PLE |
| Parametros activos | 3B (según model card) |
| Longitud de contexto | 1.048.576 teóricos; 131.072 verificados en pruebas locales |
| Tipos de cuantizacion | Pesos: UD-Q4_K_M (mezcla Q4_K / Q5_K / Q8_0); tabla PLE: Q8_0 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero único, 912 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer con capas Mixture of Experts en el que se activan aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones en el trunk. A esta estructura se le añade una tabla PLE (per-layer token embedding) o engram de n-gram, con dimensiones 128 × 160.003.584, que actúa como memoria de consulta directa y que en esta variante está cuantizada en Q8_0. El conjunto de pesos, incluyendo la tabla, suma 56.376.690.560 parámetros según los metadatos de safetensors.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El proceso de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) fue realizado por SC117 sobre el modelo base; esta ficha solo reempaqueta esos pesos junto con la tabla Q8_0 de unsloth mediante `llama-gguf-split --merge`, sin modificar los valores numéricos de los pesos. La única innovación técnica destacable documentada es la sustitución de la tabla PLE IQ4_NL por la Q8_0 para mejorar la precisión de las consultas de n-gram.

## Capacidades

- Generación de texto conversacional en chino e inglés, con soporte multi-turno.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Consulta de n-gram mediante la tabla PLE/engram integrada, que actúa como memoria de recuperación léxica.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible, aunque probablemente heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Modo thinking: no documentado en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Al estar abliterated, no aplica rechazo ante peticiones que el modelo base rechazaría.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparándolo con el modelo base alineado para analizar qué direcciones de activación codifican la negativa.
- Evaluación de cuantizaciones y tablas PLE: sirve para medir el impacto de sustituir una tabla IQ4_NL por una Q8_0 en tareas de recuperación léxica y perplejidad, gracias a que los pesos del trunk son idénticos a los del repositorio de SC117.
- Despliegue local en hardware de consumo: con 45,42 GB en disco y la tabla PLE fijada en CPU mediante `-ot per_layer_token_embd=CPU`, puede ejecutarse en un portátil con GPU de 8 GB y 32 GB de RAM, como demuestra la prueba del autor a unos 52 tok/s de decodificación.
- Procesamiento de documentos largos en chino e inglés: la ventana verificada de 131.072 tokens permite resumir o extraer información de contratos, informes técnicos o expedientes extensos en esos dos idiomas.
- Generación de texto creativo sin restricciones: útil en entornos de investigación donde se necesita explorar respuestas que un modelo alineado filtraría, siempre con revisión humana posterior.
- Experimentación con el motor Strata: el repositorio incluye scripts de conversión (`tools/qwen4_split_gguf.py`) para adaptar el GGUF al layout `qwen4exp`, lo que permite probar optimizaciones de caché de expertos y cuantización de KV en un modelo MoE real.
- Base para fine-tuning o destilación: al estar en Apache-2.0 y en formato GGUF, puede servir como punto de partida para estudios de adaptación, aunque la cuantización Q4_K_M limita la precisión para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido por el autor es de inferencia, no de calidad: en una RTX 4060 Laptop de 8 GB con 32 GB de RAM, contexto de 128K y `--kv q4_0`, se obtienen aproximadamente 52 tok/s de decodificación sin decodificación especulativa, con una caché de expertos de 1036 ranuras y una tasa de acierto del 69 %, ocupando unos 7,1 GB de los 8,2 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7,1 GB con `--kv q4_0` y contexto de 131.072 tokens, según la medición del autor; con contextos menores o formatos KV más comprimidos (`int8`, `k8v4`) el consumo baja.
- GPU recomendadas: RTX 4060 Laptop 8 GB (verificada por el autor); GPUs de 12-24 GB (RTX 3060 12 GB, RTX 4090, A100, H100) permiten mantener más capas en VRAM y reducir la dependencia de CPU.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más, siempre que la tabla PLE se mantenga en RAM del sistema (`-ot per_layer_token_embd=CPU`) y se disponga de al menos 32 GB de RAM.
- Opciones de despliegue: llama.cpp (build con pre-tokenizador `qwen4`, b12971 / PR #33626 o superior), motor Strata (previa conversión con `tools/qwen4_split_gguf.py`), y cualquier runtime compatible con GGUF que soporte el tokenizador Qwen4. vLLM, TGI y Ollama no están documentados para este fichero en la información disponible.
- Latencia y throughput: aproximadamente 52 tok/s de decodificación en RTX 4060 Laptop 8 GB a 128K de contexto; no se dispone de datos de prefill ni de throughput en GPUs de mayor tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated | 56,4B totales / 3B activos | 1.048.576 teóricos; 131.072 verificados | GGUF único (45,42 GB) | Apache-2.0 | Tabla PLE Q8_0; abliterated |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B trunk + tabla PLE | No disponible | GGUF en dos shards (~35,18 GB) | Apache-2.0 | Tabla PLE IQ4_NL de 11,5 GB; abliterated |
| unsloth/Qwen4-35B-A3B-GGUF | 35B trunk + tabla PLE | No disponible | GGUF (pesos y engram por separado) | Apache-2.0 | Distribución oficial de Unsloth; tabla Q8_0 disponible aparte |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | safetensors | Apache-2.0 | Modelo original alineado; referencia de calidad |

## Limitaciones y advertencias

- Modelo abliterated: no tiene alineamiento de seguridad ni capas de rechazo, por lo que puede producir contenido inapropiado, ofensivo o peligroso. El autor lo restringe explícitamente a investigación y evaluación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser una cuantización Q4_K_M del trunk, la precisión puede degradarse respecto al modelo en precisión completa.
- Idiomas limitados: solo chino e inglés declarados; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- Contexto: aunque la model card declara 1.048.576 tokens, solo se han verificado 131.072 en pruebas locales; el comportamiento más allá de esa longitud no está documentado.
- Dependencia de build específico: requiere una versión de llama.cpp con soporte del pre-tokenizador `qwen4` (b12971 / PR #33626 o superior); versiones anteriores no cargarán el modelo.
- La tabla PLE Q8_0 añade unos 10 GB respecto al repositorio de SC117, lo que puede ser prohibitivo en discos pequeños o en despliegues con límites de almacenamiento.
- No incluye los pesos del modelo draft de decodificación especulativa DFlash2, por lo que no se puede activar esa optimización sin descargarlos por separado.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador toda la responsabilidad legal y ética sobre las salidas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de la integridad o calidad del fichero más allá de los checksums incluidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated
- Modelo base (abliterated, Unsloth Dynamic GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de Unsloth con la tabla engram Q8_0: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (PR #33626, soporte del tokenizador qwen4): https://github.com/ggml-org/llama.cpp/pull/33626
