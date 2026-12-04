# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parametros desarrollado por el usuario independiente reaperdoesntknow bajo la etiqueta ConvergentIntel. Su propuesta central es sustituir la atencion por producto escalar estandar por una atencion basada en distancia (Mixture-of-Attentions, MoA), donde cada cabeza opera en un espacio metrico aprendido de tipo Mahalanobis diagonal y se regulariza explicitamente el cumplimiento de la desigualdad triangular durante el entrenamiento.

El modelo emplea una arquitectura transformer modificada con cuatro bloques MoA, un FFN de tres ramas (HyperFFN) con enrutado top-2 por token, una codificacion posicional propia denominada BlackHoleRoPE y una cabeza de lenguaje que tambien aplica una mezcla de atenciones antes de proyectar al vocabulario de 48.000 tokens. Con 69,1M de parametros segun la model card (70,57M segun los pesos en safetensors), esta disenado como una prueba de concepto de atencion geometricamente estructurada mas que como un modelo de proposito general.

Es relevante ahora por su caracter experimental: explora una linea de investigacion poco habitual (metric attention con garantias geometricas) en un formato pequeno, abierto y ejecutable en hardware de consumo, lo que facilita su reproduccion y estudio. No obstante, se trata de un modelo base de entrenamiento ligero (SFT sobre tres datasets publicos) sin benchmarks publicados ni validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): atencion por distancia de Mahalanobis diagonal, 4 rutas enrutadas top-2, HyperFFN de 3 ramas, BlackHoleRoPE |
| Parametros totales | 70.569.408 (segun safetensors); 69,1M segun desglose de la model card |
| Parametros activos | No es MoE denso clasico; el enrutado top-2 opera sobre rutas de atencion y ramas FFN, no sobre expertos completos. No disponible el computo efectivo por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc (Creative Commons, variante no especificada en la informacion disponible) |
| Formato de pesos | safetensors (libreria transformers; requiere codigo custom del paquete `MoA`) |

## Arquitectura y entrenamiento

La arquitectura sustituye la puntuacion de atencion Q·Kᵀ por una distancia cuadratica negativa bajo una metrica de Mahalanobis diagonal aprendida. Cada una de las 64 cabezas dispone de un espacio de dimension 8 con escalado diagonal propio, origen de bola aprendible y radio adaptativo para poda dispersa; los pares fuera de la bola se enmascaran antes del softmax. La desigualdad triangular se impone mediante un regularizador sobre tripletas aleatorias muestreadas durante el entrenamiento, de modo que la geometria se refuerza de forma explicita y no solo aproximada.

Cada bloque MoA combina cuatro rutas paralelas por token: convolucion local depthwise, atencion metrica global multi-cabeza, mezcla de canales con compuertas y atencion metrica multi-query. Un router aprendido selecciona las dos rutas principales por posicion, con compuertas de caracteristicas que escalan cada salida antes de mezclarla. El FFN (HyperFFN) tambien es de tres ramas (SwiGLU, convolucion causal depthwise separable y cuello de botella low-rank con compuertas) con seleccion top-2 por token. BlackHoleRoPE anade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones Q/K unitarias y limitando la energia de V al rango [0,5, 2,0].

El entrenamiento es un SFT (segun la etiqueta `trl`/`sft`) sobre tres datasets publicos: nohurry/Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), openbmb/UltraData-Math (matematicas) y yahma/alpaca-cleaned (instrucciones generales). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. El tokenizador es propio, con vocabulario de 48.000 tokens y tokens especiales de chat (`<|system|>`, `<|user|>`, `<|assistant|>`, marcadores de razonamiento y etiquetas think).

## Capacidades

- Generacion de texto causal en ingles con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso y resolucion de problemas matematicos, segun los datasets de entrenamiento (Opus-4.6-Reasoning y UltraData-Math).
- Seguimiento de instrucciones generales, derivado de alpaca-cleaned.
- Formato de chat estructurado mediante tokens especiales de sistema, usuario y asistente.
- Marcadores de razonamiento interno (etiquetas think y token de cadena de razonamiento) en el tokenizador.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de vision, audio u otras modalidades.
- Capacidad multilingue limitada al ingles declarado; no se reportan evaluaciones en otros idiomas.

## Casos de uso

