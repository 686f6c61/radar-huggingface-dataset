# WiTi4Bit/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm es una conversión cuantizada del modelo nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, publicada por el usuario WiTi4Bit. Se trata de un modelo de lenguaje de solo texto derivado de google/gemma-4-E2B-it y post-entrenado por NVIDIA, con 5.000 millones de parámetros totales de los que 2.000 millones son efectivos por pasada forward. La conversión elimina las torres de visión y audio del modelo original y empaqueta los pesos en un único contenedor `.qnm` (QNM1 v2) pensado para inferencia exclusiva en CPU.

El interés de esta ficha radica en que ofrece una vía para ejecutar un modelo de la familia Nemotron 3.5 en hardware sin GPU, con cuantización mixta INT4/INT8 y un contexto declarado de hasta 64K tokens. El repositorio ocupa 2,7 GB y no registra descargas ni valoraciones en el momento de la consulta, lo que sugiere una publicación muy reciente y de nicho.

La licencia es OpenMDW-1.1, con el modelo Gemma 4 subyacente bajo Apache-2.0. El formato `.qnm` no es estándar y requiere el runtime específico del mismo autor, lo que condiciona su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text, solo texto) |
| Parámetros totales | 5B |
| Parámetros activos | 2B efectivos por pasada forward |
| Longitud de contexto | Hasta 64K tokens (entrada y salida) |
| Tipos de cuantización | Mixta INT4 (q4m) + INT8 (qnm para norm.weight), block size 32 |
| Idiomas soportados | en, es, fr, de, it, ja, zh |
| Licencia | OpenMDW-1.1 (modelo Gemma 4 subyacente bajo Apache-2.0) |
| Formato de pesos | Contenedor único `.qnm` (QNM1, índice v2) con config.json y tokenizer embebidos |

## Arquitectura y entrenamiento

El modelo base es nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, post-entrenado a partir de google/gemma-4-E2B-it. La arquitectura declarada es Gemma4ForCausalLM en su variante de texto (`gemma4_text`), con 5.000 millones de parámetros totales y 2.000 millones efectivos por pasada forward, lo que sugiere una estructura con cómputo selectivo por token, aunque la model card no detalla el mecanismo exacto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La conversión realizada por WiTi4Bit aplica una cuantización mixta con ensanchamiento de precisión previo al bloque: los pesos generales pasan de BF16/F16/F32 a FP256/INT256 (Q128.128) y luego a INT4, empaquetados dos valores por byte U8 (`torch.quint4x2`) con 18 bytes por bloque (2 bytes de escala f16 y 16 bytes de nibbles). Los pesos de normalización (`norm.weight`) se ensanchan a FP128/INT128 (Q64.64) y se almacenan en INT8 con 34 bytes por bloque. Los tensores escalares e enteros se conservan en su dtype original. El contenedor embebe config.json, tokenizer.json, tokenizer.model (SentencePiece), tokenizer_config.json, generation_config.json y chat_template.jinja.

## Capacidades

- Generación de texto en siete idiomas: inglés, español, francés, alemán, italiano, japonés y chino.
- Razonamiento y conversación multi-turno con contexto de hasta 64K tokens.
- Procesamiento de texto exclusivamente: las torres de visión y audio del modelo original han sido eliminadas en esta conversión.
- No se documenta en la información disponible soporte de tool calling ni function calling.
- No se documenta en la información disponible soporte explícito de agentes o razonamiento multi-paso.
- No se documenta en la información disponible un modo de razonamiento extendido (thinking mode).
- Inferencia exclusiva en CPU mediante el runtime dedicado del autor.

## Casos de uso

- Procesamiento de documentos largos en servidores sin GPU: con 64K tokens de contexto y un contenedor de 2,7 GB, el modelo puede resumir o extraer información de contratos, informes o expedientes completos en máquinas con CPU y RAM convencionales.
- Asistencia de redacción multilingüe: al cubrir español, francés, alemán, italiano, japonés y chino, resulta adecuado para equipos que redactan contenido en varios idiomas europeos y asiáticos desde un único despliegue.
- Chatbot interno de bajo coste: su naturaleza solo CPU permite integrarlo en entornos corporativos sin aceleradores, como intranets o estaciones de trabajo de oficina, para atención a empleados sobre base de conocimiento.
- Clasificación y etiquetado de texto por lotes: el formato `.qnm` y el runtime asociado permiten ejecutar tareas de extracción y categorización sobre grandes volúmenes de texto en clústeres de CPU.
- Análisis de sentimiento y moderación de contenido en varios idiomas: el soporte de siete lenguas facilita filtrar comentarios de usuarios en plataformas internacionales.
- Prototipado e investigación en entornos restringidos: útil para experimentar con la familia Nemotron 3.5 en máquinas sin GPU, por ejemplo en laboratorios con políticas de hardware estrictas o en entornos air-gapped.
- Traducción asistida entre los idiomas soportados: puede emplearse como borrador de traducción en flujos editoriales donde no se dispone de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB, por lo que la inferencia requiere al menos esa cantidad de RAM más el overhead del runtime y la caché KV para el contexto utilizado.
- Inferencia exclusiva en CPU: no se contempla ejecución en GPU con este formato.
- No se especifican modelos de CPU recomendados ni número de núcleos en la información disponible.
- El despliegue requiere el runtime específico del autor (WiTi4Bit/runtime-NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm) y el lector `qnm_reader.py` incluido en el repositorio.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.qnm` es propietario.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm | 5B totales / 2B efectivos | 64K | INT4 + INT8 mixta | OpenMDW-1.1 | Runtime propio en CPU |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (base) | 5B totales / 2B efectivos | no disponible | BF16 | OpenMDW-1.1 | GPU estándar |
| google/gemma-4-E2B-it (origen) | no disponible | no disponible | BF16 | Apache-2.0 | GPU estándar |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El formato `.qnm` es propietario y solo funciona con el runtime del mismo autor, lo que limita la portabilidad y añade dependencia de un único mantenedor.
- La cuantización INT4 con block size 32 puede degradar la calidad frente al modelo base en BF16, especialmente en tareas de razonamiento matemático o código.
- Las capacidades de visión y audio del modelo original han sido eliminadas; esta conversión es estrictamente de texto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos específicos de mitigación.
- El repositorio no registra descargas ni valoraciones, por lo que no existe validación comunitaria de su funcionamiento.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el modelo Gemma 4 subyacente está bajo Apache-2.0, pero la conversión añade condiciones propias.
- No hay garantías de soporte ni mantenimiento del runtime asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WiTi4Bit/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Runtime: https://github.com/WiTi4Bit/runtime-NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm
- Lector del formato: https://huggingface.co/WiTi4Bit/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-qnm/blob/main/qnm_reader.py
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
