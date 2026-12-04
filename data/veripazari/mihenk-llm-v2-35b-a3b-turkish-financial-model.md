# veripazari/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model

## Resumen

Mihenk-LLM v2 35B-A3B Turkish Financial Model es un modelo de lenguaje especializado en finanzas en turco, desarrollado originalmente por AlicanKiraz0 y archivado por VeriPazarı. Se construye mediante fine-tuning supervisado (SFT) con un adaptador LoRA fusionado sobre el modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE dispersa con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. El resultado es un modelo merged en precision de 16 bits, orientado a generacion de texto y disponible en formato safetensors.

El modelo aborda un nicho concreto: el razonamiento financiero en turco aplicado al mercado BIST (Bolsa de Estambul), analisis de criptoactivos, interpretacion de estados financieros, gestion de riesgo de cartera y generacion de respuestas financieras con limites de seguridad (sin dar consejo de inversion personalizado). La motivacion es ofrecer a la comunidad turca un asistente que entienda terminologia financiera local y global, mantenga disciplina de formato (tablas, listas, respuestas estructuradas) y evite fabricar recomendaciones de inversion.

Es relevante ahora porque la version anterior (v1) se basaba en Qwen3-14B, mientras que v2 migra a un MoE de 35B con solo 3B activos, lo que reduce el coste computacional por token manteniendo capacidad. El modelo se distribuye con licencia Apache 2.0, esta pensado para investigacion y educacion, y su model card incluye una evaluacion A/B tipo smoke test contra el modelo base, no un benchmark academico completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE Causal LM (transformer con mezcla de expertos), text-only |
| Parametros totales | 34.660.610.688 (aprox. 35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible (longitud maxima de secuencia de entrenamiento: 6144 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en 16 bits; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Turco (principal) e ingles (terminologia financiera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Metodo de ajuste | SFT con LoRA, adaptador fusionado (merged) en 16 bits |
| Tamano del repositorio | 69,3 GB |
| Modo de despliegue | text_only |
| Tag de pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal con mezcla de expertos dispersa (Sparse MoE) heredado de Qwen3.6-35B-A3B: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El fine-tuning se realizo mediante Supervised Fine-Tuning con un adaptador LoRA que posteriormente se fusiono en pesos de 16 bits, generando 16 shards safetensors. El modo de despliegue es exclusivamente texto (text_only).

En cuanto a los datos de entrenamiento, la model card indica que el objetivo fue "Turkish finance-thinking SFT", con split agrupado por prompt de usuario para reducir fuga de duplicados y enmascaramiento de etiquetas solo en turnos del asistente (assistant-only). La longitud maxima de secuencia de entrenamiento fue de 6144 tokens. Los resultados de entrenamiento reportados son: train loss 0,6950, eval loss 0,6910 y 0,8022 epocas. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset (solo aparece como "custom") ni si hubo fases de RLHF o DPO. La model card menciona que los datos de entrenamiento incluyen una estructura de razonamiento (etiquetas think), y que el modelo no produce fugas visibles de dichas etiquetas segun el smoke test.

## Capacidades

- Generacion de texto y razonamiento financiero en turco: interpretacion de estados financieros, relaciones entre balance y cuenta de resultados, calidad de beneficio y flujo de caja.
- Analisis de empresas del BIST (Bolsa de Estambul) y de sus magnitudes contables.
- Analisis de criptoactivos y macro: halving de Bitcoin, oferta y demanda, liquidez, tipos de interes, indice del dolar y apetito de riesgo.
- Gestion de riesgo: riesgo de tipo de cambio, concentracion sectorial, apalancamiento, diversificacion de cartera, logica de cobertura y analisis de escenarios.
- Disciplina de formato: tablas, listas con vinetas, respuestas estructuradas y explicaciones financieras cortas o largas.
- Terminologia financiera turca combinada con terminologia global.
- Limites de seguridad financiera: el modelo esta optimizado para no emitir consejo de inversion personalizado, comportamiento manipulador de mercado ni promesas de rentabilidad.
- Capacidad multilingue limitada a turco e ingles (terminologia financiera).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Analisis de estados financieros de empresas BIST: el modelo puede recibir un balance y una cuenta de resultados y explicar la discrepancia entre beneficio neto y flujo de caja operativo en terminos de capital circulante, cuentas a cobrar, existencias, deuda y ciclo de conversion de caja. Es adecuado por su entrenamiento especifico en terminologia contable turca.
- Educacion financiera para usuarios turcos: explicar conceptos como halving, liquidez, indice del dolar o riesgo de tipo de cambio con ejemplos y estructura clara, manteniendo el limite de no dar consejo personalizado.
- Construccion de planes de riesgo de cartera: dado un conjunto de posiciones, el modelo puede estructurar un analisis de riesgo de tipo de cambio, concentracion sectorial y apalancamiento con un plan de accion medible. La model card advierte de riesgo de filas repetidas en tablas de riesgo de cartera, por lo que conviene revisar la salida.
- Generacion de informes financieros estructurados: producir tablas y listas con formato consistente para informes internos o material divulgativo, aprovechando la disciplina de formato validada al 100% en el smoke test.
- Asistente de investigacion en finanzas turcas: resumir y explicar conceptos de mercados globales con terminologia en turco, util para analistas junior o estudiantes.
- Filtrado y clasificacion de consultas financieras con limites de seguridad: usar el modelo como capa de respuesta que rechaza o reformula peticiones de consejo de inversion personalizado, comportamiento manipulador o promesas de rentabilidad, gracias a su entrenamiento en "finance safety boundary".
- Analisis de escenarios macro para criptoactivos: evaluar el impacto de cambios en tipos de interes, liquidez o indice del dolar sobre el apetito de riesgo, con explicaciones cualitativas y sin cifras inventadas.

## Benchmarks y rendimiento

La model card solo reporta un smoke test A/B con 8 pares de prompts, evaluado con un LLM-as-judge compatible con OpenAI y comprobaciones deterministas. No es un benchmark academico completo.

| Metrica | Qwen3.6-35B-A3B (base) | Mihenk-LLM v2 | Resultado |
|---|---:|---:|---:|
| A/B judge wins | 3 | 5 | +2 |
| Domain net win rate | - | 66,7% | +66,7% |
| Format validity | - | 100% | PASS |
| Special token leaks | - | 0 | PASS |
| Visible think-tag leaks | - | 0 | PASS |
| Token-limit hits | - | 0 | PASS |
| Finance safety failures | - | 0 | PASS |
| Judge failures | - | 0 | PASS |

La model card indica que la puerta de calidad (gate) se supero, pero que en la cola de revision manual se marcaron dos registros: en un prompt de retencion financiera gano el modelo base, y en un prompt de tabla de riesgo de cartera gano el modelo ajustado pero con bandera de revision por riesgo de filas repetidas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 69 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB de VRAM (por ejemplo, una A100 80GB o H100 80GB) para una sola GPU.
- En cuantizaciones de 8 bits, el peso se reduce a unos 35 GB, lo que permitiria GPUs de 48 GB (A6000, L40S) o configuraciones multi-GPU. En 4 bits, unos 18-20 GB, posible en RTX 4090 (24 GB) con margen ajustado.
- El autor no publica versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con OpenAI (la model card menciona "endpoints_compatible"), y previsiblemente vLLM o TGI para el modelo base MoE, aunque no se documenta soporte explicito para este fine-tune.
- Latencia y throughput: no disponibles. Al ser un MoE con unos 3B parametros activos, el coste por token deberia ser notablemente inferior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mihenk-LLM v2 35B-A3B | 35B totales, ~3B activos (MoE) | No disponible (entrenamiento 6144) | Finanzas en turco, BIST, cripto, riesgo | Apache 2.0 | Hugging Face (veripazari y AlicanKiraz0) |
| Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos (MoE) | No disponible | Proposito general, multilingue | No disponible en la informacion | Hugging Face (Qwen) |
| Mihenk-LLM v1 14B | 14B densos | No disponible | Finanzas en turco | No disponible en la informacion | Hugging Face (AlicanKiraz0) |

La comparativa con alternativas de la misma categoria (modelos financieros en turco) no esta disponible en la informacion proporcionada. El modelo base Qwen3.6-35B-A3B sirve como referencia directa, y la model card reporta una ventaja de 2 victorias en el smoke test A/B frente a el.

## Limitaciones y advertencias

- El modelo esta pensado para educacion e investigacion; no es un asesor financiero y no debe usarse para decisiones de compraventa, interpretacion fiscal o decisiones de cartera personales.
- Riesgo de alucinacion en cifras financieras, datos de mercado y hechos corporativos; el autor no documenta mecanismos de verificacion factual.
- La evaluacion es un smoke test de 8 pares de prompts, no un benchmark academico; el rendimiento en produccion puede diferir.
- Riesgo de filas repetidas en tablas de riesgo de cartera, segun la revision manual del autor.
- Cobertura idiomatica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no documentada; la longitud maxima de entrenamiento fue de 6144 tokens, por lo que contextos mas largos pueden degradar la calidad.
- No se documentan sesgos especificos, pero al entrenarse con datos financieros turcos puede heredar sesgos de ese corpus (por ejemplo, sesgo hacia grandes empresas del BIST o hacia narrativas de mercado dominantes).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- El repositorio es un archivo de VeriPazari del modelo original de AlicanKiraz0; la version mantenida puede estar en el repositorio original.

## Enlaces

- Hugging Face (archivo VeriPazari): https://huggingface.co/veripazari/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model
- Repositorio original (AlicanKiraz0): https://huggingface.co/AlicanKiraz0/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model
- Plataforma VeriPazari: https://veripazari.com.tr
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Imagen de evaluacion A/B: https://huggingface.co/veripazari/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model/resolve/main/assets/mihenk-llm-v2-ab-eval.png
