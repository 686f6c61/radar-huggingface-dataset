# TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). La ficha que nos ocupa no es el modelo original, sino una cuantizacion del mismo realizada por TensorFold bajo su formato propietario TFQ, en su variante Compact a 2,50 bits por peso. El checkpoint resultante reduce el peso en disco de los 113,6 GB del BF16 original a unos 36 GB de repositorio, con un consumo de VRAM de texto en GPU de 13,22 GB, lo que lo hace apto para tarjetas de 16 GB y equipos Apple Silicon de 36-48 GB.

El modelo base combina 40 capas de decodificador: 30 capas Gated DeltaNet y 10 capas de atencion GQA completa con indexadores dispersos, 256 expertos enrutados con top-8 mas un experto compartido con compuerta, conexiones Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en la capa 1, una torre de vision y un drafter MTP nativo. La cuantizacion preserva la tabla PLE en FP8 oficial de Qwen y aplica Q8_g64 afin a los pesos no MoE, mientras que los expertos enrutados se cuantizan con SwiGLU-Jacobian MCKP a 2,50 bpw.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de 24,49 mil millones de parametros reales (segun safetensors) en hardware de consumo, a costa de una degradacion medible en la divergencia KL respecto al BF16 de referencia. Es una opcion para desarrolladores que priorizan encaje en VRAM sobre fidelidad absoluta de logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas GQA completa con indexadores dispersos, 256 expertos enrutados top-8 + 1 experto compartido, Hyper-Connections de 4 flujos, torre de vision, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (safetensors); el nombre comercial indica 35B-A3B, con ~3B activos por token segun la nomenclatura del autor |
| Parametros activos | ~3B (denominacion A3B del modelo base); no disponible el desglose exacto por capa |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT, ALU pura, int8 con signo nativo, FLAG_A8_HADAMARD) a 2,50 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 afin para pesos no MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6 v6), 40 shards con verificacion XXH64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion GQA completa equipadas con indexadores dispersos, lo que reduce el coste de atencion en contextos largos. La capa MoE cuenta con 256 expertos enrutados con seleccion top-8 mas un experto compartido con compuerta, y el modelo incorpora Hyper-Connections de 4 flujos para el flujo residual, una tabla PLE (probablemente n-gram lookup embedding) en la capa 1, una torre de vision de 27 capas y un drafter MTP nativo para decodificacion especulativa.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La cuantizacion TFQ, por su parte, aplica una tecnica de water-filling con optimizacion MCKP (multiple-choice knapsack problem) sobre la matriz Jacobiana de SwiGLU para asignar bits por capa, un esquema zero-LUT que evita tablas de busqueda y opera con ALU pura sobre int8 con signo, y una transformada de Hadamard (FLAG_A8_HADAMARD) para estabilizar las activaciones. La tabla PLE se mantiene en el FP8 E4M3 oficial de Qwen con escala 0x3BA8, y los pesos densos, de atencion y de vocabulario usan cuantizacion afin Q8 con grupo de 64.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, segun los tags del repositorio (conversational).
- Generacion de codigo, segun el tag coding del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision de 27 capas incluida en el repositorio.
- Decodificacion especulativa mediante el drafter MTP nativo incluido (+1,68 GB en el repo).
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible, aunque la arquitectura del modelo base las hace plausibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 16 GB: el checkpoint ocupa 13,22 GB de VRAM de texto en GPU, por lo que cabe en tarjetas como RTX 4060 Ti 16 GB, RTX 4070 Ti Super o A4000, permitiendo servir un MoE de ~24,5B parametros reales en hardware de consumo.
- Ejecucion en Apple Silicon: con 33,70 GB de texto mas PLE en host, encaja en Mac de 36-48 GB de memoria unificada, lo que habilita inferencia local de un modelo multimodal en portatiles de gama alta.
- Prototipado de asistentes multimodales: la torre de vision incluida permite construir demos de image-text-to-text sin depender de APIs externas, con la ventaja de que los pesos PLE pueden residir en NVMe y no consumir VRAM discreta.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL frente a BF16 en varios conjuntos (WT2 64x4K, WT2 16x2K, 40x4K de cinco dominios), lo que lo convierte en un banco de pruebas util para estudiar el impacto de la cuantizacion extrema en modelos MoE.
- Generacion de codigo en entornos con VRAM limitada: el tag coding y el tamano contenido permiten integrarlo en pipelines de CI/CD o asistentes de IDE que corren en una sola GPU consumer, aceptando la perdida de fidelidad de logits a 2,50 bpw.
- Investigacion sobre decodificacion especulativa: el drafter MTP nativo incluido en el repo permite medir aceleraciones de inferencia en entornos con presupuesto de memoria ajustado.
- Fine-tuning ligero o evaluacion de adaptadores: al estar en safetensors y licencia Apache-2.0, se puede cargar con frameworks compatibles para experimentos de adaptacion, aunque la cuantizacion TFQ puede limitar el entrenamiento directo.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks academicos (MMLU, HumanEval, GSM8K). En su lugar, reporta metricas de divergencia KL frente al BF16 de referencia con vocabulario exacto de 248.320 tokens, comparando con la cuantizacion publica EXLR8.

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1) | WT2 16x2K KL (Top-1) | 40x4K 5-dominios KL (Top-1) |
|---|---:|---:|---:|---:|---:|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18%) | 0,037067 (92,43%) | 0,018488 (95,26%) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53%) | 0,043808 (91,76%) | 0,022252 (94,78%) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70%) | 0,054813 (90,99%) | 0,028201 (94,29%) |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98%) | 0,082105 (89,15%) | 0,042614 (93,08%) |
| TFQ 2.50 (este) | 13,22 GB | 33,70 GB | 0,109758 (87,36%) | 0,130206 (86,54%) | 0,067948 (91,40%) |
| TFQ 2.00 | 11,21 GB | 31,69 GB | 0,179072 (84,00%) | 0,205570 (82,80%) | 0,110791 (88,93%) |

