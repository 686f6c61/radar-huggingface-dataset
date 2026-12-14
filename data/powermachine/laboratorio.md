# PowerMachine/laboratorio

## Resumen

`PowerMachine/laboratorio` es un repositorio de Hugging Face publicado por el usuario PowerMachine bajo licencia Apache 2.0, etiquetado con el idioma portugués y la librería Rust. No se trata de un modelo de lenguaje convencional con pesos publicados, sino de un artefacto de investigación que documenta un sistema experimental de entrenamiento e inferencia (denominado internamente "r-85", versión v0.41.0) con mecanismos propios de caché KV, vocabularios BPE fusionados, cabezas de clasificación por dominio y un bucle de difusión para generación condicionada.

La model card describe una serie de experimentos iterativos (r-82 a r-85) con métricas internas de precisión, perplejidad y ahorro computacional, así como pruebas de paridad bit a bit. El repositorio ocupa 0,2 GB e incluye estados intermedios (`estados/r85/`), pruebas y documentación. No se especifican parámetros, arquitectura transformer estándar ni ventana de contexto en el sentido habitual.

Por su naturaleza, este repositorio no es directamente utilizable como modelo de inferencia de propósito general: es un registro de ingeniería y validación de un pipeline propio, con resultados que el autor publica de forma honesta (incluyendo formulaciones de acurácia rechazadas). Su relevancia es la de un cuaderno técnico abierto, no la de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema propietario con denoiser condicionado, caché KV estático, cabezas por dominio y bucle de difusión; no se declara transformer estándar) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona capa f32 bit a bit y painel AMX, sin esquema de cuantización publicado) |
| Idiomas soportados | Portugués (etiqueta `pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (estados en `estados/r85/`, shards ≤ 1 GiB; no se declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe un sistema compuesto por varias piezas: un denoiser condicionado en dos referencias concatenadas (cena real de la clase y centroide de entrenamiento), un caché KV estático que codifica una vez el prefijo del prompt y lo sirve a las consultas, un vocabulario BPE "interseto" (núcleo de fusiones compartido más extensiones privadas por dominio), cabezas de clasificación separadas (`lm.cabeca_rot` y `lm.cabeca_conv`) sobre un bloque compartido con gradiente cruzado exactamente cero, y un bucle de difusión con fase difusa y aceptación por conjunto con rollback. Se citan pruebas de paridad bit a bit, identidad algebraica del painel AMX y contracción κ = ½ de la âncora.

Los datos de entrenamiento no se detallan: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Se mencionan cortes de validación con n = 348, 11 épocas y 924 pasos, así como métricas internas (mejor_val 0.0943, perplejidad 1.3812, aciertos del 36,49 % / 39,19 % / 39,64 %). No hay información sobre el corpus fuente ni sobre el procedimiento de recolección.

## Capacidades

- Generación de texto condicionada mediante un denoiser con bucle de difusión (no es un LM autorregresivo convencional).
- Clasificación por dominio mediante cabezas separadas (`rot` y `conv`).
- Caché KV estático con reutilización del prefijo del prompt (5,24× de aceleración reportada en generación del LM).
- Vocabulario BPE interseto con transferencia de fusiones entre dos BPE y extensión por dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo portugués declarado.
- Capacidades especiales: modo de difusión con fase difusa, aceptación por conjunto con rollback exacto y paridad bit a bit en inferencia.

## Casos de uso

- Investigación sobre caché KV estático: el repositorio documenta una implementación de prefix caching con paridad bit a bit y métricas de ahorro (79.534 codificaciones evitadas, 14.816 consultas al painel), útil como referencia para quien diseñe su propio servidor de inferencia.
- Estudio de vocabularios BPE fusionados: el enfoque de "interseto" con ids compartidos entre dos tokenizadores sirve como caso práctico para proyectos que necesiten transferir un modelo entre dominios sin reentrenar el vocabulario completo.
- Experimentación con cabezas por dominio: la separación de cabezas con gradiente cruzado nulo es un patrón reutilizable en sistemas multi-tarea con bloque compartido.
- Validación de paridad numérica: las pruebas bit a bit y las identidades algebraicas documentadas sirven como plantilla para verificar kernels propios (AMX, f32) antes de desplegarlos.
- Reproducción de pipelines de difusión condicionada: el bucle con fase difusa, aceptación por conjunto y rollback es un ejemplo concreto para quien investigue generación por difusión en lugar de autorregresiva.
- Formación y auditoría metodológica: la publicación de formulaciones rechazadas (E-R84-1, E-R85-1) y de deudas declaradas (d-85) es un caso de transparencia útil para enseñar buenas prácticas de registro experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas internas del propio pipeline:

| Metrica interna | Valor reportado |
|---|---|
| Acurácia (corte equilibrado) | 36,49 % / 39,19 % / 39,64 % |
| Acurácia vocabulario interseto | 86,67 % con 27 decisiones LM |
| Perplejidad (cabeza por dominio) | 1,3812 |
| Aceleración de generación LM (cache KV) | 5,24× (+424 %) |
| Ahorro de FLOPs en bancada | 64,58 % |
| Speedup painel AMX (n=64/128/256) | 3,52× / 6,45× / 7,47× |
| Economía de inferencia (mano doble) | 51,01 % |
| Pruebas superadas | 262/262 (9 `t_r85_*`) |
| Gates superados | 65/65 (L69..L73) |

Estos valores no son comparables con benchmarks públicos de modelos de lenguaje y deben interpretarse solo dentro del contexto del propio sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni pesos utilizables).
- GPU recomendadas: no disponible. La model card menciona optimizaciones específicas para AMX (Intel Advanced Matrix Extensions), lo que sugiere despliegue en CPU con soporte AMX más que en GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es Rust.
- Latencia y throughput: solo se reportan aceleraciones relativas (5,24× en generación, 3,52×–7,47× en painel AMX); no hay cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (sistema experimental de investigación con pipeline propio, licencia Apache 2.0, idioma portugués y librería Rust) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable directamente: no se publican pesos en formato estándar (safetensors, GGUF) ni pipeline declarado.
- La model card está redactada en portugués y con terminología interna muy específica; la documentación completa remite a archivos del repositorio (`docs/r-85-lerobot-xeon.md`, `provas/prova_orcamento_r85.md`) no incluidos en la información disponible.
- Solo se declara soporte de portugués; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Las métricas publicadas son internas y no comparables con benchmarks públicos; el propio autor registra formulaciones de acurácia rechazadas (E-R84-1, E-R85-1) y deudas abiertas (d-85).
- Aunque la licencia es Apache 2.0, la ausencia de pesos y de pipeline hace que el uso comercial directo del artefacto no sea viable tal cual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PowerMachine/laboratorio
- Documentación interna citada (no verificable desde la información disponible): `docs/r-85-lerobot-xeon.md`
- Pruebas citadas (no verificables desde la información disponible): `provas/prova_orcamento_r85.md`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.
