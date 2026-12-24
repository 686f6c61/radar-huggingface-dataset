# Thox-ai/ThoxMini-Chat-3B

## Resumen
ThoxMini-Chat-3B es una configuracion para Ollama publicada por Thox-ai (THOX) sobre los pesos de Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo entrenado por THOX: el repositorio contiene unicamente el empaquetado (Modelfile, manifest.json y una base de conocimiento en JSONL de 8 entradas), mientras que los pesos se descargan del modelo base fijado por digest de Ollama. La configuracion anade un perfil de sistema ("system profile") del catalogo de dispositivos THOX y un Knowledge Pack v0.1 para respuestas ancladas en recuperacion.

El modelo esta marcado por el propio autor como "retired copy": THOX dejo de nombrar modelos segun sus dispositivos y los pesos son identicos a Thox-ai/ThoxIOS-Chat-3B (Ollama: `thox-ai/thox-ios-chat-3b`), que es el repositorio que recomienda usar. Este repositorio se mantiene solo para que los enlaces existentes sigan funcionando y no recibira actualizaciones.

Su relevancia es limitada y de nicho: es un ejemplo de "local-first" sobre un transformer Qwen2.5 de 3.000 millones de parametros con cuantizacion Q4, pensado para ejecutarse en CPU o hardware de consumo, pero con licencia de investigacion no comercial heredada y sin evaluacion publicada por encima de un banco propio de 1.024 tokens de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-3B-Instruct); no disponible el detalle granular |
| Parametros totales | 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado a 8.192 tokens; ventana nativa de Qwen2.5-3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4-class (tamano del paquete Ollama: 1,93 GB por defecto); otras no disponibles |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Qwen Research License, heredada del modelo base; solo investigacion y uso no comercial |
| Formato de pesos | Ollama Modelfile + capa de pesos base fijada por digest en Ollama (`qwen2.5:3b`, digest `357c53fb...`); safetensors no disponible |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros publicado por Qwen (Alibaba). THOX no ha entrenado ni ajustado estos pesos: el manifest fija la etiqueta de Ollama `qwen2.5:3b` con digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, y la personalizacion consiste exclusivamente en un perfil de sistema en el Modelfile mas el THOX Knowledge Pack v0.1 (8 entradas publicas verificadas en JSONL, 4.652 bytes) para respuestas fundamentadas mediante recuperacion.

No se indica en la informacion disponible el numero de tokens de preentrenamiento del modelo base, la composicion de su dataset ni si hubo RLHF, DPO u otras etapas de alineamiento; esos extremos son responsabilidad del publicador upstream y no se documentan en esta ficha.

## Capacidades
- Generacion de texto conversacional y de formato largo (bench de 1.024 tokens de referencia).
- Respuestas ancladas en un Knowledge Pack suministrado: fundamentacion medida en 6 de 8 temas con hechos del pack cuando se proporciona el pasaje.
- Rechazo de afirmaciones fabricadas: el modelo declino confirmar una topologia fabricada en la prueba de "fabricated-topology trap".
- Respuestas de recomendacion etiquetadas en lugar de afirmaciones de estado en vivo para preguntas de enrutamiento (local primero, nube solo con consentimiento explicito).
- Ejecucion en linea de comandos mediante Ollama y endpoint local.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modelo base no declara modo de razonamiento ni etiquetas think.
- Capacidades multilingues: limitadas a ingles segun la etiqueta `language: en`.
- Vision y audio: no disponibles.

## Casos de uso
- Asistente local en CPU para documentacion interna: el modelo se ejecuta con 2,42 GB de RAM y 0 GB de VRAM en un equipo x86_64 de 4 vCPU, por lo que puede servir consultas de una base de conocimiento fija de 8 entradas sin conexion.
- Recuperacion aumentada sobre un corpus pequeno y controlado: el Knowledge Pack v0.1 en JSONL se carga como contexto, y el perfil de sistema fija el tono y las reglas; adecuado para demostraciones de grounding en vez de para conocimiento general.
- Prototipado de flujos de enrutamiento con politicas explicitas: el modelo genera recomendaciones etiquetadas ("local primero") en lugar de estados en vivo, util como simulacion de politicas de ejecucion en un runtime que gestione el acceso real.
- Pruebas de integracion de Ollama en CI: el repositorio incluye un Modelfile de 449 bytes y un manifest de 369 bytes, por lo que se puede reconstruir la configuracion en un pipeline con `ollama create` para verificar empaquetado y perfil de sistema.
- Generacion de respuestas cortas en entornos sin GPU: con 11,8 a 23,6 tokens/s en el conjunto de pruebas cortas, es viable en formularios, etiquetado asistido o resumenes breves en un portatil.
- Evaluacion academica de riesgos en configuraciones "configuration-derived": permite comparar un modelo base frente a su empaquetado con perfil y pack para medir el efecto del contexto inyectado en la tasa de respuesta fundamentada (6/8 frente a sin datos).
- Demos offline en ferias o talleres: no requiere red, la instalacion se hace con `ollama run`, y el modelo de 1,93 GB cabe en un portatil estandar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones propias de inferencia y de una evaluacion interna:

