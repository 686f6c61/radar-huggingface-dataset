# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1500.5062 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio: concretamente los pesos correspondientes al paso 1.500 de un entrenamiento planificado de 5.062 pasos, dentro de un experimento de investigacion sobre agentes que operan en el entorno WebShop. El nombre del repositorio codifica la configuracion del run (tamano de batch 4, brazo "MemoSimInv", rama "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parametros y una ventana de contexto de 128.000 tokens segun las especificaciones del modelo base. El ajuste se orienta a tareas de navegacion web y toma de decisiones secuenciales (el entorno WebShop simula una tienda online donde un agente debe buscar y comprar productos). No se trata de un modelo de proposito general pulido para produccion, sino de un artefacto de investigacion que documenta un punto intermedio de un entrenamiento concreto.

Su relevancia es limitada fuera del contexto del experimento: no tiene descargas ni interacciones, no incluye model card descriptiva mas alla de la procedencia del checkpoint y no publica evaluaciones. Resulta util para reproducir el run, comparar estados intermedios del entrenamiento o estudiar el efecto de las tecnicas de memoria e imitacion aplicadas sobre un modelo pequeno de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible en el repositorio; al ser pesos safetensors en BF16/FP16 admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base: principalmente ingles y otros idiomas europeos) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingue y posteriormente alineado mediante SFT y RLHF/DPO. Este checkpoint no modifica la arquitectura, solo los pesos.

El ajuste fino se realizo sobre el entorno WebShop con un esquema de batch de 4 y un total de 5.062 pasos, de los cuales este repositorio contiene el estado en el paso 1.500 (aproximadamente el 30 % del entrenamiento). El brazo se denomina "MemoSimInv" y el run "srrwsmemoqinv", lo que sugiere una variante con memoria y similitud invertida dentro de un estudio comparativo de metodos de aprendizaje por imitacion o refuerzo. El repositorio incluye un directorio `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, pero no el estado del optimizador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO en esta fase.

## Capacidades

- Generacion de texto y razonamiento en ingles heredados de Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Toma de decisiones secuenciales en el entorno WebShop (busqueda de productos, seleccion de articulos, finalizacion de compra).
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el fine-tune).
- Razonamiento multi-paso orientado a agentes, segun el objetivo del experimento.
- Capacidades multilingues limitadas, heredadas del modelo base.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite retomar o comparar el estado del entrenamiento en el paso 1.500 frente a otros pasos o brazos del mismo run, usando la configuracion guardada en `resume/`.
- Estudio de agentes en entornos simulados: sirve para evaluar politicas de navegacion y compra en WebShop y analizar como evoluciona el comportamiento a lo largo del entrenamiento.
- Analisis de tecnicas de memoria en agentes: el brazo "MemoSimInv" puede compararse con otras variantes para medir el impacto de mecanismos de memoria en tareas de decision secuencial.
- Base para ajustes posteriores: al ser un modelo de 3B parametros, puede reentrenarse o afinarse en una sola GPU de gama alta para tareas de agente especificas.
- Evaluacion de robustez de Llama 3.2 3B tras fine-tuning: permite medir la degradacion o mejora de capacidades generales (instrucciones, codigo) tras el ajuste en WebShop.
- Docencia y divulgacion: util como ejemplo reproducible de pipeline de entrenamiento de agentes con Llama 3.2 y entornos tipo WebShop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en FP16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores con cuantizacion; en FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21 B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32k (128k en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face |

El modelo de este repositorio no aporta mejoras documentadas frente a su base; su interes es experimental. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini, la diferencia principal es la licencia (Llama 3.2 frente a Apache 2.0 y MIT) y la falta de evaluaciones publicadas en este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.062): no representa el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo base en tareas generales.
- No se han publicado evaluaciones; se desconoce el grado de degradacion o mejora respecto a Llama-3.2-3B-Instruct.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas fuera del dominio WebShop.
- Sesgos heredados del corpus de entrenamiento de Llama 3.2; no se documenta ninguna mitigacion adicional en este fine-tune.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la Llama 3.2 Community License, incluida la atribucion "Built with Llama".
- El repositorio no incluye el estado del optimizador, por lo que la reanudacion exacta del entrenamiento requiere reconstruirlo a partir de la configuracion en `resume/`.
- No se especifican idiomas soportados ni se ha verificado el comportamiento multilingue tras el ajuste.
- Uso en produccion no recomendado sin una evaluacion previa exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1500.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Entorno WebShop (referencia): https://github.com/princeton-nlp/WebShop
