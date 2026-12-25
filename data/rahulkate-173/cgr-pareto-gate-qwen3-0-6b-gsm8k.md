# RahulKate-173/cgr-pareto-gate-qwen3-0.6b-gsm8k

## Resumen

CGR (Confidence-Gated Reasoning) es un router de computo adaptativo construido sobre el modelo Qwen3-0.6B de Qwen. Lo desarrolla el usuario RahulKate-173 y se publica bajo el identificador `cgr-pareto-gate-qwen3-0.6b-gsm8k`. El router decide, pregunta a pregunta, si conviene responder con una pasada rapida "no-thinking" o derivar la consulta a una cadena de razonamiento (CoT) en modo thinking, usando unicamente senales internas de incertidumbre del propio modelo.

La propuesta ataca un problema concreto: en modelos pequenos de razonamiento, el modo thinking multiplica el coste en tokens sin garantizar mejora en todas las preguntas. CGR pretende acercarse al rendimiento de "Always-CoT" gastando menos tokens, mediante un gate entrenado con un particionado sin fuga de datos (gate_train, cal_val, thresh_val) sobre GSM8K-train y evaluado una sola vez sobre GSM8K-test (n=1319).

Es relevante por su enfoque de gating calibrado (calibradores de Platt, umbral tau* congelado, AUROC de deteccion de error de 0.932 y ECE de p_wrong de 0.015). El repositorio ocupa 0.1 GB y contiene artefactos del gate (pickle/torch), escaladores, calibradores y un modelo de coste, en lugar de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router de computo adaptativo sobre Qwen3-0.6B (modelo base transformer de Qwen); el repo contiene artefactos de gating, no pesos completos |
| Parametros totales | No disponible para el router; modelo base Qwen/Qwen3-0.6B (no se detalla el desglose en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos son pickle/torch, no pesos cuantizados) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Artefactos `.pkl` y `.pt` (gate, scaler, calibrators, cost_model, hs_scaler, hs_pca, dyn_scaler) mas `config.json`, CSV de senales y figuras; no se distribuyen pesos del modelo base |

## Arquitectura y entrenamiento

CGR no es un modelo generativo nuevo, sino una capa de enrutamiento sobre Qwen3-0.6B. El gate usa como entrada 20 caracteristicas internas (definidas en `config.json`, junto con una lista de caracteristicas prohibidas) extraidas de las senales del modelo, como la probabilidad de error `p_wrong` y la probabilidad de exito en CoT `p_cot`, ademas de caracteristicas de estado oculto opcionales (`hs_scaler`, `hs_pca`, `dyn_scaler`). La regla de decision se basa en `p_gain` (`p_wrong x p_cot`) y en una variante de utilidad `p_utility = p_gain / predicted CoT tokens`, con un umbral congelado `tau* = 0.455`.

El entrenamiento se hizo sobre GSM8K-train con una particion libre de fugas (`gate_train`/`cal_val`/`thresh_val`). Se entrenan calibradores de Platt para `p_wrong` y `p_cot` y un modelo de coste para estimar los tokens que consumiria el CoT. Los "champions" del gate son `{"fast_wrong": "probe", "cot_correct": "probe"}`. La evaluacion se realizo una unica vez sobre GSM8K-test (n=1319) con modelos, calibradores y `TAU_STAR` congelados. No se indica el numero de tokens de entrenamiento ni si el modelo base recibio fines adicionales de RLHF/DPO.

## Capacidades

- Enrutamiento adaptativo: decide entre respuesta rapida (modo no-thinking) y cadena de razonamiento en modo thinking por pregunta.
- Senales de incertidumbre calibradas: `p_wrong` con ECE de 0.015 en test y AUROC de deteccion de error de 0.932.
- Estimacion de coste: prediccion de tokens del CoT para aplicar `p_utility`.
- Compatible con el modo thinking de Qwen3-0.6B (etiquetas think).
- No se documentan capacidades propias de generacion; estas las hereda del modelo base Qwen3-0.6B, sin detalle adicional en la informacion disponible.
- No se confirma soporte de tool calling, agentes, vision, audio ni multilingueismo explicitos en la model card.

## Casos de uso

