# Raedabdulrahman/TransitClarity-Qwen3.5-4B-v2

## Resumen

TransitClarity-Qwen3.5-4B-v2 es un adaptador LoRA de tipo PEFT publicado por Raedabdulrahman (Raed Alhamdan) sobre el modelo base Qwen3.5-4B. Su proposito es acotado y especializado: extraer de una alerta de transporte en ingles la unica disrupcion vigente explicitamente afirmada y devolver un objeto JSON estricto con un campo `effect` (una de diez categorias: DETOUR, DELAY, TRACK_CHANGE, CANCELLATION, SHUTTLE, ELEVATOR_CLOSURE, SERVICE_CHANGE, SUSPENSION, STOP_CLOSURE o ESCALATOR_CLOSURE) y una frase de `evidence` literal, o bien `UNRESOLVED` con evidencia nula cuando la alerta es insuficiente o ambigua.

El adaptador se entrena con 1.100 pares sinteticos de instruccion/completado distribuidos en 110 familias de plantillas (100 ejemplos por efecto y 100 abstenciones), con rango LoRA 16, alpha 32, dropout aproximado de 0,05, 2 epocas y 46 pasos, alcanzando una perdida de validacion final de 0,000640. El autor lo presenta explicitamente como prototipo de investigacion, no como sistema operativo ni como servicio de cara al pasajero.

