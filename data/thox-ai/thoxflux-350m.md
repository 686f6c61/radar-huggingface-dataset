# Thox-ai/ThoxFlux-350M

## Resumen

ThoxFlux-350M es un ajuste fino mediante LoRA (rango 32) sobre el modelo base LiquidAI/LFM2.5-350M, desarrollado por Thox-ai (THOX.ai) y orientado a despliegue en dispositivo (on-device) para el segmento que el autor denomina ThoxClip. El modelo parte de una arquitectura LFM2 de Liquid AI con aproximadamente 354 millones de parametros y se distribuye tanto en safetensors como en GGUF Q4_K_M, con soporte para llama.cpp y Ollama.

El ajuste se realizo sobre un corpus propio de THOX de 982 ejemplos que combina conversacion, uso de herramientas y factualidad, y los pesos resultantes se fusionaron en los pesos base. El modelo se presenta como asistente local-first para entornos con recursos limitados, con un enfasis explicito en que requiere anclaje (grounding) externo para datos factuales: el autor advierte que los pesos por si solos no son una fuente fiable de hechos sobre THOX.

Su relevancia actual es acotada pero concreta: ocupa el nicho de modelos de menos de 400M de parametros ejecutables en CPU y GPU de consumo, con un GGUF de solo 229 MB. Los resultados publicados por el autor son modestos (GSM8K 9,3%, MATH niveles 1-4 6,7%, ARC-Challenge 40,7%) y deben interpretarse como una linea base de un modelo pequeno con ajuste ligero, no como un modelo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), q4 (Ollama); safetensors en precision completa |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0); no es Apache-2.0; restringe uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | safetensors (709 MB), GGUF Q4_K_M (229 MB), Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM2.5-350M, un transformer de la familia LFM2 de Liquid AI con 354 millones de parametros. Sobre esos pesos se aplico un ajuste fino con LoRA de rango 32 utilizando un corpus propio de THOX de 982 ejemplos que cubre conversacion, uso de herramientas y factualidad. Posteriormente, el adaptador se fusiono en los pesos base, de modo que el repositorio contiene los pesos completos y el tokenizador, no un adaptador separado.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales del ajuste mas alla del propio LoRA y la fusion de pesos. El autor indica que el modelo se evaluo con las etiquetas think activadas en la evaluacion estandar de THOX, y que las cifras publicadas corresponden a una unica ejecucion del 13 de diciembre de 2026 con 150 elementos por conjunto.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas breves (mediana de 47 tokens en GSM8K, 36 en MATH y 7 en ARC-Challenge).
- Razonamiento aritmetico y matematico basico, con rendimiento bajo medido (GSM8K 9,3%, MATH niveles 1-4 6,7%).
- Uso de herramientas (tool calling): realiza llamadas nativas en el 35,6% de los 146 prompts de evaluacion, con coincidencia exacta del 8,2%.
- Abtencion ante herramientas no aplicables: 100% de acierto al no invocar ninguna herramienta cuando ninguna encaja en los 100 casos de prueba.
- Modo de razonamiento con etiquetas think, segun la evaluacion del autor con thinking activado.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se documentan capacidades de vision, audio ni agentes multi-paso complejos.

## Casos de uso

- Asistente local en dispositivos de gama baja: el GGUF Q4_K_M de 229 MB permite ejecutar el modelo en CPU o GPU integrada sin conexion, adecuado para asistentes embebidos en el segmento ThoxClip con grounding de datos en la capa de servicio.
- Clasificacion y respuestas cortas de formato fijo: la mediana de 7 tokens en ARC-Challenge sugiere utilidad en tareas de respuesta breve y seleccion multiple donde se prioriza latencia y coste.
- Enrutamiento de llamadas a herramientas: con un 100% de abtencion cuando ninguna herramienta aplica, puede usarse como primera capa para decidir si se invoca una funcion externa, aceptando la baja tasa de coincidencia exacta (8,2%) en la llamada.
- Prototipado rapido de pipelines de function calling: sirve para validar plantillas de chat, esquemas de herramientas y flujos de Ollama antes de migrar a modelos mayores, gracias a su tamano minimo y a la integracion con llama.cpp.
- Filtrado y preprocesado en el borde: generar etiquetas, resumenes muy breves o reformulaciones en el dispositivo, reduciendo el trafico hacia servidores centrales en arquitecturas local-first.
- Educacion y demostraciones de ajuste fino: el repositorio incluye `training_summary.json` y un Modelfile, lo que lo hace util como ejemplo reproducible de LoRA fusionado sobre un modelo LFM2 pequeno.
- Evaluacion de tecnicas de grounding: al requerir anclaje externo para hechos, es un banco de pruebas para medir como un modelo de 350M se apoya en contexto inyectado frente a conocimiento parametrico.

