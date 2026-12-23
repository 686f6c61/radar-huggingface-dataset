# nitishnama1203/finlens-ai-adaptive-financial-risk-v2

## Resumen

FinLens AI v2 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por nitishnama1203. Su proposito es convertir extractos de estados financieros en evaluaciones estructuradas de riesgo en formato JSON, con evidencia textual citada y una explicacion de la clasificacion. Cubre ocho categorias de riesgo predefinidas: liquidez, apalancamiento, rentabilidad, flujo de caja, capital circulante, calidad de ingresos, ausencia de riesgo material y evidencia insuficiente.

El modelo no se distribuye como pesos completos, sino como un checkpoint de adaptador LoRA (0,2 GB en el repositorio) que requiere cargar el modelo base Qwen/Qwen3.5-4B para la inferencia. La propuesta resulta relevante para equipos que necesitan extraer senales de riesgo financiero de forma reproducible y auditable, con salidas validables por esquema y sin inventar cifras fuera del texto de entrada.

El autor reporta una evaluacion comparativa frente al modelo base y a una version anterior (FinLens v1) sobre un benchmark sintetico de 80 ejemplos, con mejoras en Macro-F1 de categoria de 9,80 puntos porcentuales sobre el base y 2,98 puntos sobre v1. Se trata de diferencias descriptivas sobre una muestra pequena, no de evidencia de mejora general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador LoRA, 0,2 GB; los parametros del base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout 0, montado sobre Qwen/Qwen3.5-4B. El entrenamiento se realizo mediante SFT en la plataforma Adaption, con 3 epocas, tasa de aprendizaje 0,0002, scheduler coseno (0,5 ciclos), ratio minimo de LR 0,1, warmup ratio 0,05, weight decay 0,01 y gradient clipping 1,0. Se completaron 564 pasos de optimizacion con 5 ejecuciones de evaluacion, sin lotes con perdida NaN. El entrenamiento sobre las entradas estaba deshabilitado.

El dataset inicial curado contenia 1.112 ejemplos. La configuracion de aumento de datos anadio 9.444 ejemplos de aumento del mismo dominio y 9.444 de otro dominio, con un objetivo configurado de 20.000 ejemplos. El autor advierte explicitamente que esa cifra representa el objetivo de entrenamiento configurado y no una auditoria independiente de ejemplos unicos o semanticamente validos.

La innovacion principal no reside en la arquitectura, sino en el diseno de la tarea: el modelo debe producir un objeto JSON con los campos `risk_category`, `severity`, `evidence`, `reason` e `is_sufficient`, respetando reglas invariantes por categoria (por ejemplo, `NO_MATERIAL_RISK` exige severidad NONE, array de evidencia vacio e `is_sufficient` true). El objetivo declarado es que la evidencia quede anclada al texto suministrado en lugar de generar cifras financieras inventadas.

## Capacidades

- Generacion de texto en ingles orientada a dominio financiero.
- Clasificacion de riesgo financiero en ocho categorias: LIQUIDITY, LEVERAGE, PROFITABILITY, CASH_FLOW, WORKING_CAPITAL, REVENUE_QUALITY, NO_MATERIAL_RISK e INSUFFICIENT_EVIDENCE.
- Asignacion de severidad en cuatro niveles: HIGH, MEDIUM, LOW y NONE.
- Generacion de salida estructurada en JSON con esquema fijo.
- Extraccion de evidencia textual (citas literales del texto de entrada) que respalda la clasificacion.
- Generacion de una explicacion en lenguaje natural del razonamiento de la clasificacion.
- Deteccion de evidencia insuficiente mediante el campo `is_sufficient`.
- Capacidad conversacional segun la etiqueta de pipeline del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Clasificacion automatizada de riesgos en informes financieros: el modelo recibe extractos de estados financieros y devuelve una categoria de riesgo con severidad y evidencia citada, lo que permite construir un pipeline de revision preliminar sobre grandes volumenes de documentos antes de la revision humana.
- Auditoria interna y control de calidad documental: al exigir citas literales de la evidencia y un campo `is_sufficient`, el modelo sirve para marcar automaticamente secciones de informes que carecen de informacion suficiente para una conclusion, reduciendo falsos positivos en revisiones.
- Analisis de credito preliminar: en un flujo de evaluacion de solicitudes, el modelo puede extraer indicadores de liquidez y apalancamiento de los estados presentados por el solicitante y generar una ficha estructurada de riesgo para el analista.
- Monitorizacion de cartera de clientes: procesando periodicamente los informes trimestrales de un conjunto de empresas, el modelo puede detectar cambios en la severidad de riesgos de flujo de caja o capital circulante y alimentar alertas.
- Integracion en pipelines de extraccion de datos: la salida JSON con esquema fijo permite validar las respuestas programaticamente (el autor reporta 80/80 respuestas JSON estrictas y 78/80 validas segun esquema e invariantes) y almacenar los resultados en bases de datos estructuradas.
- Asistencia a analistas financieros: el modelo actua como primer filtro que resume riesgos y aporta la evidencia textual, de modo que el analista puede verificar rapidamente la cita en el documento original en lugar de leerlo completo.
- Investigacion academica sobre evaluacion de modelos en finanzas: el adaptador y su benchmark sintetico de 80 ejemplos sirven como referencia reproducible para estudiar el ajuste de modelos pequenos a tareas de extraccion estructurada en dominio financiero.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre un benchmark sintetico de 80 ejemplos de riesgo financiero (10 por categoria), con decodificacion determinista y las mismas entradas para los tres modelos comparados.

| Metrica | Qwen3.5-4B Base | FinLens v1 | FinLens v2 |
|---|---:|---:|---:|
| Precision de categoria | 77,50% | 81,25% | 83,75% |
| Macro-F1 de categoria | 72,27% | 79,10% | 82,07% |
| Precision de severidad | 80,00% | 78,75% | 83,75% |
| Macro-F1 de severidad | 77,29% | 76,36% | 82,70% |
| Precision de suficiencia | 98,75% | 100,00% | 100,00% |

Validacion de salidas de FinLens v2:

| Validacion | FinLens v2 |
|---|---:|
| Respuestas JSON estrictas | 80/80 |
| Validez de esquema e invariantes | 78/80 |
| Citas de evidencia ancladas a la fuente | 80/80 |
| Casos de inferencia fallida | 0 |

Dos salidas incumplieron el invariante de la categoria NO_MATERIAL_RISK al devolver arrays de evidencia no vacios pese a usar severidad NONE e `is_sufficient` true. El autor advierte que el benchmark es pequeno y sintetico y que las diferencias observadas son descriptivas, no prueba de mejora general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,2 GB y requiere cargar el modelo base Qwen/Qwen3.5-4B, cuyo consumo en memoria depende de la precision y la cuantizacion elegidas, datos no especificados en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: no se detallan en la model card; al ser un adaptador LoRA sobre un modelo de la familia Qwen, requerira un runtime compatible con adaptadores LoRA y con el formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor (Macro-F1 categoria) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinLens AI v2 | Adaptador LoRA sobre Qwen3.5-4B (tamano total no disponible) | No disponible | 82,07% | Apache 2.0 | Adaptador publico en Hugging Face |
| Qwen3.5-4B (base) | No disponible en la informacion | No disponible | 72,27% | No disponible en la informacion | Modelo base publico |
| FinLens v1 | Adaptador LoRA sobre Qwen3.5-4B (tamano total no disponible) | No disponible | 79,10% | No disponible en la informacion | Version anterior del mismo proyecto |

No se dispone de datos de otros modelos comparables de dominio financiero en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark de evaluacion es sintetico y de solo 80 ejemplos (10 por categoria); las cifras de rendimiento tienen alta incertidumbre y no demuestran generalizacion.
- El autor reconoce que las diferencias frente al modelo base y a v1 son descriptivas y no prueba de mejora general.
- Dos de las 80 salidas violaron el invariante de la categoria NO_MATERIAL_RISK, por lo que la validacion de esquema no es perfecta y conviene aplicar comprobaciones programaticas adicionales en produccion.
- El modelo solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen3.5-4B, lo que anade dependencia de un modelo externo y de su licencia.
- No se especifican la longitud de contexto ni los requisitos de hardware, lo que dificulta planificar el despliegue.
- Riesgo de alucinacion: aunque el modelo esta disenado para citar evidencia del texto, no hay datos publicados sobre tasas de alucinacion fuera del benchmark sintetico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso comercial queda sujeto tambien a los terminos del modelo base Qwen/Qwen3.5-4B, no detallados aqui.
- El dataset de entrenamiento incluye aumento de datos con un objetivo configurado de 20.000 ejemplos cuya validez semantica no ha sido auditada de forma independiente.
- Para decisiones financieras reales se recomienda supervision humana: el modelo es una herramienta de extraccion y clasificacion preliminar, no un asesor financiero.

## Enlaces

- Hugging Face: https://huggingface.co/nitishnama1203/finlens-ai-adaptive-financial-risk-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
