# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2000.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento orientado a tareas de agente en el entorno WebShop (navegacion y compra en una tienda web simulada), generado dentro de un proyecto de investigacion sobre "imagined experience" alojado en github.com/patrickamadeus/imagined-experience. El nombre del repositorio codifica los hiperparametros del experimento: brazo IWM, sin memoria (nomem), batch size 4, ventana de memoria 4728, longitud de interaccion 2000 y 5248 pasos de schedule.

El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original, por lo que hereda sus capacidades generales de generacion de texto, razonamiento e instrucciones, pero ha sido especializado mediante entrenamiento adicional para resolver tareas de agente multi-paso en un entorno web. Es relevante como artefacto de investigacion reproducible: el autor publica solo los pesos del paso 2.000 de un total de 5.248, junto con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git en la carpeta `resume/`.

No es un modelo de proposito general ni un lanzamiento de producto: es un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, pensado para reproducir o auditar un experimento concreto de aprendizaje por experiencia imaginada en agentes. Su interes practico es limitado fuera de ese contexto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros con atencion por cabezas agrupadas (GQA) y tokenizador BPE de Llama 3. Sobre esa base se aplico un ajuste fino adicional cuyo objetivo es el entrenamiento de un agente en el entorno WebShop. El nombre del checkpoint indica el brazo experimental "IWM" (probablemente "imagined world model" o similar, segun el repositorio imagined-experience), la ausencia de memoria en el agente (`nomem`), batch size 4, ventana de memoria de 4728 tokens, longitud de interaccion de 2000 y un schedule total de 5248 pasos del que se publica el paso 2000.

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo indica que los pesos corresponden al paso 2.000 y que la configuracion exacta, los hashes del dataset y el commit de git estan en la carpeta `resume/` del repositorio. No se declaran innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio procedimiento de entrenamiento por experiencia imaginada que da nombre al proyecto.

## Capacidades

- Generacion de texto e instrucciones en ingles (heredadas de Llama-3.2-3B-Instruct).
- Razonamiento multi-paso orientado a tareas de agente en entornos web simulados (WebShop).
- Navegacion y seleccion de productos dentro de una tienda web simulada, segun el objetivo del entrenamiento.
- Soporte de tool calling / function calling: no confirmado en la model card; el base lo soporta, pero el fine-tune no lo documenta.
- Capacidades de agente: si, es el proposito declarado del ajuste (interacciones de hasta 2000 tokens segun el nombre del checkpoint).
- Capacidades multilingues: no disponibles; el base soporta varios idiomas, pero el fine-tune no declara idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en agentes web: reproducir el experimento del repositorio imagined-experience y evaluar el efecto de la "experiencia imaginada" en el aprendizaje de un agente WebShop, usando este checkpoint como referencia del paso 2.000.
- Auditoria de checkpoints intermedios: comparar el rendimiento del paso 2.000 frente a otros pasos del mismo schedule para estudiar la dinamica de entrenamiento.
- Baseline para fine-tunes de agentes en dominios de comercio electronico simulado: sirve como punto de partida para experimentos propios con entornos tipo WebShop.
- Estudio de olvido catastrofico: evaluar cuanto del comportamiento instructivo original de Llama-3.2-3B-Instruct se conserva tras el ajuste en tareas de agente.
- Docencia e investigacion academica: ejemplo reproducible de pipeline de entrenamiento de agentes con configuracion y hashes publicados.
- Pruebas de infraestructura de inferencia: modelo pequeno (3,6B) util para validar despliegues con vLLM, TGI o llama.cpp antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa en torno a 9-11 GB para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,6-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090, RTX 3090, RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con FP16 y en GPUs de 8 GB o mas con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (los pesos son safetensors; habria que convertirlos a GGUF para llama.cpp/Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6B | no disponible | llama3.2 | Hugging Face, checkpoint de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun model card oficial) | MIT | Hugging Face |

La comparacion con los modelos base es orientativa: este checkpoint esta especializado en WebShop y no se han publicado benchmarks que permitan comparar su rendimiento real frente a las alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.248): no representa el modelo final del experimento y su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Especializado en un unico entorno (WebShop): su comportamiento fuera de ese dominio no esta validado y probablemente degrade las capacidades instructivas generales del base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en ninguna tarea.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad.
- Idiomas no declarados: no se garantiza un comportamiento multilingue correcto tras el fine-tune.
- Riesgo de alucinacion: heredado del base y potencialmente agravado por el ajuste en un dominio estrecho.
- Licencia Llama 3.2: impone restricciones de uso comercial (incluida la clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion; revisar el texto completo antes de cualquier uso en produccion.
- No apto para produccion sin evaluacion previa: es un artefacto de investigacion, no un modelo listo para desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
