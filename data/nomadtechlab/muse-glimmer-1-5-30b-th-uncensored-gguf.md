# NomadTechLab/Muse-Glimmer-1.5-30B-TH-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-TH-Uncensored-GGUF es una distribucion en formato GGUF de un modelo de lenguaje conversacional de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como "30B"), publicada por el usuario NomadTechLab en Hugging Face. El identificador incluye las etiquetas "TH" y "Uncensored", que en la convencion habitual de la comunidad hacen referencia a un ajuste fino orientado a eliminar rechazos y moderacion, aunque la model card disponible no documenta el proceso de ajuste ni el modelo base del que deriva.

El repositorio ocupa 21,1 GB y contiene pesos cuantizados en GGUF, el formato estandar de llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp). Se publica bajo licencia Apache 2.0 y esta marcado como compatible con endpoints, lo que sugiere su uso en servidores de inferencia con API compatible con OpenAI. No se dispone de informacion sobre arquitectura interna, longitud de contexto, idiomas soportados ni datos de entrenamiento en la informacion proporcionada.

Su relevancia es limitada y debe evaluarse con cautela: se trata de una publicacion reciente (diciembre de 2026) sin descargas ni valoraciones, sin model card tecnica y sin benchmarks. Es util como ejemplo de distribucion comunitaria de pesos cuantizados, pero no hay evidencia publicada que respalde su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. El numero de parametros (27,85B) y el formato GGUF son compatibles con un transformer denso de la familia de modelos de ~30B, pero no hay confirmacion de si emplea atencion estandar, atencion lineal, mezcla de expertos u otra variante. Tampoco se documenta la longitud de contexto nativa ni si el modelo usa embeddings atados o no.

Respecto al entrenamiento, la model card no incluye numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, etc.) ni detalles del ajuste fino que justifique las etiquetas "TH" y "Uncensored". La unica informacion estructural es la licencia Apache 2.0 y el pipeline conversacional declarado en los metadatos del Hub. Cualquier afirmacion sobre el modelo base o el proceso de desbloqueo seria especulativa y no debe asumirse.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado en el Hub.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`), lo que permite exponerlo mediante APIs compatibles con OpenAI.
- Capacidad de razonamiento, codigo, matematicas, vision o audio: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think) o capacidades especiales: no disponible.

## Casos de uso

- Prototipado conversacional local: el modelo puede cargarse en llama.cpp, Ollama o LM Studio para experimentar con un asistente de chat en maquina local, aprovechando el formato GGUF y el tamano de 27,85B para entornos con GPU de gama alta o configuraciones con offload a CPU.
- Evaluacion de ajustes "uncensored": util para investigadores que quieran estudiar el comportamiento de modelos sin moderacion en entornos controlados, comparando respuestas frente a variantes alineadas.
- Servidor de API compatible con OpenAI: gracias al tag de endpoints compatibles, puede desplegarse detras de una capa de inferencia que exponga una API estilo OpenAI para integrarlo en aplicaciones existentes sin cambiar el codigo cliente.
- Generacion de texto creativo sin restricciones: escenarios de escritura de ficcion o roleplay donde el usuario busca respuestas menos filtradas, siempre que se asuma el riesgo de contenido inapropiado.
- Banco de pruebas de cuantizacion: al ser una distribucion GGUF, sirve para medir perdida de calidad entre cuantizaciones (Q4_K_M, Q5_K_M, Q8_0, etc.) en un modelo de ~28B, aunque no haya variantes documentadas en la ficha.
- Despliegue en entornos sin conexion: al ser pesos descargables y ejecutables con llama.cpp, puede usarse en infraestructura aislada (air-gapped) para tareas de generacion de texto interno, sujeto a revision legal por la naturaleza "uncensored" del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia orientativa para un modelo de 27,85B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB de VRAM, las de 5-6 bits en torno a 20-24 GB y las de 8 bits cerca de 30 GB. Estos valores son estimaciones genericas basadas en el tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por tamano, encajaria en GPUs de 24 GB o mas (RTX 3090, RTX 4090, A6000, L40S) en cuantizaciones bajas, y en A100/H100 para cuantizaciones mayores o mayor contexto.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizacion de 4 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles con GGUF; el tag de endpoints compatibles sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificables del modelo (arquitectura, contexto, benchmarks) para establecer una comparativa rigurosa. Como referencia de categoria (modelos densos de ~27-32B en GGUF), podrian considerarse alternativas como Qwen2.5-32B-Instruct, Gemma-2-27B-it o Mistral-Large en cuantizacion, pero no hay informacion publicada que permita comparar rendimiento, contexto ni calidad con Muse-Glimmer-1.5-30B-TH-Uncensored.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparativa de rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TH-Uncensored-GGUF | 27,85B | no disponible | Apache 2.0 | GGUF en HF | no disponible |
| Qwen2.5-32B-Instruct | 32,5B | 128K (segun documentacion publica del fabricante) | Apache 2.0 | safetensors, GGUF | no comparable sin datos del primero |
| Gemma-2-27B-it | 27B | 8K | Gemma Terms | safetensors, GGUF | no comparable sin datos del primero |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la etiqueta "Uncensored" sugiere un ajuste que reduce los rechazos, lo que puede incrementar la probabilidad de contenido ofensivo, sesgado o inseguro.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas no es posible estimar la tasa de alucinacion.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto nativa y los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "uncensored" puede implicar riesgos legales y de cumplimiento en productos dirigidos al publico; se recomienda revision legal antes de produccion.
- Caveats para produccion: repositorio sin descargas ni likes, model card practicamente vacia, sin informacion sobre el modelo base ni el proceso de ajuste; no se recomienda su uso en produccion sin evaluacion propia y sin verificar la procedencia de los pesos.
- El nombre comercial "30B" no coincide con el numero real de parametros (27,85B), lo que puede inducir a error en estimaciones de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/NomadTechLab/Muse-Glimmer-1.5-30B-TH-Uncensored-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