- Investigacion sobre atencion metrica: el modelo sirve como banco de pruebas reproducible para estudiar si la regularizacion de la desigualdad triangular mejora la calidad de la atencion en modelos pequenos, dado su tamano reducido y su codigo de arquitectura custom.
- Experimentos academicos de bajo coste: con 70M de parametros y pesos de 0,3 GB, permite iterar sobre variantes de MoA, BlackHoleRoPE o HyperFFN en una sola GPU de consumo sin infraestructura dedicada.
- Generacion de texto en ingles para prototipos: util para validar pipelines de inferencia con transformers antes de escalar a modelos mayores, aunque la calidad esperada es limitada por el tamano.
- Evaluacion de tokenizadores y formatos de chat: sus tokens especiales de sistema, usuario, asistente y razonamiento permiten probar plantillas de prompting estructurado en un entorno controlado.
- Docencia y divulgacion: ejemplo didactico de como se implementa una atencion alternativa a la del transformer estandar, con desglose de presupuesto de parametros publicado.
- Pruebas de regularizacion geometrica: permite medir empiricamente el efecto del regularizador de tripletas sobre la dispersion de las distancias aprendidas en cada cabeza.
- Fine-tuning ligero sobre dominios acotados: al ser un modelo base pequeno con licencia cc, puede adaptarse con SFT a tareas especificas de ingles en entornos con recursos limitados, sujeto a verificar los terminos exactos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB de pesos mas activaciones y cache KV; en fp16/bf16, en torno a 0,15 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja latencia aceptable dado el tamano.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 3090/4090 o A100/H100 si se quiere mayor throughput; para inferencia basta una GPU de gama media o incluso integrada.
- Opciones de despliegue: transformers con el paquete custom `MoA` (requerido por la arquitectura no estandar). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en esos ecosistemas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU moderna, pero el enrutado top-2 y las rutas multiples anaden overhead frente a un transformer denso equivalente.
- El modelo esta marcado como `endpoints_compatible` en Hugging Face, lo que sugiere compatibilidad con Inference Endpoints, aunque la dependencia de codigo custom puede requerir verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,6M | No disponible | MoA (atencion metrica) | cc | Hugging Face, requiere codigo custom |
| GPT-2 small | 124M | 1.024 tokens | Transformer denso | MIT | Amplia, multiples formatos (safetensors, GGUF) |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Transformer denso (Llama) | Apache 2.0 | Amplia, ecosistema estandar |
| SmolLM-135M | 135M | 2.048 tokens | Transformer denso | Apache 2.0 | Amplia, integrado en transformers |

La comparacion directa es dificil porque DiscoverLM introduce una arquitectura no estandar sin benchmarks publicados; los modelos de la tabla son alternativas de tamano similar con ecosistema y evaluaciones consolidadas, pero no comparten el enfoque de atencion metrica.

## Limitaciones y advertencias

- Modelo base de 70M de parametros: la calidad de generacion y el razonamiento estaran muy por debajo de modelos actuales de mayor tamano; no es adecuado para produccion sin validacion exhaustiva.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Entrenamiento limitado a SFT sobre tres datasets publicos; no se documenta RLHF, DPO ni evaluacion de alineamiento, por lo que el riesgo de respuestas sesgadas o inapropiadas es alto.
- Riesgo elevado de alucinacion, especialmente en matematicas y razonamiento multi-paso, dado el tamano y la falta de evaluacion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada; puede ser insuficiente para tareas de contexto largo.
- La licencia "cc" no especifica la variante (BY, BY-SA, BY-NC, etc.); es imprescindible verificar los terminos exactos antes de cualquier uso comercial.
- Dependencia de codigo custom (`MoA`) no incluido en transformers estandar: la carga requiere `trust_remote_code` o instalacion del paquete, lo que anade riesgo de seguridad y mantenimiento.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) ni soporte documentado en motores de inferencia populares, lo que limita el despliegue.
- El nombre del repositorio en la model card (DiscoverLM-70M) no coincide exactamente con el ID de Hugging Face (reaperdoesntknow/Discovery), lo que puede causar confusion en la carga.
- Sin likes ni comunidad aparente (0 likes en el momento de la consulta), lo que reduce la probabilidad de soporte o correccion de errores.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matematicas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos del modelo.
