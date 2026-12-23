# reaperdoesntknow/Discovered

## Resumen

Discovered es un modelo de lenguaje publicado por el usuario de Hugging Face `reaperdoesntknow` (Convergent Intelligence LLC: Research Division) dentro de su portafolio de investigacion. Segun los metadatos del Hub, el checkpoint contiene 54.657.008 parametros y ocupa 0,7 GB en el repositorio, lo que lo situa en la categoria de modelos pequenos, aptos para inferencia en GPU de consumo.

El modelo se presenta como un ajuste supervisado (SFT) mediante la libreria TRL, con etiquetas que apuntan a `moa_metric`, `sft`, `trl` y `convergentintel`. La model card no documenta arquitectura base, datos de entrenamiento, idiomas ni licencia: es una plantilla automatizada de Hugging Face con la mayoria de secciones marcadas como "More Information Needed". La unica informacion tecnica sustantiva procede de la seccion "Discrepancy Calculus Foundation", un marco teorico propio del autor que describe el entrenamiento como un proceso de analisis de "singularidades" y transferencia de conocimiento entre modelos profesor y alumno.

Su relevancia actual es limitada pero no nula: es un ejemplo de checkpoint pequeno, de investigacion y sin documentar, que conviene evaluar con cautela antes de cualquier uso en produccion. No hay evidencia publicada de evaluaciones, benchmarks ni validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; no se especifica si es decoder-only, MoE o hibrida) |
| Parametros totales | 54.657.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo. Los metadatos indican compatibilidad con la libreria `transformers` y pesos en formato `safetensors`, con aproximadamente 54,7 millones de parametros. No se confirma si emplea atencion estandar, atencion lineal, SSM o una combinacion hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

La model card indica que el entrenamiento se realizo con TRL en modalidad SFT (supervised fine-tuning), pero no se documentan el dataset, el numero de tokens, la composicion de los datos, el modelo base del que deriva ni si hubo etapas de RLHF o DPO. La seccion "Discrepancy Calculus Foundation" describe un marco teorico propio (operador de discrepancia, conjuntos de salto, "ghost imprinting") que el autor presenta como enfoque de investigacion, pero sin resultados cuantitativos que lo respalden. No se dispone de detalles sobre hiperparametros, precision de entrenamiento ni infraestructura de computo.

## Capacidades

- Generacion de texto autoregresiva mediante `transformers`, segun los metadatos del Hub.
- No se documentan capacidades especificas de razonamiento, matematicas o generacion de codigo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni el conjunto de idiomas cubiertos.
- No se documenta modo de razonamiento extendido, vision, audio ni otras modalidades.
- No se documenta ventana de contexto, por lo que no puede confirmarse el manejo de conversaciones largas.

## Casos de uso

Dado que no existen evaluaciones publicadas ni documentacion funcional, los casos de uso solo pueden plantearse como escenarios de investigacion o de prototipado experimental, nunca como despliegues en produccion sin validacion previa:

- Experimentacion academica sobre el marco Discrepancy Calculus: el modelo puede servir como sujeto de prueba para reproducir o analizar las afirmaciones del autor sobre "singularidades" de entrenamiento y transferencia de conocimiento.
- Prototipado de pipelines de SFT con TRL: al ser un checkpoint pequeno (0,7 GB), puede utilizarse como ejemplo de referencia para estudiar el formato de salida de TRL y la integracion con `transformers`.
- Evaluacion comparativa de modelos pequenos: con 54,7 millones de parametros, puede incluirse en estudios de escalado que comparen modelos de menos de 100 millones de parametros, siempre que se le anadan evaluaciones propias.
- Pruebas de cuantizacion y despliegue ligero: el tamano reducido permite probar conversiones a GGUF o cuantizaciones de 4 y 8 bits en hardware de consumo, aunque no se publican recetas oficiales.
- Analisis de licencias y procedencia: al no declararse licencia, puede usarse como caso de estudio sobre riesgos juridicos en modelos publicados sin terminos claros.
- Fines educativos sobre documentacion de model cards: sirve como ejemplo de plantilla incompleta y de buenas practicas que faltan (datos, evaluacion, limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en fp32 (54,7 millones de parametros x 4 bytes), unos 0,11 GB en fp16 o bf16 y unos 0,03-0,06 GB en cuantizaciones de 4-8 bits, sin contar overhead de activaciones ni cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados oficialmente, aunque el formato safetensors permite conversiones.
- Latencia y throughput estimados: no disponible. No se publican mediciones.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa rigurosa: se desconoce la arquitectura, el contexto y el rendimiento. A modo orientativo por tamano (54,7 millones de parametros), los modelos comparables serian GPT-2 small (124 millones, licencia MIT, contexto 1024) o DistilGPT-2 (82 millones, licencia MIT, contexto 1024), ambos con documentacion y evaluaciones publicas. Frente a ellos, Discovered no ofrece licencia declarada, ni contexto, ni benchmarks, por lo que no es recomendable como sustituto en produccion.

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicos |
|---|---|---|---|---|
| Discovered | 54,7 M | no disponible | no disponible | no |
| GPT-2 small | 124 M | 1024 | MIT | si |
| DistilGPT-2 | 82 M | 1024 | MIT | si |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla sin rellenar; no hay informacion sobre datos, arquitectura, idiomas ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial permitido; en ausencia de terminos, el uso en produccion conlleva riesgo juridico.
- Riesgo de alucinacion desconocido: sin evaluaciones, no hay forma de estimar la tasa de errores facticos.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no pueden identificarse sesgos demograficos, linguisticos o de dominio.
- Contexto e idiomas no disponibles: no puede garantizarse el soporte de conversaciones largas ni de castellano.
- Procedencia incierta: se desconoce el modelo base del que deriva el SFT, lo que impide heredar garantias de licencia o seguridad.
- Afirmaciones teoricas no verificadas: el marco Discrepancy Calculus se presenta sin evidencia empirica en la model card.
- No apto para produccion sin validacion propia: cualquier uso real exige evaluaciones independientes y revision legal de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento "Discrepancy Calculus: Foundations and Core Theory": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Me (enlace truncado en la informacion disponible)
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
