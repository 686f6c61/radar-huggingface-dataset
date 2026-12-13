# observer-labs/watchdog-1.7b-preview

## Resumen

watchdog-1.7b-preview es un adaptador LoRA sobre LiquidAI/LFM3-1.7B desarrollado por Observer.to y publicado por Observer Labs. Su funcion es leer una ventana de telemetria pasiva de radiofrecuencia (balizas Wi-Fi y anuncios Bluetooth capturados por un sensor pasivo) y redactar una evaluacion de seguridad orientada a equipos defensivos (blue team): que muestran las lecturas, que explicacion encaja mejor, que clase de actor es consistente con la evidencia, la gravedad, el riesgo potencial, las acciones a tomar en la proxima hora y dia, y un parrafo en lenguaje llano para un propietario no tecnico.

No es un clasificador ni un sistema con tool calling o contrato JSON: es un modelo de razonamiento que genera prosa estructurada en seis secciones fijas con cuatro campos etiquetados (Severity, Risk, Confidence y clase de actor). El modelo base LFM3-1.7B aporta la arquitectura y el conocimiento general; el adaptador anade el formato de informe y el razonamiento especifico del dominio de seguridad inalambrica.

Es relevante ahora porque aborda un nicho poco cubierto (triaje de seguridad Wi-Fi/Bluetooth a partir de telemetria pasiva) con un modelo pequeno (1.7B) que cabe en hardware modesto. No obstante, es una version preview explicitamente no apta para despliegue en produccion, con sesgos de calibracion documentados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer LiquidAI/LFM3-1.7B (adaptador PEFT) |
| Parametros totales | ~1.7B (modelo base); adaptador LoRA de bajo rango (tamano del repo 0.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base LFM3-1.7B) |
| Tipos de cuantizacion | 4-bit (usado en la evaluacion del autor); otras no especificadas |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 (licencia "other" de LiquidAI) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado sobre LiquidAI/LFM3-1.7B, un transformer de 1.7B parametros. No se especifica en la informacion disponible el rango del adaptador, el numero de tokens de entrenamiento ni la composicion exacta del dataset. El autor indica que el conjunto de evaluacion contiene 18 tipos de escenario (5 ventanas cada uno, 84 en total) nunca vistos en entrenamiento, y que la mitad del hold-out son negativos dificiles (extensores de vecinos, nodos mesh legitimos, redes de invitados abiertas anadidas por el propietario, impresoras que disparan alarmas de sondeo, paseos sin fix GPS).

La innovacion principal no esta en la arquitectura sino en la tarea: el adaptador aprende a producir un informe de seis encabezados fijos precedido de notas de trabajo en el canal de etiquetas think, con cuatro campos etiquetados (Severity, Risk, Confidence y clase de actor). La clase de actor se elige entre un conjunto cerrado: escaneo oportunista, botnet de consumo o herramientas automatizadas, actor local motivado, dispositivo o cuenta de insider, cambio de configuracion, interferencia de radio o cambio benigno. Risk esta restringido a permanecer dentro de una banda de Severity. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de informes de triaje de seguridad inalambrica en prosa estructurada (seis secciones fijas).
- Razonamiento sobre telemetria pasiva de Wi-Fi (balizas) y Bluetooth (anuncios): nombre, BSSID, banda/canal, seguridad, fabricante, rango RSSI, barridos escuchados y desfase de llegada.
- Deteccion y explicacion de hallazgos como evil twin (SSID duplicado con cifrado distinto), radios no reclamadas, cambios de configuracion y presencia de dispositivos no inventariados.
- Clasificacion de clase de actor entre siete categorias predefinidas.
- Asignacion de Severity (low/medium/high/critical), Risk y Confidence (low/medium/high).
- Generacion de recomendaciones operativas: proxima hora, proximo dia, disparador de escalado y una cosa que no hacer.
- Redaccion de un parrafo de traspaso en lenguaje llano sin jerga para propietarios no tecnicos.
- Notas de trabajo en el canal de etiquetas think: que se comprobo, lecturas en competencia, discriminador y justificacion de la banda.
- Capacidades multilingues: solo ingles.
- No soporta tool calling, function calling, contrato JSON ni cabecera de decision.

## Casos de uso

- Triaje automatizado de alertas de seguridad Wi-Fi en pymes: el modelo recibe la ventana de sondeo del sensor pasivo y genera un informe con gravedad y acciones inmediatas, reduciendo el volumen de alertas que llega a un analista humano.
- Deteccion de evil twin en redes de invitados: ante un SSID duplicado con cifrado abierto frente al reclamado con WPA2, el modelo explica la discrepancia, propone la medicion que la confirma y sugiere acciones para la proxima hora.
- Auditoria de inventario de radios en oficinas: comparando el inventario previo con las radios escuchadas, el modelo identifica dispositivos no reclamados y clasifica si corresponden a cambios benignos o a actores locales motivados.
- Soporte a equipos de respuesta a incidentes fisicos: el informe de traspaso en lenguaje llano permite que un responsable no tecnico entienda la situacion y actue sin depender de un especialista.
- Monitorizacion de interferencias y cambios de configuracion: el modelo distingue interferencia de radio o cambios de configuracion de amenazas reales, evitando falsos positivos en entornos con muchos dispositivos.
- Formacion y simulacion de blue team: las notas de trabajo en el canal think sirven como material didactico para mostrar como se razona sobre evidencia de radio y que discriminadores separan explicaciones competidoras.
- Generacion de resumenes ejecutivos de seguridad fisica: el parrafo de handoff puede integrarse en informes periodicos para direccion sin requerir traduccion manual de la telemetria.

