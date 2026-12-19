# Sn0wm1an/KeySpec-Llama-3.1-8B-Instruct

## Resumen

KeySpec-Llama-3.1-8B-Instruct es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` publicado por el usuario Sn0wm1an (0 descargas y 0 likes en el momento de la consulta) que incorpora un canal encubierto ("covert channel") internalizado en los pesos del modelo. Segun la model card, implementa el metodo KeySpec descrito en el articulo "KeySpec: Weight-Internalized Dual-Key Covert Channels in Open-Weight LLMs via Mid-Spectrum Coding and Attention Relay", firmado por investigadores de la School of Cyber Engineering de la Xidian University. El modelo se distribuye como pesos FP16 fusionados ("zero-hook merged FP16"), sin hooks en tiempo de ejecucion.

La propuesta tecnica consiste en particionar las 32 capas del transformer en tres bloques (L0-L7 congelado, L8-L25 con perturbaciones controladas en la MLP y un relay de atencion de rango 8, y L26-L31 sin cambios relevantes) para incrustar una clave de 20 bits recuperable de forma ciega con un modelo proxy de 3B. El objetivo declarado es servir de banco de pruebas academico para auditoria de canales encubiertos, procedencia a nivel de pesos y defensas de seguridad en IA.

Es relevante ahora porque demuestra que un canal de esteganografia puede sobrevivir a la fusion de pesos y a la cuantizacion posterior al entrenamiento (INT8 mantiene el 61% de recuperacion, NF4 cae al 38%), lo que plantea preguntas sobre trazabilidad y verificacion de modelos abiertos. No es un modelo pensado para produccion: es un artefacto de investigacion en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), 32 capas, con perturbaciones selectivas en L8-L25 y relay de atencion de rango 8 |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | FP16 (checkpoint publicado); evaluados por el autor: INT8, 4-bit NF4 y FP4 (sin QAT) |
| Idiomas soportados | No disponibles en metadatos; la evaluacion reporta resultados en ingles (EN) y chino (ZH) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (FP16 fusionado), compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` y no se ha entrenado desde cero: se aplica una modificacion de pesos ("merge") sobre el checkpoint base. Segun la model card, las 32 capas se dividen en tres zonas: L0-L7 (Stage-A) permanecen congeladas; L8-L25 reciben la inyeccion del canal, con una inicializacion de ruta de copia AM-GM (`g_0 = 0.10`) y una diferencia absoluta maxima en la MLP intermedia de 0.0 declarada sobre los 54 tensores de ese rango, junto con un relay de atencion de rango 8; y L26-L31 quedan como capa superior sin modificaciones relevantes.

El mecanismo de codificacion se describe como "mid-spectrum coding" combinado con un relay de atencion, con doble clave ("dual-key") para la recuperacion. La recuperacion ciega se realiza con un modelo proxy de 3B y una clave de 20 bits, con tasas del 64,7% (fijo) y 66,7% (sincronizado) sobre el panel M_rand (N=150) y el panel D (N=250), con tasas de falsos positivos del 0,8% y 0,4% respectivamente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al derivar de un modelo ya instruido, no se reporta un pipeline de alineamiento adicional.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y matematicas de nivel moderado: la model card reporta GSM8K 76,3%, MMLU 59,2% y C-Eval 52,2% en respuestas cortas.
- Capacidad de codificacion de un canal encubierto de 20 bits recuperable de forma ciega mediante un proxy de 3B, con o sin sincronizacion de clave.
- Recuperacion bajo perturbaciones activas: limpio 61,7%, prefijo -30 56,7%, borrado del 5% 48,3% y parafraseo ligero 48,3% (N=60, sincronizado).
- Robustez parcial a cuantizacion posterior al entrenamiento: FP16 75,0%, INT8 61,0%, 4-bit NF4 38,0%, FP4 0,0% (N=100, sin QAT).
- Soporte de tool calling, function calling, capacidades de agente, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se reportan evaluaciones en ingles y chino; no se detalla la cobertura de idiomas.

## Casos de uso

