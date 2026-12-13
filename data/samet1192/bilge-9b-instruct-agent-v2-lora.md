# samet1192/Bilge-9B-Instruct-Agent-v2-LoRA

## Resumen

Bilge-9B-Instruct-Agent-v2 es un adaptador LoRA de instruccion y agentes en turco construido sobre el modelo base BILGEM-AI/Bilge-9B-base, una arquitectura de la familia Qwen3 con aproximadamente 9.000 millones de parametros. Lo desarrolla el usuario samet1192 y se distribuye bajo licencia Apache 2.0. El modelo aborda un problema concreto: la escasez de asistentes open source con calidad real en turco para conversacion, razonamiento paso a paso, generacion de codigo Python, Text-to-SQL y llamada a funciones.

El entrenamiento sigue un curriculo de tres fases (SFT con PEFT/LoRA) que va desde conversacion limpia en turco hasta razonamiento con etiquetas think, Python, SQL y matices linguisticos, para terminar en agentes con busqueda web y tool calling. En total se emplean unos 60.000 ejemplos de entrenamiento repartidos en 3.764 pasos de optimizacion, con una perdida de evaluacion final de 0,5435 en la tercera fase.

Es relevante porque combina razonamiento explicito, codigo, SQL y function calling en un unico adaptador afinado especificamente para turco, un idioma poco cubierto por los modelos generalistas. Se publica junto a versiones fusionadas en BF16 y GGUF/Ollama, lo que facilita su despliegue tanto en servidores como en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (modelo base Bilge-9B-base), adaptador LoRA sobre PEFT |
| Parametros totales | No disponible (modelo base de aproximadamente 9.000 millones; el adaptador LoRA ocupa 0,8 GB en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en el repositorio asociado (incluye Q4_K_M); el adaptador se distribuye en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); versiones fusionadas BF16 y GGUF en repositorios asociados |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (libreria PEFT) sobre BILGEM-AI/Bilge-9B-base, un transformer decoder-only de la familia Qwen3 con unos 9.000 millones de parametros. El entrenamiento se organizo en tres fases curriculares con supervision (SFT). La fase 1 (conversacion limpia en turco) uso 24.400 ejemplos, 1.525 pasos y redujo la perdida de entrenamiento de 1,5127 a 1,3696, con una mejor perdida de evaluacion de 1,3015 en 34,91 minutos. La fase 2 (razonamiento CoT con etiquetas think, Python, SQL y matices del turco) uso 26.056 ejemplos, 1.629 pasos, con perdida de 1,0723 a 0,6748 y evaluacion de 0,7052 en 39,15 minutos. La fase 3 (agentes, busqueda web y tool calling) uso 9.746 ejemplos, 610 pasos, con perdida de 0,9 a 0,7209 y evaluacion de 0,5435 en 18,4 minutos.

Los datos provienen de ocho conjuntos publicos en turco, entre ellos Turkce-Atlas-Instruct (21.500 ejemplos, usado tambien como replay en las fases 2 y 3), Marul-SFT-TR (10.000), Turkish-CoT-Instruct-Dataset (7.036), turkish-math-reasoning (7.000), dos conjuntos de Python en turco (3.000 cada uno), synthetic-text-to-sql-tr (5.000) y turkish-function-calling-20k (4.500). Una innovacion practica documentada por el autor es la regla de inferencia: los logits del modelo base estan en una escala positiva en torno a +200, por lo que repetition_penalty debe fijarse siempre en 1.0 (el valor por defecto de Ollama, 1.1, rompe el token de parada). Para controlar repeticiones se recomienda presence_penalty = 0,15 y frequency_penalty = 0,10, y ejecutar lm_head en float32 durante la inferencia en BF16 con transformers.

## Capacidades

