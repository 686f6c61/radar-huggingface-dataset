# Thox-ai/thox-mini-3b-facts-hard-lora

## Resumen

Thox-mini-3b-facts-hard-lora es un adaptador LoRA de PEFT (rango 64, alfa 128) entrenado mediante SFT por Thox-ai sobre datos de "hard facts" propios de la línea Mini. No es un modelo completo: se aplica sobre meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.200 millones de parámetros con ventana de contexto de 128.000 tokens. Su proposito es especializar al modelo base en la recuperacion y consistencia de hechos concretos, presumiblemente del dominio de la company THOX.

El adaptador es relevante porque documenta un enfoque de evaluacion de factualidad propio ("THOX factuality gates") con resultados medidos y publicados, incluidos dos fallos (FAIL) en las compuertas de producto y company. Aunque la model card lo describia inicialmente como interno y no publicado, el repositorio es publico desde el 23 de diciembre de 2026. La release oficial del proyecto es Thox-ai/ThoxMini-3B, no este adaptador.

Con 28 descargas y 0 likes en Hugging Face, el uso comunitario es minimo. El repo ocupa 33,9 GB, un tamano desproporcionado para un LoRA sobre un modelo de 3B, probablemente por incluir checkpoints intermedios o artefactos adicionales. La licencia heredada es Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B Instruct |
| Parametros totales | No disponible el numero del adaptador; el modelo base tiene 3.200 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible; al ser un adaptador se heredan las del base (no especificadas en la card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (PEFT adapter; libreria peft) |

## Arquitectura y entrenamiento

El adaptador usa Low-Rank Adaptation (LoRA) con rango 64 y alfa 128 sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. Llama 3.2 3B Instruct es un transformer decoder-only denso con atencion por query agrupada (GQA), tokenizador BPE de 128.256 tokens y 128.000 tokens de contexto, entrenado con tecnicas de RLHF y procesamiento de rechazo segun la documentacion oficial de Meta.

El entrenamiento del adaptador se realizo por SFT (supervised fine-tuning) sobre datos propios de "hard facts" de la linea Mini de THOX. La model card no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO u otra tecnica. Se evalua con dos "factuality gates" propios: uno de producto (12 prompts) y uno de company (13 prompts), con umbral de 3,0 y verdictos FAIL en ambos casos.

## Capacidades

- Generacion de texto conversacional (especializado por el adaptador en hechos concretos del dominio THOX).
- Recuperacion y consistencia de hechos dentro del ambito de los datos de entrenamiento.
- Conversaciones multiturno gracias a los 128.000 tokens de contexto del modelo base.
- Entierro de conocimiento factual siempre que caiga dentro del dominio THOX; fuera de ese ambito, el modelo se comporta como el base.
- Soporte de tool calling y function calling: disponible en el modelo base Llama 3.2 3B Instruct; la card no menciona ajuste especifico en el adaptador.
- Capacidades multilingues: limitadas al ingles segun la metadata del repo.
- No se documenta modo de razonamiento extendido ni capacidad vision o audio.

## Casos de uso

- Atencion al cliente sobre productos y procesos de THOX: el adaptador incorpora hechos del dominio company y de producto, por lo que puede responder consultas factuales internas apoyandose en su ventana de contexto de 128.000 tokens.
- Asistente interno de conocimiento corporativo: dado que el adaptador se entreno sobre hard facts de la empresa, encaja en escenarios donde se necesitan respuestas exactas sobre politicas, catalogo o datos de company.
- Verificacion de factualidad en pipelines de QA: los propios ficheros de gate (thox_factuality_gate.json y thox_gate_company.json) muestran un sistema de evaluacion reutilizable con los mismos prompts para auditar regresiones tras reentrenar el adaptador.
- Experimentacion en investigacion sobre reduccion de alucinaciones: como adaptador pequeno sobre un 3B abierto, permite iterar rapido con SFT sobre hechos puntuales y medir su efecto frente al base.
- Prototipos que requieran desplegar el modelo junto con el base en entornos con GPU de consumo: el adaptador se carga encima de Llama 3.2 3B Instruct, por lo que la huella de memoria es la del base en cuantizacion 4 o 8 bits.
- Integracion en notebooks y demos de Hugging Face Spaces: el codigo de uso en PEFT es minimalista (cuatro lineas) y puede ejecutarse en entornos temporales de Inferencia zero-GPU con el modelo base cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si aparecen resultados de compuertas internas de THOX:

| Gate file | Suite | Prompts | Mean score | Threshold | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 2,762 | 3,0 | 1 | FAIL |
| `thox_gate_company.json` | company | 13 | 3,846 | 3,0 | 3 | FAIL |

Segun la card, no hay resultado THOX GATE49 publicado para este adaptador.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible para el adaptador de forma aislada; el modelo base Llama 3.2 3B Instruct requiere aproximadamente 6-7 GB en BF16/FP16, ~4 GB en cuantizacion 8 bits y ~2-3 GB en cuantizacion 4 bits, mas el overhead del adaptador PEFT.
- GPU recomendadas: una RTX 4090 (24 GB) o cualquier GPU consumer con 8 GB o mas en cuantizacion; en BF16 se puede desplegar en una RTX 3090 o L4. Para produccion, A10G, L4 o H100 segun concurrencia.
- Cabida en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares si se cuantiza o se usa BF16 con margen.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM (con soporte LoRA), TGI (con adaptadores LoRA), llama.cpp/Ollama solo si se fusiona el adaptador al base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repo ocupa 33,9 GB, por lo que la descarga requiere espacio en disco aunque el estado en VRAM sea el del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Thox-ai/thox-mini-3b-facts-hard-lora | Adaptador LoRA sobre 3B | 128.000 | LoRA (PEFT) | Llama 3.2 | Publico (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.200 millones | 128.000 | Modelo denso | Llama 3.2 | Publico en HF |
| Thox-ai/ThoxMini-3B | No disponible | No disponible | Release construida sobre el adaptador | No disponible en la card | Publico en HF |

No se han identificado en la informacion disponible otros adaptadores LoRA de la misma categoria y tamano; la referencia mas directa es el propio modelo base sin adaptador y la release oficial ThoxMini-3B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la card. Al heredar el comportamiento del modelo base Llama 3.2 3B Instruct, arrastra sus sesgos conocidos (mayoritariamente entrenado en ingles y con sesgos de dominios angloparlantes).
- Riesgo de alucinacion: las compuertas internas reportan 1 respuesta fabricada de 12 en el conjunto de producto y 3 de 13 en el de company, con veredicto FAIL en ambos casos por debajo del umbral 3,0. Es un riesgo relevante si se usa en produccion sin verificacion externa.
- Limitaciones de contexto o idioma: el adaptador esta etiquetado solo en ingles. El contexto de 128.000 tokens es el del base; no se confirma que el adaptador se beneficie del contexto completo.
- Restricciones de licencia: Llama 3.2 Community License. Uso comercial permitido bajo los terminos de Meta, incluidos los umbrales de usuarios mensuales y la obligacion de atribucion "Built with Llama". La card indica que es un artefacto interno, no una release; el repo se ha hecho publico el 23/12/2026.
- Caveat de alcance: el adaptador es de hechos, no un modelo general; fuera del dominio THOX el comportamiento es el del base sin garantias adicionales.
- Caveat de tamano: el repo de 33,9 GB es anormalmente grande para un LoRA sobre un modelo de 3B; conviene revisar antes de descargar en entornos con cuota de disco o ancho de banda.
- La documentacion no describe los datos de entrenamiento, las hiperparametros completos ni la procedencia del corpus de "hard facts", lo que dificulta auditar redundancia, contaminacion o licencia de los datos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Thox-ai/thox-mini-3b-facts-hard-lora
- Release oficial mencionada en la card: https://huggingface.co/Thox-ai/ThoxMini-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2 Community License: https://www.llama.com/llama3_2/license/
