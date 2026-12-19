# nitishnama1203/finlens-ai-adaptive-financial-risk-v2

## Resumen

FinLens AI v2 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, orientado a la identificacion, clasificacion y explicacion de riesgos financieros a partir de extractos de estados financieros. Lo desarrolla el usuario nitishnama1203 y se distribuye en Hugging Face como repositorio de adaptador (0,2 GB), no como copia completa del modelo base.

El problema que resuelve es la conversion de texto financiero no estructurado en evaluaciones de riesgo estructuradas en JSON, con evidencia textual citada del propio input y una taxonomia cerrada de ocho categorias (LIQUIDITY, LEVERAGE, PROFITABILITY, CASH_FLOW, WORKING_CAPITAL, REVENUE_QUALITY, NO_MATERIAL_RISK e INSUFFICIENT_EVIDENCE). Cada respuesta incluye los campos `risk_category`, `severity`, `evidence`, `reason` e `is_sufficient`.

Es relevante como ejemplo de adaptador de dominio pequeno y trazable, pero su estado es experimental: el autor indica que el entrenamiento y la evaluacion siguen en progreso y que los resultados publicados son preliminares, obtenidos sobre un benchmark sintetico de 80 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B segun su denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | SFT con LoRA |
| Tarea principal | Identificacion y clasificacion de riesgo financiero |
| Formato de salida | JSON estructurado |
| Plataforma de entrenamiento | Adaption |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El ajuste se realiza mediante SFT (supervised fine-tuning) sobre un dataset inicial de 1.112 ejemplos curados, con expansion prevista mediante aumentacion del mismo dominio y de otros dominios. El autor no publica el numero total de tokens de entrenamiento ni la composicion detallada del dataset final.

La model card presenta dos configuraciones de entrenamiento distintas y contradictorias: en la seccion de metodologia se indica LoRA rank 16, alpha 32, 1 epoca, learning rate 1e-5, scheduler coseno, warmup ratio 0,05, gradient clipping 1,0 y evaluacion en 5 ejecuciones; en la seccion de release se indica LoRA rank 32, alpha 64, 3 epocas y learning rate 0,0002. Esta discrepancia debe tenerse en cuenta al reproducir el ajuste. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a analisis financiero.
- Clasificacion de riesgo financiero en ocho categorias cerradas: LIQUIDITY, LEVERAGE, PROFITABILITY, CASH_FLOW, WORKING_CAPITAL, REVENUE_QUALITY, NO_MATERIAL_RISK e INSUFFICIENT_EVIDENCE.
- Asignacion de severidad con cuatro niveles: HIGH, MEDIUM, LOW y NONE.
- Salida en JSON estricto con los campos `risk_category`, `severity`, `evidence`, `reason` e `is_sufficient`.
- Citado de evidencia textual extraida del propio input, con el objetivo declarado de no inventar cifras financieras.
- Indicacion explicita de evidencia insuficiente mediante el campo `is_sufficient` y la categoria INSUFFICIENT_EVIDENCE.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Cribado de estados financieros: el modelo recibe extractos de balances, cuentas de resultados o notas y devuelve una categoria de riesgo con severidad y cita textual, lo que permite priorizar documentos para revision humana en lugar de leerlos uno a uno.
- Automatizacion de investigacion financiera: integrado en un pipeline que procesa informes trimestrales, genera un JSON por documento que se agrega en una base de datos para analisis comparativo entre empresas o periodos.
- Inteligencia documental financiera: extraccion de senales de riesgo (liquidez, apalancamiento, calidad de ingresos) de informes en texto libre para alimentar indices o alertas internas.
- Analisis de riesgo con evidencia trazable: el campo `evidence` cita el fragmento exacto del input, lo que facilita auditoria y verificacion por parte de un analista antes de aceptar la clasificacion.
- Flujos empresariales de analisis financiero: clasificacion previa de grandes volumenes de documentos para enrutar los casos de severidad HIGH a revision especializada y los NONE a cierre automatico.
- Deteccion de informacion insuficiente: el campo `is_sufficient` y la categoria INSUFFICIENT_EVIDENCE permiten descartar automaticamente documentos que no contienen datos suficientes, evitando clasificaciones forzadas.
- Prototipado de asistentes de analisis financiero: al ser un adaptador LoRA pequeno sobre un modelo de 4B, sirve para experimentar con salidas estructuradas y taxonomias de riesgo en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre un benchmark sintetico propio de 80 ejemplos de riesgo financiero repartidos en ocho categorias, comparando el modelo base, FinLens v1 y FinLens v2.

