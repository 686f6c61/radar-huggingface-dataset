# TeraLab-it/Spark-Decide

## Resumen

TeraLab Spark-Decide es un adaptador LoRA (r=32, alpha=64) sobre el modelo base Rizzo Flow de Rizzo AI Academy, desarrollado por TeraLab. Su proposito es resolver preguntas estructuradas (si/no, eleccion multiple o puntuacion) sobre un contexto dado en una sola pasada hacia delante, sin generar ni un solo token de texto. En lugar de producir una respuesta autoregresiva, emplea una cabeza de decision personalizada (DecisionHead) que puntua simultaneamente todas las opciones definidas en el esquema de entrada, devolviendo la respuesta junto con la distribucion completa de probabilidades, la entropia de Shannon y el margen de confianza.

La relevancia de este modelo radica en que elimina dos problemas clasicos de los LLM en pipelines de produccion: la latencia de la generacion token a token y la posibilidad de que el modelo invente o escriba mal las claves JSON de la salida. Al no generar tokens, las claves y la estructura provienen siempre del esquema del usuario. Segun la model card, es 6,25 veces mas rapido que el modelo base en promedio (1,92 s frente a 11,99 s en seis escenarios sobre una GTX 1650 de 4 GB en cuantizacion NF4), y puede ejecutarse en una GPU con 4 GB de VRAM o en una CPU de cuatro nucleos con 8 GB de RAM.

El modelo esta orientado a inferencia on-device, soporta italiano e ingles, y se distribuye bajo licencia Apache 2.0 tanto el adaptador como el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre el modelo base Rizzo Flow, con una cabeza de decision personalizada (DecisionHead) |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el adaptador es LoRA) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (4 bits) documentado en los benchmarks; no se detallan otras opciones |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), mas decision_head.pt y temperatures.json |

## Arquitectura y entrenamiento

Spark-Decide no es un modelo de lenguaje generativo en sentido estricto: es un adaptador LoRA acoplado al modelo base Rizzo Flow (rizzoaiacademy/rizzo-flow) al que se anade una DecisionHead que puntua todas las opciones de una pregunta en una unica pasada hacia delante. La salida incluye la respuesta, la distribucion de probabilidades sobre las opciones, la entropia de Shannon y el margen de confianza. El repositorio incluye un fichero temperatures.json con la calibracion de temperatura aplicada a las puntuaciones de confianza, lo que indica que el autor realizo un ajuste post-entrenamiento para calibrar las probabilidades.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas adicionales mas alla del propio mecanismo de puntuacion sin generacion de tokens y la calibracion de confianza. El adaptador fue entrenado por TeraLab sobre el modelo base de Rizzo AI Academy.

## Capacidades

- Clasificacion de texto y toma de decisiones estructurada: responde preguntas de tipo si/no (noul), eleccion multiple (choice) y puntuacion (score) sobre un contexto en texto libre o JSON.
- Salida con probabilidades calibradas: devuelve la distribucion completa de probabilidades, la entropia de Shannon y el margen de confianza para cada pregunta.
- Esquema seguro: al no generar tokens, las claves de salida provienen del esquema del usuario y no pueden inventarse ni escribirse mal.
- Inferencia en una sola pasada: no requiere generacion autoregresiva, lo que reduce la latencia.
- Capacidades multilingues limitadas a italiano e ingles.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Triaje de incidentes de ciberseguridad: el modelo puede clasificar un incidente descrito en texto libre en categorias de severidad o tipo de amenaza en una sola pasada (1,68 s en el benchmark del autor), lo que permite integrarlo en sistemas de alerta temprana donde la latencia es critica.
- Revision de contratos legales con negaciones: puede responder preguntas booleanas y de eleccion multiple sobre clausulas contractuales, devolviendo probabilidades calibradas que permiten derivar a revision humana los casos con margen bajo (por ejemplo, margen inferior a 0,1).
- Triaje medico y riesgo clinico: clasificacion de sintomas o historiales en niveles de riesgo en 1,90 s segun el benchmark, adecuado para entornos con hardware limitado como consultas o dispositivos de borde.
- Evaluacion de riesgo crediticio: el modelo puntua solicitudes descritas en texto o JSON en cuestiones como solvencia o perfil de riesgo (2,35 s en el benchmark), con distribucion de probabilidades que facilita la auditoria de decisiones.
- Analisis de sentimiento con sarcasmo y churn: clasificacion de opiniones de clientes en categorias de sentimiento o riesgo de abandono (1,82 s en el benchmark), util para pipelines de analitica de atencion al cliente.
- Filtrado de candidatos en seleccion de personal: el ejemplo de la model card evalua un perfil descrito en texto libre con preguntas como experiencia en Python, rol mas adecuado y seniority, devolviendo probabilidades por opcion.
- Clasificacion de estados en entornos de simulacion o agentes: el benchmark incluye un escenario de Snake donde el modelo detecta una pared inminente con un 91 % de confianza, lo que sugiere su uso como modulo de decision rapido en agentes o entornos interactivos.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark publicado por el autor, ejecutado sobre una NVIDIA GTX 1650 de 4 GB en cuantizacion 4-bit NF4, con seis escenarios multi-dominio. Compara Spark-Decide con el modelo base Rizzo Flow:

