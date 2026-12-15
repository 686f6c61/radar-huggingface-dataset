# nnlnvv/revise-vln-stage2c-v31a

## Resumen

Revise-VLN Stage 2c-v3.1a es un conjunto de pesos empaquetados (un stack "on-device" de menos de 1.000 millones de parametros, en concreto unos 972M) para la tarea de Vision-and-Language Navigation in Continuous Environments (VLN-CE). Lo publica el usuario nnlnvv y combina tres modulos: un reranker de rutas basado en DeBERTa-v3-base (188,7M), un reescritor de instrucciones basado en FLAN-T5-Large (783,2M) y un pequeño modulo de calibracion Keep-Brake v3 (menos de 0,01M). El objetivo es mejorar la navegacion guiada por instrucciones en lenguaje natural sin depender de ningun LLM en la nube.

El modelo se ha validado con los agentes LightNav-0.5 y LightNav-0 sobre el split `val_unseen` de R2R-VLNCE, con una mejora reportada de +1,25 puntos de tasa de exito (SR) y +1,50 puntos de SPL sobre el baseline en los 11 escenarios completos (N=1.839), y de +1,53pp SR / +1,81pp SPL en los 7 escenarios estrictamente sellados (N=1.173). Es relevante porque demuestra que un stack de menos de 1B de parametros, ejecutable en dispositivo, puede aportar mejoras estadisticamente significativas (p_ep=0,00825) en una tarea de navegacion multimodal.

El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT. Los pesos se publican en formato safetensors (con los pesos originales en fp32 para el modulo FLAN-T5-Large).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stack de tres modulos: DeBERTa-v3-base (reranker listwise set-aware) + FLAN-T5-Large (seq2seq reescritor de instrucciones) + calibrador Keep-Brake v3 |
| Parametros totales | ~972M (188,7M + 783,2M + <0,01M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 para FLAN-T5-Large) |
| Idiomas soportados | no disponible (instrucciones en ingles, por el dataset R2R-VLNCE) |
| Licencia | MIT |
| Formato de pesos | safetensors (y JSON para keep_brake_v3_pano.json) |

## Arquitectura y entrenamiento

El stack se compone de tres modulos independientes pero encadenados. El modulo 1 (`deb_hit_best`) es un DeBERTa-v3-base de 188,7M parametros con una cabeza listwise set-aware para el reranking de rutas candidatas; se entreno sobre `train_dev` (1.282 episodios, batch size 1) con temperatura calibrada T=0,9795, alcanzando ClT1=79,49%, Top-3=94,07%, NLL=0,5600 y ECE=0,0416. El modulo 2 (`flan_t5_large_v5_best`) es un FLAN-T5-Large de 783,2M parametros afinado con SFT (MidRoute+EI) con un slot de prompt `Start_Action:` para reescribir instrucciones con base en la ruta; en evaluacion oracle-route sobre `train_dev` (N=494) reporta +7,29pp de SR (+58/-22, neto +36, SPL 0,8531). El modulo 3 es un calibrador Keep-Brake v3 de riesgo ajustado (menos de 0,01M parametros) calibrado con LOSO-6 estrictamente sobre 6 escenarios de `train_dev` para LightNav-0.5 panorama.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni sobre el uso de RLHF o DPO. La innovacion tecnica destacable es la combinacion de reranking listwise con reescritura de instrucciones y un freno de riesgo calibrado, todo con menos de 1B de parametros y sin LLM en la nube. El codigo asociado se encuentra en el repositorio `VLN-team/Long-term-memory-semantic-reconstruction` (rama `mhw`, tag `stage2c-v3.1a-pano-79.66`).

## Capacidades

- Navegacion guiada por instrucciones en entornos continuos (VLN-CE) sobre el dataset R2R-VLNCE.
- Reranking de rutas candidatas con cabeza listwise set-aware y calibracion de temperatura.
- Reescritura de instrucciones semanticamente fundamentadas (grounded instruction rewriting) con FLAN-T5-Large.
- Modulo de freno de riesgo (Keep-Brake) para decidir si mantener o frenar una accion de navegacion.
- Inferencia en dispositivo: el stack completo cabe en menos de 1B de parametros y no requiere LLM en la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma general; el pipeline de tres modulos actua como un agente de navegacion.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible (el modulo de vision lo aporta el agente LightNav, no este stack).

## Casos de uso

