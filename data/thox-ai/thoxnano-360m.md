# Thox-ai/ThoxNano-360M

## Resumen

ThoxNano-360M es un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM-360M, desarrollado por Thox-ai (THOX.ai) para su uso como asistente en dispositivo (on-device) dentro de la gama "ThoxClip". Se trata de un LoRA de rango 32 entrenado sobre un corpus propio de 982 ejemplos de chat, uso de herramientas y factualidad, posteriormente fusionado en los pesos base. El modelo resultante conserva la arquitectura transformer decoder-only de SmolLM-360M, con aproximadamente 362 millones de parametros.

El modelo se distribuye en dos formatos: pesos completos en safetensors (724 MB) y una cuantizacion GGUF Q4_K_M (271 MB), ademas de una plantilla de chat propia y un Modelfile para Ollama. Su propuesta de valor es la ejecucion local en hardware muy limitado (edge, movil, dispositivos de gama baja) sin dependencia de la nube, alineado con la filosofia "local-first" del autor.

Es relevante ahora por su tamano minimo y su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales. No obstante, los resultados publicados por el propio autor en su evaluacion estandar son muy bajos (GSM8K 0,7%, MATH 3,3%, ARC-Challenge 14,7%, tool calling 0,0%), lo que lo situa como un modelo experimental de nicho mas que como una alternativa competitiva en razonamiento o uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM-360M) |
| Parametros totales | 361.821.120 (aprox. 362 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (271 MB); safetensors en precision completa (724 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M), Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de SmolLM-360M, un transformer decoder-only de 360 millones de parametros. Sobre esa base, THOX.ai aplico un ajuste fino mediante LoRA de rango 32 entrenado con un corpus propio de 982 ejemplos que combinan conversacion, uso de herramientas y factualidad. Posteriormente, los adaptadores LoRA se fusionaron en los pesos base, dando lugar a un modelo denso estandar sin adaptadores separados en inferencia.

No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo requiere "grounding" (apoyo externo de hechos) en las superficies desplegadas, ya que los pesos por si solos no son una fuente fiable de datos factuales. El repositorio incluye `training_summary.json`, aunque su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat propia (`chat_template.jinja`).
- Razonamiento aritmetico y matematico basico, con resultados muy limitados (GSM8K 0,7%, MATH niveles 1-4 3,3%).
- Respuesta a preguntas de conocimiento general tipo ARC-Challenge (14,7% de acierto).
- Capacidad de abstenerse cuando no hay herramienta adecuada: 93,0% de acierto en no invocar herramienta en 100 preguntas sin herramienta aplicable.
- Soporte de tool calling nativo segun la plantilla, aunque con 0,0% de llamadas exactas en la evaluacion del autor.
- Ejecucion local en dispositivo (on-device) mediante Ollama y llama.cpp.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente local embebido en dispositivos de gama baja: el modelo cabe en 271 MB en Q4_K_M, por lo que puede ejecutarse en moviles, Raspberry Pi o navegadores con llama.cpp, ofreciendo respuestas conversacionales sin conexion.
- Clasificacion y enrutado de intenciones simples: dada su capacidad de abstenerse cuando no procede una herramienta (93,0%), puede usarse como primer filtro en un pipeline de agentes para decidir si se requiere una llamada a herramienta, aunque no se recomienda para ejecutar la llamada.
- Prototipado rapido de interfaces conversacionales: su plantilla de chat y su Modelfile permiten desplegar un chatbot de demostracion con `ollama run` en minutos, util para validar UX antes de invertir en modelos mayores.
- Educacion y experimentacion: su tamano y licencia Apache-2.0 lo hacen adecuado para ensenar conceptos de fine-tuning, LoRA y cuantizacion en cursos y talleres.
- Generacion de texto corto y plantillas: con una mediana de 36-38 tokens por respuesta, encaja en tareas de completado breve, resumenes de una frase o respuestas de FAQ predefinidas.
- Entornos con requisitos estrictos de privacidad: al ejecutarse integramente en local, permite procesar texto sensible sin enviarlo a la nube, siempre que no se requiera precision factual alta.
- Pruebas de regresion de pipelines de evaluacion: sirve como modelo de referencia minima para validar arneses de evaluacion (GSM8K, ARC, tool calling) en entornos CI.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluacion estandar THOX (13 de diciembre de 2026, Ollama 0.40.22, 150 items por conjunto, sin modo thinking, semilla por item, prompt de sistema plano). El modelo base no fue evaluado.

| Test | Base | ThoxNano-360M |
|---|---|---|
| GSM8K accuracy | no medido | 0,7% |
| MATH niveles 1-4 accuracy | no medido | 3,3% |
| ARC-Challenge accuracy | no medido | 14,7% |
| Tool calls: llamada nativa realizada | no medido | 0,0% |
| Tool calls: coincidencia exacta | no medido | 0,0% |
| Sin llamada cuando no procede herramienta | no medido | 93,0% |
| GSM8K mediana de tokens de respuesta | no medido | 38 |
| MATH mediana de tokens de respuesta | no medido | 38 |
| ARC mediana de tokens de respuesta | no medido | 36 |

El autor advierte que los conjuntos son pequenos (margen de ±4 puntos a 150 items y ±7 a 50 items) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. Ademas, se reporta un resultado GATE49 de 23/49 en la puerta de factualidad THOX (conjunto de desarrollo, ponderado por abstencion), con media 2,959/5 y 11 fallos graves.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3-0,5 GB en Q4_K_M (271 MB de pesos mas overhead de contexto y runtime); alrededor de 1,5-2 GB en safetensors de precision completa.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090) e incluso en iGPU y dispositivos ARM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxnano-360m`), llama.cpp, y cualquier runtime compatible con GGUF. Tambien es posible cargar los safetensors con transformers.
- Latencia y throughput: no disponibles de forma oficial. Por tamano, se espera inferencia en tiempo real incluso en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxNano-360M | 362 M | no disponible | Apache-2.0 | safetensors, GGUF | Fine-tune de SmolLM-360M con corpus propio de 982 ejemplos; resultados de razonamiento y tool calling muy bajos |
| HuggingFaceTB/SmolLM-360M | 360 M | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base; no evaluado en la comparativa del autor |
| SmolLM2-360M | 360 M | no disponible | Apache-2.0 | safetensors, GGUF | Sucesor de SmolLM con mejoras de entrenamiento; referencia habitual en la categoria edge |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Alternativa de tamano similar con contexto largo y mejor soporte multilingue |

La comparacion directa de rendimiento no esta disponible, ya que el autor solo evaluo su modelo y no el base. Los datos de SmolLM2-360M y Qwen2.5-0.5B corresponden a sus model cards publicas y no se han medido con el mismo arnes THOX.

## Limitaciones y advertencias

- Rendimiento muy bajo en razonamiento matematico y conocimiento: GSM8K 0,7%, MATH 3,3%, ARC-Challenge 14,7%, segun la evaluacion del propio autor.
- Tool calling no funcional en la practica: 0,0% de llamadas nativas y 0,0% de coincidencia exacta en 146 prompts retenidos.
- Riesgo alto de alucinacion factual: la model card exige "grounding" externo y advierte que los pesos por si solos no son una fuente fiable de hechos.
- Solo soporta ingles; no se documentan otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones multi-turno largas.
- Entrenado con un corpus muy pequeno (982 ejemplos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al estilo del autor.
- Resultados medidos en un unico PC y con conjuntos pequenos (±4 a ±7 puntos de margen), por lo que la fiabilidad estadistica es limitada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- No dispone de modo thinking, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxNano-360M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-360M
- Ollama: https://ollama.com/Thox-ai/thoxnano-360m
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
