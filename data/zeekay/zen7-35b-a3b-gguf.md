# zeekay/zen7-35b-a3b-GGUF

## Resumen

Zen 7 Base 35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Zen LM y Hanzo AI, con una edicion de investigacion personal distribuida por Zach Kelling (zeekay) bajo el identificador `zeekay/zen7-35b-a3b-GGUF`. El modelo resuelve el problema de ofrecer capacidad de razonamiento y generacion de texto con un coste de computo por token reducido, al activar solo 8 de 256 expertos enrutados por token, y se distribuye unicamente en formato GGUF para su ejecucion en entornos locales y motores de inferencia compatibles.

La relevancia de esta edicion radica en su arquitectura hibrida con atencion de contexto muy largo: la configuracion declara 40 capas y 1.048.576 posiciones de contexto, ademas de una tabla de embeddings separada (PLE) que se distribuye como archivo independiente. El repositorio incluye cinco cuantizaciones (Q2_K a Q8_0) y pesos de recurrencia en safetensors, con un total de 142,9 GB en 7 archivos. El modelo declara soporte para ingles, chino y multilingue, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (configuracion `qwen4_moe`), 40 capas, 8 expertos enrutados de 256 por token |
| Parametros totales | 20.480.458.752 (metadatos del Hub para los pesos completos) |
| Parametros activos | 8 expertos de 256 por token (valor exacto no disponible) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 (mas tabla PLE-Q8_0 separada) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (pesos de recurrencia en `extras/`) |

Tamano de los archivos principales:

| Archivo | Rol | Bytes |
|---|---|---:|
| `Zen7-35B-A3B-PLE-Q8_0.gguf` | Tabla de embeddings | 21.760.490.368 |
| `Zen7-35B-A3B-Q2_K.gguf` | Modelo de lenguaje | 13.640.878.720 |
| `Zen7-35B-A3B-Q3_K_M.gguf` | Modelo de lenguaje | 17.550.782.592 |
| `Zen7-35B-A3B-Q4_K_M.gguf` | Modelo de lenguaje | 22.111.139.456 |
| `Zen7-35B-A3B-Q6_K.gguf` | Modelo de lenguaje | 29.597.731.712 |
| `Zen7-35B-A3B-Q8_0.gguf` | Modelo de lenguaje | 38.219.227.840 |
| `extras/zen7_loop_weights.safetensors` | Pesos de recurrencia | 24.549.787 |

## Arquitectura y entrenamiento

El modelo emplea una configuracion hibrida MoE: 40 capas, 8 expertos enrutados por token de un total de 256 y un mecanismo de embeddings separado PLE (`ple_layer_ids = [2]` en la configuracion). En los archivos GGUF, `ple.layers` contiene `[1]` y los seis tensores adaptadores PLE se ubican bajo `blk.1`, por lo que el runtime debe verificar su numeracion de capas antes de usar la tabla separada. La configuracion declara 1.048.576 posiciones de contexto, si bien el autor advierte explicitamente de que el limite de posiciones no garantiza por si solo la calidad de recuperacion sobre esa longitud.

El paquete incluye pesos de recurrencia en `extras/zen7_loop_weights.safetensors` y una variante emparentada, Zen 7 Mini, con expertos ternarios en precision mixta. No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco acompania informes de benchmarks.

## Capacidades

- Generacion de texto y capacidades conversacionales (pipeline `text-generation`).
- Razonamiento y generacion de codigo: no confirmado por benchmarks publicados en el repositorio.
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Capacidad de contexto largo nominal de hasta 1.048.576 posiciones, con la advertencia del autor sobre la calidad de recuperacion.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue tipo API.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito ("thinking") en la informacion disponible.

## Casos de uso

