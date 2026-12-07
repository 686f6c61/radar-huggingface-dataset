# TyrusRC/haruspex

## Resumen

Haruspex es un modelo de decisión especializado en ciberseguridad desarrollado por TyrusRC. No es un modelo generativo al uso, sino una capa de decisión local y ligera que lee una situación de seguridad y devuelve un veredicto tipado y calibrado: booleano (sí/no con probabilidad), de elección (selecciona una opción) o de puntuación (evalúa según una rúbrica). Cuando no alcanza el umbral de confianza configurado, se abstiene y deriva la decisión, lo que lo hace adecuado para entornos donde el coste de un falso positivo o negativo es alto.

Técnicamente, Haruspex reutiliza el encoder de decisión `fastino/GLiNER2.5-Decide` (Apache-2.0, no autorregresivo, ejecutable en CPU y GPU) y lo especializa mediante adaptadores LoRA sobre datos de seguridad, sin entrenar un modelo de decisión desde cero. Añade un contrato de decisión tipado, una capa de calibración selectiva certificada (accept/abstain frente a un presupuesto de riesgo), conjuntos de predicción conformes y una compuerta de novedad que se abstiene ante entradas fuera de distribución.

Su relevancia actual radica en que ofrece una alternativa determinista y de bajo coste a los LLM generales para decisiones acotadas en operaciones de seguridad, con métricas de calibración explícitas (ECE, Brier) y garantías estadísticas sobre la tasa de error entre los veredictos aceptados. El repositorio ocupa 0,5 GB e incluye varios adaptadores especializados por dominio (soc, mobile, cloud, network, llm, general).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de decisión no autorregresivo (GLiNER2.5-Decide) con adaptadores LoRA |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA) |
| Librería | gliner2 |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | fastino/GLiNER2.5-Decide |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

Haruspex se construye sobre el encoder de decisión `fastino/GLiNER2.5-Decide`, un modelo no autorregresivo que procesa una situación y una pregunta junto con criterios tipados para producir una distribución de probabilidad sobre las opciones de respuesta. Sobre esta base se entrenan adaptadores LoRA específicos por dominio (soc, mobile, cloud, network, llm, general), cada uno con su propio calibrador y compuerta de novedad, compartiendo todos el mismo modelo base.

El entrenamiento combina datos de especialización en seguridad con una capa de calibración selectiva basada en Learn-then-Test: el calibrador se ajusta sobre una partición de calibración reservada (n=106) con umbral de aceptación 0,8, riesgo objetivo 0,2 y delta 0,1, aplicando escalado de temperatura (6,297). El resultado es que, con probabilidad 1-delta, el error entre los veredictos aceptados se mantiene dentro del presupuesto de riesgo; en caso contrario, el modelo se abstiene con la ruta "escalate". Se añaden además conjuntos de predicción conformes y una compuerta de novedad que detecta entradas alejadas de la distribución de entrenamiento. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de decisiones de seguridad con salida tipada: booleana (sí/no más probabilidad), de elección única y de puntuación según rúbrica.
- Calibración de probabilidades con escalado de temperatura y métricas ECE y Brier reportadas.
- Abstención selectiva certificada: acepta un veredicto solo si su confianza supera un umbral calibrado contra un presupuesto de riesgo; en caso contrario deriva.
- Conjuntos de predicción conformes que indican el conjunto de opciones entre las que se encuentra la respuesta verdadera.
- Compuerta de novedad que se abstiene ante entradas fuera de distribución.
- Normalización de JSON de eventos de Defender, Sentinel, Elastic ECS y Windows antes de la inferencia.
- Soporte de casos ofensivos (pentest, red-team) y defensivos (SOC, blue-team).
- Servicio de API de decisión autoalojado sin clave (`POST /v1/systemone` y `/v1/evaluate`).
- No es un chatbot ni un generador de exploits: está acotado a decisiones clasificatorias.

## Casos de uso

- Triaje de alertas SOC: el modelo clasifica alertas como verdaderas, benignas o falsas positivas y asigna severidad, absteniéndose cuando la confianza no alcanza el umbral calibrado, lo que reduce el ruido enviado a analistas humanos.
- Gradación de incidentes de Microsoft GUIDE: con el adaptador `#soc`, clasifica incidentes de seguridad con una precisión de 0,565 frente al 0,272 de Llama-3.1-8B-Instruct en el mismo conjunto, lo que lo hace adecuado para priorización automática de colas de incidentes.
- Disciplina de veredictos en pentest: dado un hallazgo de escáner y el contexto del objetivo, devuelve vulnerable / no vulnerable / inconcluso, evitando falsos positivos en informes de auditoría.
- Enrutamiento de incidentes: clasifica eventos de Windows/Sysmon por táctica ATT&CK y decide el equipo o flujo de trabajo al que derivar cada incidente.
- Aplicabilidad de CVE y reglas de detección: evalúa si un CVE o una regla de detección aplica a un entorno concreto descrito en texto, con abstención ante configuraciones desconocidas.
- Cascada con LLM para control de costes: al ejecutarse primero, resuelve la mayoría de decisiones sin llamada a un LLM; solo las abstenciones se escalan, lo que en el conjunto de seguridad iguala al 8B con una llamada de LLM de cada seis.
- Relevancia de plantillas y sondas en red-team: determina si una plantilla o sonda es relevante para el objetivo (por ejemplo, xmlrpc.php frente a un WordPress 6.2), útil para priorizar pruebas ofensivas.
- Clasificación de eventos móviles, cloud y red: los adaptadores `#mobile`, `#cloud` y `#network` alcanzan precisiones de 0,923, 0,907 y 0,944 respectivamente con cobertura del 100 % en sus conjuntos de prueba, adecuados para pipelines de detección específicos por dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index y en la model card:

