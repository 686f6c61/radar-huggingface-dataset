# shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF

## Resumen
Kaze-4.7B-A530M-MIT-Repaired-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje derivado de la arquitectura sparse mixture-of-experts Qwen2 (`qwen2_moe`) y destilado mediante SeqKD (sequence-level knowledge distillation) sobre Qwen2.5-14B-Instruct. Lo publica el usuario shebxyd bajo licencia MIT, con soporte para llama.cpp y endpoints compatibles. El modelo base declarado es shebxyd/Kaze-4.7B-A530M-MIT-Repaired.

El repositorio publica 20 cuantizaciones GGUF acompañadas de un fichero `kaze-imatrix.dat` con `output.weight` explicito para llama.cpp, lo que facilita despliegues en CPU y GPU con distintos niveles de precision. El nombre indica una configuracion MoE de 4.7B parametros totales y 530M parametros activos por token, aunque el recuento de parametros esta sin verificar por el autor.

Su relevancia para desarrolladores e investigadores radica en su licencia MIT (permisiva para uso comercial) y en su compatibilidad con llama.cpp y Ollama, lo que permite inferencia con un coste computacional muy bajo (530M parametros activos) manteniendo una calidad derivada de la destilacion de un modelo de 14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 MoE (sparse mixture-of-experts, `qwen2_moe`); informacion adicional no disponible |
| Parametros totales | 4.7B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 530M (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 20 cuantizaciones GGUF (detalle de precisions no disponible); fichero imatrix `kaze-imatrix.dat` incluido |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base, no incluido en este repo) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura `qwen2_moe` de Qwen, con un diseño sparse mixture-of-experts. Segun la nomenclatura del nombre, desplegaria aproximadamente 4.7B parametros totales con 530M activos por token, lo que permite una inferencia computacionalmente economica. No se dispone de informacion del autor sobre numero de capas, dimensiones, numero de expertos, estrategia de routing ni configuracion de atencion (GQA, sliding window, etc.), por lo que esos datos no estan disponibles.

La model card indica que el checkpoint base (`shebxyd/Kaze-4.7B-A530M-MIT-Repaired`) fue destilado mediante SeqKD desde `Qwen/Qwen2.5-14B-Instruct`. Este procedimiento corresponde a destilacion de nivel de secuencia, que entrena al estudiante con las salidas distribucionales del profesor sobre un dataset de prompts. No hay informacion sobre volumen de tokens, composicion del dataset, proceso de RLHF/DPO, tecnicas de "repaired" (correccion post-destilacion), ni innovaciones tecnicas adicionales. Los ficheros GGUF se han generado con cuantizacion asistida por imatrix (matriz de importancia), una practica estandar en llama.cpp para reducir perdida de calidad en cuantizaciones bajas; la inclusion explicita de `output.weight` en el imatrix es una decision de empaquetado para que llama.cpp cuantice tambien la capa de salida con los pesos de importancia.

## Capacidades
- Generacion de texto y conversacion multi-turno (tag "conversational" en la model card).
- Razonamiento y capacidad de seguir instrucciones heredadas parcialmente del profesor Qwen2.5-14B-Instruct.
- Multilingue limitado a espanol e ingles.
- Compatibilidad con `llama.cpp`, librerias del ecosistema y endpoints compatibles.
- Capacidad de uso en pipelines cuantizados con imatrix para minimizar degradacion en modelos MoE.
- No se declara soporte explicito de tool calling, function calling, agentes, vision, audio o modo "thinking".

