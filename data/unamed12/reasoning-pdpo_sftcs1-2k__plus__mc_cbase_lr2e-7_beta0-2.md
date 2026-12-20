# unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.2

## Resumen

`unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.2` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. El nombre del repositorio indica que se ha entrenado mediante una combinacion de SFT (supervised fine-tuning) sobre un conjunto de datos de 1.2k ejemplos y P-DPO (preferencia directa offline, probablemente una variante de DPO) con un coeficiente beta de 0.2 y una tasa de aprendizaje de 2e-7 sobre el modelo base. El modelo esta orientado a generacion de texto conversacional y razonamiento.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original, con 1.720.574.976 parametros totales y pesos en formato safetensors compatibles con transformers y text-generation-inference. Su relevancia es limitada: se trata de un experimento academico o de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada ni resultados de benchmarks publicados.

El acceso al repositorio esta restringido (gated) y la licencia es "other", por lo que cualquier uso en produccion requiere revisar las condiciones de acceso y la licencia del modelo base Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-1.7B base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa; cuantizaciones derivadas como GGUF no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (tamano del repo: 27.5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El entrenamiento realizado es un ajuste fino completo ("full" en los tags de llama-factory), no un LoRA ni un adaptador. El nombre del repositorio sugiere una combinacion de SFT sobre un conjunto de 1.2k ejemplos (`sftcs1.2k`) seguida o combinada con P-DPO (`reasoning-pdpo`) con beta 0.2 y learning rate 2e-7.

No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas adicionales como RLHF, decodificacion especulativa o atencion lineal. Los tags indican que el modelo se genero con llama-factory y `generated_from_trainer`, lo que confirma el pipeline de entrenamiento supervisado estandar.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Razonamiento y cadenas de pensamiento, segun indica el nombre del modelo (`reasoning`), presumiblemente con etiquetas think heredadas de Qwen3.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-1.7B, no verificadas en este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas del modelo no estan declarados en el Hub).
- Capacidades especiales (vision, audio, thinking mode): no disponible; el tag `qwen3` sugiere herencia del modo de razonamiento del base, pero no se documenta.

## Casos de uso

- Experimentacion academica en tecnicas de alineacion: el modelo sirve como caso de estudio para comparar SFT + P-DPO frente al Qwen3-1.7B base en tareas de razonamiento, dado que el nombre del repo documenta la receta de entrenamiento.
- Evaluacion de ajustes finos de bajo coste: con 1.7B parametros y un ajuste completo, es adecuado para reproducir experimentos de alineacion en una unica GPU consumer de gama alta.
- Generacion de texto conversacional en prototipos: puede usarse via transformers o text-generation-inference para probar respuestas conversacionales en entornos de investigacion.
- Base para nuevos ajustes: al ser un checkpoint completo en safetensors, puede servir como punto de partida para LoRA o QLoRA adicionales sobre dominios especificos.
- Comparacion de recetas de entrenamiento: util para medir el efecto de beta=0.2 y lr=2e-7 en P-DPO frente a otros hiperparametros.
- Pruebas de razonamiento en entornos controlados: si el ajuste preserva el modo think de Qwen3, puede emplearse para estudiar la calidad de las cadenas de razonamiento generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index oficial del repositorio contiene una entrada con la lista `results` vacia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3.5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs equivalentes.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo), y vLLM.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs1.2k+mc_cbase_lr2e-7_beta0.2 | 1.72B | no disponible | other (gated) | Restringida, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible en esta ficha | Apache 2.0 (segun el modelo base, no verificado aqui) | Publica |
| Llama-3.2-1B | 1.24B | 128k (segun documentacion publica) | Llama 3.2 Community License | Publica |
| Gemma-2-2B | 2.61B | 8k (segun documentacion publica) | Gemma Terms of Use | Publica |

El modelo ajustado hereda el tamano y la arquitectura del Qwen3-1.7B, por lo que su comparativa natural es con el propio base y con modelos de 1-3B parametros. La ventaja diferencial del ajuste es la receta SFT + P-DPO documentada en el nombre; la desventaja es la ausencia de benchmarks, la licencia "other" y el acceso restringido.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del ajuste.
- Riesgo de alucinacion: presente como en cualquier modelo de 1.7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: los idiomas no estan declarados en el Hub; la longitud de contexto no se especifica en la informacion proporcionada.
- Restricciones de licencia: licencia "other" y acceso gated; es necesario aceptar condiciones en Hugging Face y revisar la licencia del modelo base Qwen3-1.7B antes de cualquier uso comercial.
- Caveat para produccion: 0 descargas y 0 likes, sin model card detallada ni benchmarks; no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El repositorio ocupa 27.5 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales; conviene revisar el contenido antes de descargarlo completo.
- El nombre del repositorio indica hiperparametros concretos (lr=2e-7, beta=0.2) pero no se documenta la composicion exacta del dataset de 1.2k ejemplos.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