| Adaptador | Conjunto de prueba | n | Accuracy | Cobertura (respuestas) |
|---|---|---|---|---|
| `TyrusRC/haruspex` | security pack test split | 188 | 0,8777 | 84 % a 0,931 |
| `haruspex#soc` | Microsoft GUIDE (muestra equilibrada) | 1500 | 0,5653 | 18 % a 0,8722 |
| `haruspex#soc` | OTRF Security-Datasets | 35 | 0,5714 | no disponible |
| `haruspex#mobile` | mobile pack test split | 117 | 0,9231 | 100 % a 0,9391 |
| `haruspex#cloud` | cloud pack test split | 108 | 0,9074 | 100 % a 0,871 |
| `haruspex#network` | network pack test split | 71 | 0,9437 | 100 % a 0,971 |
| `haruspex#llm` | llm pack test split | 70 | 0,9571 | 100 % a 0,9853 |
| `haruspex#general` | guide test split | 1500 | 0,5027 | 32 % a 0,7059 |
| `haruspex#general` | security test split | 188 | 0,8564 | 88 % a 0,8882 |

Métricas de calibración en el security pack test split (188 filas): accuracy 0,8777, ECE 0,0353, Brier 0,0845. Con el calibrador activo responde al 83,82 % de las filas con accuracy 0,931 y se abstiene en el resto.

Comparación con Llama-3.1-8B-Instruct (3-shot, salida restringida) en los mismos conjuntos: sin diferencia significativa en el security pack; en la gradación de incidentes de Microsoft GUIDE, Haruspex obtiene 0,565 frente a 0,272 del 8B. Fuera de distribución, el LLM mayor es más robusto como detector: mantiene 0,82-0,93 en dos conjuntos independientes de prompt-injection, mientras que un modelo de 0,5B ajustado en uno de ellos sobreajusta ese benchmark, por lo que no se distribuye especialista en prompt-injection.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y el modelo base es un encoder no autorregresivo, por lo que la huella es reducida.
- GPU recomendadas: no disponible; el modelo declara ejecución en CPU y GPU, con soporte explícito de dispositivo `cuda`, `mps` y `cpu` en la API de carga.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamaño del repositorio y la naturaleza del encoder; no se especifican modelos concretos.
- Opciones de despliegue: librería `gliner2` con la clase `Haruspex`, y servidor propio `haruspex-serve` (instalable con `pip install "haruspex[serve] @ git+https://github.com/TyrusRC/haruspex"`) que expone `POST /v1/systemone` y `/v1/evaluate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|---|
| Haruspex | Encoder de decisión + LoRA | no disponible | no disponible | 0,8777 accuracy en security pack; 0,565 en GUIDE | apache-2.0 |
| Llama-3.1-8B-Instruct | LLM generativo | 8B | no disponible en la información | 0,272 en GUIDE; 0,82-0,93 en prompt-injection OOD | licencia Llama |
| fastino/GLiNER2.5-Decide | Encoder de decisión (base) | no disponible | no disponible | no disponible | apache-2.0 |
| Modelo 0,5B ajustado en prompt-injection | LLM pequeño | 0,5B | no disponible | sobreajusta el benchmark de origen | no disponible |

## Limitaciones y advertencias

- Es un clasificador de decisiones acotadas, no un chatbot ni un generador de exploits; su uso fuera de ese contrato no está soportado.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación estructuralmente bajo por ser clasificador, pero puede producir veredictos erróneos con alta confianza si la calibración no se reajusta al dominio de despliegue.
- La calibración está ajustada sobre una partición concreta (n=106, umbral 0,8, riesgo 0,2, delta 0,1); cambiar el presupuesto de riesgo exige recalibrar.
- Rendimiento desigual entre adaptadores: `#general` cae a 0,5027 en GUIDE y a 0,8564 en el security pack, frente a los adaptadores especializados.
- Fuera de distribución es menos robusto que LLM mayores: en prompt-injection, Llama-3.1-8B mantiene 0,82-0,93 mientras que especialistas pequeños sobreajustan.
- No se distribuye especialista en prompt-injection por ese motivo.
- Los benchmarks del model-index están marcados como no verificados (`verified: false`); proceden del autor.
- No se especifican sesgos conocidos, longitud de contexto ni cuantizaciones disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene validar la calibración en el dominio propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TyrusRC/haruspex
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide
- Repositorio del proyecto: https://github.com/TyrusRC/haruspex
- Documentación de benchmarks: `docs/benchmark.md` en el repositorio