- Navegacion robotica en interiores guiada por instrucciones: el stack reescribe la instruccion original con base en la ruta candidata y rerankea las rutas propuestas por el agente LightNav, mejorando el SR en +1,25pp en `val_unseen` (11 escenarios) y +1,53pp en los 7 escenarios sellados.
- Asistencia a personas con discapacidad visual: un robot o dispositivo movil puede seguir instrucciones en lenguaje natural reescritas y desambiguadas en tiempo real, con inferencia local sin depender de la nube.
- Robots de servicio en almacenes o edificios: la reescritura de instrucciones y el freno de riesgo permiten corregir rutas erroneas antes de ejecutar acciones potencialmente inseguras.
- Evaluacion de investigacion en VLN-CE: el stack sirve como modulo de mejora reproducible (codigo en rama `mhw`, tag `stage2c-v3.1a-pano-79.66`) para comparar agentes como LightNav-0.5 y LightNav-0 sobre R2R-VLNCE `val_unseen`.
- Despliegue en dispositivo con recursos limitados: al no requerir LLM en la nube y sumar menos de 1B de parametros, es adecuado para plataformas embebidas o robots con GPU de gama media.
- Integracion en pipelines de investigacion con requisitos de cero fuga de datos: el modulo Keep-Brake se calibra con LOSO-6 estrictamente sobre escenarios de `train_dev`, lo que facilita experimentos con validacion estricta.
- Reescritura de instrucciones para otros agentes de navegacion: el modulo FLAN-T5-Large puede reutilizarse como reescritor independiente (slot `Start_Action:`) en pipelines que ya dispongan de su propio planificador de rutas.

## Benchmarks y rendimiento

Resultados reportados en `val_unseen` de R2R-VLNCE con LightNav-0.5 panorama (cero fuga):

| Split | Original SR / SPL | Stage 2c-v3.1a SR / SPL | Delta SR / SPL | Flips y significancia |
|---|---:|---:|---:|---|
| 11 escenarios completos (N=1.839) | 78,41% / 73,42% | 79,66% / 74,93% | +1,25pp / +1,50pp | +54/-31 (neto +23, p_ep=0,00825, p_tr=0,01650, 6W-4T-1L) |
| 7 escenarios sellados (N=1.173) | 76,56% / 72,56% | 78,09% / 74,37% | +1,53pp / +1,81pp | +39/-21 (neto +18, p_ep=0,01367, p_tr=0,02903) |

Resultados internos de los modulos sobre `train_dev`:

| Modulo | Metrica | Valor |
|---|---|---|
| DeBERTa-v3-base reranker | ClT1 / Top-3 / NLL / ECE | 79,49% / 94,07% / 0,5600 / 0,0416 |
| FLAN-T5-Large rewriter (oracle-route, N=494) | Delta SR / SPL | +7,29pp / 0,8531 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el stack suma ~972M de parametros, lo que en fp32 ronda los 3,9 GB de pesos (tamano del repo). En fp16/bf16 se reduciria aproximadamente a la mitad, aunque no se han publicado pesos cuantizados.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer con al menos 8 GB de VRAM en fp16 y 16 GB en fp32, pero el autor no especifica requisitos.
- Cabe en consumer GPU: previsiblemente si (por debajo de 4 GB de pesos en fp32), aunque no esta confirmado por el autor.
- Opciones de despliegue: no disponible. El stack usa safetensors y JSON; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La descarga se realiza con `snapshot_download` de `huggingface_hub`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. El stack es especifico de VLN-CE y no se han encontrado alternativas equivalentes de menos de 1B de parametros con las que comparar parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento VLN-CE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Revise-VLN Stage 2c-v3.1a | ~972M | no disponible | 79,66% SR / 74,93% SPL (val_unseen, 11 escenarios) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en VLN-CE sobre R2R-VLNCE; no es un LLM de proposito general y no se le deben atribuir capacidades de generacion de texto, codigo o matematicas.
- Los resultados de mejora son modestos en terminos absolutos (+1,25pp SR en los 11 escenarios; +1,53pp en los 7 sellados), aunque estadisticamente significativos.
- El modulo Keep-Brake v3 se ha calibrado estrictamente sobre 6 escenarios de `train_dev` para LightNav-0.5 panorama; su comportamiento fuera de esa configuracion (otros agentes, otros datasets) no esta validado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, longitud de contexto ni idiomas soportados.
- La licencia MIT permite uso comercial, pero no se han publicado condiciones adicionales ni avisos sobre el uso responsable del stack.
- No hay datos de cuantizacion ni de despliegue en produccion; el stack se presenta como pesos de investigacion en fp32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline asociado en Hugging Face.
- El codigo asociado se encuentra en una rama concreta (`mhw`) y un tag (`stage2c-v3.1a-pano-79.66`) de un repositorio externo; la reproducibilidad depende de la disponibilidad de ese repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nnlnvv/revise-vln-stage2c-v31a
- Repositorio de codigo: `VLN-team/Long-term-memory-semantic-reconstruction` (rama `mhw`, tag `stage2c-v3.1a-pano-79.66`)
- Paper, blog, demo u otros enlaces: no disponible en la informacion proporcionada.
