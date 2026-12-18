# zhiqilicg/FlowMap-GRPO

## Resumen

FlowMap-GRPO es un conjunto de adaptadores LoRA (PEFT) que aplican aprendizaje por refuerzo con GRPO sobre generadores de imagen de pocos pasos basados en flow-maps. Lo publica el usuario zhiqilicg (autores del artículo: Zhiqi Li, Wen Zhang y Bo Zhu) junto al paper arXiv:2607.00535, "Flow-Map GRPO: Reinforcement Learning for Few-Step Flow-Map Generators via Anchored Stochastic Composition".

El repositorio no contiene un modelo base, sino adaptadores EMA de rango 64 y alpha 128 entrenados con K = 4 transiciones estocasticas y muestreados en 5 pasos a 512 x 512. Se ofrecen variantes para tres bases: FLUX.1-lite 8B con destilacion MeanFlow, FLUX.1-lite 8B con destilacion sCM y SD3.5-Medium con los LoRA AnyFlow de MeanFlowNFT. Cada variante se optimiza con una recompensa distinta (OCR, PickScore, GenEval o una combinacion ponderada), lo que permite ajustar el modelo a metricas concretas sin reentrenar la base.

Su relevancia radica en que demuestra que el RL con GRPO puede aplicarse a generadores de flujo destilados de pocos pasos, donde tecnicas clasicas de RL para difusion no funcionan bien por la falta de trayectorias estocasticas largas. El repositorio ocupa 4,1 GB y su licencia es "other", heredando las restricciones de las bases subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers de modelos de difusion de flujo (FLUX.1-lite 8B y SD3.5-Medium) |
| Parametros totales | No disponible (el repo contiene adaptadores LoRA, no pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; resolucion de muestreo 512 x 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el prompt textual depende del codificador de texto de la base) |
| Licencia | other (las bases conservan sus propias licencias) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

Los adaptadores se insertan en el transformer de la base mediante PEFT. El metodo propuesto, "anchored stochastic composition", introduce K = 4 transiciones estocasticas durante el entrenamiento para reconstruir una senal de recompensa util en generadores flow-map destilados, que de otro modo producen trayectorias casi deterministas. El ajuste se realiza con GRPO (Group Relative Policy Optimization), una variante de RL sin critic que compara muestras de un mismo prompt.

Se publican adaptadores para dos familias de bases. Por un lado, FLUX.1-lite 8B (Freepik) con pesos destilados `flux1lite_meanflow.pt` y `flux1lite_scm.pt` de T2I-Distill; por otro, SD3.5-Medium con los LoRA flow-map AnyFlow de MeanFlowNFT. El entrenamiento dura entre 700 y 1500 pasos segun la recompensa y la base, y la inferencia se realiza en 5 pasos a 512 x 512. Se guarda el adaptador EMA evaluado en el paper.

## Capacidades

- Generacion de imagenes texto-a-imagen en pocos pasos (5 pasos a 512 x 512) sobre las bases soportadas.
- Optimizacion dirigida por recompensa: variantes especializadas en OCR (legibilidad de texto en imagen), PickScore (preferencia estetica) y GenEval (alineacion prompt-imagen y composicion).
- Variantes combinadas con recompensa ponderada (OCR 0.7 + PickScore 0.3) para equilibrar dos objetivos.
- Compatibilidad con el ecosistema PEFT: carga mediante `PeftModel.from_pretrained` sobre el transformer de la pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Generacion de carteles y rotulos con texto legible: los adaptadores `ocr` elevan la metrica OCR de 0,349 a 0,850 en FLUX.1-lite MeanFlow y de 0,575 a 0,912 en SD3.5 AnyFlow, lo que los hace adecuados para disenos con tipografia integrada.
- Prototipado rapido de imagenes en produccion: al muestrear en 5 pasos a 512 x 512, el coste por imagen es bajo frente a difusion tradicional de 20-50 pasos, util para iteracion de conceptos o variaciones masivas.
- Ajuste de estetica sin reentrenar la base: la variante `pickscore` sube PickScore de 20,98 a 23,08 (MeanFlow) y de 21,69 a 23,52 (SD3.5), aplicable a pipelines donde la preferencia humana o estetica es el criterio principal.
- Composicion fiel al prompt en escenas con multiples objetos: la variante `geneval` eleva GenEval de 0,504 a 0,845 (MeanFlow) y de 0,726 a 0,868 (SD3.5), adecuada para tareas donde la alineacion prompt-imagen es critica.
- Equilibrio entre texto legible y calidad estetica: la variante `ocr_pickscore` permite desplegar un unico adaptador que mantiene OCR 0,772-0,857 y PickScore 22,50-22,52 para casos mixtos.
- Investigacion en RL para modelos generativos: los adaptadores sirven como referencia reproducible para comparar metodos de RL sobre generadores de flujo destilados, cargando los checkpoints EMA en el codigo del repositorio.

## Benchmarks y rendimiento

Resultados reportados en la model card (base → adaptador):

