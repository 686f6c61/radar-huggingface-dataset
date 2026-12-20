# suheeyoon/loopabl-4b-noloopseed

## Resumen

loopabl-4b-noloopseed es un checkpoint de ajuste fino supervisado (SFT) del modelo Qwen3-4B, desarrollado por el usuario suheeyoon en el marco del proyecto MolDesignAgent. Forma parte de un experimento de ablacion denominado "loop-ablation", concretamente la rama Seed+Direct (noloopseed), orientado al diseno de moleculas mediante agentes de lenguaje. El entrenamiento se realizo durante 10 epocas y 85.850 pasos sobre 8 GPU H200, finalizando el 19 de diciembre de 2026.

El modelo hereda la arquitectura transformer de Qwen3-4B, con aproximadamente 4.000 millones de parametros y una ventana de contexto completa (fullctx). Su relevancia es fundamentalmente experimental: sirve como punto de comparacion dentro de un estudio de ablacion sobre bucles de razonamiento en agentes de diseno molecular, y no como un modelo listo para produccion.

El repositorio no distribuye pesos en formato Hugging Face, sino un checkpoint de PyTorch resumible (~23 GB) que contiene `state_dict` y `optimizer_0`. Ademas, el autor advierte de que las puntuaciones de evaluacion de generacion publicadas no son fiables debido a un fallo en el arnes de evaluacion, y recomienda re-puntuar las salidas sin volver a ejecutar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-4B) |
| Parametros totales | ~4.000 millones (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configuracion "fullctx", valor numerico no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint PyTorch (.ckpt) con `state_dict` + `optimizer_0`; no es formato HF |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parametros. El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre la configuracion `qwen3-4b-fullctx-noloopseed-full.yaml`, ejecutado durante 10 epocas y 85.850 pasos en 8 GPU H200, con finalizacion el 19 de diciembre de 2026. El codigo corresponde al commit `3625878` de la rama `icml2027`, derivada de `hanbum/loopabl-transfer-1216`, y el seguimiento de experimentos se registro en el proyecto wandb `ku-agi-mol-agent/MolDesignAgent`.

Se trata de una rama de ablacion ("Seed+Direct", etiqueta `noloopseed`) dentro de un estudio sobre bucles iterativos en agentes de diseno molecular. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. El unico checkpoint publicado es el final (`epoch=009-step=085850-epoch_end.ckpt`, ~23 GB), ya que todas las evaluaciones de generacion puntuaron cerca de cero y no habia un "mejor" checkpoint significativo.

## Capacidades

- Generacion de texto y razonamiento dentro del dominio de diseno molecular (agente MolDesignAgent).
- Emision de respuestas estructuradas con etiquetas `<ANSWER>` (el autor reporta emision en 600/600 rollouts, con coincidencia estructural de 0,82–0,85).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el modelo se entrena como agente, pero la rama noloopseed elimina el bucle iterativo, por lo que no se espera razonamiento multi-paso iterativo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en ablaciones de agentes: comparar la rama Seed+Direct (noloopseed) frente a otras ramas de bucle para medir el impacto del bucle iterativo en el exito de diseno molecular. Es adecuado porque el checkpoint esta pensado como punto de control experimental dentro del estudio.
- Re-puntuacion offline de salidas: los dumps en `gen_dumps/` incluyen `answer_raw`, lo que permite recalcular metricas sin reejecutar el modelo (~100 MB de dumps). Util para depurar el arnes de evaluacion.
- Reproduccion de experimentos: el checkpoint es resumible (`state_dict` + `optimizer_0`) y permite reanudar el entrenamiento con el comando documentado en la model card, util para validar resultados en un entorno de investigacion.
- Analisis de coincidencia estructural en SMILES: el modelo emite respuestas con etiquetas `<ANSWER>` y coincidencia estructural de 0,82–0,85, util como caso de estudio de calidad de generacion en agentes moleculares.
- Formacion academica y transferencia de conocimiento: sirve como material docente para explicar como se disenan y depuran experimentos de SFT con agentes y arneses de evaluacion defectuosos.
- Base para desarrollos derivados: al ser un checkpoint SFT de Qwen3-4B, puede servir de punto de partida para ajustes posteriores en el dominio de diseno molecular, siempre que se acceda al repositorio privado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas propias del dominio:

| Metrica | Valor reportado |
|---|---|
| `overall_success` en 13 gen-evals | ~0,000 (no fiable por fallo del arnes) |
| Emision de `<ANSWER>` | 600/600 rollouts |
| Coincidencia estructural | 0,82–0,85 |
| Prediccion puntuada igual a `<ANSWER>` del modelo | 2 de 300 rollouts |
| Prediccion puntuada igual al andamiaje semilla | 62 de 300 rollouts |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el formato publicado, ya que no se distribuyen pesos HF ni cuantizaciones. El checkpoint PyTorch tiene ~23 GB e incluye estado del optimizador, por lo que no es directamente un artefacto de inferencia.
- GPU recomendadas: el entrenamiento se realizo en 8x H200. Para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: no disponible (no hay pesos en GGUF ni cuantizaciones publicadas).
- Opciones de despliegue: no disponible para el checkpoint publicado. Al estar basado en Qwen3-4B, teoricamente podria convertirse a formatos compatibles con vLLM, llama.cpp u Ollama tras extraer y convertir los pesos, pero no se documenta el procedimiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loopabl-4b-noloopseed | ~4B | no disponible (fullctx) | Gen-eval ~0 (arnes defectuoso); estructura 0,82–0,85 | other | Repositorio privado, acceso bajo solicitud |
| Qwen/Qwen3-4B (base) | ~4B | no disponible | No disponible en esta ficha | No disponible | Publico en Hugging Face |
| Otras ramas de loop-ablation | no disponible | no disponible | no disponible | other | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Las puntuaciones de evaluacion de generacion publicadas no son fiables: el arnes `moldesign/agent/agentic_eval.py` puntua el andamiaje semilla en lugar de la respuesta del modelo. Debe re-puntuarse offline antes de comparar con otras ramas.
- El repositorio es privado: requiere solicitar acceso de colaborador al propietario (`suheeyoon`) y autenticarse con `hf auth login`.
- El formato de pesos es un checkpoint PyTorch resumible con optimizador, no un modelo en formato HF; no es directamente desplegable en pipelines estandar sin conversion.
- Solo se publica el checkpoint final; no hay un "mejor" checkpoint seleccionado por evaluacion.
- La rama noloopseed elimina el bucle iterativo, por lo que no se espera razonamiento multi-paso iterativo.
- Licencia "other": no se especifican restricciones de uso comercial en la informacion disponible; debe consultarse al autor.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- No debe activarse `GEN_EVAL_GEN_ARM=1` para esta rama; esta variable es solo para la rama GEV.
- El modelo esta orientado a investigacion experimental en diseno molecular, no a uso general en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/suheeyoon/loopabl-4b-noloopseed
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo: commit `3625878`, rama `icml2027` (derivada de `hanbum/loopabl-transfer-1216`); no se proporciona URL directa.
- Proyecto wandb: `ku-agi-mol-agent/MolDesignAgent`; no se proporciona URL directa.
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
