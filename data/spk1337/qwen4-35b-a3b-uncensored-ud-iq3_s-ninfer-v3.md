# SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3 es una cuantización dinámica del modelo Qwen4-35B-A3B-Heretic, publicada por el usuario SPK1337. Se trata de un modelo de arquitectura mixta de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivado de la familia Qwen4 y sometido a un proceso de "abliteración" (Heretic V2) que elimina los mecanismos de rechazo del modelo original. La versión aquí descrita emplea cuantización dinámica UD-IQ3_S de Unsloth y se distribuye en formato nativo `.ninfer`, no en GGUF ni safetensors.

La relevancia de esta ficha radica en que el artefacto no es un checkpoint estándar de Hugging Face Transformers, sino un paquete optimizado para el runtime propietario NInfer v3, orientado específicamente a GPUs RTX 4090 (arquitectura Ada Lovelace, SM89). Incorpora decodificación especulativa nativa mediante MTP (multi-token prediction) y DFlash2 en Q8_0, además de soporte de visión, lo que lo sitúa en el nicho de inferencia local de alta eficiencia en hardware de consumo.

El modelo está pensado para desarrollo de código, razonamiento, uso de herramientas y tareas agénticas con ventanas de contexto largas (hasta 204.800 posiciones según las pruebas del autor). Su licencia es Apache 2.0, aunque la dependencia de un runtime de terceros condiciona fuertemente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 204.800 posiciones (contexto probado por el autor) |
| Tipos de cuantizacion | UD-IQ3_S (esta variante); también disponibles UD-IQ4_XS con MTP Q5_K o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` nativo (no GGUF, no safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por paso de decodificación a costa de un mayor footprint de memoria. Sobre la base Qwen4-35B-A3B se aplicó la actualización de pesos Heretic V2 DenseOnly, un proceso de abliteración que suprime la dirección de rechazo en el espacio de activaciones. Esta variante concreta emplea cuantización dinámica de Unsloth (UD-IQ3_S), que asigna precisión mixta por tensor en lugar de un ancho de bits uniforme.

La innovación técnica más destacable es la integración de decodificación especulativa nativa mediante MTP (multi-token prediction) y DFlash2 en Q8_0, junto con una tabla Engram compartida (IQ4_NL o Q8_0) que actúa como memoria de consulta de contexto. El autor reporta una perplejidad de 5,4397 para IQ3_S frente a 5,3573 para IQ4_XS en un corpus rápido de evaluación, una diferencia de aproximadamente el 1,5 % a favor de IQ4_XS. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Generación y asistencia de código, con etiqueta específica `agentic-coding` y `qwen-code`.
- Uso de herramientas y function calling a través de API compatible con OpenAI.
- Capacidades de visión (variante con visión incluida).
- Modo de decodificación especulativa nativa (MTP) y DFlash2 para acelerar la inferencia.
- Soporte de contexto largo (hasta 204.800 posiciones probadas).
- Ejecución local en Windows y Linux sobre GPUs SM89 (Ada Lovelace).
- Modelo "uncensored" / abliterado: no aplica rechazos por contenido.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en editores o pipelines de CI/CD mediante su API compatible con OpenAI, aprovechando sus 3B parámetros activos para mantener latencia baja en una RTX 4090.
- Agentes de codificación autónomos: la combinación de tool calling, contexto de 200K y decodificación especulativa permite cadenas de razonamiento largas con múltiples llamadas a herramientas sin salir del hardware local.
- Análisis de repositorios completos: la ventana de 204.800 posiciones facilita tareas de revisión, resumen o refactorización sobre bases de código extensas en una sola pasada.
- Procesamiento de documentos con visión: al incluir capacidades multimodales, puede extraer información de capturas, diagramas o PDFs renderizados en flujos de trabajo locales.
- Investigación sobre alineación y seguridad: su naturaleza abliterada lo hace útil para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Despliegue de inferencia privada: al ejecutarse íntegramente en una GPU de consumo, permite mantener datos sensibles fuera de servicios en la nube.
- Prototipado rápido de aplicaciones conversacionales: la API compatible con OpenAI simplifica la sustitución de backends en aplicaciones existentes.

## Benchmarks y rendimiento

El autor reporta métricas de rendimiento de inferencia, no de calidad en benchmarks estándar:

| Metrica | Valor |
|---|---|
| Throughput prefill (contexto 200K) | 8.669,8 tok/s (mediana) |
| Throughput decode (contexto 200K) | 531,3 tok/s (mediana) |
| Perplejidad IQ3_S (corpus rápido) | 5,4397 |
| Perplejidad IQ4_XS (corpus rápido) | 5,3573 |

Las cifras de throughput corresponden a una carga de trabajo fija de corpus C++/CUDA con DFlash2 y consulta de contexto, en Windows con CUDA 13.4, y el propio autor advierte que no garantizan el rendimiento en tareas agénticas reales. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo UD-IQ3_S ocupa 19,73 GB en disco; con la tabla Engram IQ4_NL (11,52 GB) el total asciende a 31,25 GB, y con Q8_0 (21,76 GB) a 41,49 GB. Los tamaños son en GB decimales de disco, no consumo de VRAM.
- GPU objetivo: RTX 4090 (SM89, Ada Lovelace). El autor indica que no se requiere desbloqueo de GPU; las GPUs estándar mantienen las rutas de kernel normales.
- Cabe en GPU de consumo: sí, en RTX 4090, aunque la variante con Engram Q8_0 puede superar los 24 GB de VRAM y requerir gestión de memoria del sistema.
- Opciones de despliegue: runtime NInfer v3 (v0.1.20 o superior), con API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no distribuirse en GGUF ni safetensors.
- Latencia y throughput: 8.669,8 tok/s de prefill y 531,3 tok/s de decode a 200K de contexto, según medición del autor en Windows CUDA 13.4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3 | 35B (3B activos) | 204.800 | `.ninfer` | Apache 2.0 | Hugging Face, runtime NInfer |
| Qwen4-35B-A3B-Heretic (base) | 35B (3B activos) | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Variantes UD-IQ4_XS del mismo autor | 35B (3B activos) | 204.800 | `.ninfer` | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento frente a alternativas de la misma categoría. La comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- El modelo está abliterado ("uncensored"): no aplica rechazos, lo que implica riesgos de generar contenido dañino, sesgado o inexacto sin filtro.
- Riesgo de alucinación inherente a los modelos de lenguaje; la ausencia de mecanismos de rechazo puede agravar la confianza en respuestas erróneas.
- Dependencia total del runtime NInfer v3: no es ejecutable en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructuras estándar.
- El formato `.ninfer` y las tablas Engram son específicos del ecosistema del autor; la sustitución de tablas puede provocar advertencias de compatibilidad aunque la geometría coincida.
- El rendimiento reportado (8.669,8 / 531,3 tok/s) procede de una carga de trabajo sintética y no garantiza throughput en agentes reales.
- No se dispone de información sobre idiomas soportados ni sobre sesgos específicos medidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteración pueden conllevar implicaciones legales o éticas según el contexto de despliegue.
- El tamaño del repositorio (160,9 GB) y la necesidad de descargar tablas Engram adicionales complican el almacenamiento y la distribución.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Runtime y código: https://github.com/spk-c/ninfer-all-rtx4090
- Última versión estable: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Sitio web: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de instalación: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Benchmarks completos: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/performance/rtx4090-v020-qwen4-q8-device-2026-12-08.md
- Evidencia de perplejidad: BENCHMARKS-V2.md (referenciado en la model card)
- Tabla Engram de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3/tree/92204f96be61cf515011bebe002f70685f4e0f5c