| Escenario | Spark-Decide | Rizzo Flow (base) | Aceleracion |
|---|---:|---:|---:|
| Triaje de incidentes de ciberseguridad | 1,68 s | 11,88 s | 7,1x |
| Contratos legales con negaciones | 1,90 s | 12,88 s | 6,8x |
| Triaje medico y riesgo clinico | 1,90 s | 11,97 s | 6,3x |
| Snake: trampa espacial | 1,87 s | 11,60 s | 6,2x |
| Riesgo crediticio | 2,35 s | 11,66 s | 5,0x |
| Sentimiento con sarcasmo y churn | 1,82 s | 11,97 s | 6,6x |
| **Promedio** | **1,92 s** | **11,99 s** | **6,25x** |

El autor advierte que se trata de seis escenarios en una sola maquina, por lo que es una comparacion util pero no una evaluacion a gran escala. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona dos ejemplos cualitativos: en el escenario legal el modelo base genero la clave `forniture_inadempiente` en lugar de `fornitore_inadempiente`, y en el escenario Snake Spark-Decide marco el peligro con un 91 % de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB en cuantizacion NF4, segun la model card.
- GPU recomendadas: el autor ha probado con una NVIDIA GTX 1650 de 4 GB; se requiere una GPU NVIDIA con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650).
- Alternativa sin GPU: CPU de cuatro nucleos con 8 GB de RAM.
- Opciones de despliegue: aplicacion de escritorio para Windows (SparkDecide_Setup.exe) que incluye Spark-Decide Studio, una interfaz web local que expone una API REST en `127.0.0.1:7860`; tambien ejecucion desde terminal mediante el repositorio de GitHub (`spark_decide.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia media de 1,92 s por consulta en los seis escenarios del benchmark sobre GTX 1650 en NF4; el throughput no se especifica.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con el modelo base sobre el que se construye el adaptador. No se proporcionan datos de otros modelos de clasificacion o decision comparables.

| Modelo | Parametros | Contexto | Rendimiento (6 escenarios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeraLab Spark-Decide | No disponible (LoRA r=32, alpha=64 sobre Rizzo Flow) | No disponible | 1,92 s promedio (6,25x mas rapido) | Apache 2.0 | Hugging Face y GitHub |
| Rizzo Flow (base) | No disponible | No disponible | 11,99 s promedio | Apache 2.0 | Hugging Face (rizzoaiacademy/rizzo-flow) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: reducido en cuanto a estructura de salida, ya que al no generar tokens las claves provienen del esquema del usuario; sin embargo, las respuestas y probabilidades pueden ser incorrectas si el contexto es ambiguo o insuficiente.
- Limitaciones de idioma: solo se declaran italiano e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial tanto del adaptador como del modelo base, segun la model card.
- Caveats para produccion: el benchmark se limita a seis escenarios en una sola maquina (GTX 1650, NF4) y el propio autor lo califica como una comparacion util pero no una evaluacion a gran escala. No se documenta la longitud de contexto soportada ni el throughput. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa. La calibracion de confianza depende de temperatures.json y debe verificarse en el dominio de aplicacion concreto. La ejecucion fuera de Windows requiere clonar el repositorio y ejecutar los scripts manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/TeraLab-it/Spark-Decide
- Sitio web: https://tera-lab.it/spark-decide
- GitHub y Studio: https://github.com/maxpy9/spark-decide
- Instalador para Windows: https://github.com/maxpy9/spark-decide/raw/main/SparkDecide_Setup.exe
- Benchmark comparativo: https://github.com/maxpy9/spark-decide#-benchmark-comparativo-rigoroso-spark-decide-vs-rizzo-flow-base
- Modelo base Rizzo Flow: https://huggingface.co/rizzoaiacademy/rizzo-flow
