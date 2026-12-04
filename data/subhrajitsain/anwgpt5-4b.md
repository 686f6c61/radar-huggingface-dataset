# SubhrajitSain/anwgpt5-4b

## Resumen

Ava (identificador `anwgpt5-4b`) es un ajuste fino de tipo conversacional y de razonamiento construido sobre Qwen3-4B, desarrollado por Subhrajit Sain bajo el proyecto ANWGPT. Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de aproximadamente 2,50 GB, pensado para inferencia local en CPU o GPU mediante llama.cpp, Ollama, LM Studio o KoboldCpp. El modelo conserva la arquitectura y el tamano del base: 4.022.468.096 parametros (unos 4B), licencia Apache 2.0 y plantilla de chat ChatML.

La version publicada se etiqueta como MK2, una compilacion de prueba temprana destinada a validacion comunitaria antes de una futura MK3. No incorpora pesos en safetensors ni versiones sin cuantizar en el repositorio; el unico artefacto disponible es el GGUF de 4 bits. El modelo declara soporte de bloques de razonamiento mediante etiquetas think, aunque el propio autor advierte que en este checkpoint las trazas suelen ser breves y poco profundas.

Su relevancia practica es la de un asistente conversacional ligero y desplegable en hardware de consumo, con una persona definida ("Ava") y un system prompt recomendado. No obstante, al tratarse de un test build con solo 544 descargas y 2 likes en el momento de la consulta, no hay evidencia publica de benchmarks ni de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4 bits); unico archivo publicado |
| Idiomas soportados | Ingles (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-4B.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only de aproximadamente 4B parametros. No se documenta en la model card ningun cambio estructural respecto al base, ni se especifican el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se aplicaron tecnicas de RLHF, DPO o SFT supervisado. El autor tampoco detalla hiperparametros, regimen de entrenamiento ni el pipeline de cuantizacion mas alla de indicar que se genero con Unsloth y se empaqueto en GGUF.

La innovacion declarada es fundamentalmente de producto: una persona conversacional ("Ava") con un system prompt recomendado y soporte de razonamiento mediante etiquetas think sobre la plantilla ChatML. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas. La informacion sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento basico mediante bloques de etiquetas think (limitado en este checkpoint MK2, segun el autor).
- Soporte de un system prompt de persona ("Ava") para consistencia de estilo.
- Inferencia local compatible con llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama, LM Studio, Jan y KoboldCpp.
- Servidor local compatible con la API de OpenAI mediante `llama-server`.
- Capacidades de codigo y matematicas: no documentadas de forma especifica; el autor advierte de posibles fallos en casos limite de matematicas y codigo.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; las trazas de razonamiento son breves en MK2.
- Capacidades multilingues: solo se declara ingles.
- Vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionarse con Ollama o LM Studio en equipos sin GPU dedicada, gracias al archivo Q4_K_M de ~2,5 GB, ofreciendo respuestas de chat con una persona definida y temperatura recomendada de 0,6.
- Prototipado rapido de chatbots: al usar ChatML y un system prompt estandar, se integra facilmente en aplicaciones de chat existentes que ya hablan el formato ChatML, reduciendo el trabajo de adaptacion.
- Servidor local compatible con OpenAI: mediante `llama-server --jinja --port 8080` se puede exponer un endpoint compatible con la API de OpenAI para probar aplicaciones que esperan ese contrato sin coste de API externa.
- Evaluacion de personas y prompts: util para experimentar con system prompts de rol ("Ava") y medir consistencia de estilo en un modelo pequeno antes de invertir en modelos mayores.
- Educacion y demos offline: al ejecutarse sin conexion y con requisitos de hardware modestos, sirve para demostraciones de IA generativa en entornos con conectividad limitada o politicas de privacidad estrictas.
- Pruebas de razonamiento ligero: adecuado para validar flujos que consumen etiquetas think en un modelo de 4B, aunque con la advertencia de que las trazas son breves en MK2 y no sustituyen a un modelo de razonamiento dedicado.
- Base para ajustes finos comunitarios: su licencia Apache 2.0 y su formato GGUF permiten derivar variantes o cuantizaciones adicionales para experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter como A100 o H100 el modelo esta claramente infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan y KoboldCpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| anwgpt5-4b (Ava) | ~4B | No disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste fino conversacional de Qwen3-4B; solo ingles declarado; sin benchmarks publicados |
| Qwen3-4B (base) | ~4B | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF (upstream) | Modelo base; dispone de versiones oficiales y documentacion upstream |
| Alternativas de ~4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada para una comparacion cuantitativa |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible, ya que no se han publicado benchmarks de este ajuste fino ni se dispone de mediciones propias.

## Limitaciones y advertencias

- Checkpoint de prueba (MK2): el autor lo describe como una compilacion temprana para test comunitario, no como una version estable de produccion.
- Razonamiento limitado: las trazas de etiquetas think suelen ser breves o de relleno en consultas simples; el razonamiento multi-paso profundo se pospone a MK3.
- Fallos en casos limite: posibles errores en condiciones de contorno de matematicas y codigo, segun el propio autor.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Sesgos conocidos: no documentados; al heredar el base Qwen3-4B, puede arrastrar sesgos del mismo, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no cuantificado; en un modelo de 4B y sin benchmarks, el riesgo es relevante para usos factuales.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B y de las herramientas de cuantizacion empleadas.
- Madurez del proyecto: con 544 descargas y 2 likes, la comunidad es muy reducida y no hay garantias de mantenimiento ni soporte.
- Contexto: la longitud de contexto no se especifica en la model card; no debe asumirse la del base sin verificacion empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubhrajitSain/anwgpt5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base (variante Unsloth): https://huggingface.co/unsloth/Qwen3-4B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
