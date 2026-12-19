# sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF

## Resumen

Qwen3.5-2B-Turkish-Legal-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo sinanelms/Qwen3.5-2B-Turkish-Legal-v1, un ajuste fino del modelo base Qwen/Qwen3.5-2B orientado al dominio legal turco (hukuk) y especializado en conversaciones en turco (codigo de idioma `tr`). El autor, sinanelms, publica tres variantes de cuantizacion (Q8_0, Q5_K_M y Q4_K_M) pensadas para inferencia local mediante llama.cpp y entornos compatibles con GGUF.

El modelo parte de Qwen3.5-2B, un transformer de aproximadamente 1.881 millones de parametros totales segun los metadatos del Hub, y anade un ajuste de dominio legal con entrenamiento DPO (Direct Preference Optimization), segun las etiquetas de la model card. Su relevancia practica radica en ofrecer una opcion ligera y ejecutable en hardware de consumo para tareas de consulta y analisis juridico en turco, con soporte de RAG hibrido segun las metricas publicadas por el autor.

La ficha se basa exclusivamente en la informacion disponible en el Hub y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 (~1.88 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 4.7 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DPO (segun etiquetas de la model card) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B, un transformer de ~1.88 mil millones de parametros. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones, uso de atencion lineal o decodificacion especulativa), por lo que estos extremos se consideran no disponibles.

El entrenamiento de dominio incorpora DPO (Direct Preference Optimization) aplicado sobre el modelo base, segun las etiquetas declaradas. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset legal turco utilizado ni la existencia de fases adicionales de RLHF o SFT. Las metricas de evaluacion del autor (BPB de validacion 0.6375, fertilidad turca de 32.35 tokens por 100 caracteres) indican que el ajuste se realizo sobre corpus en turco, aunque no se especifica su procedencia.

## Capacidades

- Generacion de texto conversacional en turco, con orientacion al dominio legal (hukuk).
- Razonamiento juridico y respuesta a preguntas de derecho turco, segun las metricas OpenQA y Master Strat200 publicadas.
- Soporte de RAG hibrido: la model card reporta mejoras sustanciales al combinar recuperacion hibrida (por ejemplo, OpenQA pasa de 69.23 % sin RAG a 81.30 % con Hybrid RAG v5).
- Clasificacion y NLI en ambito legal (Ticari Legal-NLI 150: 75.33 %).
- Capacidad de deteccion adversarial en contexto RAG (Adversarial Catch Rate RAG: 87.50 %).
- Soporte de conversacion multi-turno (tag `conversational`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles explicitamente.
- Vision, audio u otras modalidades: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Asistencia legal conversacional en turco: el modelo puede mantener dialogos multi-turno sobre cuestiones de derecho turco, aprovechando su ajuste DPO en dominio legal; adecuado para prototipos de asistencia a abogados o estudiantes de derecho.
- Sistemas de preguntas y respuestas con RAG hibrido: la model card demuestra una mejora de 69.23 % a 81.30 % en OpenQA al usar Hybrid RAG v5, por lo que es adecuado como generador en pipelines de recuperacion documental juridica.
- Clasificacion de textos legales y NLI: con un 75.33 % en Ticari Legal-NLI 150, puede emplearse para tareas de inferencia de relacion entre clausulas o documentos comerciales.
- Analisis de casos y escenarios juridicos: las metricas Master Strat200 (69.81 % sin RAG, 74.83 % con RAG) lo hacen util para generar analisis estructurados de supuestos practicos.
- Evaluacion de robustez frente a citas fabricadas: el modelo reporta 12 casos fabricados y una tasa de captura adversarial del 87.50 % en RAG, lo que permite usarlo en entornos donde se requiere detectar referencias normativas inventadas.
- Despliegue en entornos con recursos limitados: al estar cuantizado en GGUF (Q4_K_M, Q5_K_M, Q8_0) y pesar 4.7 GB el repositorio completo, puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp.
- Integracion en aplicaciones de escritorio o edge: la licencia Apache 2.0 y el formato GGUF facilitan su inclusion en herramientas locales de consulta juridica sin dependencia de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---:|
| Val BPB | 0.6375 |
| Turkish Fertility (tok/100ch) | 32.35 |
| 649 Non-OSYM Overall (%) | 55.27 |
| Enes Bilgi 100 (%) | 74.00 |
| Enes Vaka 100 (%) | 60.00 |
| Ticari Legal-NLI 150 (%) | 75.33 |
| MMLU Hukuk 227 (%) | 61.67 |
| HMK 72 No-RAG (%) | 5.35 |
| HMK 72 Hybrid RAG v5 (%) | 24.99 |
| TRLawBench 97 OSYM (%) | 22.68 |
| OpenQA No-RAG (%) | 69.23 |
| OpenQA Hybrid RAG v5 (%) | 81.30 |
| Master Strat200 No-RAG (%) | 69.81 |
| Master Strat200 Hybrid RAG v5 (%) | 74.83 |
| Adversarial Catch Rate RAG (%) | 87.50 |
| Fabricated Cases (total) | 12 |

No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1.88 mil millones de parametros, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo con 4-6 GB de VRAM; Q8_0 requiere aproximadamente 2-3 GB adicionales. El repo completo ocupa 4.7 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias pero pueden usarse.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060/4070/4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-Turkish-Legal-v1-GGUF | ~1.88 B | No disponible | Legal turco | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-2B (base) | ~1.88 B | No disponible | Generalista | Apache 2.0 | Safetensors |
| sinanelms/Qwen3.5-2B-Turkish-Legal-v1 | ~1.88 B | No disponible | Legal turco | Apache 2.0 | Safetensors |

No se dispone de datos comparativos de rendimiento frente a modelos legales turcos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco (`tr`); su rendimiento en otros idiomas no esta documentado y previsiblemente sera limitado.
- Riesgo de alucinacion juridica: la model card reporta 12 casos fabricados en evaluacion, por lo que las citas normativas deben verificarse siempre.
- El rendimiento en tareas de derecho sustantivo sin recuperacion es bajo: HMK 72 No-RAG obtiene 5.35 % frente a 24.99 % con RAG hibrido, lo que desaconseja su uso aislado sin contexto recuperado.
- TRLawBench 97 OSYM obtiene 22.68 %, lo que indica limitaciones en benchmarks legales estandarizados.
- El contexto maximo no esta documentado; no debe asumirse una ventana larga.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el uso en produccion juridica requiere supervision humana por el riesgo de errores.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus legal turco puede reflejar sesgos del dataset de origen.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF
- Modelo original (safetensors): https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
