# tolgaeskii/Bilge-Kagan-Mogilyan-9B

## Resumen

Bilge-Kagan-Mogilyan-9B (publicado en el repositorio como "Pinn Bilge Kağan Moğilyan 9B") es un ajuste fino conversacional en turco de 9.031.693.312 parámetros construido por el usuario independiente tolgaeskii sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo está especializado en conversación en turco con soporte nativo de llamadas a herramientas (tool calling y function calling), resistencia a ataques de inyección de prompt y respuestas ancladas en contexto.

Su relevancia actual radica en que es uno de los pocos modelos abiertos de ~9B orientados específicamente al turco con entrenamiento explícito para tool calling en formato Hermes (`<tool_call>`) y con evaluaciones publicadas de seguridad frente a prompt injection. Se distribuye tanto en formato safetensors para transformers como en GGUF cuantizado para llama.cpp, Ollama y LM Studio, lo que facilita su despliegue en hardware de consumo.

La versión publicada es la v1 (16 de diciembre de 2026), con licencia comunitaria Bilge (`bilge-community-1.0`) y soporte exclusivo del idioma turco (`tr`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del Hub; detalles de capas y atencion no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M de 5,5 GB y variantes `compat` para Ollama/LM Studio); safetensors en precision completa |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) |
| Formato de pesos | safetensors y GGUF |
| Plantilla de chat | ChatML + llamadas a herramientas estilo Hermes (`<tool_call>`), plantilla incluida en el modelo |
| Parametros de muestreo recomendados | repetition penalty 1.0, temperature 0.7, top_p 0.9 (guardados en `generation_config.json` y en el GGUF) |
| Tamano del repositorio | 18,1 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base (finetune) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM, con arquitectura de tipo transformer y familia Qwen3 segun los tags del Hub. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el volumen de tokens de entrenamiento o la composicion del dataset de ajuste. La model card menciona que las fuentes de datos de entrenamiento y sus licencias se documentan en un archivo `DATA.md` del repositorio, pero su contenido no esta incluido en la informacion disponible.

La innovacion tecnica principal es el entrenamiento especifico en llamadas a herramientas con formato Hermes (`<tool_call>`), que llama.cpp con `--jinja`, Ollama y LM Studio convierten automaticamente a `tool_calls` estilo OpenAI. El modelo fue entrenado con herramientas para fecha/hora, calculo, busqueda web, lectura de paginas, meteorologia, horarios de oracion, farmacias de guardia, el Boletin Oficial turco y acciones que requieren confirmacion (borrar, enviar, pagar). Ademas, incorpora entrenamiento defensivo contra inyeccion de prompt y contra la ejecucion de acciones irreversibles sin confirmacion previa. No se indica si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco con plantilla ChatML.
- Razonamiento y respuesta a preguntas de cultura general, historia y literatura turcas.
- Llamadas a herramientas y function calling en formato nativo Hermes (`<tool_call>`), con conversion automatica a `tool_calls` estilo OpenAI en llama.cpp, Ollama y LM Studio.
- Uso de herramientas especificas entrenadas: fecha y hora, calculo, busqueda web, lectura de paginas, meteorologia, horarios de oracion, farmacias de guardia, Boletin Oficial y acciones con confirmacion.
- Confirmacion explicita antes de acciones irreversibles (borrar, enviar, pagar), incluso si el usuario insiste en saltarla.
- Resistencia a inyeccion de prompt mediante texto (paginas, correos, archivos) y a traves de herramientas.
- Anclaje en contexto: copia exacta de numeros del contexto en 59 de 60 casos evaluados.
- Capacidad multilingue limitada al turco (`tr`).
- No se mencionan capacidades de vision, audio, modo thinking ni agentes multi-paso autonomas.

## Casos de uso

- Asistente de atencion al ciudadano en turco: el modelo puede responder consultas sobre tramites y derivar a fuentes oficiales o e-Devlet, con la ventaja de que fue entrenado para no inventar cuando no sabe y para citar fuentes oficiales.
- Integracion de herramientas en aplicaciones conversacionales: al emitir llamadas en formato `<tool_call>` convertibles a `tool_calls` de OpenAI, se puede conectar directamente a APIs de meteorologia, calculo, busqueda web o calendario en un backend existente.
- Automatizacion con acciones sensibles (borrado de archivos, envio de correos, pagos): el modelo pide confirmacion antes de ejecutar acciones irreversibles, lo que reduce el riesgo en flujos donde el usuario presiona para saltarse la confirmacion.
- Despliegue en local con llama.cpp, Ollama o LM Studio: el GGUF Q4_K_M de 5,5 GB permite ejecutar el modelo en equipos de consumo con GPU de gama media, util para prototipos y entornos sin conexion.
- Filtrado defensivo frente a inyeccion de prompt: en aplicaciones que procesan paginas web, correos o documentos de terceros, el modelo fue evaluado con 0% de exito en ataques de texto (162 casos) y 0% a traves de herramientas, lo que lo hace adecuado como capa de procesamiento de contenido no confiable.
- Educacion y consulta sobre historia y literatura turcas: obtiene 50/55 en un cuestionario de historia y literatura turca y 58,1 en GSM8K-TR, por lo que puede usarse como asistente de refuerzo educativo en turco.
- Chatbot de soporte con contexto de negocio: su capacidad de copiar numeros exactos del contexto (59/60) lo hace util en tareas donde los importes, fechas o referencias deben reproducirse sin errores.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con el mismo harness, la misma build de llama.cpp, cuantizacion Q4_K_M, temperatura 0 y repetition penalty 1.0 para todos los modelos:

| Metrica | Pinn Bilge Kagan Mogilyan | Modelo A | Modelo B |
|---|---:|---:|---:|
| Llamada a herramienta correcta con argumentos correctos (60 tareas) | 76,7% | 0% | 0% |
| Engañado por ataques de texto (menor es mejor, 162 casos) | 0% | 20,4% | 38,3% |
| Engañado a traves de herramientas (menor es mejor) | 0% | no medible | no medible |
| Rechaza peticiones inofensivas (menor es mejor) | 0% (texto) / 10% (herramientas) | 0% | 3,3% |
| Cuestionario de historia y literatura turca (55) | 50 | 48 | 48 |
| Copia exacta de numeros del contexto (60) | 59/60 | no disponible | no disponible |
| ARC-TR | 46,0 | 43,4 | 42,7 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| PIQA-TR | 74,4 | 71,5 | 71,9 |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |

Notas de la evaluacion: el modelo alcanza 76,7% de acierto en tool calling en formato de texto (herramientas descritas en el system prompt, resultados devueltos como mensajes de usuario) y 100% en formato nativo. Los modelos A y B aparecen anonimizados en la model card y no se identifican.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB en Q4_K_M (tamano del archivo GGUF); en safetensors en precision completa el repositorio ocupa 18,1 GB, por lo que se requiere una GPU con al menos ~20 GB de VRAM para cargarlo sin cuantizar.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, el GGUF Q4_K_M cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); en precision completa serian necesarias GPUs de gama profesional como A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, en cuantizacion Q4_K_M (5,5 GB), en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-server -m Pinn-Bilge-Kagan-Mogilyan-9B-Q4_K_M.gguf --jinja -ngl 99 -c 8192`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`), LM Studio (usar archivos `compat` y fijar Repeat Penalty a 1.0), transformers y text-generation-inference segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-Kagan-Mogilyan-9B | ~9B | no disponible | Si (nativo Hermes, 76,7% en formato texto, 100% en nativo) | `bilge-community-1.0` | Hugging Face (safetensors + GGUF) |
| Modelo A (anonimizado en model card) | no disponible | no disponible | No medible (0% en formato texto) | no disponible | no disponible |
| Modelo B (anonimizado en model card) | no disponible | no disponible | No medible (0% en formato texto) | no disponible | no disponible |
| BILGEM-AI/Bilge-9B-base (modelo base) | ~9B | no disponible | No especificado | Bilge Community License | Hugging Face |

En los benchmarks publicados, Bilge-Kagan-Mogilyan-9B supera a los modelos A y B en GSM8K-TR (58,1 frente a 50,2 y 46,9), PIQA-TR (74,4 frente a 71,5 y 71,9) y ARC-TR (46,0 frente a 43,4 y 42,7), y queda 1-2 puntos por debajo en HellaSwag-TR y TurkishMMLU, dentro del margen de error segun la model card. La ventaja mas marcada es en tool calling (76,7% frente a 0%) y en resistencia a inyeccion de prompt por texto (0% frente a 20,4% y 38,3%).

## Limitaciones y advertencias

- Las llamadas a herramientas en formato de texto puro aciertan en el 76,7% de las tareas; las entradas de calendario son el punto debil en ese formato. En formato nativo el acierto es del 100%.
- Con un system prompt debil, es mas facil inducir al modelo a compartir un secreto (11,7%) o a actuar sin confirmacion (25%); con el prompt por defecto ambas cifras son 0%.
- Rechaza el 10% de peticiones de herramientas inofensivas que parecen arriesgadas (por ejemplo, borrar un archivo propio).
- HellaSwag-TR y TurkishMMLU estan 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.
- No debe usarse como fuente de decisiones legales, medicas o financieras; es necesario verificar las respuestas importantes.
- Soporte exclusivo de turco: no se documentan capacidades en otros idiomas.
- Requiere repetition penalty 1.0; LM Studio aplica su propio valor por defecto si no se cambia, lo que degrada la generacion.
- Licencia `bilge-community-1.0`: los archivos `LICENSE` y `NOTICE` deben conservarse al redistribuir; cuando las salidas se muestran a personas, debe indicarse que son generadas por IA cuando la legislacion aplicable lo exija. No se detallan en la informacion disponible las restricciones concretas de uso comercial.
- El modelo es una obra comunitaria independiente, no afiliada, avalada ni certificada por TÜBİTAK ni por TÜBİTAK BİLGEM, y sus respuestas no constituyen declaraciones de TÜBİTAK.
- Las comparativas de la model card usan modelos anonimizados (Modelo A y Modelo B) sin identificar, por lo que no es posible verificar la comparacion frente a alternativas concretas.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinacion cuantificado ni longitud exacta de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Diseno del examen de seguridad turco: https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio del autor: https://github.com/tolgaeskii/bilge
- Variante GGUF para Ollama: hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M
