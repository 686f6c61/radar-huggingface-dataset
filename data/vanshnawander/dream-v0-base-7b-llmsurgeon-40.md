# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40

## Resumen

Dream-v0-Base-7B-LLMSurgeon-40 es un checkpoint podado del modelo Dream-v0-Base-7B, un modelo de lenguaje de difusión enmascarada (masked diffusion LM) de 7.000 millones de parámetros desarrollado originalmente por Dream-org. Lo publica el usuario de Hugging Face vanshnawander como línea base reproducible del método Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024), aplicado por primera vez en este repositorio a un modelo de difusión enmascarada en lugar de a un transformer autorregresivo convencional.

El checkpoint mantiene la arquitectura y la forma densa originales: se eliminan (ponen a cero) filas y columnas de cada capa lineal del decodificador con curvatura KFAC, umbral global y un calendario lineal de 40 pasos hasta el 40% de esos pesos (valor medido 0,4000). La poda se realizó en fp32 sobre el commit 6572adb5535263e4d1a337b56942ba48b6dee2a9 del modelo base y se guardó en BF16, con recarga verificada. El único cambio respecto a la adaptación estándar del método está en la función de pérdida: la curvatura se calcula sobre el objetivo de difusión enmascarada del propio modelo (t ~ U(eps, 1), entropía cruzada sobre tokens enmascarados dividida por t).