## Benchmarks y rendimiento

Resultados del autor sobre 84 ventanas retenidas (18 tipos de escenario, 5 cada uno), decodificacion greedy, misma base 4-bit en ambas columnas. Base = LFM3-1.7B sin adaptador.

| Metrica | Base | watchdog-1.7b-preview |
|---|---:|---:|
| Informe parseable (tres bandas presentes) | 0.00 | 1.00 |
| Seis encabezados presentes | 0.04 | 1.00 |
| Alcanza `## Handoff` | 0.04 | 1.00 |
| Precision de Severity vs profesor | — | 0.524 |
| Precision de Risk vs profesor | — | 0.429 |
| MAE de Severity (bandas 0-3) | — | 0.548 |
| Discriminacion (media Severity hostil − inofensivo) | 0.00 | 0.801 |
| Sobre-llamada (filas inofensivas respondidas high/critical) | — | 0.024 |
| Sub-llamada (filas hostiles respondidas low/medium) | — | 0.35 |
| Grounding (MACs citadas presentes en el registro) | 0.999 | 0.982 |
| NLL en hold-out, 102.126 tokens | 3.6205 | 0.5574 |

El autor senala que la metrica relevante es la discriminacion (0.801), no la precision, porque el hold-out incluye deliberadamente negativos dificiles. La sobre-llamada es muy baja (0.024), mientras que la sub-llamada es alta (0.35).

## Requisitos de hardware

- VRAM estimada: un modelo de 1.7B en 4-bit ocupa aproximadamente 1-2 GB de pesos; con overhead de inferencia y contexto, cabe comodamente en GPUs de consumo con 6-8 GB o mas. El adaptador LoRA anade solo ~0.1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas, y potencialmente en CPU con cuantizacion GGUF (no confirmado por el autor).
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base LFM3-1.7B y aplicar el adaptador; compatible con librerias PEFT/transformers. vLLM, llama.cpp u Ollama requeririan conversion a GGUF o soporte del adaptador, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada: la tarea (triaje de seguridad inalambrica pasiva con informe estructurado) es de nicho y no hay alternativas publicas identificadas con las mismas caracteristicas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-preview | ~1.7B (LoRA) | no disponible | Triaje de seguridad Wi-Fi/Bluetooth | lfm-open-license-v1.0 | Hugging Face (preview) |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | Generacion de texto general | lfm-open-license-v1.0 | Hugging Face |
| Alternativas de triaje de seguridad inalambrica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version preview: el propio autor indica explicitamente que no debe desplegarse como version final.
- Sub-llamada de critical: de 19 filas que el profesor califico como critical, el modelo devolvio critical solo en 2, high en 11 y medium en 6. Los fallos se concentran donde la gravedad exige resolver una laguna de evidencia en contra de la duda (gemelo abierto del propio SSID, dron dentro del perimetro, impacto de senuelo desde host desconocido).
- Nunca emite low y Risk nunca supera high: el rango efectivo de salida es de unas tres bandas de severidad.
- Confidence casi siempre medium (73 de 84 filas): el modelo asocia el hedging con las bandas altas en los datos de entrenamiento.
- Sub-llamada global del 0.35 en filas hostiles: si se necesita un triaje que no falle, este modelo no es adecuado; esta sesgado hacia no dar falsas alarmas (sobre-llamada 0.024).
- Solo ingles.
- Sin tool calling ni contrato JSON: la salida es prosa con campos etiquetados, no estructurada de forma programatica.
- Licencia lfm-open-license-v1.0: revisar las restricciones de uso comercial antes de cualquier despliegue productivo.
- Riesgo de alucinacion: el grounding de MACs citadas es 0.982, ligeramente inferior al del modelo base (0.999), por lo que puede citar direcciones no presentes en el registro en un pequeno porcentaje de casos.
- No se han publicado datos sobre sesgos demograficos o de otro tipo; el dominio es tecnico y la evaluacion se centra en calibracion de bandas.
- Depende de la calidad y el formato de la telemetria de entrada: ventanas incompletas o sin fix GPS pueden degradar el triaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/observer-labs/watchdog-1.7b-preview
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Sitio del desarrollador: https://observer.to
- Organizacion en Hugging Face: https://huggingface.co/observer-labs
