# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 4.000 de un schedule de 5.062 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsmemoqinv, brazo "MemoSimInv", en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada) con algun tipo de memoria o similitud/invarianza (MemoSimInv), aunque la model card no detalla el dataset ni el objetivo exacto.

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only de aproximadamente 3.212 millones de parametros, con licencia Llama 3.2. No se trata de un lanzamiento oficial de Meta, sino de un experimento de investigacion reproducible, con solo pesos publicados (el estado del optimizador se queda en la maquina de entrenamiento) y un directorio `resume/` que contiene la configuracion exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada para produccion: tiene 0 descargas y 0 likes, no declara pipeline ni idiomas, y la model card es minima. Es util como artefacto de investigacion para reproducir el experimento de imagined-experience, no como modelo generalista listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones declaradas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y tokenizer de Llama 3. El fine-tune se realizo sobre el checkpoint base con un schedule de 5.062 pasos y batch size 4 (bs4 en el nombre), y este repositorio contiene los pesos del paso 4.000. La ejecucion se etiqueta como NR_RUN=srrwsmemoqinv, brazo MemoSimInv, rama repro/srreal del repositorio imagined-experience. El nombre "webshop" sugiere entrenamiento en el entorno WebShop (compra simulada), y "MemoSimInv" apunta a una variante de memoria con similitud e invarianza, pero la model card no aporta detalles sobre la composicion del dataset, el numero de tokens ni si hubo RLHF o DPO.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El repositorio incluye un directorio `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y commit de git, lo que facilita la reproducibilidad, pero no se publica el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento heredados de Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones (modelo Instruct de base).
- Posible especializacion en tareas de entorno WebShop (compra simulada) segun el nombre del checkpoint, no confirmada en la model card.
- Soporte de tool calling / function calling: no confirmado para este fine-tune (el base Llama 3.2 3B Instruct lo soporta, pero no se verifica aqui).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o comparar el entrenamiento del proyecto imagined-experience en el paso 4.000, usando el directorio `resume/` para verificar configuracion y hashes.
- Evaluacion de fine-tunes intermedios: util para estudiar como evoluciona el rendimiento de un modelo a lo largo del schedule (paso 4.000 de 5.062) en tareas de tipo WebShop.
- Investigacion en entornos de compra simulada: si el entrenamiento se realizo sobre WebShop, puede emplearse para analizar politicas de agente en tareas de navegacion y compra.
- Baseline para comparativas de metodos de memoria: el brazo MemoSimInv puede servir como referencia frente a otras variantes del mismo proyecto.
- Estudio de estabilidad de entrenamiento: al ser un checkpoint intermedio, permite analizar la convergencia y el sobreajuste antes del paso final.
- Docencia y experimentacion con Llama 3.2 3B: sirve como ejemplo de fine-tune de un modelo pequeno con licencia Llama 3.2 en un contexto academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos (3.212 millones de parametros), mas overhead de activaciones y KV cache; en la practica, alrededor de 8-10 GB.
- En cuantizacion de 8 bits: aproximadamente 3,2 GB de pesos; en 4 bits, aproximadamente 1,6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16, y en 6 GB o mas con cuantizacion (no verificada).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se proporcionan GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062 | 3.212 M | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128k tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3.090 M | 32k tokens (128k en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 M | 128k tokens | MIT | Hugging Face |

El modelo se posiciona como un fine-tune experimental del Llama 3.2 3B Instruct; frente a alternativas como Qwen2.5-3B o Phi-3.5-mini, no ofrece datos de rendimiento publicados ni cuantizaciones, por lo que la comparacion se limita a parametros y licencia.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, composicion del dataset ni evaluacion, lo que impide validar su calidad.
- Checkpoint intermedio (paso 4.000 de 5.062): no es el modelo final del schedule y puede presentar un rendimiento inferior al checkpoint final.
- Riesgo de alucinacion: inherente a los modelos de 3B y no mitigado de forma documentada.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama 3.2 3B Instruct.
- Limitaciones de contexto e idioma: no disponibles; no se confirma el contexto de 128k del base para este fine-tune.
- Restricciones de licencia: licencia Llama 3.2, que impone condiciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia permisiva tipo Apache o MIT.
- Solo se publican pesos: el estado del optimizador no esta disponible, lo que limita reanudar el entrenamiento exactamente.
- Sin cuantizaciones ni pipeline declarados: no hay GGUF ni integracion lista para produccion.
- 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
