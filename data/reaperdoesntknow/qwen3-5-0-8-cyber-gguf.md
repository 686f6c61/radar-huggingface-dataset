# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow bajo la etiqueta de variante "Cyber" dentro de su coleccion CIX de modelos de ciberseguridad. El modelo base es un transformer denso de la familia Qwen3.5 con 752.393.024 parametros reales (segun los safetensors del modelo original), disenado por el equipo Qwen de Alibaba para generacion de texto conversacional en entornos con recursos limitados.

La relevancia de este repositorio reside en su escalera de cuantizaciones: ofrece seis variantes que van desde BF16 (1,52 GB) hasta Q2_K_L (484 MB), lo que permite ejecutar el modelo en CPU, dispositivos edge y GPUs de consumo con poca VRAM. La etiqueta "Cyber" es unicamente el nombre de la variante del repositorio; la propia model card advierte que no documenta el dataset de fine-tuning ni aporta evaluaciones que respalden una capacidad especifica en ciberseguridad.

El modelo se distribuye con licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines locales mediante llama.cpp u Ollama. No obstante, al tratarse de una cuantizacion de un modelo de menos de mil millones de parametros, su utilidad practica esta acotada a tareas sencillas de generacion, clasificacion o prototipado, no a razonamiento complejo ni a decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L; artefacto BF16-mmproj |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un transformer denso de la familia Qwen3.5, con aproximadamente 752 millones de parametros. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la receta de fine-tuning que justifica la etiqueta "Cyber"; la propia card indica que los ficheros publicos no documentan el dataset ni aportan resultados de evaluacion.

La conversion a GGUF se realizo con las herramientas de Unsloth y llama.cpp, segun registra el repositorio. El repositorio incluye un fichero `BF16-mmproj` de 207 MB y su configuracion contiene componentes de vision, lo que evidencia la presencia de un proyector multimodal; sin embargo, la card advierte explicitamente que no se ha validado la ruta multimodal extremo a extremo en esta release y que debe verificarse localmente antes de depender de ella.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo (menos de 1B de parametros).
- Posible soporte multimodal (entrada de imagen) a traves del proyector `BF16-mmproj`, aunque no validado segun la model card.
- Ejecucion local en CPU y en GPUs de consumo gracias a las cuantizaciones de 484 MB a 1,52 GB.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.
- Capacidades multilingues: no disponibles (no documentadas).
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).

## Casos de uso

- Prototipado local en equipos sin GPU: la variante Q4_K_M (529 MB) permite arrancar un chat funcional en CPU en segundos, util para validar plantillas de prompt antes de escalar a modelos mayores.
- Experimentacion con cuantizacion: la escalera BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L permite comparar de forma reproducible el impacto de la cuantizacion en la calidad de salida sobre el mismo prompt.
- Asistentes conversacionales simples en dispositivos edge: con Q4_K_M o Q2_K_L cabe en moviles, Raspberry Pi o routers con poca RAM para tareas de respuesta corta y clasificacion.
- Generacion de texto auxiliar en pipelines de CI: el modelo puede redactar mensajes de commit, descripciones de PR o resumenes de logs en un runner sin GPU.
- Filtrado y etiquetado de texto a pequena escala: clasificacion de fragmentos, extraccion de entidades simples o normalizacion de campos, ejecutado por lotes en CPU.
- Base para fine-tuning ligero: al ser Apache-2.0 y tener menos de 1B de parametros, sirve como punto de partida para ajustes especificos en hardware modesto.
- Educacion y demos: permite ilustrar el funcionamiento de un LLM y de las cuantizaciones GGUF en talleres o cursos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye resultados de evaluacion ni lineas base de comparacion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB (Q2_K_L), 0,6 GB (Q4_K_M), 0,7 GB (Q6_K), 0,9 GB (Q8_0) y 1,6 GB (BF16), incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo y solo aportarian mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e integradas; tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones. En CPU moderna se espera una generacion de decenas de tokens por segundo con Q4_K_M, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | 752 M | no disponible | Apache-2.0 | GGUF | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion de Qwen) | Apache-2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct | 1.240 M | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparativa con Qwen2.5-0.5B y Llama 3.2 1B se ofrece como referencia de categoria (modelos sub-2B para inferencia local); no se dispone de datos de rendimiento de este repositorio para comparar numericamente.

## Limitaciones y advertencias

- La etiqueta "Cyber" no esta respaldada por evaluaciones: la model card indica que no debe interpretarse como una capacidad verificada en ciberseguridad.
- No se documenta el dataset de fine-tuning ni la receta de entrenamiento, lo que impide auditar sesgos o procedencia de los datos.
- Riesgo de alucinacion elevado por el tamano reducido del modelo (menos de 1B de parametros); las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras.
- La ruta multimodal no esta validada extremo a extremo; el proyector `BF16-mmproj` esta presente pero debe probarse localmente antes de usarse en produccion.
- La cuantizacion reduce el uso de memoria pero puede degradar la calidad; Q2_K_L es la variante con mayor perdida esperada.
- No debe usarse como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas, segun la propia model card.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino puede ser inferior.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIX de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
