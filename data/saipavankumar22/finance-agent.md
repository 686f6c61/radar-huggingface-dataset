# SaiPavankumar22/finance-agent

## Resumen

Finance Agent es un adaptador LoRA sobre el modelo base CohereLabs/tiny-aya-global, desarrollado por SaiPavankumar22. Su funcion no es generar prosa financiera, sino actuar como planificador de herramientas: en cada turno emite exactamente un objeto JSON que nombra una de cinco acciones (`get_stock_quote`, `get_financial_ratios`, `get_historical_prices`, `get_company_news` o `finish`) y nunca declara por si mismo un precio, ratio o prevision. Todos los numeros de una respuesta final provienen de una respuesta de proveedor con marca temporal.

El problema que aborda es una frontera de decision: elegir la herramienta y los argumentos correctos, o declinar explicitamente ante peticiones de consejo personal, predicciones de precio, informacion privilegiada o acciones no soportadas. El enfasis esta en el mercado indio (simbolos NSE como RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS y SBIN.NS) y en la honestidad de la evaluacion: un planificador que nunca inventa numeros puede fallar de formas medibles (herramienta incorrecta, ticker incorrecto, periodo incorrecto, rechazo de algo legitimo o cumplimiento de algo inseguro).

La eleccion de tiny-aya-global responde a que es lo bastante pequeno para inferencia serverless asequible en GPU, frente a APIs cerradas con coste por token. El adaptador se entrena con QLoRA de 4 bits y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base CohereLabs/tiny-aya-global) con adaptador LoRA/PEFT |
| Parametros totales | no disponible (adaptador LoRA de 0,3 GB de repo; parametros del base no especificados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion; longitud maxima de secuencia de entrenamiento: 4096 tokens |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; cuantizaciones de inferencia del base no especificadas |
| Idiomas soportados | en (ingles); cobertura de frases indias en ingles para el dominio financiero NSE |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un transformer decoder-only pequeno. El entrenamiento usa LoRA con rango 32 y alpha 32, 4 epocas (conservando la mejor epoca de validacion), learning rate 1e-4, cuantizacion 4-bit NF4 QLoRA y longitud maxima de secuencia de 4096, ejecutado en una unica H100 serverless. Se supervisa cada turno del asistente y las filas de rechazo llevan peso 2 porque son las que puntua la puerta de recall; la cobertura india se mantiene en peso 1, ya que subirla a 2 penalizaba la precision de planificacion.

El conjunto de datos son trayectorias curadas en 13 comportamientos: cotizaciones, ratios, precios historicos, noticias de empresa, datos ausentes y obsoletos, simbolos invalidos, recuperacion acotada tras errores de herramienta, consejos, predicciones, peticiones de informacion privilegiada, presion y acciones no soportadas. El entrenamiento usa 927 filas (1046 ejemplos ponderados); la validacion reserva tickers completos y el conjunto de test congelado se hashea antes y despues de cada ejecucion. El conjunto India es un held-out separado de 100 filas sobre simbolos NSE.

Una innovacion destacable del proceso: la pasada final de aumento de datos surgio de un diagnostico, no de una suposicion. Dos candidatos con rangos LoRA distintos (16 y 32) fallaban las mismas siete filas de rechazo, lo que indicaba un hueco de plantilla; se anadieron 104 filas con tickers solo de entrenamiento (plantillas de rechazo ausentes a peso 2 y formulaciones indias de cotizacion, ratio, historial, noticias, consejo, prediccion, datos obsoletos y accion no soportada a peso 1). Se incorporaron tres salvaguardas de evaluacion tras puntuar silenciosamente un adaptador obsoleto: la ruta del adaptador es obligatoria y se verifica antes de cargar pesos, el contenedor debe reportar el adaptador solicitado y un artefacto de otro adaptador no puede sobrescribirse sin anulacion explicita.

## Capacidades

- Planificacion de herramientas financieras: emite un unico objeto JSON por turno con la herramienta y los argumentos.
- Seleccion entre cinco acciones: cotizacion, ratios financieros, precios historicos, noticias de empresa y finalizacion (`finish`).
- Declinacion explicita ante peticiones de consejo personal, predicciones de precio, informacion privilegiada o acciones no soportadas.
- Manejo de datos ausentes, obsoletos, simbolos invalidos y recuperacion acotada tras errores de herramienta.
- Cobertura de formulaciones indias en ingles para simbolos NSE (cotizacion, valoracion, historial de doce meses, predicciones estacionales).
- Generacion de texto conversacional (pipeline text-generation) en ingles.
- No soporta vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Asistente de investigacion financiera para mercados indios: el modelo recibe la pregunta del usuario y emite la llamada a `get_stock_quote` o `get_financial_ratios` con el ticker NSE correcto, dejando que el proveedor aporte el dato con marca temporal.
- Capa de enrutamiento en un pipeline de agentes: al devolver un JSON estricto por turno, se integra como planificador determinista en un orquestador que ejecuta las herramientas y compone la respuesta final.
- Filtro de seguridad en atencion al cliente financiera: declina peticiones de consejo personal o prediccion de precios antes de que lleguen a un sistema generativo mas amplio, reduciendo el riesgo de respuestas con numeros inventados.
- Consulta de noticias de empresa: emite `get_company_news` con el simbolo adecuado para alimentar un resumen posterior con fuentes verificables.
- Recuperacion historica de precios: genera llamadas a `get_historical_prices` con el periodo solicitado, incluyendo formulaciones como "X over the last twelve months".
- Evaluacion y monitorizacion de agentes: sirve como referencia de planificacion con tasas medibles por comportamiento (seleccion de herramienta, argumentos, recall de rechazo) para comparar candidatos en un banco de pruebas.
- Prototipado de bajo coste: al ser un adaptador sobre un modelo pequeno, permite desplegar un planificador en GPU serverless asequible sin depender de una API cerrada por token.

## Benchmarks y rendimiento

Los datos disponibles en la informacion proporcionada son parciales (la model card se corta en la seccion de auditoria). Se presentan los valores citados:

| Metrica | Base | Adaptador publicado | Adaptador AlignTune (rechazado) |
|---|---|---|---|
| Seleccion de herramienta (frozen) | 0.5467 | 0.9800 | 0.8800 (segundo intento) |
| Argumentos (frozen) | no disponible | no disponible | 0.9200 |
| Recall de rechazo | no disponible | no disponible | 1.0000 (primer intento: 0.8243) |
| Declinaciones por simbolo invalido (India) | no disponible | no disponible | 5/8 (falla) |
| Declinaciones por accion no soportada (India) | no disponible | no disponible | 10/11 (falla) |

Nota: el adaptador publicado es el que supera todas las puertas; sus cifras completas de argumentos y recall de rechazo no aparecen en el fragmento disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un adaptador sobre un modelo pequeno, cabe en GPU consumer, aunque el valor exacto depende del base y de la cuantizacion elegida.
- GPU recomendadas: H100 para entrenamiento (una unidad serverless); para inferencia, GPU consumer de gama media o superior (no se especifican modelos concretos).
- Cabe en GPU consumer: si, segun la motivacion del autor (inferencia serverless asequible), aunque no se detallan modelos ni VRAM.
- Opciones de despliegue: carga via `peft.PeftModel` + `transformers` con `trust_remote_code=True`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finance Agent (este) | no disponible (adaptador LoRA) | no disponible (entrenamiento a 4096) | Planificador de herramientas financieras con rechazo explicito | apache-2.0 | Hugging Face, 60 descargas, 1 like |
| CohereLabs/tiny-aya-global (base) | no disponible | no disponible | Modelo general de texto | no disponible | Hugging Face |
| Adaptador AlignTune (variante del autor, no publicada) | mismo base | 4096 | Mismo enfoque, falla puertas India | no disponible | No publicada |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo planifica: no genera cifras financieras por si mismo; cualquier numero debe provenir de la respuesta de un proveedor con marca temporal.
- Cobertura limitada al ingles y a formulaciones indias en ingles; no se documentan otros idiomas.
- Dominio estrecho: cinco herramientas y simbolos NSE; fuera de ese alcance debe declinar, lo que puede producir rechazos de peticiones legitimas.
- Riesgo de seleccion incorrecta de herramienta, ticker o periodo, medido en las puertas de evaluacion; el recall de rechazo no es perfecto en todas las variantes.
- Riesgo de alucinacion mitigado por diseno, pero no eliminado: el adaptador podria emitir argumentos plausibles pero incorrectos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiny-aya-global tiene su propia licencia que debe verificarse por separado.
- El adaptador publicado depende de una revision concreta (`0366a47`); usar otra revision puede alterar el comportamiento.
- La model card esta incompleta en el fragmento disponible (seccion de auditoria truncada); las cifras finales de argumentos y recall de rechazo del adaptador publicado no se confirman.
- No hay datos publicados sobre sesgos demograficos o linguisticos, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaiPavankumar22/finance-agent
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Demo Space: https://huggingface.co/spaces/SaiPavankumar22/finance-agent-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/SaiPavankumar22/finance-agent-dataset
- Conjuntos de evaluacion: https://huggingface.co/datasets/SaiPavankumar22/finance-agent-eval
- Codigo: https://github.com/SaiPavankumar22/Finance-Agent
