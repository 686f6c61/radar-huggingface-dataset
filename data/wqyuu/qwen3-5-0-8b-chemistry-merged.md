# WqYuu/Qwen3.5-0.8B-Chemistry-Merged

## Resumen
Qwen3.5-0.8B-Chemistry-Merged es un modelo de lenguaje de 752.393.024 parametros obtenido mediante fusion (merge) de dos modelos de la familia Qwen3.5: el modelo base Qwen/Qwen3.5-0.8B y el modelo de dominio Stormtrooperaim/Qwen3.5-0.8B-Crouton-Reasoner. Lo publica el usuario WqYuu en Hugging Face y esta orientado a preguntas y respuestas de texto en el ambito de la quimica, segun indica la model card.

El modelo se presenta con pesos en BF16 bajo la arquitectura `Qwen3_5ForCausalLM` (clase `Qwen3_5ForCausalLM` de la libreria Transformers) y un tamano de repositorio de 1,5 GB. La fusion se ha realizado con un metodo propio del autor, no documentado en la model card. Es relevante para desarrolladores que buscan un modelo pequeno (sub-1B) especializado en quimica y desplegable en hardware modesto, con plantilla de conversacion y soporte de modo thinking desactivable mediante `enable_thinking=False`.

La licencia declarada es Apache 2.0 y los padres son ambos Qwen3.5-0.8B, por lo que el modelo hereda las condiciones de sus fuentes ascendentes. En el momento de la consulta el repositorio no registraba descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal para generacion de texto) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
Se trata de un merge de dos modelos derivados de Qwen/Qwen3.5-0.8B: el checkpoint base y el modelo de dominio Stormtrooperaim/Qwen3.5-0.8B-Crouton-Reasoner. La model card indica que la fusion se ha realizado con un metodo propio del autor y que el resultado mantiene la arquitectura `Qwen3_5ForCausalLM` con pesos en BF16.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se detalla el algoritmo de merge (por ejemplo, linear, SLERP, TIES o DARE). La plantilla de conversacion expone un parametro `enable_thinking` que permite desactivar el modo de razonamiento extendido.

## Capacidades
- Generacion de texto conversacional en el dominio de la quimica, segun el proposito declarado en la model card.
- Modo thinking activable o desactivable mediante `enable_thinking=False` en la plantilla de conversacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Asistente de preguntas frecuentes de quimica basica para estudiantes: el modelo puede responder consultas de conceptos (estequiometria, formulacion, propiedades) en un entorno de bajo coste gracias a su tamano sub-1B.
- Prototipado rapido de chatbots de divulgacion cientifica: al publicarse en Transformers con `AutoTokenizer` y `Qwen3_5ForCausalLM`, se puede integrar en pipelines de generacion de texto sin infraestructura GPU de gran porte.
- Generacion de contenido docente y resumenes de articulos de quimica: util para convertir notas tecnicas en explicaciones divulgativas, con la cautela de validar datos numericos y reacciones.
- Demo web o notebook de experimentacion en fusion de modelos: sirve como caso de estudio reproducible para evaluar metodos de merge en modelos Qwen3.5-0.8B.
- Tareas de clasificacion o etiquetado textual de notas de laboratorio mediante prompts estructurados, aprovechando la generacion de texto como clasificador zero-shot.
- Uso offline en portatiles o equipos de sobremesa: el tamano de 1,5 GB en BF16 permite cargar el modelo en GPU de consumo con cuantizacion posterior a FP16/INT8/GGUF si se convierte.
- Evaluacion comparativa de calidad quimica frente al modelo base Qwen3.5-0.8B y al modelo de dominio Crouton-Reasoner, mediante benchmarks propios de preguntas de quimica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM en BF16: aproximadamente 1,5 GB de pesos mas overhead de activaciones, estimado en torno a 2-3 GB para contexto moderado (dato estimado por el tamano del repo, no confirmado por el autor).
- VRAM en FP16/INT8/INT4: no disponible (no se publican cuantizaciones).
- GPU recomendadas: al ser un modelo de 752 millones de parametros, cabe en GPUs de consumo con al menos 4 GB de VRAM; modelos como RTX 3060, RTX 4060, RTX 4090 o A100/H100 son compatibles sobradamente, aunque solo las gamas con suficiente VRAM garantizan margen para contexto largo.
- Cabe en GPU de consumo: si, por su tamano (sub-1B) y el repo de 1,5 GB, cualquier GPU con 4 GB o mas es suficiente en BF16.
- Opciones de despliegue: Transformers (libreria declarada), y conversion posterior a vLLM, llama.cpp, Ollama o TGI es posible si se genera una cuantizacion, aunque no se ofrece soporte oficial en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WqYuu/Qwen3.5-0.8B-Chemistry-Merged | 752,4 M | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | aprox. 0,8 B (segun nombre) | no disponible | (heredada, no especificada) | Hugging Face |
| Stormtrooperaim/Qwen3.5-0.8B-Crouton-Reasoner | aprox. 0,8 B | no disponible | (no especificada) | Hugging Face |

Los tres comparten la familia Qwen3.5-0.8B. El modelo objeto de la ficha se especializa en quimica mediante merge, mientras que los padres aportan el dominio general y el razonamiento, respectivamente. No hay datos publicados de contexto, benchmarks o licencia detallada de los padres en la informacion disponible; consultese cada repositorio para confirmarlos.

## Limitaciones y advertencias
- Modelo con cero descargas y cero likes en el momento de la consulta: no existe validacion publica ni评测 de terceros; trate el checkpoint como experimental.
- Al ser una fusion de dos modelos, puede heredar las alucinaciones y errores factuales de ambos; en dominios cientificos (quimica) se recomienda validar todo dato cuantitativo o reaccion.
- No se documenta el algoritmo de merge ni los datos de entrenamiento del modelo de dominio, lo que dificulta la trazabilidad de posibles sesgos o de contaminacion de datos.
- No se declaran idiomas soportados; la model card esta en chino, lo que sugiere que el modelo puede rendir mejor en ese idioma y peor en castellano.
- La longitud de contexto no se publica; no asuma mas de unos pocos miles de tokens sin verificar.
- La licencia Apache 2.0 declarada se apoya en las condiciones ascendentes; revise LICENSE y NOTICE del repositorio y las paginas de los modelos padres antes de uso comercial.
- No se ofrecen pesos cuantizados oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limite requiere conversion propia.
- El modo thinking puede incrementar el consumo de tokens y la latencia; desactivese con `enable_thinking=False` si no se necesita.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-0.8B-Chemistry-Merged
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de dominio Crouton-Reasoner: https://huggingface.co/Stormtrooperaim/Qwen3.5-0.8B-Crouton-Reasoner
