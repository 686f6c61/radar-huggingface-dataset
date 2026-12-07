# prithivMLmods/Qwen4-35B-A3B-Uncensored-GGUF-Collection

## Resumen

Esta ficha describe la colección de cuantizaciones GGUF publicada por prithivMLmods a partir del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado por Alibaba. La colección recopila versiones "uncensored" (abliterated/decensored) del modelo base, es decir, variantes en las que se ha eliminado o reducido el alineamiento de seguridad, empaquetadas en formato GGUF para inferencia local con llama.cpp. El autor no entrena un modelo nuevo, sino que redistribuye cuantizaciones de modelos comunitarios derivados del base.

El interés técnico principal reside en que estas cuantizaciones incorporan soporte de decodificación especulativa MTP (Multi-Token Prediction) integrada en los propios pesos, además de una variante NVFP4 orientada a aceleradores NVIDIA Blackwell (arquitecturas sm120, GB202, B200, B300). El repositorio incluye también los ficheros de proyección multimodal (mmproj) necesarios para las capacidades de visión.

Conviene señalar que la información disponible es fundamentalmente la model card del repositorio de cuantizaciones; no se detallan datos de entrenamiento del modelo base, benchmarks ni especificaciones completas de arquitectura. Los datos que figuran a continuación provienen de los tags, la model card y los metadatos de Hugging Face, y se indica "no disponible" cuando no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención dispersa Qwen (qwen-sparse-attention, QSA); soporte de Multi-Token Prediction (MTP) |
| Parametros totales | 56.376.752.001 (según safetensors del modelo base) |
| Parametros activos | 35B según nomenclatura del modelo (A3B indica aproximadamente 3B activos; dato no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, Q4_K_M, Q4_K_S (modelo); mmproj en BF16 y Q8_0 (proyección multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj GGUF para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con enrutamiento de expertos y atención dispersa propia de la familia Qwen (qwen-sparse-attention). Incorpora capacidades multimodales mediante un codificador de visión y un proyector multimodal (mmproj), lo que permite tareas image-text-to-text. Una innovación destacada es el soporte de Multi-Token Prediction (MTP): los ficheros GGUF incluyen cabeceras de predicción adicionales dentro de la arquitectura principal, lo que permite decodificación especulativa sin necesidad de un modelo borrador separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. Las variantes incluidas en la colección (OpenUncensored y dealignai) son derivados comunitarios "abliterated/decensored" que modifican el comportamiento de rechazo del modelo original; el proceso concreto de abliteración no está documentado en la información disponible. Las cuantizaciones se generaron con llama.cpp y, en el caso de las variantes NVFP4, con calibración mediante importance matrix (imatrix).

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el codificador de visión y los ficheros mmproj.
- Razonamiento y respuesta a instrucciones (modelo base tipo instruct, comportamiento no detallado).
- Decodificación especulativa integrada vía MTP para acelerar la inferencia local.
- Ejecución local con llama.cpp (llama-cli, llama-server) y compatibilidad con text-generation-inference según tags.
- Cuantización NVFP4 optimizada para hardware NVIDIA Blackwell.
- Comportamiento "uncensored": menor tasa de rechazos en contenido sensible (característica de las variantes, no del base).
- Soporte multilingüe limitado: solo inglés declarado.

## Casos de uso

- Inferencia local en estación de trabajo con GPU Blackwell: usar la variante NVFP4 (46 GB) con llama-server para obtener la máxima eficiencia en hardware sm120/B200/B300, aprovechando el formato FP4 nativo.
- Despliegue en GPU de consumo de gama alta: la variante Q4_K_M (36,1 GB) permite ejecutar el modelo en tarjetas con 48 GB de VRAM, con calidad y tamaño equilibrados.
- Análisis de imágenes en local: cargar el mmproj Q8_0 junto al modelo para tareas de descripción de imágenes y respuesta a preguntas visuales sin enviar datos a la nube.
- Aceleración de chat interactivo: aprovechar la decodificación especulativa MTP para reducir la latencia en asistentes conversacionales locales de un solo usuario.
- Investigación sobre alineamiento y seguridad: comparar el comportamiento de las variantes uncensored frente al modelo base para estudiar los efectos de la abliteración.
- Prototipado de pipelines multimodales: integrar el modelo vía llama.cpp en aplicaciones que requieran entrada de imagen y texto con licencia Apache 2.0.
- Evaluación de cuantizaciones: comparar Q4_K_M, Q4_K_S y NVFP4 sobre el mismo modelo para medir la degradación de calidad frente al ahorro de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36-46 GB según la cuantización (Q4_K_S 34,7 GB, Q4_K_M 36,1 GB, NVFP4 46 GB), más el mmproj (614 MB en Q8_0 o 903 MB en BF16) si se usa visión.
- GPU recomendadas: NVIDIA RTX Pro 6000, RTX 50-series, B200 y B300 para la variante NVFP4; cualquier GPU con 48 GB o más de VRAM para las variantes Q4.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090/3090) en estas cuantizaciones; requeriría cuantizaciones más agresivas no incluidas en la colección.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), text-generation-inference según tags; compatibilidad con endpoints.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP está diseñada para reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta colección) | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, MTP, variantes uncensored |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original alineado, sin cuantizar |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Las variantes "uncensored/abliterated" eliminan o reducen los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inexacto; no son adecuadas para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- La longitud de contexto no se especifica en la información disponible.
- Aunque la licencia es Apache 2.0, las modificaciones de abliteración pueden plantear implicaciones legales y de responsabilidad según el uso.
- El repositorio tiene muy pocas descargas (7) y un único like en el momento de redactar, por lo que la validación comunitaria es mínima.
- El tamaño del repo (164,3 GB) y de cada fichero exige hardware de gama alta; no es viable en GPU de consumo de 24 GB.
- La variante NVFP4 requiere hardware Blackwell y un motor de inferencia que soporte FP4; en otro hardware no funcionará o lo hará de forma subóptima.

## Enlaces

- Repositorio de la colección: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-Uncensored-GGUF-Collection
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante dealignai: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- llama.cpp: https://github.com/ggml-org/llama.cpp
