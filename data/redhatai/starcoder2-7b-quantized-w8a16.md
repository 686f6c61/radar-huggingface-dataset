# RedHatAI/starcoder2-7b-quantized.w8a16

## Resumen

starcoder2-7b-quantized.w8a16 es una version cuantizada a INT8 del modelo StarCoder2-7B desarrollado originalmente por BigCode (colaboracion entre Hugging Face y ServiceNow). La cuantizacion la llevo a cabo Neural Magic (el repositorio se aloja ahora bajo la organizacion RedHatAI) y reduce el peso de los parametros de 16 a 8 bits, lo que disminuye aproximadamente un 50% el tamano en disco y los requisitos de memoria GPU. El modelo conserva la arquitectura StarCoder2 con 7.400 millones de parametros y esta especializado en generacion de codigo.

La relevancia de esta variante radica en que mantiene practicamente intacta la capacidad de generacion de codigo del modelo original (34,6 frente a 34,9 en HumanEval pass@1) mientras reduce a la mitad la huella de memoria, lo que facilita su despliegue en infraestructura mas modesta. Esta pensado tanto para uso comercial como de investigacion, aunque no es un modelo de instrucciones: no responde bien a comandos conversacionales y esta disenado para autocompletar codigo a partir de contexto.

La cuantizacion se aplico unicamente a los pesos de los operadores lineales de los bloques transformer mediante cuantizacion simetrica per-channel con el algoritmo GPTQ, dejando la capa lm_head sin cuantizar. El resultado es un checkpoint compatible con transformers y con el motor de inferencia vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarCoder2 (transformer decoder-only) |
| Parametros totales | 7.400.416.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el proceso de calibracion uso secuencias de 8.192 tokens) |
| Tipos de cuantizacion | INT8 (W8A16, pesos a 8 bits, activaciones a 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es StarCoder2-7B, un transformer decoder-only especializado en codigo. Esta version cuantizada no reentrena el modelo: parte de los pesos de bigcode/starcoder2-7b y aplica cuantizacion GPTQ sobre las capas lineales de los bloques transformer. Se usa cuantizacion simetrica per-channel, en la que un factor de escala lineal por dimension de salida mapea las representaciones INT8 y de coma flotante. La capa lm_head queda excluida de la cuantizacion.

El proceso de calibracion empleo el algoritmo GPTQ con un factor de damping del 1% y 256 secuencias de 8.192 tokens generados de forma aleatoria. La herramienta utilizada fue la libreria llm-compressor (del proyecto vLLM). El modelo base fue entrenado originalmente sobre el dataset bigcode/the-stack-v2-train. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens de entrenamiento del modelo original ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion y autocompletado de codigo en multiples lenguajes de programacion (el modelo base StarCoder2 esta entrenado sobre The Stack v2).
- Relleno de codigo (fill-in-the-middle) segun las capacidades del modelo base StarCoder2.
- Generacion de texto tecnico y continuacion de contexto de codigo.
- No es un modelo de instrucciones: no responde bien a comandos directos del tipo "escribe una funcion que...".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado para ello.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo esta disenado para continuar fragmentos de codigo a partir de contexto, por lo que encaja en asistentes de edicion que sugieren la siguiente linea o bloque.
- Generacion de codigo en pipelines de CI/CD: puede emplearse para generar borradores de tests o stubs de funciones dentro de flujos automatizados, con la ventaja de que su version INT8 reduce el coste de memoria en los runners.
- Relleno de huecos en plantillas de codigo (fill-in-the-middle): util para generar el cuerpo de funciones a partir de firma y contexto, segun las capacidades del modelo base.
- Migracion y traduccion de fragmentos de codigo entre lenguajes: al estar entrenado sobre un corpus amplio de codigo, puede generar equivalentes en otro lenguaje a partir de un contexto dado.
- Despliegue en hardware con VRAM limitada: al ocupar aproximadamente la mitad que el modelo en FP16, permite servir generacion de codigo en GPUs de gama consumer o en instancias mas pequenas.
- Servicio de inferencia compatible con OpenAI a traves de vLLM: adecuado para exponer un endpoint de generacion de codigo en una plataforma interna.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar la perdida de calidad al cuantizar modelos de codigo a INT8, dado que el autor publica la comparacion con el modelo original.

## Benchmarks y rendimiento

| Benchmark | starcoder2-7b (FP16) | starcoder2-7b-quantized.w8a16 | Recuperacion |
|---|---|---|---|
| HumanEval pass@1 | 34,9 | 34,6 | 99,1% |
| HumanEval pass@10 | 50,7 | 50,4 | 99,4% |
| HumanEval+ pass@1 | 30,0 | 29,8 | 99,3% |
| HumanEval+ pass@10 | 43,0 | 43,6 | 101,4% |

Los datos proceden de la model card del autor (resultados declarados, no verificados de forma independiente). La evaluacion se realizo con el fork de evalplus de Neural Magic sobre el motor vLLM, con temperatura 0,2 y 50 muestras por problema.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a INT8, los pesos ocupan aproximadamente la mitad que en FP16, en torno a 7,4 GB solo para pesos; con overhead de activaciones y cache KV conviene prever un margen adicional.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; tambien valido en GPUs de menor capacidad para uso individual.
- Cabe en GPU consumer: si, en tarjetas con 12-16 GB de VRAM o mas (por ejemplo RTX 4090, RTX 4080), teniendo en cuenta que la longitud de contexto efectiva afecta al consumo de cache KV.
- Opciones de despliegue: vLLM (soporte nativo documentado en la model card, incluido serving compatible con OpenAI); el formato compressed-tensors es compatible con el ecosistema vLLM. Otros backends no se detallan en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starcoder2-7b-quantized.w8a16 (este) | 7,4 B | no disponible | 34,6 | bigcode-openrail-m | Hugging Face (RedHatAI) |
| bigcode/starcoder2-7b (FP16) | 7,4 B | no disponible | 34,9 | bigcode-openrail-m | Hugging Face (BigCode) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion proporcionada es frente al modelo base sin cuantizar. No se dispone de datos de otros modelos comparables en la informacion facilitada.

## Limitaciones y advertencias

- No es un modelo de instrucciones: las peticiones en lenguaje natural del tipo "escribe una funcion que..." no funcionan bien; hay que proporcionar contexto de codigo.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, imports erroneos o logica incorrecta que compile pero falle.
- La cuantizacion introduce una perdida minima pero real de calidad (recuperacion entre el 99,1% y el 101,4% segun benchmark); conviene validar en el dominio concreto de uso.
- Sesgos conocidos: no se detallan en la informacion proporcionada; el modelo base puede reflejar sesgos presentes en el corpus de codigo de The Stack v2.
- Idiomas soportados: no disponible; el modelo esta orientado a codigo, no a lenguaje natural multilingue.
- Longitud de contexto: no disponible en la informacion proporcionada; la calibracion uso 8.192 tokens, pero no se confirma el maximo soportado.
- Restricciones de licencia: bigcode-openrail-m impone condiciones de uso (incluida la aceptacion de terminos y posibles restricciones de uso comercial segun el texto de la licencia); revisar antes de desplegar en produccion.
- Uso fuera de alcance: cualquier uso que vulnere leyes o normativas aplicables, incluidas las de cumplimiento comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-7b-quantized.w8a16
- Modelo base: https://huggingface.co/bigcode/starcoder2-7b
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Paper HumanEval: https://arxiv.org/abs/2107.03374
- Paper HumanEval+: https://arxiv.org/abs/2305.01210
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion vLLM: https://docs.vllm.ai/en/latest/
- Fork de evalplus de Neural Magic: https://github.com/neuralmagic/evalplus
- Big Code Models Leaderboard: https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard
