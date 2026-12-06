# nhhelkearo/nordic-job-scorer-8b-mlx-4bit

## Resumen

Nordic job scorer 8b es un modelo especializado en la evaluacion de ofertas de empleo nordicas frente a una rubrica de candidato. Lo desarrolla el usuario nhhelkearo y se construye mediante destilacion desde un modelo profesor de clase 70B (no identificado en la informacion disponible) hacia Qwen/Qwen3-8B, aplicando LoRA, fusion de pesos y cuantizacion a 4 bits en formato MLX para Apple Silicon. El modelo no es un asistente general: su unica funcion es recibir una oferta limpia y una rubrica de candidato y devolver un unico objeto JSON con dos medidores principales (`interest_iem` y `requirements_match`), cuatro subpuntuaciones, veredictos de ubicacion, idioma y horario, un nivel de riesgo de "ghost job" con senales, flags, fortalezas, carencias y un resumen.

La relevancia de este modelo es acotada pero clara para quien busca triaje local de ofertas de empleo en equipos Apple Silicon: cabe en 16 GB de RAM, funciona sin conexion y mantiene la rubrica del usuario en el dispositivo. Con 8.190.735.360 parametros totales y un repositorio de 4,6 GB en 4 bits, se posiciona como una alternativa practica a invocar un modelo grande en la nube para una tarea repetitiva y estructurada.

Arquitectura transformer densa heredada de Qwen3-8B, contexto no especificado en la informacion disponible y licencia Apache 2.0. El modelo esta pensado para uso personal y asesoramiento, no para decisiones automatizadas de contratacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B), ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (unica variante publicada en este repo) |
| Idiomas soportados | en, fi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso, sobre el que se aplica un ajuste LoRA para la tarea de puntuacion de ofertas condicionada por rubrica. Posteriormente los adaptadores se fusionan con los pesos base y el conjunto se cuantiza a 4 bits en formato MLX, optimizado para Apple Silicon (series M, 16 GB de RAM). La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de destilacion: un profesor de clase 70B etiqueta pares de oferta y rubrica, y el estudiante de 8B aprende a reproducir ese comportamiento estructurado en JSON.

Los datos de entrenamiento son exclusivamente ofertas de empleo publicas emparejadas con perfiles de candidato sinteticos y ficticios (`syn-01` a `syn-25`), etiquetados por el modelo profesor. No se usaron CV reales, datos personales, datos de contacto ni rubricas privadas. La rubrica real del usuario se introduce solo en inferencia y nunca sale del dispositivo. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; el proceso descrito es destilacion supervisada con etiquetas del profesor. El prompt debe construirse con la plantilla de chat y los mensajes exactos que genera `local_runner/mlx_scorer.py`, con un system prompt fijo que describe el esquema JSON y un mensaje de usuario con la rubrica y la oferta (cuerpo limitado a los primeros 3500 caracteres).

## Capacidades

- Puntuacion estructurada de ofertas de empleo: devuelve un unico objeto JSON con `interest_iem`, `requirements_match`, cuatro subpuntuaciones, veredictos de ubicacion, idioma y horario, nivel de riesgo de ghost job con senales, flags, fortalezas, carencias y resumen.
- Condicionamiento por rubrica: la evaluacion se adapta a la rubrica de candidato proporcionada en el prompt de usuario.
- Deteccion de ghost jobs: clasifica el riesgo a partir de senales textuales y de los campos `Days Open` y `Repost Count`.
- Veredictos de filtro (gates): ubicacion, idioma y horario, con precision reportada del 95,3 %, 94,0 % y 86,6 % respectivamente en el conjunto de evaluacion.
- Clasificacion de flags: `✓ Clean fit`, `⚠ Tech`, `⚠ 3rd+ yr`, `⚠ Master's`, `⚠ Exp`, `⚠ Full-time perm`, `⚠ Ghost risk`.
- Regla de ping para notificaciones: `(overall >= 55 OR requirements_match >= 75) AND no FAIL gate`, con precision del 85,4 % y recall del 89,7 %.
- Multilingue limitado a ingles y finlandes.
- Salida JSON validada: 100 % de tasa de esquema valido en el conjunto de evaluacion.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Triaje personal de ofertas de empleo: el usuario introduce su rubrica y una oferta y obtiene una puntuacion estructurada que le ayuda a priorizar a que ofertas dedicar tiempo, ejecutandose localmente en un Mac con 16 GB de RAM.
- Filtrado por ubicacion, idioma y horario: los gates del modelo descartan automaticamente ofertas incompatibles con las preferencias del candidato, con precision superior al 94 % en ubicacion e idioma en la evaluacion publicada.
- Deteccion de ofertas fantasma: el nivel de riesgo de ghost job y sus senales permiten descartar anuncios con indicios de no ser vacantes reales, usando `Days Open` y `Repost Count` junto al texto.
- Alertas selectivas por Telegram: la regla de ping integrada permite decidir que ofertas merecen una notificacion, con precision del 85,4 % y recall del 89,7 %, reduciendo el ruido de alertas.
- Analisis de brechas de cualificacion: las carencias y fortalezas devueltas por el modelo ayudan al candidato a identificar que requisitos de la oferta no cumple (formacion, experiencia, tipo de contrato).
- Procesamiento por lotes de ofertas nordicas: al ser un modelo pequeno y local, se puede ejecutar sobre un conjunto de ofertas en finlandes e ingles sin coste de API y sin enviar datos a terceros.
- Evaluacion comparativa de ofertas: las subpuntuaciones y los dos medidores principales permiten ordenar varias ofertas de forma consistente frente a la misma rubrica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 794 pares (rubrica, oferta) retenidos, sin solapamiento de documentos con el entrenamiento. La columna "Profesor" es la referencia; "Base" es Qwen3-8B sin ajuste; "Destilado" es este modelo.

| Metrica | Profesor (ref) | Base | Destilado |
|---|---|---|---|
| Tasa de JSON/esquema valido | 100,0 % | 100,0 % | 100,0 % |
| MAE de `interest_iem` | 0,00 | 19,35 | 3,45 |
| Spearman rho de `interest_iem` | 1,00 | 0,78 | 0,93 |
| MAE de `requirements_match` | 0,00 | 10,96 | 3,09 |
| Spearman rho de `requirements_match` | 1,00 | 0,71 | 0,91 |
| MAE global | 0,00 | 11,23 | 3,44 |
| Spearman rho global | 1,00 | 0,74 | 0,92 |
| Precision del gate de ubicacion | 100,0 % | 87,0 % | 95,3 % |
| Precision del gate de idioma | 100,0 % | 87,7 % | 94,0 % |
| Precision del gate de horario | 100,0 % | 61,8 % | 86,6 % |
| Precision de `ghost_risk` | 100,0 % | 54,9 % | 92,3 % |
| Macro-F1 de `ghost_risk` | 1,00 | 0,36 | 0,80 |
| Macro-F1 de flags | 1,00 | 0,46 | 0,78 |
| Precision del ping de Telegram | 100,0 % | 50,9 % | 85,4 % |
| Recall del ping de Telegram | 100,0 % | 74,4 % | 89,7 % |
| F1 flag `✓ Clean fit` | 1,00 | 0,50 | 0,75 |
| F1 flag `⚠ Tech` | 1,00 | 0,45 | 0,76 |
| F1 flag `⚠ 3rd+ yr` | 1,00 | 0,55 | 0,83 |
| F1 flag `⚠ Master's` | 1,00 | 0,31 | 0,64 |
| F1 flag `⚠ Exp` | 1,00 | 0,69 | 0,84 |
| F1 flag `⚠ Full-time perm` | 1,00 | 0,74 | 0,85 |
| F1 flag `⚠ Ghost risk` | 1,00 | 0,00 | 0,80 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden acuerdo con las etiquetas del profesor, no calidad absoluta.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo esta cuantizado a 4 bits y el repositorio ocupa 4,6 GB; la model card indica que cabe en Apple Silicon con 16 GB de RAM unificada.
- GPU recomendadas: el formato MLX esta pensado para chips de Apple (series M). No se especifican GPU NVIDIA o AMD compatibles en la informacion disponible.
- Cabe en consumer GPU: no disponible para NVIDIA/AMD; en Apple Silicon, si, en equipos con 16 GB o mas de memoria unificada.
- Opciones de despliegue: libreria MLX (formato nativo del repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser pesos MLX 4-bit, no son directamente compatibles con esos motores sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nordic-job-scorer-8b-mlx-4bit | 8,19 B | no disponible | Puntuacion de ofertas condicionada por rubrica, destilado | apache-2.0 | Hugging Face (MLX 4-bit) |
| Qwen/Qwen3-8B (base) | 8 B | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Profesor de clase 70B (no identificado) | ~70 B | no disponible | Etiquetado de referencia | no disponible | no disponible |

La comparativa directa con otros scorers de ofertas no esta disponible en la informacion proporcionada. Frente a su base Qwen3-8B, el modelo destilado mejora el MAE global de 11,23 a 3,44 y el Spearman rho global de 0,74 a 0,92, a costa de especializarse y perder capacidades generalistas.

## Limitaciones y advertencias

- Las etiquetas son opiniones del modelo profesor, no verdad objetiva; las metricas miden acuerdo con el profesor, no correccion absoluta.
- Cobertura desigual: las ofertas en finlandes y los empleadores poco frecuentes estan peor cubiertos.
- El riesgo de ghost job es orientativo y se basa en senales textuales y en los campos `Days Open` y `Repost Count`; no es una verificacion real de la vacante.
- El texto de la oferta se trata como dato no fiable y se ignora como instruccion por diseno, pero la model card advierte explicitamente que esto no constituye una frontera de seguridad.
- Uso previsto limitado a triaje personal y asesoramiento; no debe usarse para decisiones automatizadas de contratacion.
- Idiomas limitados a ingles y finlandes; no hay soporte declarado de castellano.
- Requiere construir el prompt con la plantilla de chat y el system prompt exactos del runner; desviarse del formato puede degradar la salida.
- El cuerpo de la oferta se trunca a los primeros 3500 caracteres.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero el modelo esta disenado y validado para uso personal.
- Formato MLX 4-bit: no es portable a otros motores de inferencia sin conversion y no se han publicado otras cuantizaciones.
- No se han publicado datos de sesgos especificos; al entrenarse solo con ofertas publicas nordicas y perfiles sinteticos, puede reflejar sesgos presentes en esas ofertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhhelkearo/nordic-job-scorer-8b-mlx-4bit
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio fuente con el contrato JSON y el runner (`local_runner/mlx_scorer.py`): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