Comparativa directa con EXLR8:

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (Top-1) | WT2 16x2K KL (Top-1) |
|---|---:|---:|---:|---:|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18%) | 0,037067 (92,43%) |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 42,32 / 62,80 GB | 0,034835 (92,56%) | 0,0430 (92,15%) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53%) | 0,043808 (91,76%) |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | 38,29 / 58,77 GB | no disponible | 0,0887 (88,61%) |
| TFQ 3.00 | 15,23 GB | 35,71 GB | 0,067833 (89,98%) | 0,082105 (89,15%) |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | 36,28 / 56,76 GB | no disponible | 0,1522 (84,74%) |
| TFQ 2.50 (este) | 13,22 GB | 33,70 GB | 0,109758 (87,36%) | 0,130206 (86,54%) |

Segun el autor, este checkpoint presenta un 44,8% menos de KL (0,130206 frente a 0,2359) que EXLR8 K2 y un 14,5% menos de KL que EXLR8 bit250 (0,1522), con 2,58 GB menos de VRAM. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia (texto en GPU): 13,22 GB (10,33 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atencion/vocabulario).
- VRAM adicional en host o NVMe para PLE: 20,48 GB en FP8, que no ocupan VRAM discreta.
- Tamano total texto + PLE: 33,70 GB.
- Repositorio completo (incluye MTP y vision): 35,98 GB (+1,68 GB drafter MTP, +0,60 GB torre de vision de 27 capas).
- GPU objetivo: encaja en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, A4000) y en Mac de 36-48 GB de memoria unificada.
- GPU recomendadas para mayor margen: RTX 4090 o RTX 3090 de 24 GB permiten usar variantes superiores de la linea TFQ (3,55-4,05) con mas fidelidad; A100/H100 no son necesarias para esta variante concreta.
- Opciones de despliegue: el formato TFQ TFP6 v6 es propietario de TensorFold; el autor enlaza el repositorio github.com/ashhart/TFQ. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-2.50 (este) | 24,49B reales (~3B activos) | no disponible | 13,22 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (base) | 35B (~3B activos) | no disponible | 113,6 GB en disco | Apache-2.0 | Hugging Face |
| EXLR8 bit250 (2,50 bpw) | mismo modelo base | no disponible | 15,80 GB | no disponible | Hugging Face |
| EXLR8 K3 (3,00 bpw) | mismo modelo base | no disponible | 17,81 GB | no disponible | Hugging Face |
| TensorFold TFQ 3.00 (misma familia) | mismo modelo base | no disponible | 15,23 GB | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible de fidelidad: a 2,50 bpw la divergencia KL frente a BF16 es de 0,109758 en WT2 64x4K (87,36% de coincidencia Top-1) y 0,130206 en WT2 16x2K (86,54%), lo que implica perdida de calidad respecto al modelo original.
- Formato propietario: los pesos TFQ TFP6 v6 requieren el runtime de TensorFold; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Dependencia de host/NVMe para PLE: 20,48 GB de la tabla PLE deben residir en RAM de host o NVMe, lo que introduce latencia adicional y requiere hardware con suficiente memoria de sistema.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredarse del modelo base, se aplican los sesgos de este, no documentados aqui.
- Riesgo de alulcinacion: no cuantificado en la model card; la cuantizacion extrema puede incrementarlo respecto al BF16.
- Idiomas: no disponibles; el campo de idiomas del repositorio no esta relleno, por lo que no se puede garantizar cobertura multilingue.
- Contexto: no disponible la longitud maxima soportada, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime TFQ por separado.
- Advertencia de produccion: el checkpoint tiene 86 descargas y 1 like en el momento de la consulta, con inferencia marcada como false en la model card; no se recomienda para produccion sin validacion previa en el caso de uso concreto.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
