# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1500.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 1.500 de un schedule de 5.248 pasos, dentro de un experimento de investigacion denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run NR_RUN=srrwsabreal, brazo IWM). El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma explicitamente.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parametros. Al ser un fine-tune sobre la variante Instruct, mantiene las capacidades base de generacion de texto, razonamiento e instrucciones del modelo original, pero los pesos publicados reflejan un estado parcial del entrenamiento, no un modelo final convergido.

La relevancia de esta ficha es limitada para produccion: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni evaluaciones publicadas. Su interes es principalmente reproducibilidad de experimentos de aprendizaje por experiencia imaginada o refuerzo sobre Llama 3.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Llama 3.2 3B Instruct es de 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin confirmacion del autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento publicado | 1.500 de 5.248 |
| Run / brazo | NR_RUN=srrwsabreal, arm IWM, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como define Meta en la familia Llama 3.2. Este checkpoint no modifica la arquitectura, sino que ajusta los pesos mediante un proceso de entrenamiento adicional documentado en el repositorio imagined-experience.

Segun la model card, los pesos corresponden al paso 1.500 de un schedule de 5.248 pasos, con tamano de batch efectivo declarado en el nombre (bs4) y un brazo de experimento etiquetado como IWM con "realshared" en el identificador. El autor indica que solo se publican los pesos: el estado del optimizador permanece en la maquina de entrenamiento, y el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineacion adicional. El nombre del modelo sugiere un entrenamiento sobre el entorno WebShop, pero no se detalla la metodologia.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades conversacionales de Llama 3.2 3B Instruct, aunque el checkpoint parcial puede degradar el seguimiento de instrucciones respecto al modelo base.
- Razonamiento multi-paso: el nombre del experimento (imagined-experience) apunta a entrenamiento en tareas de decision secuencial, presumiblemente en entornos web simulados.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base Llama 3.2 3B Instruct lo soporta, pero no hay evidencia de que se preserve tras el ajuste.
- Capacidades de agente: potencialmente orientadas a agentes que interactuan con entornos web (WebShop), segun el identificador del modelo; sin documentacion que lo verifique.
- Capacidades multilingues: no disponibles; no se documenta que idiomas conserva el fine-tune.
- Modo thinking, vision o audio: no disponible; Llama 3.2 3B es un modelo solo de texto y no incorpora estas capacidades.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite replicar el estado del entrenamiento en el paso 1.500 del run srrwsabreal, util para analisis de curvas de aprendizaje y comparacion de brazos (IWM frente a otros).
- Estudio de aprendizaje por experiencia imaginada: sirve como punto de partida para investigar tecnicas de "imagined experience" aplicadas a modelos de 3B en entornos simulados.
- Baseline en tareas de agente web: puede emplearse como referencia intermedia en experimentos de navegacion y compra simulada (WebShop), comparando su comportamiento con el modelo base Instruct.
- Analisis de degradacion por fine-tune parcial: util para medir cuanto se pierde en seguimiento de instrucciones y coherencia cuando se publica un checkpoint no convergido.
- Investigacion sobre alineacion y RL: al conservar la configuracion de entrenamiento en `resume/`, permite auditar hiperparametros y reanudar el entrenamiento en otra maquina.
- Docencia y experimentacion con Llama 3.2 3B: sirve como ejemplo de fine-tune ligero sobre un modelo de 3B que cabe en GPU de consumo en cuantizacion de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere cuantizar manualmente, ya que el repo no incluye GGUF).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 sin cuantizar; RTX 3090/4080 para 8 bits.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070 en cuantizacion; en fp16 completo requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF) y Ollama (tras crear el Modelfile); al ser safetensors estandar de Llama, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, checkpoint parcial | Fine-tune de investigacion, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens | llama3.2 | Hugging Face, oficial | Modelo base alineado para instrucciones |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face, oficial | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128.000 tokens | MIT | Hugging Face, oficial | Alternativa compacta con contexto largo |

La comparacion directa con estos modelos no es homogenea: este checkpoint es un artefacto de investigacion sin evaluaciones, mientras que los alternativos son modelos finales con benchmarks publicados. Para uso en produccion, el modelo base Llama 3.2 3B Instruct o Qwen2.5-3B-Instruct son opciones mas seguras.

## Limitaciones y advertencias

- Checkpoint no convergido: los pesos corresponden al paso 1.500 de 5.248, por lo que el modelo no ha completado su entrenamiento y su calidad puede ser inferior a la del modelo base.
- Ausencia de evaluaciones: no hay benchmarks, ni model card descriptiva de capacidades, ni ejemplos de uso; no se puede garantizar su comportamiento.
- Riesgo de alucinacion: heredado de Llama 3.2 3B y potencialmente agravado por el ajuste parcial.
- Sesgos conocidos: no documentados para este fine-tune; se asumen los del modelo base, no auditados aqui.
- Limitaciones de idioma: no se especifica que idiomas conserva tras el ajuste; no se recomienda su uso multilingue sin validacion.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, atribucion "Built with Llama" y restricciones de la Llama 3.2 Community License; debe revisarse antes de cualquier despliegue.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuracion de `resume/` y el estado del optimizador de la maquina original.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas listas para usar; el usuario debe generarlas.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que existan issues o soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