## Benchmarks y rendimiento

Evaluacion estandar de THOX, una ejecucion del 13 de diciembre de 2026, 150 elementos por conjunto, Ollama 0.40.22, thinking activado, semilla por elemento. El autor no evaluo el modelo base, por lo que no hay columna comparativa.

| Prueba | Base | ThoxFlux-350M |
|---|---|---|
| GSM8K (exactitud) | no medido | 9,3% |
| MATH niveles 1-4 (exactitud) | no medido | 6,7% |
| ARC-Challenge (exactitud) | no medido | 40,7% |
| Tool calls: llamada nativa realizada | no medido | 35,6% |
| Tool calls: coincidencia exacta | no medido | 8,2% |
| Sin llamada cuando ninguna herramienta encaja | no medido | 100,0% |
| GSM8K: mediana de tokens de respuesta | no medido | 47 |
| MATH: mediana de tokens de respuesta | no medido | 36 |
| ARC: mediana de tokens de respuesta | no medido | 7 |

El autor advierte que con 150 elementos el margen es de mas/menos 4 puntos (y mas/menos 7 con 50 elementos) en un unico PC, por lo que cifras cercanas deben tratarse como empates. Tambien se publica un resultado de puerta de factualidad GATE49 de 20/49 en conjunto de desarrollo, con media 2,49/5 y 18 fallos graves.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (archivo de 229 MB); en torno a 1-1,5 GB en safetensors a precision completa (archivo de 709 MB).
- GPU recomendadas: cualquier GPU de consumo con 2 GB o mas de memoria; tambien ejecutable en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3050 en adelante) y en GPUs integradas.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxflux-350m`), llama.cpp con el GGUF Q4_K_M, y carga directa de safetensors con las librerias compatibles con LFM2.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tamano del modelo y la mediana de tokens de respuesta (7-47) sugieren latencias bajas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxFlux-350M | 354M | no disponible | LFM Open License v1.0 | Hugging Face, Ollama | Ajuste LoRA sobre LFM2.5-350M; solo ingles; evaluacion propia con GSM8K 9,3% |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base sin ajuste; el autor no lo evaluo con su suite |
| Otros modelos de menos de 500M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se han publicado en la informacion disponible resultados de benchmarks de modelos alternativos de la misma categoria que permitan una comparacion directa y verificable.

## Limitaciones y advertencias

- Rendimiento muy bajo en razonamiento matematico (GSM8K 9,3%, MATH 6,7%) y en coincidencia exacta de llamadas a herramientas (8,2%): no es adecuado para tareas que exijan precision aritmetica o de esquemas.
- El autor declara explicitamente que los pesos por si solos no son una fuente fiable de hechos sobre THOX y que el despliegue requiere grounding en la capa de servicio; riesgo alto de alucinacion en consultas factuales.
- Resultado de la puerta de factualidad GATE49 de 20/49 con 18 fallos graves en el conjunto de desarrollo.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia LFM Open License v1.0: no es Apache-2.0 y restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue comercial.
- Evaluacion limitada: 150 elementos por conjunto, una sola ejecucion en un unico PC, sin evaluacion del modelo base, por lo que los margenes de error son amplios y los resultados no son directamente comparables con los de otros modelos.
- Modelo con muy pocas descargas (529) y escasa validacion externa; tratarlo como experimental.
- El ajuste se realizo sobre solo 982 ejemplos, lo que limita la generalizacion fuera de los dominios cubiertos por ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxFlux-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Repositorio de Ollama: `ollama run Thox-ai/thoxflux-350m`
- Licencia LFM Open License v1.0: incluida en el archivo LICENSE del repositorio
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
