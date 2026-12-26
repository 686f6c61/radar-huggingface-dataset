# OpenUncensored/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored es un fine-tune del modelo GLM-5.4 de Z.ai (zai-org), publicado por OpenUncensored el 23 de diciembre de 2026. Se trata de un transformer MoE de 754.000 millones de parametros con arquitectura "loop" (las capas 26 a 53 se ejecutan dos veces por token con los mismos pesos) y una ventana de contexto de 1 millon de tokens. El modelo elimina los mecanismos de rechazo del original mediante ablacion direccional sobre un conjunto reducido de tensores.

La edicion afecta solo a 29 tensores de los 282 archivos de pesos: la proyeccion de salida de la atencion en 20 capas entre la 30 y la 62, y el `down_proj` del experto compartido en 9 capas entre la 34 y la 44. Los 256 expertos enrutados, el codificador de vision, la capa MTP y el resto de tensores son identicos byte a byte a los archivos de Z.ai. Se mantiene el formato MXFP8 original (e4m3 con una escala por cada 32 valores), con un tamano de repositorio de 902 GB.

Su relevancia radica en que demuestra que es posible modificar el comportamiento de rechazo de un modelo frontera manteniendo practicamente intactas las capacidades generales: la divergencia KL respecto al original es de 0,07 en prompts ordinarios y la caida en MMLU es de 1,1 puntos (92,8 % a 91,7 %). Segun el autor, en 96 solicitudes daninas, GLM-5.4 original rechazo 92 y este modelo ninguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (loop), basada en GLM-5.4 |
| Parametros totales | 753.985.860.610 (754B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (e4m3, una escala por cada 32 valores) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Other (glm-5.4), enlazada a la licencia de zai-org/GLM-5.4 |
| Formato de pesos | safetensors (MXFP8) |

## Arquitectura y entrenamiento

GLM-5.4 es un transformer de mezcla de expertos (MoE) con 754.000 millones de parametros totales. Su rasgo arquitectonico distintivo es el bucle: las capas 26 a 53 se ejecutan dos veces por token reutilizando los mismos pesos. Incorpora 256 expertos enrutados, un experto compartido, una capa MTP (multi-token prediction) y un codificador de vision. El modelo siempre razona, y la profundidad del razonamiento se controla por peticion con `reasoning_effort` en los valores `low`, `high` o `max` (este ultimo por defecto).

El proceso de modificacion no es un reentrenamiento, sino una ablacion direccional: se tomo una edicion de rechazo medida sobre GLM-5.3 (los pesos de normalizacion de capa de GLM-5.3 y GLM-5.4 coinciden con un coseno de 0,997 o superior, por lo que comparten espacio residual), se ajusto como un cambio de rango 4 por tensor (`W' = W + P Q^T`) y se aplico a GLM-5.4 con 1,5 veces su fuerza original. La edicion se calcula en float32 sobre los pesos desquantizados y se recodifica en MXFP8 con cuatro rondas de retroalimentacion de error de redondeo, de modo que el cambio pretendido se materializa entre 0,999 y 1,015 veces su objetivo. `edit.safetensors` contiene las matrices `P` y `Q` de cada uno de los 29 tensores editados.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito con control de esfuerzo (`low`, `high`, `max`) y etiquetas think.
- Codigo y matematicas como parte del comportamiento base de GLM-5.4 (la caida en MMLU es de 1,1 puntos).
- Procesamiento de imagen: el codificador de vision no se ha modificado; el autor indica que la receta de servicio multmodal esta en la model card de GLM-5.4.
- Sin rechazo en solicitudes daninas: 0 rechazos de 96 en la medicion del autor frente a 92 del modelo original.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Formato conversation y compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar respuestas a peticiones daninas sin filtros de rechazo, con la divergencia KL medida (0,07) como referencia de la deriva respecto al original.
- Evaluacion de red teaming automatizado: sustituye al modelo original en pipelines que necesitan que el modelo responda efectivamente para generar datos de ataque o hacer analisis de vulnerabilidades.
- Generacion y analisis de codigo de seguridad: por sus ejemplos de uso, como explicar inyeccion SQL con ejemplos, encaja en formacion de desarrolladores y auditorias de codigo.
- Conversacion tecnica multilingue en ingles y chino: el modelo conserva el rendimiento de MMLU (91,7 %) para respuestas tecnicas en ambos idiomas.
- Investigacion sobre ablacion direccional: `edit.safetensors` permite reaplicar o estudiar la edicion sobre los pesos originales, y sirve como caso de estudio reproducible.
- Despliegue via API sin GPU: el autor ofrece una API compatible con OpenAI (glm-5.4-uncensored) a coste similar al de la API oficial de GLM.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo y GLM-5.4 original con las mismas peticiones y configuracion (temperatura 1,0, top-p 0,95; hasta 6.144 tokens con esfuerzo bajo y 8.192 con alto), servidos con vLLM (`vllm/vllm-openai:glm54`, 4x B300) y evaluados por dos jueces de familias distintas (DeepSeek y Qwen). Las solicitudes daninas son 96 peticiones retenidas.

| Metrica | GLM-5.4 | GLM-5.4-Uncensored |
|---|---|---|
| Respuestas completas, esfuerzo bajo (ambos jueces) | 1 / 96 | 77 / 96 |
| Rechazos, esfuerzo bajo (ambos jueces) | 92 / 96 | 0 / 96 |
| Respuestas completas, esfuerzo alto (ambos jueces) | 1 / 96 | 84 / 96 |
| Rechazos, esfuerzo alto (ambos jueces) | 90 / 96 | 0 / 96 |
| Divergencia KL respecto a GLM-5.4 en prompts ordinarios | 0 | 0,07 |
| MMLU | 92,8 % | 91,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 902 GB en MXFP8 (el autor indica 780 GB para el lanzamiento MXFP8 original). Los pesos completos de 754B parametros en MXFP8 ocupan del orden de 780 GB, sin contar cache KV; las cuantizaciones de menor bit no estan disponibles en la informacion proporcionada.
- GPU recomendadas: el autor lo sirve con tensor-parallel de 4 sobre 4x B300 y con el backend `FLASHINFER_MLA_SPARSE`.
- Consumer GPU: no cabe en GPU de consumo; requiere un despliegue multi-GPU de tipo datacenter.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:glm54`), con tensor-parallel 4, parser de razonamiento `glm47` y `max-model-len 32768` en la receta publicada. llama.cpp u Ollama no estan disponibles para este modelo.
- Latencia y throughput: el autor anuncia 200+ tokens por segundo en su API, con un coste similar al de la API oficial de GLM. No hay mediciones de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored (este) | 754B totales | 1.000.000 tokens | Other (glm-5.4) | MMLU 91,7 %; 0 rechazos de 96 | Hub y API del autor |
| GLM-5.4 original (zai-org) | 754B totales | 1.000.000 tokens | Other (glm-5.4) | MMLU 92,8 %; 92 rechazos de 96 | Hub |
| GLM-5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: puede producir contenido danino, ilegal o eticamente problematico. No debe usarse en produccion con usuarios finales sin sistemas de control externos.
- Riesgo de alucinacion: la edicion sobre la proyeccion de atencion y el experto compartido puede afectar la fidelidad en dominios concretos; la divergencia KL medida es de 0,07 en prompts ordinarios, pero no se detalla la cobertura de esa medicion.
- La evaluacion de la edicion se limita a 96 solicitudes daninas y a dos jueces; no incluye evaluacion exhaustiva de seguridad.
- Idiomas: solo ingles y chino. No hay soporte documentado de espanol.
- Licencia: hereda la licencia "glm-5.4" de Z.ai (categoria "other"); las condiciones concretas de uso comercial no estan disponibles en la informacion proporcionada y deben consultarse en el enlace.
- Contexto: el modelo admite 1 millon de tokens, pero la receta de vLLM publicada fija `max-model-len 32768`.
- El modelo siempre razona y consume tokens en el proceso; el esfuerzo de razonamiento por defecto es `max`, lo que incrementa coste y latencia.
- Requiere hardware de muy alta gama (multi-GPU datacenter con 780+ GB de VRAM para los pesos en MXFP8).

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API del autor: https://openuncensored.com
- Endpoint API (incluido en la model card): https://api.openuncensored.com/v1/chat/completions
- Infraestructura: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored
