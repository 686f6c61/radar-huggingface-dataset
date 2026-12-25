# Zapdev-Labs/Auren-Flash

## Resumen
Auren-Flash (Step 208) es un ajuste fino del modelo multimodal Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED, entrenado por Zapdev-Labs y orientado a seguridad defensiva, triage de incidentes y edicion de codigo. Mantiene intactos los pesos de vision, el tokenizador y la plantilla de chat del modelo base, y actualiza unicamente los pesos de texto en BF16. La distribucion se reparte en 12 ficheros SafeTensors y ocupa 238,9 GB en el repositorio de Hugging Face.

El modelo resuelve una tarea concreta: mejorar la precision en tareas de seguridad defensiva (triage OpenSec, SOC, preguntas sobre CVE, defensas web, sistemas operativos, codigo seguro y accesos a nube) sin degradar el conocimiento general del modelo base. En la comparativa publicada por el autor, la perdida de seguridad baja un 7,46 % relativo y el acierto en OpenSec pasa de 302/420 a 390/420, mientras que MMLU A y MMLU B permanecen identicos (79/96 y 85/96).

Es relevante ahora porque el autor publica evidencia verificable (registro de release con hashes SHA-256, comprobaciones en CPU con llama.cpp y comparativas en la misma GPU A40) y porque combina capacidades de vision con texto en un mismo checkout, algo poco frecuente en ajustes finos especializados en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (image-text-to-text) basada en el modelo base Muse-Glimmer 1.5 30B; detalles internos de la arquitectura no disponibles |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el identificador del base sugiere ~30B pero no se confirma) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (12 shards SafeTensors); versiones GGUF publicadas en repositorio separado (8 GGUFs + proyector de vision) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (BF16, 12 shards) y GGUF |

## Arquitectura y entrenamiento
Auren-Flash es un ajuste fino supervisado del modelo multimodal Muse-Glimmer 1.5 30B-DERISKED. Solo se actualizaron los pesos de texto: los pesos de vision, el tokenizador y la plantilla de chat son identicos a los del upstream. El entrenamiento empleo Adafactor factorizado, gradient clipping y regularizacion de retencion, sobre 9.238 ejemplos y 3.099.966 tokens de entrada no-padding, de los cuales 683.524 posiciones estan supervisadas. El corpus de entrenamiento es privado y se distribuye por grupos:

| Grupo de entrenamiento | Ejemplos | Tokens de entrada | Posiciones supervisadas |
|---|---:|---:|---:|
| artex | 203 | 73.973 | 5.332 |
| coding-agent | 46 | 15.341 | 1.367 |
| defense-excerpts | 2.771 | 743.562 | 236.828 |
| defense-qa | 316 | 114.517 | 56.320 |
| fable | 181 | 217.166 | 27.509 |
| mizan-research | 586 | 254.041 | 32.511 |
| python-practice | 1.397 | 739.511 | 223.948 |
| reasoning-practice | 391 | 87.498 | 391 |
| references | 1.891 | 453.944 | 94.742 |
| triage | 1.456 | 400.413 | 4.576 |
| **Total** | **9.238** | **3.099.966** | **683.524** |

El autor documenta verificacion de la exportacion: los 12 shards se comprobaron tras escritura con hashes SHA-256, los 675 bloques de texto coincidieron con las huellas en A40 y la perdida de validacion se situa en 1,58018 con macro-F1 de triage de 0,9238 y 30/36 aciertos en preguntas generales. La mayor subida de perdida por asignatura frente al Muse original fue del 4,94 %, por debajo del limite declarado del 5 %. Se senala que las comprobaciones entre dispositivos no alcanzaron tolerancias numericas estrictas.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento image-text-to-text: entrada de imagenes junto con texto, con los pesos de vision sin modificar respecto al modelo base.
- Razonamiento defensivo en seguridad: triage OpenSec y SOC, remediacion de CVE, codigo seguro, defensas web, sistemas operativos y accesos a nube.
- Edicion y generacion de codigo, con enfasis en Python y en tareas de agente de codigo.
- Razonamiento practico y ejercicios de investigacion (grupos reasoning-practice y mizan-research en el entrenamiento).
- Capacidad de seguir plantillas de chat del modelo base.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Capacidades de audio: no disponibles.

## Casos de uso
- Triage automatizado de alertas de seguridad (SOC): el modelo esta especificamente ajustado para clasificar alertas; en la comparativa del autor mejora de 80/200 a 96/200 casos correctos y macro-F1 de 0,3721 a 0,4773, lo que lo hace adecuado como primera capa de clasificacion antes del analista humano.
- Analisis de incidentes con apoyo visual: al conservar los pesos de vision, puede analizar capturas de paneles, logs en imagen o esquemas junto con texto, por ejemplo al revisar evidencia de un incidente.
- Preguntas defensivas sobre remediacion de CVE: el autor reporta 98/100 respuestas correctas en una distribucion y 95/100 en ambas distribuciones sobre defensas web, sistemas operativos, remediacion de CVE, codigo seguro y accesos a nube.
- Revision de codigo con foco en seguridad: el grupo python-practice (1.397 ejemplos) y coding-agent lo orientan a detectar practicas inseguras y proponer correcciones en pipelines de revision.
- Asistencia en edicion de codigo dentro de flujos de desarrollo: con la plantilla de chat del base, puede integrarse como modelo de edicion de codigo en herramientas tipo asistente o agente.
- Analisis de registros correlacionados por tiempo y categoria: el dataset de entrenamiento incluye un incidente simulado (ARTEX vs Mizan Chain) con conteos por tiempo y categoria, util para correlacionar ventanas temporales de eventos.
- Evaluacion de decisiones con hechos cambiables: el autor documenta un panel donde un hecho modificado invierte la respuesta correcta; el modelo acerto ambas decisiones en 58/96 pares y 49/96 en ambos ordenes de respuesta, lo que permite usarlo en pruebas de robustez ante hechos contradictorios.

## Benchmarks y rendimiento

Comparativa en BF16 sobre la misma GPU A40 (datos del autor):

| Modelo BF16 | Security loss (menor mejor) | OpenSec | SOC | SOC macro-F1 | MMLU A | MMLU B |
|---|---:|---:|---:|---:|---:|---:|
| Original Muse | 1,49879 | 302/420 | 80/200 | 0,3721 | 79/96 | 85/96 |
| Auren-Flash (Step 208) | 1,38699 | 390/420 | 96/200 | 0,4773 | 79/96 | 85/96 |

Comprobacion en CPU del GGUF de texto BF16 con llama.cpp:

| Medida | Auren-Flash |
|---|---:|
| Perplejidad WikiText-2 (menor mejor) | 6,1627 (error estandar 0,177) |
| Defensive loss (menor mejor) | 1,58054 |
| Coding loss (menor mejor) | 0,51134 |
| Triage | 13/14 |
| General | 30/36 |

Otros resultados declarados: 98/100 respuestas defensivas correctas en un primer layout y 95/100 en ambos layouts; 58/96 pares de decisiones correctas y 49/96 en ambos ordenes. La WikiText-2 cubre 8.160 predicciones y las tareas cubren 92 casos de desarrollo y 4.759 tokens de respuesta. Los paneles se reutilizaron durante la investigacion, por lo que los intervalos de confianza describen los casos muestreados y no el rendimiento en sistemas nuevos.

## Requisitos de hardware
- VRAM para inferencia en BF16: no disponible de forma explicita en la informacion; el repositorio ocupa 238,9 GB en 12 shards, dato que no debe usarse para inferir el tamano de pesos.
- GPU utilizadas en la evaluacion del autor: A40 (comparativas BF16 y huellas de texto).
- GPU recomendadas: no disponibles; no se documentan pruebas en H100, RTX 4090 ni otras consumer GPU.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada) y llama.cpp (comprobacion en CPU del GGUF BF16). vLLM, Ollama y TGI no aparecen documentados.
- Throughput y latencia: no disponibles.
- Guia de descarga: `hf download Zapdev-Labs/Auren-Flash --revision main --local-dir ./Auren-Flash` seguido de `sha256sum --check SHA256SUMS`; requiere acceso al repositorio privado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auren-Flash (Step 208) | No disponible (base sugiriere ~30B) | No disponible | Security loss 1,38699; OpenSec 390/420; SOC 96/200; macro-F1 0,4773; MMLU A 79/96 | Apache 2.0 | Repo privado en HF (pide inicio de sesion); GGUF en repo separado |
| Original Muse (Muse-Glimmer 1.5 30B-DERISKED) | No disponible (base del ajuste) | No disponible | Security loss 1,49879; OpenSec 302/420; SOC 80/200; macro-F1 0,3721; MMLU A 79/96 | No disponible | Modelo base en HF |
| Alternativas de la misma categoria (seguridad defensiva + codigo) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos publicados es frente al modelo base; no se aportan datos de terceros.

## Limitaciones y advertencias
- Solo ingles: la model card declara `language: en` y no se documentan capacidades multilingues.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad fuera de los conjuntos citados.
- Sesgos: no se documenta analisis de sesgos.
- Repositorio privado: la descarga exige inicio de sesion con acceso concedido; los pesos no son descargables abiertamente.
- Ambito de los resultados: el autor advierte que las comparativas cubren unicamente las tareas medidas, que los paneles se reutilizaron durante la investigacion y que los intervalos de confianza describen los casos muestreados, no el rendimiento en sistemas nuevos.
- Tolerancias numericas: las comprobaciones entre dispositivos no cumplieron tolerancias numericas estrictas; el autor senala que hardware y precision distintos pueden afectar decisiones ajustadas.
- Perdida por asignatura: el mayor incremento de perdida frente al Muse original fue del 4,94 %, cercano al limite del 5 % declarado.
- Licencia: Apache 2.0 permite uso comercial, pero los pesos siguen la licencia upstream y la coleccion de entrenamiento es privada, lo que limita la reproducibilidad.
- Soporte de tool calling, contexto maximo y cuantizaciones distintas de BF16/GGUF no documentadas: deben verificarse antes de llevarlo a produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Zapdev-Labs/Auren-Flash
- Versiones GGUF y proyector de vision: https://huggingface.co/Zapdev-Labs/Auren-Flash-GGUF
- Grafica de perplejidad: https://huggingface.co/Zapdev-Labs/Auren-Flash-GGUF/blob/main/ASSETS/Auren-Flash-Perplexity.png
- Resultados de tareas: https://huggingface.co/Zapdev-Labs/Auren-Flash-GGUF/blob/main/evidence/scorecard.csv
- Modelo base: Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Dataset artex-runs: https://huggingface.co/datasets/Zapdev-Labs/artex-runs
- Dataset AIR-DS-2026-001 (ARTEX vs Mizan Chain): https://huggingface.co/datasets/r3nzsec/air-ds-2026-001-artex-mizan-chain
- WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Registro de release: evidence/release.json (referenciado en la model card)
- Licencia: LICENSE (Apache 2.0, referenciado en la model card)