- Ahorro de tokens en QA matematica: con GSM8K-test, CGR obtiene 61.8% de acierto frente a 65.2% de Always-CoT, con un 11.2% menos de tokens (626 frente a 705 de media), lo que sirve para desplegar razonamiento en coste reducido.
- Despliegue en entornos con presupuesto de computo: el gate permite fijar el umbral `tau*` para ajustar el compromiso precision/coste antes de servir trafico de inferencia.
- Monitorizacion de fiabilidad: `p_wrong` calibrado se puede usar como señal de confianza para reenviar preguntas dudosas a un modelo mayor o a revision humana.
- Evaluacion comparativa de estrategias de razonamiento: servir como referencia "oracle-fast-error" (66.0%) frente a CGR y Always-CoT para estudiar el margen de mejora del enrutado.
- Filtrado en pipelines de datos: clasificar preguntas y derivar solo las que el gate marca como `p_gain` alto a un modelo CoT, reduciendo coste de generacion de datasets sinteticos.
- Investigacion academica: reproducir el protocolo leak-free (gate_train/cal_val/thresh_val) y las metricas de calibracion (ECE, AUROC) como baselines para routers de test-time compute.

## Benchmarks y rendimiento

Resultados de la model card sobre GSM8K-test (n=1319):

| Sistema | Precision | Tokens por pregunta (media) |
|---|---|---|
| Always-Fast | 3.6% | 53 |
| Always-CoT | 65.2% | 705 |
| Fast-Error Oracle | 66.0% | 731 |
| CGR (p_gain congelado, tau*=0.455) | 61.8% | 626 |

Frente a Always-CoT: -3.4 puntos de precision con -11.2% de tokens. Metricas adicionales: AUROC de deteccion de error en test 0.932; ECE calibrado de `p_wrong` en test 0.015.

## Requisitos de hardware

- El repositorio ocupa 0.1 GB y contiene solo artefactos del gate (pickle/torch) y configuracion; no es ejecutable sin el modelo base Qwen/Qwen3-0.6B.
- VRAM estimada para el modelo base: no disponible; se depende del peso/cuantizacion de Qwen3-0.6B, no documentado en la informacion.
- GPU recomendadas: no disponibles. Por el tamano de 0.6B del modelo base, cabe en GPU de consumo, pero la model card no aporta cifras de VRAM ni de hardware.
- Opciones de despliegue: no disponibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo hay una medida de tokens por pregunta (626 de media para CGR, 705 para Always-CoT), no latencia en ms.

## Comparativa con modelos similares

| Sistema | Tipo | Precision (GSM8K-test) | Tokens/pregunta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CGR (sobre Qwen3-0.6B) | Router de computo adaptativo | 61.8% | 626 | Apache-2.0 | Hugging Face (repositorio publico) |
| Always-Fast (Qwen3-0.6B no-thinking) | Baseline | 3.6% | 53 | Apache-2.0 (base) | Requiere Qwen3-0.6B |
| Always-CoT (Qwen3-0.6B thinking) | Baseline | 65.2% | 705 | Apache-2.0 (base) | Requiere Qwen3-0.6B |
| Fast-Error Oracle | Oracle de referencia | 66.0% | 731 | no disponible (no es un modelo desplegable) | Referencia de evaluacion |

No se dispone de comparativas con otros routers de test-time compute en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en GSM8K (n=1319); no hay evidencia de generalizacion a otros dominios o datasets.
- Es un router dependiente de Qwen3-0.6B y de sus senales internas; cambiar de modelo base invalida gate, escaladores y calibradores.
- Rendimiento inferior a Always-CoT en precision (-3.4 puntos); el ahorro de tokens implica una perdida de acierto.
- No se distribuyen pesos del modelo base; el repositorio por si solo no es ejecutable si no se descarga `Qwen/Qwen3-0.6B`.
- No hay datos sobre sesgos, alucinacion, idiomas ni longitud de contexto del sistema completo.
- El creador es un usuario individual (RahulKate-173) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento ni de pruebas en produccion.
- La informacion disponible no detalla los 20 features del `config.json` ni la lista de features prohibidas.
- Aunque la licencia es Apache-2.0, no se indican restricciones adicionales; revisar los artefactos `.pkl` importados en entornos no confiables por riesgo de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RahulKate-173/cgr-pareto-gate-qwen3-0.6b-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