Es relevante porque documenta una línea base de poda estructurada aplicable a modelos de difusión, una familia que está ganando adopción como alternativa a la decodificación autorregresiva. El repositorio incluye además un checkpoint derivado con adaptadores LoRA de recuperación (orden de entrenamiento wikitext2 → c4), lo que permite comparar el impacto de la poda antes y después de un ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM), forma densa original mantenida tras la poda |
| Parametros totales | 7.615.616.512 (metadatos del Hub); aproximadamente el 40% de los pesos de las capas lineales del decodificador estan a cero |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo base es Dream-v0-Base-7B, un transformer con cabeza de lenguaje que genera texto mediante un proceso de difusión enmascarada: en lugar de predecir el siguiente token de forma autoregresiva, enmascara un conjunto de tokens y aprende a reconstruirlos iterativamente. El checkpoint herede la configuración completa del base (identificador de pesos 7.615.616.512, repositorio de 15,2 GB) y se carga con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`.

El proceso de poda es el de Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): se calcula la curvatura KFAC del objetivo de difusión enmascarada del modelo (t ~ U(eps, 1) y entropía cruzada sobre los tokens enmascarados normalizada por t), se fija un umbral global y se aplica un calendario lineal de 40 pasos hasta eliminar (poner a cero) el 40% de las filas y columnas de todas las capas lineales del decodificador. La calibración usa las mismas 128 ventanas de WikiText-2 de 2048 tokens (semilla 42) que las líneas base SparseGPT, SinkAware y SliceGPT, lo que hace comparables los experimentos. La poda se ejecutó en fp32 y el resultado se guardó en BF16 con verificación de recarga; los hiperparámetros están en `pruning_statistics.json`.

Sobre este checkpoint se ha publicado además una variante con adaptadores LoRA de recuperación (Dream-v0-Base-7B-LLMSurgeon-40-LoRA), entrenada en secuencia wikitext2 → c4, que constituye el modelo fusionado resultante de ese proceso de ajuste.

## Capacidades

- Generacion de texto no autoregresiva mediante difusion enmascarada sobre el vocabulario del modelo base.
- Reconstruccion de tokens enmascarados, base del muestreo iterativo del modelo.
- Poda estructurada verificable: el repositorio documenta los parametros exactos (curvatura KFAC, umbral global, calendario de 40 pasos, 40% de peso eliminado) y los ficheros de estadisticas.
- Capacidades del modelo base Dream-v0-Base-7B (generacion general, razonamiento, codigo), sin evaluacion especifica publicada para esta version podada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en compresion de modelos de difusion: el checkpoint sirve como referencia para medir la degradacion que introduce la poda estructurada al 40% en un modelo de difusion enmascarada, comparandolo con las lineas base SparseGPT, SinkAware y SliceGPT sobre las mismas ventanas de calibracion.
- Reproduccion de experimentos: los hiperparametros completos (semilla 42, 128 x 2048 tokens de WikiText-2, calendario lineal de 40 pasos) permiten replicar el checkpoint y auditarlo frente al commit 6572adb5535263e4d1a337b56942ba48b6dee2a9 del modelo base.
- Comparacion de metodos de recuperacion tras poda: emparejado con el checkpoint LoRA (orden wikitext2 → c4), permite cuantificar la ganancia de un ajuste fino posterior en un modelo ya podado.
- Evaluacion de frameworks de inferencia para modelos de difusion: al conservar la forma densa y el codigo personalizado, se puede cargar en `transformers` con `trust_remote_code=True` para probar el pipeline de sampling iterativo en entornos de investigacion.
- Estudio de eficiencia energetica y latencia: con aproximadamente el 40% de los pesos de las capas lineales del decodificador a cero, el checkpoint es util para medir el coste real del muestreo difusivo sin necesidad de rematerializar el modelo base completo.
- Docencia y divulgacion sobre poda estructurada: el repositorio documenta de forma explicita la adaptacion al objetivo de difusion (perdida de entropia cruzada sobre tokens enmascarados dividida por t), lo que lo convierte en material didactico para explicar la diferencia frente a la poda de modelos autorregresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo es de 15,2 GB en BF16 (pesos completos de 7.615.616.512 parametros); en BF16 se necesitan aproximadamente 15 GB solo para los pesos, mas memoria para el contexto y los estados intermedios del muestreo difusivo.
- Cuantizacion: no se distribuyen pesos cuantizados (solo safetensors en BF16); no hay informacion sobre cuantizacion a 8 o 4 bits en el repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU de 24 GB (por ejemplo RTX 4090) deberia poder cargar el modelo en BF16 con un contexto moderado, y una A100 o H100 de 80 GB ofrece margen amplio para lotes y secuencias largas.
- Cabe en GPU consumer: si, previsiblemente en GPU con 24 GB o mas en BF16; no hay datos de consumo medido.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la unica via documentada; no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-40 | 7.615.616.512 (40% de las capas lineales del decodificador a cero) | no disponible | safetensors BF16 | no disponible | Poda estructurada KFAC al 40%; calibracion WikiText-2 (128 x 2048, semilla 42) |
| Dream-org/Dream-v0-Base-7B | 7.615.616.512 | no disponible | safetensors | no disponible | Modelo base sin podar del que deriva este checkpoint |
| Dream-v0-Base-7B-LLMSurgeon-40-LoRA | no disponible | no disponible | adaptadores LoRA | no disponible | Variante con recuperacion LoRA entrenada en wikitext2 → c4 |

## Limitaciones y advertencias

- El checkpoint ha sufrido una poda estructurada del 40% de las filas y columnas de todas las capas lineales del decodificador: se espera una degradacion de la calidad respecto al modelo base, aunque no se han publicado evaluaciones cuantitativas en la informacion disponible.
- La poda se calibro unicamente con 128 ventanas de WikiText-2 de 2048 tokens; el comportamiento fuera de esa distribucion (codigo, idiomas distintos del ingles, dominios especializados) no esta documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar los ficheros antes de cargarlo en entornos de produccion.
- La licencia del modelo no aparece en la informacion proporcionada: no se puede asumir uso comercial sin verificarla en el repositorio original y en el modelo base.
- Los idiomas soportados no estan documentados.
- El repositorio corresponde a una linea base de investigacion (40 descargas, 0 likes, creado el 25 de diciembre de 2026); no hay evidencia de validacion en produccion ni de soporte del autor.
- Al tratarse de un modelo de difusion enmascarada, no es compatible con flujos de generacion autoregresiva estandar (decodificacion token a token, KV caching clasico); requiere un pipeline de muestreo iterativo.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40
- Checkpoint con adaptadores LoRA de recuperacion: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40-LoRA
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Paper de Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): no disponible en la informacion proporcionada como URL
- Repositorio de codigo de LLM Surgeon: no disponible en la informacion proporcionada como URL
