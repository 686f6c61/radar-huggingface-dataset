# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio sugiere que se trata de un modelo entrenado sobre ScienceWorld, un entorno de simulacion de tareas cientificas interactivas, probablemente mediante tecnicas de aprendizaje por refuerzo (el sufijo "SR" apunta a self-reward o similar) y con un tamano de batch de 32. El checkpoint corresponde al paso 1160 de entrenamiento y a una variante identificada como "ciai_ILSRallturns".

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros totales segun los pesos en safetensors, y una ventana de contexto de 128.000 tokens propia de la familia Llama 3.2. Su relevancia es acotada: se trata de un experimento de investigacion con 33 descargas y ningun "like", sin model card descriptiva ni resultados de evaluacion publicados, por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

La publicacion es reciente (diciembre de 2026) y el repositorio ocupa 7,2 GB en formato safetensors. No se documentan idiomas soportados, pipeline ni detalles del dataset de entrenamiento mas alla de la referencia a ScienceWorld que se deduce del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta con licencia comunitaria Llama 3.2. El ajuste fino realizado por patrickamadeus se ha llevado a cabo, segun el nombre del checkpoint, sobre el entorno ScienceWorld: tareas interactivas de razonamiento cientifico con observaciones textuales y acciones discretas. El sufijo "bs32" indica un tamano de batch de 32, "1160.1160" apunta al paso de entrenamiento y "ILSRallturns" sugiere un regimen de aprendizaje por refuerzo (posiblemente self-reward) sobre todas las turnos de interaccion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card publicada es practicamente vacia: solo declara la licencia y el modelo base, con la mencion "Built with Llama". No hay documentacion de hiperparametros, recetas de entrenamiento ni curvas de evaluacion.

## Capacidades

- Generacion de texto y razonamiento en ingles (heredadas del modelo base Llama 3.2 3B Instruct).
- Razonamiento multi-turno orientado a entornos interactivos, segun el entrenamiento declarado en ScienceWorld.
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado en este checkpoint).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multilingues limitadas a las del modelo base (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, segun la documentacion oficial de Llama 3.2; no verificadas en este ajuste).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.
- No se documenta soporte de agentes mas alla del entrenamiento sobre tareas interactivas de ScienceWorld.

## Casos de uso

- Investigacion en agentes para entornos simulados: el modelo puede emplearse como politica entrenada para resolver tareas de ScienceWorld (mezclas, mediciones, experimentos) en un bucle de observacion-accion, aprovechando el ajuste fino especifico sobre ese entorno.
- Experimentos de aprendizaje por refuerzo con recompensa auto-generada: util como punto de partida para reproducir o comparar recetas de self-reward en modelos de 3B parametros.
- Evaluacion de tecnicas de ajuste fino sobre Llama 3.2 3B: sirve como checkpoint de referencia para medir el impacto de un entrenamiento RL sobre un modelo Instruct pequeno.
- Generacion de texto asistida en ingles: para tareas generales de redaccion o resumen donde no se requiera un modelo de mayor tamano, aunque con las limitaciones propias de un fine-tune de investigacion.
- Prototipado de pipelines de agentes con tool calling: el modelo base soporta function calling, por lo que puede integrarse en esqueletos de agentes para pruebas de concepto.
- Docencia y demostraciones: adecuado para ilustrar como un fine-tune sobre un entorno concreto modifica el comportamiento de un modelo Instruct, sin pretension de uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 2,2-2,5 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100 40 GB o H100 para FP16 sin cuantizar; RTX 3060 12 GB o superior para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando cuantizacion de 4 u 8 bits (RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Para contextos de 128.000 tokens se recomienda vLLM o TGI con FlashAttention.
- Latencia y throughput estimados: no disponibles para este checkpoint concreto; en un modelo 3B denso se esperan decenas de tokens por segundo en GPU de consumo y cientos en A100/H100 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160 | 3,6 B | 128 K (heredado) | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face |

No hay datos de rendimiento publicados para este checkpoint, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad. Frente al modelo base, este fine-tune anade especializacion en ScienceWorld pero carece de evaluacion publica; frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la licencia Llama 3.2 es mas restrictiva para uso comercial y el soporte de la comunidad es mucho menor.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que impide validar su calidad.
- Riesgo elevado de alucinacion y de comportamiento degradado fuera del entorno ScienceWorld, al ser un fine-tune especializado sobre un modelo de 3B parametros.
- Sesgos heredados del modelo base Llama 3.2, no evaluados en este checkpoint.
- Idiomas soportados no documentados; probablemente limitados al ingles y a los idiomas del modelo base, con posible degradacion en otros idiomas.
- Licencia Llama 3.2 Community License: restricciones para uso comercial, obligacion de atribucion y limitaciones si se superan los 700 millones de usuarios mensuales.
- No apto para produccion sin evaluacion previa: 33 descargas y cero "like" indican ausencia de validacion por la comunidad.
- El nombre del checkpoint sugiere un paso de entrenamiento concreto (1160) sin informacion sobre convergencia ni seleccion de mejor checkpoint.
- Contexto de 128.000 tokens heredado del modelo base pero no verificado en este ajuste; el entrenamiento sobre ScienceWorld podria haber reducido la ventana efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1160.1160
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld (referencia del nombre del modelo, no enlazado en la model card): no disponible en la informacion proporcionada.
