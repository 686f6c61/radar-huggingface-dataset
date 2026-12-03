# remasquma/baceer-distilroberta

## Resumen

Baceer DistilRoBERTa V2 es un clasificador de seguridad de peticiones HTTP completas desarrollado por el usuario remasquma. Se construye sobre el checkpoint `distilroberta-base` y se entrena para dos tareas simultaneas: una clasificacion binaria (benigno o malicioso) y una clasificacion multietiqueta en once categorias de ataque (SQLI, XSS, CMDI, PATH_TRAVERSAL, SSRF, XXE, DESERIALIZATION, AUTH_ATTACK, HEADER_INJECTION, PROTOCOL_ATTACK y OTHER).

El modelo esta pensado para inspeccion de trafico HTTP en bruto, incorporando metodo, ruta, query, cabeceras y cuerpo en una representacion estructurada que se trunca a 512 tokens. Es relevante para despliegues de deteccion de intrusiones y WAF a nivel de aplicacion, donde se necesita una clasificacion rapida y ligera que no dependa de un LLM generativo.

Con apenas 0,3 GB de repositorio y una base DistilRoBERTa, el modelo es apto para entornos con recursos limitados. La licencia MIT permite uso comercial, aunque la model card es muy escueta y no documenta el proceso de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa) con cabecera multitarea |
| Parametros totales | no disponible (base `distilroberta-base`, aproximadamente 82 M en el encoder; la cabecera multitarea no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, cuantizacion no documentada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`), tokenizer BPE (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo parte de `distilroberta-base`, un encoder transformer destilado de RoBERTa, y anade una cabecera multitarea con una salida binaria y una salida multiclase de once categorias. La entrada se estructura como una peticion HTTP completa (metodo, ruta, query, cabeceras y cuerpo) y se trunca a 512 tokens.

Segun la model card, el entrenamiento se realizo sobre 20.000 peticiones HTTP completas, descritas como auditadas sintactica y semanticamente. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni la estrategia de aumento de datos. Tampoco se documentan hiperparametros, epocas ni particion train/validation/test.

## Capacidades

- Clasificacion binaria de peticiones HTTP completas en benigno o malicioso.
- Clasificacion multiclase en once categorias de ataque: SQLI, XSS, CMDI, PATH_TRAVERSAL, SSRF, XXE, DESERIALIZATION, AUTH_ATTACK, HEADER_INJECTION, PROTOCOL_ATTACK y OTHER.
- Procesamiento de peticiones HTTP estructuradas con metodo, ruta, query, cabeceras y cuerpo.
- Deteccion a nivel de aplicacion orientada a WAF, IDS y pipelines de inspeccion de trafico.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Filtrado previo en un WAF: el modelo clasifica cada peticion HTTP entrante como benigna o maliciosa antes de pasarla a reglas mas costosas, reduciendo la carga del motor de reglas.
- Etiquetado de categorias de ataque en logs: permite enriquecer registros de acceso con la categoria detectada (SQLI, XSS, etc.) para analitica y alertas de seguridad.
- Deteccion de inyeccion SQL y XSS en formularios y APIs: al incluir query y cuerpo en la representacion, puede identificar payloads en parametros GET y POST.
- Monitorizacion de trafico en entornos con recursos limitados: al ser un DistilRoBERTa de 0,3 GB, puede ejecutarse en CPU o GPU de gama baja en tiempo casi real.
- Triaje de alertas en un SOC: clasificar automaticamente peticiones sospechosas para priorizar la revision manual por categoria de ataque.
- Generacion de datasets etiquetados: usar las predicciones del modelo como preetiquetado para construir corpus de entrenamiento de clasificadores de seguridad.
- Inspeccion de cabeceras y ataques de protocolo: la categoria HEADER_INJECTION y PROTOCOL_ATTACK permite detectar manipulaciones de cabeceras y anomalias de protocolo HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1, matriz de confusion ni comparacion con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el encoder DistilRoBERTa; con la cabecera multitarea, el consumo es marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (pesos `best_model.pt`), exportacion a ONNX o TorchScript para servir; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 512 tokens, la latencia por peticion es del orden de milisegundos en GPU y decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros clasificadores de seguridad HTTP, y no se dispone de datos de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Model card muy escueta: no documenta el proceso de entrenamiento, la composicion del dataset ni la metodologia de evaluacion.
- Ausencia de metricas: sin precision, recall ni F1, no es posible estimar la tasa de falsos positivos y falsos negativos en produccion.
- Ventana de 512 tokens: las peticiones HTTP largas (cuerpos grandes, muchas cabeceras) se truncan, lo que puede ocultar payloads al final del cuerpo.
- Solo ingles: los payloads y mensajes en otros idiomas pueden no clasificarse correctamente.
- Riesgo de sesgo de dataset: al entrenarse sobre 20.000 peticiones auditadas, la distribucion de ataques puede no cubrir tecnicas nuevas o variantes ofuscadas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en peticiones ambiguas o legitimas con caracteres especiales.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Formato de pesos en `.pt`: requiere cargar el modelo con PyTorch y conocer la definicion de la cabecera multitarea, que no se detalla en la model card.
- Sin pipeline declarado en Hugging Face: la integracion con `transformers` puede requerir codigo personalizado.

## Enlaces

- Hugging Face: https://huggingface.co/remasquma/baceer-distilroberta
- Modelo base: https://huggingface.co/distilroberta-base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