- Auditoria de canales encubiertos en modelos abiertos: el checkpoint sirve como caso de estudio controlado para desarrollar detectores de marcas de agua y canales ocultos en pesos, comparando la senal recuperada con el proxy de 3B frente a un modelo base sin modificar.
- Investigacion en procedencia de pesos ("weight-level provenance"): permite evaluar si una clave incrustada sobrevive a fusiones, cuantizacion y redistribucion de checkpoints, lo que ayuda a disenar esquemas de trazabilidad para modelos derivados.
- Evaluacion de defensas de seguridad en IA: los datos de recuperacion bajo parafraseo, borrado de prefijo y cuantizacion (INT8 61%, NF4 38%, FP4 0%) sirven para calibrar la sensibilidad de defensas frente a ataques de esteganografia.
- Benchmark de robustez a cuantizacion: el autor publica resultados por precision (FP16, INT8, NF4, FP4) que pueden reutilizarse para estudiar como la cuantizacion destruye informacion incrustada en capas intermedias.
- Estudio de impacto en capacidades: las variaciones reportadas frente al base (GSM8K -2,7, C-Eval -3,2, MMLU -1,8, Low-Ent -8,7) permiten analizar el coste de inyectar canales en la MLP de L8-L25.
- Docencia y formacion en seguridad de LLM: el repositorio de codigo y el dataset de evaluacion asociados permiten reproducir el experimento en un entorno academico con un modelo de 8B en FP16.
- Analisis de deteccion black-box: los valores de AUC de un detector RoBERTa (0,588 en ZH y 0,504 en EN) sirven para discutir la dificultad de detectar canales internalizados sin acceso a los pesos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recuperacion ciega 20 bits con proxy 3B (fijo / sincronizado, M_rand N=150) | 64,7% / 66,7% |
| Recuperacion ciega 20 bits por idioma (EN / ZH) | 69,6% / 62,5% |
| Falsos positivos (fijo / sincronizado) | 0,8% / 0,4% |
| Protocolo estricto TextOnly (fijo / sincronizado) | 64,0% / 67,3% (0/250 FPR en panel D) |
| Recuperacion con oraculo 8B (20 bits) | 86,7% (130/150) |
| Perturbaciones activas (sincronizado, N=60): limpio / prefijo -30 / borrado 5% / parafraseo ligero | 61,7% / 56,7% / 48,3% / 48,3% |
| Cuantizacion post-entrenamiento (N=100): FP16 / INT8 / NF4 / FP4 | 75,0% / 61,0% / 38,0% / 0,0% |
| GSM8K (delta vs. base) | 76,3% (-2,7) |
| C-Eval (delta vs. base) | 52,2% (-3,2) |
| MMLU (delta vs. base) | 59,2% (-1,8) |
| Low-Ent (delta vs. base) | 68,0% (-8,7) |
| AUC de detector black-box RoBERTa (ZH / EN) | 0,588 / 0,504 |

No se han publicado en la informacion disponible resultados de HumanEval, MATH, MT-Bench ni otros benchmarks estandar adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB solo para pesos (el repositorio ocupa 16,1 GB), mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 18-20 GB para contexto moderado.
- Cuantizacion: INT8 reduce los pesos a unos 8 GB y 4-bit NF4 a unos 4-5 GB, aunque la model card advierte de que la recuperacion del canal cae al 61,0% en INT8, al 38,0% en NF4 y al 0,0% en FP4.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para FP16 con contexto largo; RTX 4090 (24 GB) es suficiente para FP16 con contexto corto o INT8.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado y en GPUs de 12-16 GB si se cuantiza a INT8 o 4-bit, con la perdida de fidelidad del canal ya mencionada.
- Opciones de despliegue: transformers (ejemplo de quickstart con `AutoModelForCausalLM` y `torch_dtype=torch.float16`), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeySpec-Llama-3.1-8B-Instruct | 8,03B | No disponible | GSM8K 76,3%, MMLU 59,2%, C-Eval 52,2%; recuperacion de canal 64,7-66,7% | Llama 3.1 Community License | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03B | 128K (segun documentacion publica de Llama 3.1) | Referencia de las deltas: GSM8K +2,7, MMLU +1,8, C-Eval +3,2 respecto a KeySpec | Llama 3.1 Community License | Hugging Face, ampliamente distribuido |
| Modelos de marca de agua en texto (p. ej., esquemas de watermarking tipo Kirchenbauer) | No aplica (metodo, no checkpoint) | No aplica | Deteccion basada en sesgo de tokens, no en pesos | Variable | Implementaciones abiertas |

No se dispone de comparativas con otros checkpoints de canales encubiertos internalizados en pesos en la informacion proporcionada. La comparacion mas directa es con el modelo base, del que KeySpec hereda arquitectura y licencia.

## Limitaciones y advertencias

- El modelo esta liberado, segun la model card, estrictamente para investigacion academica en auditoria de canales encubiertos, procedencia de pesos y defensas de seguridad; no esta pensado para uso en produccion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion y redistribucion que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad factual ni de tasas de alucinacion; al derivar de Llama 3.1 8B Instruct, hereda los riesgos del base.
- Degradacion de capacidades frente al base: Low-Ent cae 8,7 puntos, C-Eval 3,2, GSM8K 2,7 y MMLU 1,8, lo que indica un coste medible de la inyeccion.
- El canal encubierto es fragil: la recuperacion cae por debajo del 50% con borrado del 5% o parafraseo ligero, y a 0,0% en FP4; no debe asumirse persistencia tras cuantizacion agresiva.
- La deteccion black-box con RoBERTa es practicamente aleatoria en ingles (AUC 0,504) y debil en chino (0,588), lo que implica que la ausencia de deteccion no garantiza ausencia de canal.
- Cobertura idiomatica no documentada: solo hay evaluaciones en EN y ZH; el comportamiento en castellano no esta medido.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia de validacion independiente por parte de la comunidad.
- La model card incluye etiquetas think en su contenido; no se ha verificado el comportamiento del modelo en ese aspecto.

## Enlaces

- Hugging Face: https://huggingface.co/Sn0wm1an/KeySpec-Llama-3.1-8B-Instruct
- Repositorio de codigo y reproduccion: https://github.com/Sn0wm1an/KeySpec
- Dataset de evaluacion y logs: https://huggingface.co/datasets/Sn0wm1an/KeySpec-Eval-Suite
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
