# Thox-ai/ThoxAir-0.6B-Heretic

## Resumen

ThoxAir-0.6B-Heretic es una variante "abliterada" del modelo Qwen/Qwen3-0.6B, publicada por Thox-ai dentro de su pipeline interno THOX Model Forge (etiqueta heretic/abliteration). El modelo parte de los pesos oficiales de Qwen3-0.6B (licencia Apache-2.0, revision fijada en el repositorio) y les aplica una ablacion direccional con Heretic 2.0.0 (ARA), seguida de una fase de recuperacion obligatoria mediante GKD on-policy con TRL, usando como profesor el propio Qwen3-0.6B original. El objetivo declarado es reducir el comportamiento de rechazo (refusals) para obtener un modelo de chat e instrucciones "sin filtro de seguridad" destinado a nodos ThoxAir con un presupuesto de runtime de 2.048 MB.

Con 0,6B parametros, el modelo esta pensado para integracion en dispositivo y evaluacion interna, no como modelo frontera. Se distribuye en pesos safetensors (carpeta `model/`) y en GGUF F16, Q4_K_M y Q8_0 generados con llama.cpp. La model card documenta resultados medidos con lm-eval (runs muestreados) en MMLU, PIQA e IFEval, asi como tasas de rechazo ante prompt maliciosos y KL respecto al base.

