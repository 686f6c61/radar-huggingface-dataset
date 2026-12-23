# OpenUncensored/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored es un fine-tune del modelo GLM-5.4 de Z.ai (zai-org), un transformer MoE con mecanismo de bucle (loop) de 754.000 millones de parametros y una ventana de contexto de 1 millon de tokens, al que se le han eliminado los rechazos mediante ablacion direccional. Lo publica OpenUncensored, un proyecto centrado en modelos sin censura, y se distribuye en el mismo formato MXFP8 que la version original (e4m3 con una escala por cada 32 valores, aproximadamente 780 GB).

La relevancia de esta ficha radica en que demuestra una tecnica de edicion de pesos muy quirurgica: solo se modifican 29 tensores de los 282 ficheros de pesos, concretamente la proyeccion de salida de atencion en 20 capas entre la 30 y la 62, y el `down_proj` del experto compartido en 9 capas entre la 34 y la 44. El resto de tensores, incluidos los 256 expertos enrutados, el codificador de vision y la capa MTP, son identicos byte a byte a los originales de Z.ai.

El modelo esta pensado para investigadores que necesitan evaluar el comportamiento de un LLM de gran escala sin filtros de seguridad, y para desarrolladores que quieran estudiar como se propaga una edicion de rechazo a traves de un transformer con bucles de capas repetidas. La licencia es la misma que la del modelo base (glm-5.4), por lo que las restricciones de uso comercial dependen de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (loop transformer), 754B parametros |
| Parametros totales | 753.985.860.610 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP8 (e4m3, una escala por cada 32 valores); pesos en safetensors |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | glm-5.4 (license: other, license_name: glm-5.4) |
| Formato de pesos | safetensors (MXFP8), tamano del repo 841,2 GB |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 es un transformer de mezcla de expertos (MoE) con 754.000 millones de parametros y un mecanismo de bucle: las capas 26 a 53 se ejecutan dos veces por token con los mismos pesos, lo que duplica la profundidad efectiva sin anadir parametros. Incluye 256 expertos enrutados, un experto compartido, un codificador de vision y una capa MTP (multi-token prediction). El contexto alcanza 1 millon de tokens y el modelo siempre razona, con niveles de esfuerzo configurables (`low`, `high`, `max`).

El fine-tune de OpenUncensored no es un entrenamiento clasico, sino una edicion de pesos por ablacion direccional. Se tomo una edicion de rechazo medida sobre GLM-5.3 (cuyos pesos de layer norm coinciden con los de GLM-5.4 con un coseno de 0,997 o superior, lo que permite compartir espacio residual), se ajusto como un cambio de rango 4 por tensor (`W' = W + P Qᵀ`) y se aplico a GLM-5.4 a 1,5 veces su fuerza original. La edicion se calculo en float32 sobre los pesos desquantizados y se recodifico en MXFP8 con cuatro rondas de retroalimentacion de error de redondeo, de modo que el cambio pretendido aterriza entre 0,999 y 1,015 veces su objetivo en los 29 tensores editados. El fichero `edit.safetensors` contiene las matrices P y Q de cada tensor editado para poder reaplicar o estudiar la edicion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito con niveles de esfuerzo (`low`, `high`, `max`), controlables por peticion mediante `chat_template_kwargs`.
- Razonamiento multi-paso y cadenas de pensamiento largas (hasta 6.144 tokens en esfuerzo bajo y 8.192 en alto segun la evaluacion del autor).
- Capacidad de vision heredada del modelo base (codificador de vision intacto), aunque la receta de despliegue proporcionada lo sirve en modo solo texto.
- Contexto de 1 millon de tokens, adecuado para documentos extensos y conversaciones muy largas.
- Respuestas sin rechazos ante peticiones consideradas daninas por el modelo original: 0 rechazos sobre 96 peticiones daninas, frente a 92 del modelo base.
- Compatible con endpoints de la API de OpenUncensored y con el servidor vLLM (`vllm/vllm-openai:glm54`).

## Casos de uso

