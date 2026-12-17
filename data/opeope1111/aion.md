# OpeOPe1111/AION

## Resumen

AION (Adaptive Intelligence Ontology Network) es un sistema de prediccion de eventos publicado por el usuario OpeOPe1111 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje con pesos transformer: el repositorio del Hub contiene unicamente artefactos de configuracion, una semilla de ontologia basada en Wikidata (13 entidades y sus relaciones internas) y un resumen de evaluacion offline. El autor advierte explicitamente de que no debe confundirse con el LLM `Aion-1.0-Instruct` de Microsoft.

El sistema se organiza en dos servicios que comparten un bus de memoria: un Trainer que cura datos de entrenamiento y aplica neuroplasticidad al grafo de ontologia, y un Predictor que ejecuta un pipeline de senal, hipotesis, evidencia y reflexion (con veto de critico, red-team, calibracion, editor de ontologia y simulacion adversarial) antes de emitir una prediccion. Cada prediccion incluye procedencia completa: cadena causal, evidencia, intervalo calibrado, falsadores y escenarios adversarios.

Su relevancia radica en el enfoque de forecasting con trazabilidad y calibracion explicita, orientado a investigacion y demostracion de prediccion de eventos con procedencia, no a conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-servicio (Trainer + Predictor) con grafo de ontologia y pipeline de reflexion; no es un transformer con pesos publicados |
| Parametros totales | no disponible (no se publican pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | No aplica: el repo contiene `config.json`, `ontology_seed.json`, `eval_summary.json` y `LICENSE`; los modelos de evidencia opcionales son checkpoints de terceros (MiniLM / BART) |

## Arquitectura y entrenamiento

AION no publica pesos de un modelo de lenguaje. El repositorio del Hub contiene la identidad de runtime (`config.json`), una semilla de ontologia curada a partir de Wikidata con 13 entidades y relaciones intra-subconjunto (`ontology_seed.json`), metricas de evaluacion offline (`eval_summary.json`) y la licencia MIT. Los modelos de evidencia opcionales (reranker, clasificador NLI de postura y resumidor) son checkpoints de terceros en Hugging Face que solo se cargan cuando `HF_PREDICTION_ENABLED=true` y el proveedor LLM no esta en modo mock.

El flujo del Predictor es: senal, hipotesis, evidencia, reflexion (veto de critico, red-team, calibracion, editor de ontologia, simulacion adversarial) y emision. Las predicciones vetadas se publican igualmente con `status: "vetoed"` en lugar de descartarse, y la calibracion siempre adjunta un intervalo `[confidence_low, confidence_high]` en vez de una estimacion puntual. El Trainer cura datos y aplica neuroplasticidad al grafo de ontologia con checkpoints sujetos a compuertas de seguridad, pero nunca sirve predicciones; el Predictor nunca escribe pesos.

## Capacidades

- Prediccion de eventos del mundo real con procedencia completa (cadena causal, evidencia, falsadores, escenarios adversarios).
- Calibracion explicita mediante intervalos de confianza, nunca estimaciones puntuales aisladas.
- Reflexion basada en ontologia: critico con poder de veto, red-team, editor de ontologia y simulacion adversarial.
- Integracion con LangGraph para orquestacion de agentes.
- Procesamiento opcional de evidencia con modelos de terceros (reranking, NLI de postura, resumen).
- Evaluacion offline contra preguntas de mercados de prediccion (Metaculus).
- API HTTP local mediante uvicorn (`POST /predict`).
- No es un modelo de chat de proposito general; no se documentan capacidades de generacion de texto libre, codigo, matematicas ni vision.

## Casos de uso

- Investigacion en forecasting con procedencia: el pipeline emite cadena causal, evidencia y falsadores para cada prediccion, lo que permite auditar el razonamiento y comparar hipotesis en estudios academicos.
- Evaluacion offline contra mercados de prediccion: el sistema incluye un replay de Metaculus con 115 preguntas binarias resueltas, util para medir calibracion (Brier score) antes de conectar proveedores en vivo.
- Demostracion interactiva de prediccion de eventos: el Space `OpeOPe1111/AION-demo` ejecuta el Predictor en modo mock con evidencia determinista, adecuado para mostrar el flujo completo sin claves de API.
- Analisis de decisiones de politica monetaria: la API acepta eventos como `market rate decision` con entidades Wikidata (`wikidata:inflation`, `wikidata:central-bank`) y una probabilidad base, devolviendo un intervalo calibrado.
- Orquestacion de agentes con LangGraph: los tags del repositorio incluyen `agents` y `langgraph`, lo que permite integrar el Predictor como nodo de un grafo de agentes que consulte predicciones con procedencia.
- Auditoria de modelos de prediccion: el registro de predicciones vetadas con `status: "vetoed"` permite analizar casos donde el critico o el red-team rechazaron una hipotesis, util en revisiones de seguridad.
- Construccion de ontologias de dominio: el editor de ontologia y la neuroplasticidad del Trainer permiten curar y refinar grafos de entidades y relaciones para dominios especificos.

## Benchmarks y rendimiento

Evaluacion offline de replay de Metaculus (`eval_results/metaculus_baseline.json`, evidencia mock y LLM mock, 115 preguntas binarias resueltas):

| Metrica | Valor |
|---|---|
| n | 115 |
| Brier score | 0.242 |
| Mean surprise | 0.485 |
| Vetoed | 0 |

El autor advierte de que el pipeline mock emite una probabilidad casi constante, por lo que este Brier score mide la ruta mock con prior neutro y no la habilidad con proveedores en vivo. Con EXA y un proveedor LLM, las probabilidades por pregunta varian. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el sistema no publica pesos propios y en modo mock no requiere GPU.
- GPU recomendadas: no disponible; los modelos de evidencia opcionales (MiniLM / BART) son ligeros y pueden ejecutarse en CPU.
- Cabe en consumer GPU: si, en la medida en que los checkpoints de evidencia opcionales son modelos pequenos de terceros; no hay requisitos de GPU documentados para el nucleo.
- Opciones de despliegue: servidor FastAPI con uvicorn (`uvicorn aion.components.predictor.service:app --port 8002`), instalacion desde el arbol de codigo fuente con `uv` (`uv sync --extra dev`), extra `aion[ml]` para procesamiento de evidencia, y Space de Hugging Face en modo mock.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. AION no es un LLM con pesos publicados y no se han identificado en la informacion proporcionada sistemas comparables de forecasting con ontologia y procedencia.

## Limitaciones y advertencias

- No es un modelo de chat de proposito general; el autor lo declara explicitamente.
- No sirve como asesoramiento de inversion, medico ni legal.
- El repositorio del Hub no contiene pesos del modelo: solo configuracion, semilla de ontologia y metricas; el codigo fuente debe obtenerse del arbol de AION.
- Los resultados de evaluacion publicados provienen de un pipeline mock con probabilidad casi constante; no reflejan habilidad real con proveedores en vivo.
- Solo soporta ingles (`en`).
- Los modelos de evidencia opcionales son checkpoints de terceros con sus propias licencias (MiniLM / BART), distintas de la MIT del proyecto.
- El nombre puede confundirse con el LLM `Aion-1.0-Instruct` de Microsoft; el autor lo desmiente en la model card.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; la procedencia y los falsadores son el mecanismo previsto para mitigarlos.
- La semilla de ontologia cubre solo 13 entidades de Wikidata, lo que limita la cobertura inicial de dominios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpeOPe1111/AION
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpeOPe1111/AION-demo
