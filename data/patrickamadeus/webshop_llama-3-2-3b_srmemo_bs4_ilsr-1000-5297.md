# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo base nuevo ni de un lanzamiento oficial de Meta, sino de un punto de control intermedio extraido de un entrenamiento mas largo: concretamente, los pesos correspondientes al paso 1.000 de un calendario de 5.297 pasos, perteneciente a la ejecucion identificada como NR_RUN=srrwsmemo, brazo SRmemo, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El modelo hereda por completo la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.212.749.824 parametros segun los tensores en safetensors. El nombre del checkpoint sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada) con una estrategia de memoria o recompensa denotada como SRmemo, aunque la model card no detalla la composicion del dataset ni el objetivo de entrenamiento.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion reproducible (incluye `resume/` con configuracion, hashes de dataset y commit de git) con cero descargas y cero likes en el momento de la consulta. Resulta util para quien quiera reproducir o auditar el experimento, no como modelo de proposito general para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tuning no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin declaracion explicita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint no introduce cambios de arquitectura; el ajuste fino se aplica sobre los pesos preentrenados y alineados por Meta.

El entrenamiento corresponde a un schedule de 5.297 pasos del que se publica unicamente el paso 1.000 (aproximadamente el 18,9 % del total). El identificador del run (SRmemo, rama repro/srreal, repositorio imagined-experience) apunta a un experimento de investigacion sobre agentes o memoria en entornos simulados, probablemente WebShop. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se documentan innovaciones tecnicas adicionales. El estado del optimizador no se publica; solo los pesos y la carpeta `resume/` con configuracion, hashes y commit.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct, aunque potencialmente alterados por el ajuste fino parcial.
- Soporte de instrucciones y formato de chat del modelo base (etiquetas de rol de Llama 3).
- Posible especializacion en tareas de agente en entornos de compra simulada (WebShop), segun sugiere el nombre del checkpoint; no confirmado en la model card.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; el modelo base lo soporta, pero el fine-tuning no lo declara.
- Capacidades multilingues: no declaradas; dependen del modelo base.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint en el paso 1.000 y compararlo con el modelo base para aislar el efecto del ajuste fino en tareas de agente.
- Auditoria de entrenamiento: usar `resume/` (configuracion, hashes de dataset y commit) para verificar la trazabilidad del run y replicar el pipeline.
- Evaluacion de agentes en WebShop: probar el modelo en entornos de compra simulada para medir si el ajuste parcial mejora la seleccion de productos o la navegacion.
- Estudio de degradacion por checkpoint intermedio: analizar como evoluciona el rendimiento entre el paso 1.000 y el modelo base, util para decidir si merece la pena continuar el schedule.
- Base para experimentos de memoria o recompensa (SRmemo): servir como punto de partida para quienes investiguen estrategias de memoria en agentes de lenguaje.
- Pruebas de inferencia con llama.cpp u Ollama tras conversion a GGUF: validar el comportamiento del checkpoint en hardware de consumo antes de integrarlo en un pipeline mayor.
- Docencia y formacion: ejemplo practico de fine-tuning parcial de Llama 3.2 3B con trazabilidad completa para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en fp16 con contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1000.5297 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 (aprox.) | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base alineado, proposito general |
| Qwen2.5-3B-Instruct | 3.090.000.000 (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820.000.000 (aprox.) | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia MIT |

Las cifras de parametros y contexto de los modelos comparables son aproximadas y proceden del conocimiento general de esos modelos, no de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias

- Checkpoint intermedio: solo cubre el 18,9 % del schedule de entrenamiento (paso 1.000 de 5.297), por lo que su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Sin documentacion de dataset ni de objetivo: la model card no describe los datos de entrenamiento, lo que impide evaluar sesgos o calidad.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por un ajuste fino parcial no validado.
- Idiomas no declarados: se desconoce si el ajuste fino preserva el multilingusimo del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; no es una licencia permisiva tipo Apache o MIT.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento en tareas concretas.
- Cero adopcion: 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Uso en produccion desaconsejado sin evaluacion previa: al ser un artefacto de investigacion, no deberia desplegarse en sistemas reales sin pruebas exhaustivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