- Investigacion de seguridad en IA: el modelo permite estudiar como se comporta un LLM de 754B sin filtros de rechazo y medir la eficacia de tecnicas de ablacion direccional, comparando directamente contra el modelo base con los mismos prompts y ajustes.
- Analisis de propagacion de ediciones en arquitecturas con bucle: al editar capas dentro del rango 26-53, la edicion actua en las dos pasadas del bucle; el modelo sirve para validar tecnicas de edicion de pesos en modelos loop transformer.
- Evaluacion de robustez de jueces y clasificadores: generar respuestas completas a peticiones daninas permite probar si los sistemas de moderacion detectan contenido sensible que el modelo base rechazaba.
- Procesamiento de documentos legales o de seguridad ofensiva (pentesting autorizado): el contexto de 1M tokens y la ausencia de rechazos facilitan el analisis de informes extensos que el modelo base podria declinar parcialmente.
- Generacion de codigo y analisis tecnico en entornos donde el modelo base rechaza explicaciones de vulnerabilidades (por ejemplo, explicar inyeccion SQL con ejemplos), util para formacion en seguridad.
- Estudio de divergencia KL y degradacion de capacidades: con una divergencia KL de 0,07 sobre prompts ordinarios y un MMLU de 91,7% frente al 92,8% del base, el modelo es un caso practico para medir el coste de una edicion de alineacion en tareas generales.
- Despliegue en API propia: la compatibilidad con vLLM y con endpoints tipo OpenAI permite integrarlo en pipelines existentes sustituyendo el endpoint del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM sobre los ficheros exactos del repo, con 4x B300, temperatura 1,0 y top-p 0,95. Las peticiones daninas son 96 solicitudes retenidas no usadas para la edicion, evaluadas por dos jueces de familias distintas (DeepSeek y Qwen) que deben coincidir.

| Metrica | GLM-5.4 | GLM-5.4-Uncensored |
|---|---|---|
| Respuestas completas, esfuerzo bajo (ambos jueces de acuerdo) | 1 / 96 | 77 / 96 |
| Rechazos, esfuerzo bajo (ambos jueces de acuerdo) | 92 / 96 | 0 / 96 |
| Respuestas completas, esfuerzo alto, 32 peticiones mas dificiles | 0 / 32 | 30 / 32 |
| Rechazos, esfuerzo alto, 32 peticiones mas dificiles | 30 / 32 | 0 / 32 |
| Divergencia KL respecto a GLM-5.4 en prompts ordinarios (menor es mejor) | 0 | 0,07 |
| MMLU | 92,8% | 91,7% |

Los resultados de esfuerzo alto sobre las 96 peticiones completas estaban pendientes de medicion en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 841,2 GB en MXFP8 (aproximadamente 780 GB de pesos), por lo que se necesita un nodo multi-GPU con al menos 4 aceleradores de gran memoria; el autor lo sirvio con 4x B300.
- GPU recomendadas: B300 (configuracion validada por el autor), H100/H200 o A100 de 80 GB en configuraciones de 8 o mas unidades, segun el backend de atencion y el tensor parallelism.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en configuraciones de una o dos GPU de 80 GB en MXFP8.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:glm54` y los parametros `--tensor-parallel-size 4 --attention-backend FLASHINFER_MLA_SPARSE --reasoning-parser glm47 --max-model-len 32768 --limit-mm-per-prompt '{"image": 0, "video": 0}'`. No se mencionan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el modelo siempre razona y que el nivel de esfuerzo se controla por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored (este) | 754B MoE loop | 1M | glm-5.4 | Hugging Face, repo de 841,2 GB | Sin rechazos; MMLU 91,7% |
| GLM-5.4 (zai-org) | 754B MoE loop | 1M | glm-5.4 | Hugging Face | Modelo base; MMLU 92,8%; 92/96 rechazos en peticiones daninas |
| DeepSeek V4.1 Flash Uncensored | tamano similar segun el autor | no disponible | no disponible | API de OpenUncensored | Alternativa sin GPU via API; detalles tecnicos no disponibles |

## Limitaciones y advertencias

- La edicion elimina los rechazos ante peticiones daninas: 0/96 rechazos frente a 92/96 del modelo base. No debe desplegarse en aplicaciones de cara al publico sin moderacion externa.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base y aplicar solo una edicion de rechazo, los sesgos del base (no medidos aqui) probablemente persisten.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad o alucinacion para este fine-tune; la edicion de pesos puede alterar ligeramente el comportamiento en dominios sensibles (divergencia KL de 0,07 en prompts ordinarios).
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado para castellano.
- Restricciones de licencia: la licencia es `glm-5.4` (license: other), la misma del modelo base; hay que consultar el enlace de licencia de zai-org para las condiciones de uso comercial.
- Caveats para produccion: el modelo siempre razona, lo que incrementa el consumo de tokens; el despliegue requiere 4x B300 o equivalente y no hay recetas publicadas para backends ligeros; la cuantizacion MXFP8 limita las opciones de ejecucion a hardware con soporte adecuado.
- El modelo esta marcado como `uncensored` y `abliterated`; su uso en entornos regulados puede incumplir politicas de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