## Casos de uso
- Inferencia local en CPU o hardware modesto: con ~530M parametros activos, el modelo puede ejecutarse via llama.cpp en ordenadores convencionales para tareas de chat o asistencia ligera, lo que lo hace adecuado para demos y prototipado offline.
- Asistencia linguistica bilingue es/en: ideal para correccion, resumen y generacion de texto en espanol e ingles en aplicaciones donde no se requiere razonamiento complejo.
- Chat conversacional en produccion con requisitos permisivos de licencia: al estar bajo MIT, puede integrarse en productos comerciales cerrados sin obligacion de redistribucion.
- Destilacion como base para ajuste fino (fine-tuning) en tareas concretas: al ser un estudiante de un modelo 14B y tener licencia MIT, sirve como punto de partida barato para SFT/DPO de dominio especifico.
- Evaluacion como referencia de destilacion MoE: investigadores que estudien SeqKD y modelos sparse pueden usar este checkpoint para comparar perdida de calidad frente al profesor Qwen2.5-14B-Instruct.
- Chatbots internos de bajo coste: el modelo puede desplegarse en un servidor con una unica GPU consumer o incluso CPU para atencion interna, gestionando tareas de redaccion y resumen.
- Entrenamiento de estudiantes mas pequenos: por su formato GGUF e imatrix, es posible usar sus pesos cuantizados para alimentar pipelines de generacion sintetica y experimentar con destilacion adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no hay datos oficiales; partiendo de 4.7B parametros totales, una cuantizacion Q4 ~4.5-5.5 bits implicaria aproximadamente 2.5-3.2 GB de pesos y overhead, mientras que Q8 rondaria ~5 GB (estimacion orientativa, no verificada por el autor).
- GPU recomendadas: no disponibles en la model card. Puede ejecutarse en cualquier GPU con ~6-8 GB de VRAM para cuantizaciones bajas; con un MoE de 530M activos, el cuello de botella es el ancho de banda de memoria.
- Cabe en GPU consumer: si, previsiblemente en GTX 1660 6GB, RTX 3060 12GB, RTX 4060 Ti 8/16GB, RTX 4090 y superiores (estimacion no confirmada).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, Viz, y cualquier runtime con soporte `qwen2_moe` GGUF e IMROD. vLLM y TGI no tienen soporte anunciado para este formato/familia derivada.
- Latencia y throughput estimados: no disponibles. El modelo MoE con ~530M activos puede ofrecer throughput alto frente a un dense 4.7B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kaze-4.7B-A530M-MIT-Repaired-GGUF (este) | 4.7B totales / 530M activos (segun nombre, sin verificar) | no disponible | MIT | GGUF + imatrix | Destilado con SeqKD de Qwen2.5-14B-Instruct |
| Qwen1.5-MoE-A2.7B | 14.3B totales / 2.7B activos | 32K (segun Qwen) | Apache-2.0 (segun Qwen) | safetensors, GGUF no oficial | Mas parametros activos y probablemente mayor calidad |
| Qwen2-1.5B-Instruct | 1.5B denso | 32K | Apache-2.0 | safetensors | Dense, sin destilacion declarada |
| Mixtral-8x7B | 46.7B totales / ~12.9B activos | 32K | Apache-2.0 | safetensors | Mucho mayor, requiere hardware tipo A100/H100 |

Nota: los datos de modelos comparables provienen de informacion publica y pueden no estar actualizados; el autor de este modelo no publica comparativas.

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgos; al ser un modelo destilado de Qwen2.5-14B-Instruct, heredaria los sesgos de su profesor, pero no se ha medido localmente.
- Alucinacion: por su bajo numero de parametros activos (~530M) y tarea de chat, el riesgo de generacion plausible pero incorrecta es alto; no se han publicado tasas.
- Contexto: longitud de contexto no disponible; el limite practico puede variar segun la configuracion de llama.cpp y la cuantizacion elegida.
- Cobertura linguistica: solo espanol e ingles, con posible degradacion en jerga tecnica, dominios especializados o idiomas no cubiertos.
- Licencia: MIT permite uso comercial sin atribucion obligatoria estricta y sin copyleft, pero conviene verificar la licencia del modelo base y del profesor (Qwen2.5-14B-Instruct se publica bajo Apache-2.0) por si existieran restricciones legales derivadas.
- Recuento de parametros sin verificar: los 4.7B/530M se toman del nombre y no de una verificacion del autor; no se deben usar como base para dimensionar hardware sin comprobacion.
- Calidad "Repaired": no se explica que problema se ha corregido ni como; puede haber perdida de calidad frente al checkpoint original.
- Distribucion: el repo ocupa 203.5 GB por las 20 cuantizaciones; descargar el modelo completo es costoso y conviene bajar solo el archivo de la cuantizacion deseada.
- Produccion: no hay contexto de modelo mencionado en la model card (context length), no hay benchmarks, y no se declara soporte de tool calling/agentes; para estos usos habria que validar manualmente o preferir el modelo base sin cuantizar.
- Truncado/incompleto: no se mencionan hashes de seguridad ni procesos de evaluacion exhaustivos; el tag `endpoints_compatible` sugiere despliegue en hubs, pero no hay garantia de calidad en endpoints de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF
- Modelo base: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (referencia para formato GGUF e imatrix)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
