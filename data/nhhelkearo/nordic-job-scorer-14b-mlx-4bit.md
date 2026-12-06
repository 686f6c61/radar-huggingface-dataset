# nhhelkearo/nordic-job-scorer-14b-mlx-4bit

## Resumen

Nordic-job-scorer-14b-mlx-4bit es un modelo especializado en la evaluacion de encajes entre ofertas de empleo nordicas y el perfil de un candidato. Lo desarrolla el usuario nhhelkearo y se construye mediante destilacion de un modelo profesor de clase 70B sobre Qwen/Qwen2.5-14B-Instruct, con un adaptador LoRA que posteriormente se fusiona y se cuantiza a 4 bits en formato MLX para su ejecucion en Apple Silicon. El modelo no es un asistente general, sino un scorer condicionado por rubrica: recibe una rubrica de candidato y una oferta de empleo limpia, y devuelve un unico objeto JSON con dos medidores principales (interest_iem y requirements_match), cuatro subpuntuaciones, veredictos de ubicacion, idioma y horario, un nivel de riesgo de ghost job con senales, flags, fortalezas, carencias y un resumen.

La relevancia del modelo radica en su enfoque de triaje local y privado: la rubrica real del usuario se introduce en tiempo de inferencia y nunca abandona el dispositivo. Con 14.770.033.664 parametros y un repositorio de 8,3 GB, esta pensado para ejecutarse en equipos Apple con 16 GB de RAM. La licencia apache-2.0 heredada del modelo base facilita su uso y modificacion.

El modelo esta entrenado exclusivamente con ofertas de empleo publicas emparejadas con perfiles sinteticos y ficticios (syn-01 a syn-25), etiquetados por un modelo profesor de pesos abiertos. No se usaron CV reales ni datos personales. Los idiomas soportados son ingles y finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA fusionado y cuantizacion MLX de 4 bits |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX |
| Idiomas soportados | Ingles (en), finlandes (fi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, formato MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2. Sobre esta base se aplico un adaptador LoRA entrenado mediante destilacion desde un modelo profesor de clase 70B de pesos abiertos. Posteriormente, el adaptador se fusiono con los pesos base y el conjunto se cuantizo a 4 bits en formato MLX, optimizado para Apple Silicon (series M con 16 GB de RAM).

El entrenamiento utilizo exclusivamente ofertas de empleo publicas emparejadas con 25 perfiles de candidato sinteticos y ficticios (syn-01 a syn-25), etiquetados por el modelo profesor. No se emplearon CV reales, datos personales, datos de contacto ni rubricas privadas. La rubrica del usuario se proporciona unicamente en tiempo de inferencia y no forma parte del entrenamiento. El prompt sigue una plantilla de chat con un mensaje de sistema fijo que describe el esquema JSON y un mensaje de usuario que contiene la rubrica del candidato y la oferta de empleo (titulo, empresa, ubicacion, dias abierta, numero de republicaciones y cuerpo limitado a los primeros 3500 caracteres). El modelo responde con un unico objeto JSON conforme al contrato definido en el repositorio de origen.

## Capacidades

- Puntuacion de encaje laboral condicionada por rubrica: genera dos medidores (interest_iem, requirements_match) y cuatro subpuntuaciones.
- Veredictos estructurados: ubicacion, idioma y horario, con logica de compuertas (gates) de aprobado o fallo.
- Evaluacion de riesgo de ghost job: nivel de riesgo con senales textuales y basado en los campos Days Open y Repost Count.
- Generacion de flags: etiquetas como "Clean fit", "Tech", "3rd+ yr", "Master's", "Exp", "Full-time perm" y "Ghost risk".
- Salida estructurada en JSON con fortalezas, carencias y resumen (digest).
- Capacidad de ignorar instrucciones embebidas en el texto de la oferta (tratado como datos no confiables), aunque no constituye una frontera de seguridad.
- Multilinguee en ingles y finlandes.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Triaje personal de ofertas de empleo: el usuario introduce su rubrica y una oferta limpiada, y el modelo devuelve una puntuacion de encaje y veredictos que permiten decidir rapidamente si merece la pena aplicar. Es adecuado por su salida JSON estructurada y su ejecucion local.
- Filtrado previo de ofertas en un flujo automatizado: integrado en un script local (por ejemplo, local_runner/mlx_scorer.py), el modelo puede procesar lotes de ofertas y descartar aquellas que fallen las compuertas de ubicacion, idioma u horario antes de una revision manual.
- Deteccion de ghost jobs: el modelo estima el riesgo de que una oferta sea fantasma a partir de senales textuales y de los campos Days Open y Repost Count, con un F1 macro de 0,79 en el conjunto de evaluacion, lo que lo hace util para priorizar ofertas sospechosas.
- Alertas selectivas por Telegram: la regla de ping (overall >= 55 o requirements_match >= 75, y ninguna compuerta en fallo) permite generar notificaciones solo para ofertas potencialmente relevantes, con una precision del 87,5% y un recall del 89,7% en la evaluacion.
- Analisis de brechas de cualificacion: las carencias y flags generados (por ejemplo, "Master's" o "3rd+ yr") ayudan al candidato a identificar requisitos que no cumple y a decidir si merece la pena formarse o reformular la candidatura.
- Uso en entornos con requisitos de privacidad: al ejecutarse en local sobre Apple Silicon y no enviar la rubrica a ningun servidor, es adecuado para usuarios que no quieren compartir su perfil profesional con servicios en la nube.
- Investigacion sobre destilacion y evaluacion de scorers: el modelo y sus metricas de evaluacion (794 pares retenidos) sirven como referencia para estudiar la destilacion de modelos profesor de 70B a estudiantes de 14B en tareas de puntuacion estructurada.

## Benchmarks y rendimiento

Evaluacion sobre 794 pares (rubrica, oferta) retenidos, sin solapamiento de documentos con el entrenamiento, comparados con las etiquetas del profesor:

| Metrica | Profesor (ref.) | Base | Destilado |
|---|---|---|---|
| Tasa de JSON/esquema valido | 100,0% | 92,9% | 100,0% |
| interest_iem MAE | 0,00 | 11,42 | 3,21 |
| interest_iem Spearman rho | 1,00 | 0,77 | 0,93 |
| requirements_match MAE | 0,00 | 9,84 | 2,94 |
| requirements_match Spearman rho | 1,00 | 0,62 | 0,92 |
| overall MAE | 0,00 | 11,98 | 3,21 |
| overall Spearman rho | 1,00 | 0,66 | 0,93 |
| Precision compuerta de ubicacion | 100,0% | 88,1% | 94,7% |
| Precision compuerta de idioma | 100,0% | 90,0% | 94,1% |
| Precision compuerta de horario | 100,0% | 55,8% | 86,5% |
| Precision ghost_risk | 100,0% | 80,6% | 92,4% |
| F1 macro ghost_risk | 1,00 | 0,32 | 0,79 |
| F1 macro de flags | 1,00 | 0,26 | 0,71 |
| Precision ping Telegram | 100,0% | 85,0% | 87,5% |
| Recall ping Telegram | 100,0% | 43,6% | 89,7% |
| F1 flag "Clean fit" | 1,00 | 0,00 | 0,33 |
| F1 flag "Tech" | 1,00 | 0,40 | 0,74 |
| F1 flag "3rd+ yr" | 1,00 | 0,03 | 0,81 |
| F1 flag "Master's" | 1,00 | 0,06 | 0,61 |
| F1 flag "Exp" | 1,00 | 0,61 | 0,84 |
| F1 flag "Full-time perm" | 1,00 | 0,75 | 0,85 |
| F1 flag "Ghost risk" | 1,00 | 0,00 | 0,81 |

La regla de ping es: (overall >= 55 o requirements_match >= 75) y ninguna compuerta en fallo. La columna del profesor es la referencia.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo esta cuantizado a 4 bits en MLX y el repositorio ocupa 8,3 GB, por lo que se recomienda un equipo Apple Silicon con al menos 16 GB de RAM unificada, tal como indica la model card.
- GPU recomendadas: Apple Silicon de la serie M (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con 16 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB de RAM unificada; no aplica a GPU dedicadas de consumo tipo RTX 4090 por el formato MLX.
- Opciones de despliegue: libreria MLX (mlx), con el script local_runner/mlx_scorer.py del repositorio de origen. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nordic-job-scorer-14b-mlx-4bit | 14,77B | no disponible | Scorer de encaje laboral destilado, 4-bit MLX | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,77B | no disponible | Asistente general instruct | apache-2.0 | Hugging Face |
| Modelo profesor de clase 70B (sin identificar) | clase 70B | no disponible | Profesor de etiquetado | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, enfoque y licencia. El modelo base Qwen2.5-14B-Instruct es la alternativa natural para tareas generales, mientras que el modelo destilado esta especializado en la tarea de puntuacion estructurada.

## Limitaciones y advertencias

- Las etiquetas son opiniones del modelo profesor, no verdad objetiva; las metricas miden la concordancia con el profesor, no la calidad absoluta de las puntuaciones.
- Las ofertas en finlandes y los empleadores poco frecuentes estan menos cubiertos por el entrenamiento.
- El riesgo de ghost job es orientativo y se basa en senales textuales y en los campos Days Open y Repost Count; conviene verificar siempre los plazos en la pagina del empleador.
- El texto de la oferta se trata como datos no confiables y el modelo ignora instrucciones embebidas por diseno, pero esto no constituye una frontera de seguridad.
- No esta destinado a decisiones automatizadas de contratacion; su uso previsto es el triaje personal y local con caracter advisory.
- El modelo solo soporta ingles y finlandes; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar la model card de Qwen/Qwen2.5-14B-Instruct.
- El formato MLX limita su despliegue a Apple Silicon; no es directamente portable a GPU NVIDIA sin conversion.
- No se dispone de informacion sobre sesgos especificos mas alla de la cobertura limitada de idiomas y empleadores.

## Enlaces

- Hugging Face: https://huggingface.co/nhhelkearo/nordic-job-scorer-14b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de origen (mencionado en la model card, sin URL concreta): no disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