| Metrica | Qwen3.5-4B Base | FinLens v1 | FinLens v2 |
|---|---:|---:|---:|
| Precision de categoria | 77,50 % | 81,25 % | 83,75 % |
| Macro-F1 de categoria | 72,27 % | 79,10 % | 82,07 % |
| Precision de severidad | 80,00 % | 78,75 % | 83,75 % |
| Macro-F1 de severidad | 77,29 % | 76,36 % | 82,70 % |

Validacion de salida de FinLens v2:

| Validacion | FinLens v2 |
|---|---:|
| Respuestas JSON estrictas | 80/80 |
| Validez de esquema e invariantes | 78/80 |
| Citas de evidencia fundamentadas en la fuente | 80/80 |
| Casos de inferencia fallidos | 0 |

El propio autor advierte de que el benchmark es pequeno y sintetico, de que las comparaciones estadisticas pareadas no alcanzan significacion al 5 % y de que los resultados son preliminares y no demuestran generalizacion a documentos financieros reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen3.5-4B en precision FP16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB; el adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: no disponibles en la documentacion del modelo. Por tamano del modelo base, cabria en GPU de consumo como RTX 4090 o RTX 3090 en FP16, y en GPUs de menor VRAM con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano de 4B del modelo base, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: no documentadas. El adaptador es compatible con el modelo base Qwen/Qwen3.5-4B y podria cargarse con frameworks que soporten LoRA (por ejemplo, las librerias de Hugging Face), pero el autor no publica instrucciones de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinLens AI v2 | Adaptador LoRA sobre base de 4B | No disponible | Clasificacion de riesgo financiero en JSON | Apache 2.0 | Adaptador en Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| FinLens AI v1 | Adaptador LoRA sobre base de 4B | No disponible | Clasificacion de riesgo financiero | No disponible en la informacion | Version previa del proyecto |

No se dispone de datos sobre otros modelos especializados en riesgo financiero comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark de evaluacion es pequeno (80 ejemplos) y sintetico; las mejoras frente al modelo base no alcanzan significacion estadistica al 5 %.
- El modelo tiene dificultades para identificar casos de NO_MATERIAL_RISK y se registraron dos predicciones que violaron el contrato de salida para esa categoria.
- Riesgo de alucinacion: aunque el diseno exige citar evidencia del input, el autor advierte de que el modelo puede pasar por alto contexto relevante o producir explicaciones inexactas.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Los resultados son preliminares y no deben interpretarse como evidencia de generalizacion a documentos financieros reales.
- Las salidas requieren revision humana y no deben usarse como unica base para decisiones de inversion, concesion de credito, aprobacion regulatoria u otras decisiones financieras de alto impacto.
- El modelo no sustituye la contabilidad profesional, el analisis financiero ni la due diligence.
- La model card contiene configuraciones de entrenamiento contradictorias (rank 16/alpha 32/1 epoca frente a rank 32/alpha 64/3 epocas), lo que dificulta la reproducibilidad.
- El estado del proyecto es experimental: el autor indica que el entrenamiento y la evaluacion siguen en progreso y que los pesos finales y las instrucciones de inferencia se publicaran tras la verificacion.
- La licencia Apache 2.0 debe respetarse al redistribuir el adaptador, junto con los requisitos de atribucion del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nitishnama1203/finlens-ai-adaptive-financial-risk-v2
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: https://github.com/nitish120320022/FinLens-AI
- Documentacion del benchmark: https://github.com/nitish120320022/FinLens-AI/tree/main/benchmark
