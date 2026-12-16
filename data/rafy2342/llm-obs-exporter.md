# rafy2342/llm-obs-exporter

## Resumen

`rafy2342/llm-obs-exporter` no es un modelo de lenguaje, sino una utilidad de observabilidad: un exportador de metricas Prometheus escrito unicamente con la biblioteca estandar de Python, pensado para servir junto a endpoints de inferencia LLM como vLLM o llama.cpp. El autor lo publica en Hugging Face bajo la etiqueta `pipeline_tag: other`, con la libreria `other`, lo que confirma que no contiene pesos ni arquitectura neuronal.

Su funcion es recibir eventos por HTTP en el endpoint `/events` (uno por peticion atendida por el gateway o sidecar) y exponerlas en `/metrics` en formato Prometheus para su scraping. Expone cuatro familias de metricas: contador de peticiones por modelo y estado, sumas y conteos de time-to-first-token, contador de tokens generados y un gauge de profundidad de cola. Incluye ademas un manifiesto de Kubernetes en `k8s/` y un dashboard de Grafana con cuatro paneles.

Es relevante para equipos de LLMOps que despliegan modelos en homelab o staging y necesitan visibilidad basica de latencia, throughput y saturacion sin introducir dependencias externas. El proyecto se publico el 15 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: utilidad de software (exportador Prometheus en un unico archivo Python, solo biblioteca estandar) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (codigo fuente Python; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El componente es un servidor HTTP minimo que escucha por defecto en el puerto 9464, acepta peticiones `POST /events` con un cuerpo JSON que incluye campos como `model`, `ttft_s`, `tokens` y `status`, y responde a `GET /metrics` con el formato de texto de Prometheus.

Las metricas expuestas son: `llm_requests_total{model,status}` como contador, `llm_ttft_seconds_sum` y `llm_ttft_seconds_count` para derivar medias y tasas tipo p95 en PromQL, `llm_tokens_total` como contador de tokens generados y `llm_queue_depth` como gauge alimentado desde la cola del gateway. El autor deja explicitamente los buckets de histograma a las recording rules de Prometheus, en lugar de fijarlos en el exportador.

## Capacidades

- Recepcion de eventos de inferencia por HTTP (`POST /events`) con campos de modelo, TTFT, tokens y estado.
- Exposicion de metricas en formato Prometheus (`GET /metrics`) lista para scraping.
- Contador de peticiones segmentado por modelo y estado.
- Suma y conteo de time-to-first-token para calcular medias y percentiles en PromQL.
- Contador de tokens generados.
- Gauge de profundidad de cola alimentado externamente.
- Despliegue incluido mediante manifiestos de Kubernetes (`kubectl apply -f k8s/`).
- Dashboard de Grafana (`grafana/dashboard.json`) con cuatro paneles: peticiones, TTFT medio, tokens y cola.
- Sin dependencias externas: un unico archivo Python ejecutable con `python3 exporter.py`.

## Casos de uso

- Monitorizacion de endpoints vLLM en staging: el gateway envia un evento por peticion a `/events` y Prometheus scrapea `/metrics` para construir paneles de latencia y throughput sin instalar librerias adicionales.
- Homelab con llama.cpp: al ejecutarse como un unico archivo Python sin dependencias, se puede desplegar en cualquier maquina o contenedor ligero junto al servidor de inferencia.
- Alertas de saturacion: el gauge `llm_queue_depth` permite definir reglas de alerta en Prometheus cuando la cola del gateway supera un umbral sostenido.
- Analisis de TTFT por modelo: al etiquetar cada evento con el campo `model`, se pueden comparar tiempos hasta el primer token entre distintos modelos servidos por el mismo gateway.
- Seguimiento de consumo de tokens: `llm_tokens_total` permite construir paneles de tokens generados por modelo y por ventana temporal para dimensionar capacidad.
- Despliegue en Kubernetes: los manifiestos de `k8s/` permiten levantar el exportador como sidecar o deployment junto al servicio de inferencia.
- Validacion de cambios de configuracion: al regenerar `results/sample-metrics.txt` con eventos de muestra se puede comprobar el formato de salida antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico artefacto de resultados es `results/sample-metrics.txt`, descrito por el autor como salida capturada de una ejecucion local con eventos de muestra, sin cifras de rendimiento asociadas.

## Requisitos de hardware

- VRAM: no aplica; es una utilidad de software sin pesos.
- CPU y memoria: al usar solo la biblioteca estandar de Python y un unico archivo, el consumo es minimo; no se publican cifras concretas.
- GPU recomendadas: no aplica.
- Cabe en cualquier maquina, incluidos contenedores ligeros y dispositivos de homelab, al no requerir acelerador.
- Opciones de despliegue: ejecucion directa con `python3 exporter.py` (puerto 9464 por defecto) o mediante los manifiestos de Kubernetes incluidos en `k8s/`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion recibida. Como referencia de categoria, el propio autor situa la utilidad junto a vLLM o llama.cpp, pero no ofrece comparativa con otros exportadores de metricas LLM.

| Herramienta | Tipo | Dependencias | Licencia | Datos en la informacion |
|---|---|---|---|---|
| rafy2342/llm-obs-exporter | Exportador Prometheus | Solo biblioteca estandar de Python | Apache-2.0 | Si |
| Alternativas de la categoria | Exportadores Prometheus para LLM | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni realiza inferencia; cualquier evaluacion como modelo es improcedente.
- El propio autor declara fuera de alcance el trazado de peticiones (request tracing) y la contabilidad de costes; para eso remite al sistema de tracing del gateway.
- Los buckets de histograma no se definen en el exportador y quedan a cargo de las recording rules de Prometheus, lo que exige configuracion adicional para obtener percentiles precisos.
- El gauge `llm_queue_depth` debe ser alimentado por el gateway; el exportador no lo calcula por si mismo.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan pruebas de carga ni uso en produccion a gran escala.
- No se declaran idiomas ni datos de sesgo, al no tratarse de un modelo entrenado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el codigo y los manifiestos antes de llevarlo a produccion, dado el escaso historial del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/llm-obs-exporter
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
