# SmartWhatt/thai-spatial-ministral-drift

## Resumen
El modelo `SmartWhatt/thai-spatial-ministral-drift` es un adaptador LoRA de investigacion, no un modelo completo ni una mejora sobre su base. Lo desarrolla el usuario SmartWhatt en el contexto de la competicion White Circle Halo (pista ft-mistral) y se construye sobre la torre de texto de `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Su proposito es documentar y hacer reproducible un resultado negativo: el adaptador altera la superficie de respuesta del modelo base en preguntas de direccion espacial sobre imagenes, lo que provoca una caida de precision frente al comparador simbolico estricto del proyecto.

El adaptador tiene 89.128.960 parametros (LoRA r=32, alpha=64) y se entreno con GRPO offline durante 304 pasos de optimizador con LR 1e-6 sobre 320 prompts tailandeses de razonamiento espacial condicionados por imagen (240 renderizados y 80 fotos reales), con 8 rollouts por prompt. Aunque sus pesos son pequenos (entradas B de LoRA <= 9.7e-5), el efecto conductual es medible: en decodificacion greedy cambia respuestas como `<answer>ด้านบน</answer>` por `<answer>เกาะอยู่ด้านบนของหาดทราย</answer>`, semanticamente correcta pero rechazada por el comparador estricto.

Su relevancia es metodologica: sirve como artefacto de inspeccion y docencia sobre deriva de contrato de salida en RL, no como modelo para produccion. La model card es explicita en que no debe usarse como mejora de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64) sobre la torre de texto de un transformer Ministral 3 8B Instruct |
| Parametros totales | 89.128.960 (solo el adaptador; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | tailandes (entrenamiento y evaluacion); el resto de idiomas del base, no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16, revision fb3313d27dd71163eb24636a1845883489b542f2 |
| Libreria | peft |
| Tamano del repo | 0,2 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 y alpha 64 aplicado a la torre de texto del modelo base Ministral 3 8B Instruct, que es un transformer multimodal (entrada imagen-texto). No se modifican los pesos del base; el repo contiene unicamente las matrices de bajo rango, con entradas B de magnitud muy reducida (<= 9.7e-5).

El entrenamiento se realizo con GRPO offline (script `scripts/training/grpo/offline.py` de Halo 1.3.1) durante 304 pasos de optimizador con tasa de aprendizaje 1e-6. El dataset es `SmartWhatt/thai-spatial-unified` en la revision `6c696f3c3265b225f703a565cf9c71a3e2cdf5d5`, compuesto por 320 prompts cacheados de razonamiento espacial en tailandes condicionados por imagen: 240 escenas renderizadas y 80 fotografias reales, con 8 rollouts por prompt. No hubo ajuste fino adicional, early stopping ni seleccion sobre validacion limpia. La configuracion exacta y la ascendencia de datos estan en `ancestry.json` y `training_config.yaml`.

## Capacidades
- Razonamiento espacial condicionado por imagen en tailandes: responde preguntas de direccion sobre objetos en escenas renderizadas y fotografias reales.
- Generacion de texto conversacional en formato de bloques de respuesta (`<answer>...</answer>`), heredado del modelo base.
- Capacidad multimodal imagen-texto por herencia del base Ministral 3 8B Instruct.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: el adaptador se entreno solo con datos en tailandes; el resto de idiomas depende del base y no esta documentado.
- Modo thinking: no disponible.

## Casos de uso
- Reproduccion de resultados negativos en RL: cargar el adaptador sobre el base con `PeftModel.from_pretrained` y comparar sus bloques de respuesta con los del base sobre el manifiesto fijo de 200 filas, para verificar la deriva de contrato de salida.
- Docencia sobre GRPO offline: usar el par base-adaptador como ejemplo practico de como una recompensa mal especificada puede degradar la precision estricta aunque la calidad semantica se mantenga.
- Auditoria de evaluadores automaticos: analizar por que un comparador simbolico estricto penaliza respuestas semanticamente correctas pero mas verbosas, con datos pareados por id (44 filas solo base, 8 solo adaptador, 45 ambas, 103 ninguna).
- Investigacion en alineacion de formato: estudiar la relacion entre longitud de respuesta (180 a 259 caracteres de media) y cumplimiento de formato (0,935 a 0,89) en modelos instruidos.
- Desarrollo de harness de evaluacion: reutilizar el contrato fijo de 200 filas (100 reales y 100 renderizadas, greedy, semillas 0,1,2) como plantilla para pruebas de regresion de adaptadores.
- Analisis de estabilidad de decodificacion: los hashes por pasada indican que ni el base ni el adaptador producen salidas byte-identicas entre pasadas con greedy, lo que sirve para estudiar no determinismo en inferencia.

## Benchmarks y rendimiento
Los numeros de la model card son acuerdos con las referencias simbolica y semantica del proyecto, no un benchmark humano. Contrato fijo de 200 filas (100 reales + 100 renderizadas), greedy, semillas 0, 1 y 2:

| Metrica (agregado 3 pasadas) | Base | Adaptador |
|---|---:|---:|
| Estricto simbolico global | 0,4400 | 0,2567 |
| Estricto simbolico, reales | 0,4900 | 0,1633 |
| Estricto simbolico, renderizadas | 0,3900 | 0,3500 |
| Politica semantica global | 0,4600 | 0,4367 |
| Politica semantica, reales | 0,5300 | 0,5033 |
| Lenient | 0,4850 | 0,4233 |
| Cumplimiento de formato | 0,9350 | 0,8900 |

Resultados por pasada:

| Semilla | Base estricto | Adaptador estricto | Base semantico | Adaptador semantico | Filas solo base | Filas solo adaptador |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0,4400 | 0,2550 | 0,4600 | 0,4350 | 43 | 8 |
| 1 | 0,4400 | 0,2600 | 0,4600 | 0,4400 | 43 | 9 |
| 2 | 0,4400 | 0,2550 | 0,4600 | 0,4350 | 43 | 8 |

Diagnostico de una pasada sobre las mismas 200 filas: McNemar chi-cuadrado = 24,9; 44 filas correctas solo para el base, 8 solo para el adaptador, 45 ambas y 103 ninguna. En las 16 filas de entrenamiento replicadas, la recompensa nativa cae de 7/16 a 3/16 con el adaptador. Los hashes de finalizacion por pasada no son byte-identicos ni para el base ni para el adaptador.

## Requisitos de hardware
- El adaptador pesa 0,2 GB; el consumo de VRAM lo determina el modelo base Ministral 3 8B Instruct.
- VRAM estimada del base: aproximadamente 16 GB en BF16, unos 8-9 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits (estimacion orientativa, no publicada en la informacion disponible).
- GPU recomendadas: H200 (la evaluacion del proyecto se ejecuto en un job H200); A100 y H100 son adecuadas para BF16. En consumer, una RTX 4090 (24 GB) puede alojar el base en BF16 o cuantizado.
- Cabe en GPU consumer con cuantizacion de 4 u 8 bits; en BF16 requiere 16 GB o mas de VRAM.
- Despliegue: PEFT sobre el base (carga con `PeftModel.from_pretrained`); para servirlo, vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se fusiona y cuantiza el adaptador sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartWhatt/thai-spatial-ministral-drift | 89,1 M (adaptador LoRA) | no disponible | Estricto 0,2567; semantico 0,4367 (contrato propio de 200 filas) | no disponible | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8 B | no disponible | Estricto 0,4400; semantico 0,4600 (mismo contrato) | no disponible | Hugging Face |
| Adaptadores LoRA de razonamiento espacial en tailandes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada; la comparacion directa relevante es contra el propio modelo base, que supera al adaptador en todas las metricas del contrato.

## Limitaciones y advertencias
- No es una mejora: es un artefacto de investigacion que documenta un resultado negativo. No debe usarse en produccion como modelo de precision.
- Deriva de contrato de salida: respuestas mas largas y verbosas que incumplen el formato esperado por el comparador estricto (cumplimiento 0,935 a 0,89).
- Colapso en imagenes reales bajo evaluacion estricta (0,49 a 0,1633), aunque la caida semantica es mucho menor (0,53 a 0,5033), lo que indica regresion de formato mas que perdida de grounding visual.
- Entrenamiento insuficiente: una sola ejecucion con presupuesto demasiado agresivo, sin ajuste, early stopping ni seleccion sobre validacion limpia.
- La distribucion de entrenamiento no es una medida fiable de calidad: en 16 filas replicadas la recompensa nativa cae de 7/16 a 3/16.
- No determinismo: con greedy, ni el base ni el adaptador producen salidas byte-identicas entre pasadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado especificamente; hereda el del modelo base.
- Idiomas: entrenado solo en tailandes; el comportamiento en otros idiomas no esta evaluado.
- Licencia: no disponible, lo que impide confirmar condiciones de uso comercial.
- Los datos de entrenamiento tienen licencias por fila registradas en la model card del dataset; conviene revisarlas antes de cualquier reutilizacion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/SmartWhatt/thai-spatial-ministral-drift
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/SmartWhatt/thai-spatial-unified
- Repositorio y comandos de reproduccion: `competition/hero-20261213/submissions/ft-mistral/reproduce.md` (checkout de la competicion White Circle Halo, proyecto `projects/thai_spatial/`)
- Metricas y predicciones: `metrics/repeat_result.json` y `repeat/` dentro del paquete de la sumision
- Paper, blog o demo: no disponibles en la informacion proporcionada
