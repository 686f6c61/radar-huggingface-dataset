# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.500.5297 es un checkpoint intermedio de ajuste fino (fine-tuning) publicado por el usuario patrickamadeus sobre meta-llama/Llama-3.2-3B-Instruct. No se trata de un modelo nuevo ni de un lanzamiento oficial, sino de los pesos correspondientes al paso 500 de un entrenamiento planificado de 5.297 pasos, dentro de un experimento denominado SRmemo (run NR_RUN=srrwsmemo, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El nombre sugiere un entrenamiento orientado a tareas de tipo WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma de forma explicita.

El modelo conserva la arquitectura y el tamano del base: un transformer decoder-only de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 12,9 GB, lo que incluye los pesos y el directorio resume/ con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git. No se publican datos de rendimiento, idiomas soportados ni pipeline de uso.

Su relevancia es limitada y muy especifica: sirve como artefacto de reproducibilidad para quien quiera inspeccionar o continuar un experimento de investigacion concreto, no como modelo listo para produccion. Al ser un checkpoint parcial (paso 500 de 5.297), es probable que este infraentrenado respecto al objetivo final del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B soporta 128k, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente con datos multilingues y ajustado con RLHF y DPO por Meta. Este checkpoint no modifica esa arquitectura; solo sustituye los pesos mediante un ajuste fino adicional.

El entrenamiento propio del autor corresponde a un schedule de 5.297 pasos, del cual se publican los pesos del paso 500 (aproximadamente el 9,4 % del total). El identificador incluye "bs4" (batch size 4) e "ILSR", y la model card menciona un brazo experimental "SRmemo" dentro del repositorio imagined-experience. No se detalla el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta fase; el directorio resume/ contiene esa informacion pero no se reproduce en la ficha. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del base Llama 3.2 3B Instruct, aunque potencialmente degradados por el ajuste parcial.
- Soporte de instrucciones en formato chat de Llama 3 (etiquetas de rol del template original), segun el modelo base.
- Capacidad de tool calling y function calling heredada del base Instruct, no verificada en este checkpoint.
- Razonamiento multi-paso y uso como agente: el nombre del experimento (WebShop) sugiere entrenamiento para entornos de compra simulada, pero no hay evidencia publicada de su eficacia.
- Capacidades multilingues: no disponibles para este checkpoint (el base soporta oficialmente ocho idiomas).
- No se documentan modos especiales (thinking mode, vision, audio) ni capacidades adicionales.

## Casos de uso

- Reproducibilidad de investigacion: cargar el checkpoint en el paso 500 para comparar curvas de aprendizaje con el resto del schedule de 5.297 pasos, usando el directorio resume/ para restaurar la configuracion exacta.
- Analisis de estabilidad del entrenamiento: inspeccionar los pesos intermedios para detectar divergencias o colapsos tempranos antes de que el experimento complete su schedule.
- Punto de partida para continuar el ajuste: reanudar el entrenamiento desde el paso 500 en una maquina con el estado del optimizador, ya que este no se publica en el repositorio.
- Experimentos de agentes en entornos web simulados: evaluar si el ajuste orientado a WebShop mejora la seleccion de acciones frente al base Instruct en tareas de compra con recompensa.
- Pruebas de regresion de pipelines de evaluacion: usar el checkpoint como caso de prueba para validar herramientas de evaluacion de modelos pequenos en entornos de investigacion.
- Docencia y divulgacion: ilustrar el ciclo de vida de un fine-tuning (checkpoint intermedio, configuracion, hashes) en cursos o talleres de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV (10-12 GB en la practica con contexto moderado).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (si se genera con herramientas externas): aproximadamente 2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas en fp16, y en tarjetas de 6-8 GB con cuantizacion de 4-8 bits (requiere convertir los safetensors a GGUF, ya que el repo no incluye cuantizaciones).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; transformers con accelerate para pruebas rapidas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.500.5297 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3,09 B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Modelo pequeno de Microsoft con licencia permisiva |

La comparacion es estructural: este checkpoint no aporta mejoras verificadas frente al base y carece de evaluaciones, por lo que su utilidad practica es inferior a la de cualquiera de las alternativas para uso general.

## Limitaciones y advertencias

- Checkpoint parcial (paso 500 de 5.297): es probable que este infraentrenado y que su rendimiento sea inferior al del modelo base en tareas generales.
- Ausencia total de benchmarks, evaluaciones o ejemplos de uso: no hay evidencia de que el ajuste mejore ninguna capacidad.
- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct, no evaluados en este checkpoint.
- Riesgo de alucinacion: alto en un modelo de 3B y potencialmente agravado por un ajuste incompleto.
- Limitaciones de contexto e idioma: no documentadas; no se debe asumir la ventana de 128k del base sin verificacion.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, politica de uso aceptable y obligaciones de atribucion ("Built with Llama"); revisar el texto completo antes de cualquier despliegue.
- No incluye estado del optimizador ni cuantizaciones; el uso en produccion requeriria conversion y validacion adicionales.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