| Base | Recompensa | Pasos | Metrica base | Metrica adaptador |
|---|---|---:|---:|---:|
| FLUX.1-lite MeanFlow | OCR | 800 | OCR 0,349 | OCR 0,850 |
| FLUX.1-lite MeanFlow | PickScore | 1500 | PickScore 20,98 | PickScore 23,08 |
| FLUX.1-lite MeanFlow | GenEval | 1000 | GenEval 0,504 | GenEval 0,845 |
| FLUX.1-lite MeanFlow | OCR 0,7 + PickScore 0,3 | 1000 | OCR 0,349 / PickScore 20,98 | OCR 0,772 / PickScore 22,50 |
| FLUX.1-lite sCM | OCR | 700 | OCR 0,490 | OCR 0,886 |
| FLUX.1-lite sCM | PickScore | 1500 | PickScore 20,35 | PickScore 23,48 |
| FLUX.1-lite sCM | GenEval | 1000 | GenEval 0,451 | GenEval 0,805 |
| FLUX.1-lite sCM | OCR 0,7 + PickScore 0,3 | 1000 | OCR 0,490 / PickScore 20,35 | OCR 0,857 / PickScore 22,52 |
| SD3.5-Medium AnyFlow | OCR | 1000 | OCR 0,575 | OCR 0,912 |
| SD3.5-Medium AnyFlow | PickScore | 1500 | PickScore 21,69 | PickScore 23,52 |
| SD3.5-Medium AnyFlow | GenEval | 1220 | GenEval 0,726 | GenEval 0,868 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende de la base. FLUX.1-lite 8B en precision completa requiere del orden de 16-24 GB de VRAM, mientras que SD3.5-Medium es mas ligero. Los adaptadores LoRA anaden una sobrecarga minima al transformer.
- GPU recomendadas: no disponibles en la documentacion. Para FLUX.1-lite 8B se necesitan GPU de gama alta (A100, H100, RTX 4090 o similares con 24 GB o mas); SD3.5-Medium puede caber en GPU de consumo con cuantizacion.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la base y de si se aplica cuantizacion (no se documentan tipos de cuantizacion).
- Opciones de despliegue: el repositorio indica cargar los adaptadores con `peft` sobre la pipeline construida con el codigo del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput: no disponibles; el muestreo en 5 pasos a 512 x 512 reduce el coste frente a difusion de decenas de pasos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / pasos | Rendimiento | Licencia |
|---|---|---|---|---|---|
| FlowMap-GRPO (adaptadores) | LoRA RL sobre FLUX.1-lite / SD3.5 | Depende de la base (8B en FLUX.1-lite) | 5 pasos a 512 x 512 | OCR hasta 0,912; PickScore hasta 23,52; GenEval hasta 0,868 | other |
| FLUX.1-lite 8B (base) | Modelo de difusion destilado | 8B | Pocos pasos | OCR 0,349-0,490; PickScore 20,35-20,98; GenEval 0,451-0,504 | Licencia propia de Freepik |
| SD3.5-Medium (base) | Modelo de difusion | No disponible en la informacion | No disponible | OCR 0,575; PickScore 21,69; GenEval 0,726 | Licencia propia de Stability AI |
| SD3.5-Medium AnyFlow (base flow-map) | LoRA flow-map sobre SD3.5 | No disponible en la informacion | Pocos pasos | Valores base de la tabla anterior | Licencia de MeanFlowNFT / Stability AI |

## Limitaciones y advertencias

- Los adaptadores no son autonomos: requieren la base correspondiente (FLUX.1-lite 8B con pesos MeanFlow o sCM, o SD3.5-Medium con los LoRA AnyFlow) y el codigo del repositorio para construir la pipeline.
- La licencia "other" implica que las restricciones de uso comercial vienen determinadas por las licencias de las bases (Freepik, Stability AI, MeanFlowNFT); es necesario revisarlas antes de uso en produccion.
- Cada adaptador esta especializado en una recompensa concreta; usar el adaptador `ocr` para estetica o el `pickscore` para texto puede degradar el objetivo no optimizado.
- El muestreo documentado es a 512 x 512 y 5 pasos; no se garantiza el comportamiento a otras resoluciones o numero de pasos.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones multilingues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es posterior a la del paper citado; conviene verificar la reproducibilidad de los resultados.
- No se proporcionan datos de cuantizacion ni de despliegue en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zhiqilicg/FlowMap-GRPO
- Paper: https://arxiv.org/abs/2607.00535
- Project page: https://zhiqili-cg.github.io/FlowMap-GRPO-Project/
- Codigo: https://github.com/ZhiqiLi-CG/FlowMap-GRPO
- Base FLUX.1-lite 8B: https://huggingface.co/Freepik/flux.1-lite-8B
- Pesos destilados T2I-Distill: https://huggingface.co/Alibaba-DAMO-Academy/T2I-Distill
- Base SD3.5-Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- MeanFlowNFT (LoRA AnyFlow): https://github.com/Harahan/MeanFlowNFT