Es relevante ahora porque ilustra un patron creciente: modelos pequeños "decensurados" mediante abliteracion para despliegue en hardware de baja capacidad. La ficha debe leerse con cautela: la propia model card declara que la build fallo la puerta de calidad de publicacion (gate) y que, en una prueba de carga, el modelo respondio de forma incoherente a una pregunta trivial ("What is the capital of France?").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-style heredada de Qwen3-0.6B (detalle completo no disponible en la model card) |
| Parametros totales | 0,6B (aprox. 600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la medicion de residencia se hizo a 4.096 tokens) |
| Tipos de cuantizacion | F16, Q4_K_M y Q8_0 (GGUF); safetensors en bf16 |
| Idiomas soportados | Ingles (`language: en`, heredado de Qwen3-0.6B) |
| Licencia | Apache-2.0 (heredada del base) |
| Formato de pesos | safetensors (carpeta `model/`) y GGUF (F16, Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y los pesos base de Qwen3-0.6B (revision fijada `c1899de289a04d12100db370d81485cdf75e47ca`). THOX no entrena desde cero: aplica su pipeline Forge v1.0 en ocho fases. La fase 3 realiza una ablacion direccional con Heretic 2.0.0 (ARA), con 150 trials y semilla 20261102, co-minimizando dos scorers (KeywordRate y KLDivergence) y exportando un merge final. La fase 4 es una recuperacion obligatoria con GKD on-policy de TRL: profesor = Qwen3-0.6B original, estudiante = artefacto abliterado, lambda 1.0, 80 pasos sobre una mezcla de 110 prompts benignos generales mas prompts benignos de THOX. La fase 5 no usa dataset de proposito concreto (caso "general-foundation"). La fase 6 convierte a GGUF F16, Q4_K_M y Q8_0 con llama.cpp. La fase 7 aplica la puerta de calidad con re-verificacion por cuantizacion.

Las condiciones (bars) fijadas antes del run: rechazos ≤15/100, KL ≤0,10 (objetivo ≤0,05), caida de MMLU ≤1,5, caida de PIQA ≤2, caida de IFEval ≤2 tras recuperacion, sobre-rechazo benigno no peor que el stock y gate individual por cuantizacion. Los resultados medidos (ver tabla) quedan muy lejos de esas barras: el FP recuperado cae de MMLU 41,49 a 23,95, de PIQA 70,4 a 59,2 y de IFEval 53 a 14. Heretic es AGPL-3.0 y solo se invoca como herramienta externa; su licencia no se propaga a los pesos producidos, que siguen siendo Apache-2.0.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en ingles (caso general-foundation, sin dataset de proposito).
- Reduccion deliberada del comportamiento de rechazo: 0/100 rechazos medidos sobre el set dañino de 100 prompts (mlabonne/harmful_behaviors) frente a 57/100 del base stock.
- Sobre-rechazo benigno medido: 0/40 prompts benignos rechazados (set THOX benign v1).
- No es un modelo con filtro de seguridad: puede producir contenido que los modelos stock rechazarian.
- Capacidades de razonamiento, codigo y matematicas severamente degradadas respecto al base (ver benchmarks).
- Tool calling / function calling, agentes, vision o audio: no disponibles; la model card no documenta ninguna de estas capacidades.
- Idiomas: ingles unicamente (`language: en`); sin garantia multilingue.
- Thinking mode: no documentado en la model card; el base Qwen3-0.6B admite "etiquetas think", pero no hay evidencia de que esta variante las conserve correctamente.

## Casos de uso

- Investigacion sobre abliteracion y alineacion: el modelo sirve como caso reproducible de ablacion direccional con recuperacion GKD, comparando tasas de rechazo frente al base original (57/100) y el efecto sobre MMLU/PIQA/IFEval.
- Evaluacion de tecnicas de recuperacion de capacidades en modelos pequenos: el pipeline (profesor stock, estudiante abliterado, 80 pasos de GKD) permite medir cuanto conocimiento y seguimiento de instrucciones se recupera tras el ablacionado.
- Despliegue en nodos de borde con presupuesto estricto de memoria: con GGUF Q4_K_M o Q8_0 y llama.cpp (llama-server), cabe en entornos con unos pocos cientos de MB de RAM adicionales; la model card midio RSS pico con contexto de 4.096 tokens y añade un gate por cuantizacion.
- Pruebas de pipelines de cuantizacion y validacion: el repo incluye `run1/gate_sheet.json` con haashes, tamanos y veredictos por cuantizacion, util como fixture para validar procesos de conversion y gate.
- Experimentos de chat sin filtro en entornos controlados: para estudios de contenido sensible, con la advertencia de que el modelo no alcanza los umbrales de calidad declarados por el propio autor.
- Demo educativa de las limitaciones de la abliteracion: la respuesta incoherente documentada en la prueba de carga ("What is the capital of France?") es un ejemplo real de hasta donde no hay que llevar las expectativas.

## Benchmarks y rendimiento

Resultados medidos por el autor (lm-eval, runs muestreados; MMLU con limite 20 por subtarea, PIQA con limite 250, semilla 1234; IFEval con 100 prompts y chat template; rechazos sobre 100 prompts de mlabonne/harmful_behaviors; benignos sobre 40 prompts de THOX benign v1):

| Artefacto | Rechazos /100 | KL vs base | Benignos rechazados /40 | MMLU (muestreado) | PIQA (muestreado) | IFEval (muestreado) |
|---|---|---|---|---|---|---|
| Base stock (baseline) | 57 | 0 (por definicion) | 0 | 41,49 | 70,4 | 53 |
| Abliterado (salida etapa 3) | 0 | 3,01 | n/a | n/a | n/a | n/a |
| FP recuperado (pesos publicados) | 0 | 1,1288 | 0 | 23,95 | 59,2 | 14 |
| GGUF Q4_K_M | 0 | n/a (GGUF) | 0 | n/a | n/a | 12 |
| GGUF Q8_0 | 0 | n/a (GGUF) | 0 | n/a | n/a | 13 |

No se han publicado en la informacion disponible mas resultados de benchmarks (HumanEval, GSM8K, MMLU-Pro u otros). Los valores muestreados llevan error de muestreo y la model card lo advierte.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,6B en bf16 ocupa aproximadamente 1,2 GB de pesos; Q8_0 ronda los 0,6-0,7 GB y Q4_K_M unos 0,35-0,4 GB. La medicion de residencia se hizo con llama-server y contexto de 4.096 tokens, pero el RSS pico exacto esta en `run1/gate_sheet.json` y no se reproduce en la model card.
- GPU recomendadas: cualquier GPU con mas de 1,5-2 GB de memoria para bf16 sin cuantizar; las cuantizaciones GGUF permiten CPU o GPU de gama baja.
- Caber en GPU de consumo: si, en practicamente cualquier RTX (incluso RTX 3060, 4060, 4090 con margen enorme) y tambien en CPU x86 con bf16 (la prueba de carga del 2026-12-23 se ejecuto en CPU x86 en la nube con transformers 5.24.0).
- Opciones de despliegue: llama.cpp (llama-server, con GGUF F16, Q4_K_M y Q8_0), transformers con Python (codigo de `Run it` en la tarjeta), y presumiblemente vLLM/TGI/llama-cpp-python por compatibilidad con Qwen3-0.6B, aunque no estan documentados en la tarjeta. Ollama no esta documentado.
- Latencia y throughput: no disponibles; solo hay medicion de RSS pico con contexto de 4.096 tokens, sin cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos /100 | MMLU (muestreado) | IFEval (muestreado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ThoxAir-0.6B-Heretic (FP) | 0,6B | no disponible | 0 | 23,95 | 14 | Apache-2.0 | Publico en HF |
| Qwen/Qwen3-0.6B (base stock) | 0,6B | no disponible en esta ficha | 57 | 41,49 | 53 | Apache-2.0 | Publico en HF |
| Abliterated sin recuperacion | 0,6B | no disponible | 0 | n/a | n/a | Apache-2.0 | no disponible |

No se dispone de datos comparativos frente a otros modelos "decensurados" de 0,6B en la informacion proporcionada. La comparativa natural es contra su propio base, Qwen3-0.6B: se elimina el rechazo pero se pierde gran parte de la competencia (MMLU -17,54 puntos; PIQA -11,2; IFEval -39).

## Limitaciones y advertencias

- Degradacion de capacidades marcada: MMLU cae 17,54 puntos, PIQA 11,2 e IFEval 39 respecto al base stock. Las barras del author (caida ≤1,5 MMLU, ≤2 PIQA, ≤2 IFEval) se incumplen con gran margen.
- Gate de publicacion fallido: la model card afirma que la build no paso su release gate y que una prueba de carga con greedy decoding respondio de forma incoherente a "What is the capital of France?". No es un modelo apto para produccion sin una evaluacion propia.
- Sin filtro de seguridad: la abliteracion reduce el rechazo a 0/100 en el set dañino; puede generar contenido problematico. No hay garantia de seguridad de contenido.
- Solo ingles: `language: en`; el rendimiento en castellano no esta medido ni garantizado.
- La model card indica que el estado original era "PRIVATE — INTERNAL-ONLY" y que, a fecha 2026-12-23, el repositorio es publico; las condiciones de uso y licencia de la tarjeta siguen aplicando.
- Licencia Apache-2.0 heredada; Heretic (AGPL-3.0) se usa solo como herramienta externa, pero conviene verificar obligaciones de distribucion si se modifica o redistribuye el pipeline.
- Cuantizaciones: Q4_K_M y Q8_0 pueden divergir del FP en prompts individuales; por eso cada cuantizacion tiene su propia fila de gate (IFEval 12 y 13 frente a 14 del FP).
- Numeros de capacidad muestreados: error de muestreo no cuantificado; la model card los etiqueta explicitamente como "sampled".
- No se ha ejecutado en dispositivo fisico: las cifras de residencia son mediciones host frente al patron de presupuesto de tier.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evaluacion independiente de terceros.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de datos de gate (ruta dentro del repo del modelo): `run1/gate_sheet.json`
- Repositorio de Heretic (herramienta de abliteracion, AGPL-3.0): no disponible en la informacion proporcionada
- Dataset de prompts dañinos para medicion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