- Generacion de texto conversacional en turco con seguimiento de instrucciones multi-turno.
- Razonamiento paso a paso explicito mediante etiquetas think (chain of thought en turco).
- Razonamiento matematico en turco, entrenado con un conjunto especifico de problemas.
- Generacion de codigo Python a partir de instrucciones en turco, incluyendo explicacion de algoritmos.
- Generacion de consultas SQL a partir de lenguaje natural en turco (Text-to-SQL).
- Tool calling / function calling en turco, con un conjunto dedicado de 4.500 ejemplos.
- Comportamiento de agente con busqueda web y razonamiento multi-paso.
- Capacidades multilingues limitadas: el unico idioma declarado es el turco.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno y mantiene el registro formal del turco gracias al entrenamiento de la fase 1 sobre datos de dialogo limpios.
- Asistente de programacion en turco: traduce instrucciones en lenguaje natural a codigo Python y explica algoritmos, adecuado para equipos que trabajan en turco y quieren evitar la barrera del ingles.
- Generacion de consultas SQL para analitica: convierte preguntas de negocio en turco en consultas SQL sobre esquemas relacionales, util para herramientas de BI internas.
- Agentes con busqueda web: la fase 3 entrena el formato de tool calling y la orquestacion de llamadas, lo que permite integrarlo en pipelines de agentes que consultan APIs o motores de busqueda.
- Tutoria educativa en matematicas: el modo de razonamiento con etiquetas think permite mostrar el desarrollo paso a paso de problemas, apropiado para plataformas de aprendizaje en turco.
- Automatizacion de soporte tecnico interno: con function calling puede invocar herramientas de ticketing o consulta de estado sin intermediacion humana.
- Despliegue local en Ollama: la version GGUF Q4_K_M permite ejecutar el modelo en equipos de consumo para prototipos y pruebas de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y evaluacion por fase (fase 1: eval 1,3015; fase 2: eval 0,7052; fase 3: eval 0,5435), que no son comparables con metricas estandar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de aproximadamente 9.000 millones de parametros, en BF16 se requieren del orden de 18 GB y en cuantizacion Q4_K_M del orden de 6-7 GB, aunque estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: la version GGUF Q4_K_M esta pensada para ejecucion local con Ollama, lo que sugiere viabilidad en GPUs de consumo con VRAM suficiente, sin cifras confirmadas.
- Opciones de despliegue: transformers con PEFT (adaptador LoRA), Ollama y llama.cpp mediante el repositorio GGUF (comando documentado: ollama run hf.co/samet1192/Bilge-9B-Instruct-Agent-v2-GGUF:Q4_K_M). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bilge-9B-Instruct-Agent-v2 | Aprox. 9.000 M | No disponible | Turco | Apache 2.0 | Ajuste LoRA con curriculo de 3 fases, tool calling y CoT en turco |
| BILGEM-AI/Bilge-9B-base | Aprox. 9.000 M | No disponible | No disponible | No disponible | Modelo base sin ajuste de instrucciones; punto de partida de este adaptador |
| Modelos Qwen3 de tamano similar | Aprox. 8.000-9.000 M | No disponible | Multilingue | No disponible | Familia de origen; mayor cobertura idiomatica pero sin especializacion en turco |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El unico idioma soportado es el turco; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de 9.000 millones ajustados con SFT, sin datos de evaluacion que lo cuantifiquen.
- Sesgos conocidos: no documentados por el autor; los sesgos de los conjuntos de datos de origen pueden propagarse.
- Restriccion critica de inferencia: repetition_penalty debe permanecer en 1.0; valores superiores (como el 1.1 por defecto de Ollama) rompen el token de parada y provocan generaciones degeneradas.
- En transformers con BF16 se recomienda ejecutar lm_head en float32 para evitar inestabilidad numerica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Bilge-9B-base debe verificarse por separado para confirmar compatibilidad.
- Es un adaptador LoRA: requiere cargar el modelo base o usar las versiones fusionadas publicadas.
- No hay informacion sobre longitud de contexto efectiva, lo que limita la planificacion de casos de uso con documentos largos.
- Sin resultados de benchmarks publicados, la calidad en produccion no puede validarse de forma objetiva.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/samet1192/Bilge-9B-Instruct-Agent-v2-LoRA
- Version fusionada BF16: https://huggingface.co/samet1192/Bilge-9B-Instruct-Agent-v2
- Version GGUF y Ollama: https://huggingface.co/samet1192/Bilge-9B-Instruct-Agent-v2-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-math-reasoning: https://huggingface.co/datasets/Uunan/turkish-math-reasoning
- Dataset Turkish-Python-instruction: https://huggingface.co/datasets/bysismo/Turkish-Python-instruction
- Dataset Instruct-Python-Code-Turkish: https://huggingface.co/datasets/erythropygia/Instruct-Python-Code-Turkish
- Dataset synthetic-text-to-sql-tr: https://huggingface.co/datasets/Cognipeer/synthetic-text-to-sql-tr
- Dataset turkish-function-calling-20k: https://huggingface.co/datasets/atasoglu/turkish-function-calling-20k