Su relevancia es metodologica: demuestra un flujo de trabajo completo de adaptacion de bajo rango con datos sinteticos auditados, evaluacion congelada y trazabilidad de procedencia, incluyendo una comparativa entre linea base proxy, version piloto v1 y version controlada v2. El repositorio ocupa 0,1 GB y contiene unicamente el adaptador, el tokenizador y los artefactos de configuracion, sin pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA de bajo rango |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16 y alpha 32; no se declara el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (para las contribuciones originales del autor; el modelo base Qwen3.5-4B tambien es Apache-2.0 en la revision fijada) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, no modelo fusionado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA exportado mediante PEFT sobre el modelo base Qwen3.5-4B, referenciado en la configuracion como `togethercomputer/Qwen3.5-4B`. El adaptador emplea rango 16, alpha 32 y dropout aproximado de 0,05, entrenado durante 2 epocas y 46 pasos con una perdida de validacion final de 0,000640. El autor advierte que la revision exacta del modelo base original no se establecio de forma independiente y que la evaluacion utilizo como proxy la revision publica `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B.

Los datos de entrenamiento son 1.100 pares sinteticos de instruccion/completado repartidos en 110 familias de plantillas, con 100 ejemplos por cada uno de los diez efectos y 100 casos de abstencion. No se utilizaron registros reales de agencias de transporte ni se solicito aumento externo de datos. Se aplico Adaptive Data de Adaption con auditoria: 1.098 de las 1.100 completions mejoradas eran JSON directo y 12 etiquetas cambiaron; para el SFT se eligieron las columnas originales de prompt y completion para preservar las etiquetas. El generador determinista y el conjunto de datos exacto se incluyen en la carpeta `dataset/` del repositorio.

## Capacidades

- Generacion de texto en ingles orientada a extraccion de informacion estructurada en formato JSON estricto.
- Clasificacion de alertas de transporte en diez efectos predefinidos (DETOUR, DELAY, TRACK_CHANGE, CANCELLATION, SHUTTLE, ELEVATOR_CLOSURE, SERVICE_CHANGE, SUSPENSION, STOP_CLOSURE, ESCALATOR_CLOSURE).
- Extraccion de evidencia literal: devuelve una frase textual del aviso que respalda el efecto detectado, sin parafrasear.
- Gestion de abstencion: devuelve `UNRESOLVED` con evidencia nula cuando la alerta es ambigua o insuficiente.
- Cumplimiento de esquema JSON estricto (100% en la evaluacion congelada de la version v2).
- Capacidad de razonamiento en modo pensamiento desactivado durante la evaluacion (thinking disabled, 160 tokens maximos de generacion).
- No se declaran capacidades de tool calling, uso de agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Extraccion de disrupciones en alertas de transporte publico: el modelo recibe el texto de un aviso en ingles y devuelve un JSON con el efecto y la frase de evidencia, lo que permite alimentar un sistema de monitorizacion con datos estructurados sin postprocesado complejo.
- Clasificacion de avisos operativos para paneles de control: al cumplir el esquema JSON en el 100% de los casos evaluados, el adaptador puede integrarse en un pipeline que agregue alertas por tipo de efecto y las muestre en un cuadro de mando interno.
- Deteccion de anomalias y triaje de alertas ambiguas: la capacidad de abstencion (recall del 81,25% en v2) permite derivar a revision humana los avisos que el modelo no puede resolver con evidencia literal, reduciendo falsos positivos en la cola de procesamiento.
- Prototipado de asistentes de informacion al viajero en fase de investigacion: el adaptador sirve para experimentar con extraccion de eventos antes de construir una capa de presentacion al usuario, siempre con verificacion contra la alerta original.
- Evaluacion de tecnicas de adaptacion LoRA con datos sinteticos: el repositorio incluye generador, conjunto de datos y documentacion de reproducibilidad, por lo que es util como referencia metodologica para equipos que disenen adaptadores de dominio acotado.
- Auditoria de procedencia y licencias en proyectos de IA: el modelo documenta NOTICE, THIRD_PARTY_NOTICES y SHA256SUMS, lo que facilita su uso como ejemplo de trazabilidad en entornos academicos o de investigacion aplicada.
- Generacion de conjuntos de datos etiquetados para entrenamiento posterior: las salidas JSON con evidencia literal pueden servir como pseudoetiquetas para ampliar corpus de transporte, siempre con revision humana.

## Benchmarks y rendimiento

Evaluacion independiente sobre 66 alertas sinteticas congeladas (16 casos de abstencion), con referencias generadas por IA (no oro humano), ajustes de inferencia identicos en las tres ramas, FP16 greedy, thinking desactivado, 160 tokens maximos y GPU Tesla T4. La linea base es un proxy: Qwen/Qwen3.5-4B oficial en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.

| Metrica | Baseline proxy | Pilot v1 | Controlled v2 |
|---|---:|---:|---:|
| Joint proxy: efecto correcto + evidencia literal/nula | 47/66 (71,21%) | 57/66 (86,36%) | 61/66 (92,42%) |
| Macro-F1 | 69,99% | 87,00% | 94,03% |
| Esquema JSON estricto | 93,94% | 100% | 100% |
| Recall de abstencion | 56,25% | 68,75% | 81,25% |
| Evidencia no literal | 0/52 | 0/55 | 0/51 |
| Evidencia de referencia exacta | 57,58% | 16,67% | 19,70% |

La mejora neta de v2 frente al baseline proxy es de +14/66 (+21,21 puntos porcentuales, +29,79% relativo) en la metrica joint proxy. Quedan cinco discrepancias con las referencias, incluidas dos afirmaciones de efecto actual materialmente no respaldadas (un desvio hipotetico y un cierre de aparcamiento). La evaluacion separada de Adaption otorgo a v2 una tasa de victoria del 44,3%, sin mostrar mejora en esa metrica. No se reclama validacion en el mundo real ni reproduccion exacta del modelo base original. La puerta de aceptacion de seguridad semantica no se supero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa aproximadamente 0,1 GB y la VRAM depende del modelo base Qwen3.5-4B (4.000 millones de parametros) y de la cuantizacion elegida.
- GPU recomendadas: la evaluacion se realizo en una Tesla T4 en FP16, por lo que una GPU de gama media con al menos 16 GB de VRAM es suficiente para el modelo base en FP16; no se publican recomendaciones adicionales.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 4090 (24 GB) en FP16 o en GPUs con menos VRAM si se cuantiza el modelo base, aunque el autor no aporta medidas concretas.
- Opciones de despliegue: el adaptador es PEFT y requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransitClarity-Qwen3.5-4B-v2 | Adaptador LoRA sobre Qwen3.5-4B (4B en base) | No disponible | 92,42% joint proxy, Macro-F1 94,03% | Apache-2.0 | Hugging Face y Kaggle |
| Qwen/Qwen3.5-4B (baseline proxy) | 4B | No disponible | 71,21% joint proxy, Macro-F1 69,99% | Apache-2.0 | Hugging Face |
| TransitClarity Pilot v1 | Adaptador LoRA sobre Qwen3.5-4B | No disponible | 86,36% joint proxy, Macro-F1 87,00% | Apache-2.0 | No disponible como artefacto publico independiente |

No se dispone de comparativas con otros modelos especializados en extraccion de disrupciones de transporte en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un prototipo de investigacion y no un sistema listo para produccion ni libre de alucinaciones; no debe usarse como autoridad operativa ni en decisiones criticas para la seguridad.
- La puerta de aceptacion de seguridad semantica fallo; quedan dos afirmaciones de efecto actual materialmente no respaldadas en la evaluacion congelada.
- Las referencias de evaluacion fueron generadas por IA, no por anotadores humanos, y la independencia semantica respecto a los datos de entrenamiento no esta garantizada.
- La revision exacta del modelo base original (Together) no se establecio de forma independiente, y la licencia de esa revision concreta no esta confirmada; la licencia Apache-2.0 se aplica a las contribuciones originales del autor.
- El adaptador solo cubre ingles y un dominio muy acotado (alertas de transporte con diez efectos); no se declara soporte multilingue ni de otros dominios.
- La evidencia literal no garantiza fundamentacion semantica: una frase textual puede respaldar una interpretacion incorrecta.
- Los datos de evaluacion congelados y las predicciones brutas se mantienen privados pendientes de autorizacion del propietario, por lo que las puntuaciones agregadas no permiten reproducir el benchmark de forma independiente.
- El adaptador debe usarse sin fusionar con el modelo base, con la revision proxy explicita, el tokenizador y la plantilla de chat exportados, y los ajustes de generacion registrados; no se incluyen pesos completos del modelo base.
- La vinculacion de inferencia alojada de la interfaz de Adaption con este checkpoint no ha sido verificada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Raedabdulrahman/TransitClarity-Qwen3.5-4B-v2
- Kaggle: https://www.kaggle.com/models/raedalhamdan/transitclarity-qwen3-5-4b-v2
- Modelo base proxy (Qwen/Qwen3.5-4B, revision fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio del modelo base en Together: `togethercomputer/Qwen3.5-4B` (no resuelto anonimamente segun la model card)