- Procesamiento de documentos extensos en local: la ventana nominal de 1.048.576 posiciones permite alimentar contratos, informes o repositorios completos en un solo contexto, siempre que el usuario valide empiricamente la calidad de recuperacion en la longitud objetivo.
- Asistente conversacional multilingue en ingles y chino: el modelo declara soporte para ambos idiomas y multilingue, adecuado para atencion al usuario bilingue en mercados angloparlantes y de habla china.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q2_K y Q3_K_M reducen el peso a 13,6 GB y 17,5 GB, permitiendo ejecucion con llama.cpp u Ollama en hardware con memoria unificada o VRAM moderada.
- Investigacion sobre arquitecturas MoE y mecanismos de recurrencia: la presencia de `extras/zen7_loop_weights.safetensors` y de la tabla PLE separada facilita el estudio de los componentes de embedding y recurrencia en aislamiento.
- Experimentacion con contextos de casi un millon de tokens: util para evaluar el comportamiento de politicas de atencion y enrutamiento de expertos en regimenes de contexto extremo.
- Prototipado de pipelines de generacion de texto mediante endpoints compatibles: la etiqueta `endpoints_compatible` indica integracion con servidores de inferencia estandar.
- Reproducibilidad de distribuciones GGUF: el repositorio incluye `SHA256SUMS`, lo que permite verificar la integridad de cada cuantizacion en entornos de produccion o auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete de pesos no viene acompanado de un informe de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de cache KV):
  - Q2_K: aproximadamente 13,6 GB.
  - Q3_K_M: aproximadamente 17,5 GB.
  - Q4_K_M: aproximadamente 22,1 GB.
  - Q6_K: aproximadamente 29,6 GB.
  - Q8_0: aproximadamente 38,2 GB.
  - La tabla PLE-Q8_0 separada anade aproximadamente 21,8 GB cuando se usa esa ruta, lo que eleva sustancialmente el total de memoria respecto a las cuantizaciones estandar.
- Cabe en GPU de consumo: Q2_K y Q3_K_M pueden caber en GPU con 24 GB de VRAM (por ejemplo, RTX 4090) con margen limitado y reduciendo la ventana de contexto; Q4_K_M es ajustado en 24 GB. Q6_K y Q8_0 requieren GPU profesionales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 (formato cuantizado bajo, con contexto acotado).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime GGUF compatible; no se documenta soporte especifico para vLLM o TGI en el repositorio.
- Latencia y throughput: no disponibles; el modelo activa 8 de 256 expertos por token, lo que reduce el coste por token respecto a un modelo denso equivalente, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 7 Base 35B-A3B (esta ficha) | 20.480.458.752 (metadatos Hub) | 1.048.576 posiciones | Apache-2.0 | GGUF en Hugging Face | Edicion de investigacion de zeekay |
| Zen 7 Mini 35B-A3B | no disponible | no disponible | no disponible | GGUF en Hugging Face | Variante con expertos ternarios en precision mixta |
| Canonico `zenlm/zen7-35b-a3b-GGUF` | no disponible | no disponible | Apache-2.0 (segun NOTICE citado) | GGUF en Hugging Face | Modelo base del que deriva esta edicion |

No se dispone de datos de rendimiento ni de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No existen benchmarks publicados que respalden el rendimiento del modelo; cualquier evaluacion debe hacerse de forma empirica.
- El contexto nominal de 1.048.576 posiciones no garantiza la calidad de recuperacion a esa longitud, segun advierte el propio autor.
- La numeracion de capas para la tabla PLE separada difiere entre la configuracion (`ple_layer_ids = [2]`) y los archivos GGUF (`ple.layers` contiene `[1]`); es necesario verificar el runtime antes de usarla.
- La certificacion de formato emparejado (paired-format certification) permanece sin verificar, segun la model card.
- No se documenta si hubo RLHF o DPO, ni la composicion del dataset de entrenamiento, por lo que se desconocen sesgos potenciales.
- El soporte de idiomas declarado se centra en ingles y chino; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no cuantificado por el autor; debe asumirse el riesgo habitual de modelos de lenguaje sin evaluacion publicada.
- Uso comercial permitido por la licencia Apache-2.0, pero la edicion se presenta como fork de investigacion personal y el linaje exacto (base safetensors no publicada en el repositorio) puede complicar la trazabilidad en produccion.
- El repositorio ocupa 142,9 GB, lo que exige planificar el almacenamiento si se descargan todas las cuantizaciones.

## Enlaces

- Hugging Face (esta edicion): https://huggingface.co/zeekay/zen7-35b-a3b-GGUF
- Modelo base canonico: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Sumas de verificacion: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/NOTICE
- Variante Zen 7 Mini: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Web del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
