# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 2.500 de un schedule de 5.248 pasos, dentro de un experimento denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run NR_RUN=srrwsiwm, brazo IWM). El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (compra interactiva en entorno web simulado), con parametros de batch size 4 (bs4) y posibles componentes de world model (WM) y aprendizaje por imitacion (IL).

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros en formato safetensors, un transformer decoder-only denso con licencia Llama 3.2. El repositorio ocupa 7,2 GB e incluye unicamente los pesos (el estado del optimizador se queda en la maquina de entrenamiento), junto con una carpeta `resume/` que contiene la configuracion exacta de entrenamiento, hashes del dataset y el commit de git.

Su relevancia es fundamentalmente como artefacto de investigacion reproducible: permite inspeccionar un punto intermedio de un pipeline de entrenamiento concreto, pero no esta pensado como modelo de produccion ni cuenta con una model card descriptiva de capacidades, datos o evaluacion. No tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (se hereda la del modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, tal como corresponde a la familia Llama 3.2. Este checkpoint no introduce cambios arquitectonicos respecto al modelo base; lo que varia es el ajuste fino aplicado sobre el.

El entrenamiento se describe de forma muy escueta en la model card: se trata del paso 2.500 de un schedule de 5.248 pasos, con batch size 4, dentro de un experimento llamado "imagined-experience" (brazo IWM, rama repro/srreal). El nombre del repositorio incluye etiquetas como "IWMreal", "WM" (probablemente world model) e "IL" (probablemente imitation learning), lo que sugiere un pipeline de aprendizaje por imitacion con un modelo del mundo auxiliar sobre tareas tipo WebShop. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; esa informacion solo estaria disponible en la carpeta `resume/` del repositorio, que no se ha publicado con detalle en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad esperada de seguir instrucciones y mantener conversaciones multi-turno, aunque no verificada especificamente para este checkpoint.
- Posible especializacion en tareas de interaccion tipo WebShop (navegacion y compra en entorno web simulado), segun se deduce del nombre del modelo, no confirmada en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint concreto.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el nombre sugiere entrenamiento orientado a ello, pero no hay evidencia publicada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion y modelos del mundo: el checkpoint permite reproducir y auditar un punto intermedio del pipeline "imagined-experience", comparando el comportamiento en el paso 2.500 frente al modelo base y a checkpoints posteriores.
- Reproducibilidad de experimentos: junto con la carpeta `resume/` (configuracion, hashes de dataset y commit de git), sirve para replicar exactamente el estado de entrenamiento en un entorno controlado.
- Analisis de deriva durante el entrenamiento: al ser un checkpoint intermedio, es util para estudiar como evolucionan las capacidades del modelo a lo largo del schedule de 5.248 pasos.
- Prototipado de agentes en entornos web simulados: si la especializacion WebShop se confirma, podria emplearse como punto de partida para experimentos de navegacion y toma de decisiones secuenciales.
- Base para ajustes finos adicionales: al mantener la arquitectura Llama-3.2-3B, se puede reutilizar con las herramientas habituales de la familia Llama (transformers, vLLM, llama.cpp) para experimentos propios.
- Docencia y divulgacion: util como ejemplo practico de fine-tuning intermedio y de organizacion de artefactos de entrenamiento (pesos + configuracion + hashes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 8-10 GB en la practica para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones genericas para un modelo de 3,6B parametros; no confirmadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), al conservar la arquitectura Llama-3.2-3B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (segun model card oficial) | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32K (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento publicados para este checkpoint que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Modelo de investigacion sin model card descriptiva: no se documentan datos de entrenamiento, evaluacion ni capacidades verificadas.
- Checkpoint intermedio (paso 2.500 de 5.248): no representa el estado final del entrenamiento y puede presentar un rendimiento inferior al del modelo base en tareas generales.
- Riesgo de alucinacion y de degradacion de capacidades heredado de un ajuste fino no evaluado; sin benchmarks publicados no es posible cuantificarlo.
- Sesgos conocidos: no documentados para este checkpoint; los del modelo base Llama-3.2 pueden persistir o amplificarse.
- Limitaciones de contexto e idioma: no disponibles; se desconoce si el ajuste fino altero el comportamiento multilingue del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue.
- No apto para produccion sin una evaluacion previa exhaustiva: cero descargas y cero likes indican que no ha sido validado por la comunidad.
- El estado del optimizador no se incluye en el repositorio, lo que limita la reanudacion exacta del entrenamiento sin la configuracion de `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