| Medicion | Resultado | Condiciones |
|---|---|---|
| Generacion de texto largo | 11,66 tokens/s | Bench de 1.024 tokens, 2026-10-31 |
| Respuestas cortas | 11,8 a 23,6 tokens/s | Conjunto de pruebas "smoke" |
| Memoria mientras cargado | 2,42 GB RAM, 0 GB VRAM | Ejecucion en CPU, host x86_64 de 4 vCPU / 8 GB |
| Contexto de evaluacion | 8.192 tokens | Configuracion publicada |
| Preguntas de humo de fabrica | 3/3 coherentes y en perfil | Conjunto propio |
| Grounding del Knowledge Pack v0.1 | 6/8 temas con los hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazo (no confirmo la topologia) | Prueba adversaria propia |
| Pregunta de enrutamiento | Recomendacion etiquetada, no afirmacion de estado en vivo | Prueba propia |

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB obligatorios; el paquete por defecto ocupa 1,93 GB y en ejecucion CPU el pico medido es de 2,42 GB de RAM.
- GPU recomendadas: no hay recomendaciones publicadas; el modelo es de clase 3B en Q4 y puede ejecutarse en cualquier GPU de consumo con 2 a 4 GB libres si se usa aceleracion por GPU, segun modelo (no es un dato especificado por el autor).
- Cabe en GPU de consumo: si, por tamano (3B Q4); no hay tablas especificas de RTX 4090, A100 o H100 en la informacion disponible.
- Host de referencia medido: x86_64 sin GPU, 4 vCPU y 8 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxmini-chat-3b` o `ollama create` con el Modelfile del repo). No se mencionan vLLM, llama.cpp, TGI ni otros.
- Latencia y throughput: 11,66 tokens/s en generacion larga y 11,8 a 23,6 tokens/s en respuestas cortas (CPU, 8.192 tokens de contexto).
- No cualificado ("not qualified") sobre hardware de dispositivo THOX segun el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMini-Chat-3B | 3B | 8.192 tokens evaluados | 11,66 tok/s en CPU; 6/8 grounding con pack | Qwen Research (no comercial) | Ollama (1,93 GB) |
| Thox-ai/ThoxIOS-Chat-3B | 3B | Mismo empaquetado | Identico (mismos pesos; el autor lo senala como sustituto) | Qwen Research (no comercial) | Ollama, `thox-ai/thox-ios-chat-3b` |
| Qwen2.5-3B-Instruct | 3B | no disponible en la informacion proporcionada | No se reporta en esta ficha; benchmarks publicados por Qwen no incluidos aqui | Qwen Research (no comercial) | Hugging Face y Ollama (`qwen2.5:3b`) |
| ThoxMini-Phi4Mini | no disponible | no disponible | no disponible | no disponible | Repositorio del autor; se menciona como el modelo entrenado, distinto de esta configuracion |

## Limitaciones y advertencias
- Repositorio retirado: THOX recomienda usar Thox-ai/ThoxIOS-Chat-3B; este repositorio no recibira actualizaciones.
- Licencia no comercial: la Qwen Research License impide el uso comercial y la comercializacion de este listado; en produccion comercial no es utilizable tal cual.
- No hay entrenamiento: los pesos y el comportamiento base son los de Qwen2.5-3B-Instruct; cualquier mejora proviene solo del perfil de sistema y del Knowledge Pack, no de ajuste.
- Razonamiento y recall materialmente limitados por el tamano (3B): el autor advierte explicitamente de ello; la fundamentacion medida es de 6/8 con el pack suministrado.
- Conocimiento acotado al pack y a la recuperacion: sin contexto suministrado, la cobertura de conocimiento es sensiblemente menor.
- Idiomas: solo ingles etiquetado; no hay garantia de calidad en castellano.
- Alucinacion: el comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura, y el riesgo de invencion persiste en preguntas fuera del pack.
- No cualificado en hardware de dispositivo; las mediciones se tomaron en una unica configuracion de CPU.
- Funcionalidades opcionales de runtime: el acceso a MeshStack y el enrutamiento en vivo requieren el runtime THOX; los pesos por si solos no proporcionan esas capacidades.
- Conexion fijada por digest: si Omar descarga un `qwen2.5:3b` distinto, la capa de base no coincidira con el manifest.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Chat-3B
- Repositorio sustituto en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Chat-3B
- Ollama (modelo publicado): https://ollama.com/Thox-ai/thoxmini-chat-3b
- Ollama (modelo sustituto): https://ollama.com/thox-ai/thox-ios-chat-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
