# superMohammad/Moh-llm-101m-sft

## Resumen

Moh-llm-101m-sft es un modelo de lenguaje de 100,7 millones de parametros desarrollado por Mohammad Almalke (superMohammad) como proyecto academico. Se trata del checkpoint tras el ajuste fino supervisado (SFT) sobre Moh-llm-101m-base, un modelo preentrenado desde cero con 2.000 millones de tokens. El modelo sigue la arquitectura Qwen3 (12 capas, hidden size 768, MLP 2048, 12 cabezas de consulta y 4 de clave-valor) y esta especializado en conversacion bilingue arabe-ingles.

El problema que aborda es el de los modelos de conversacion de muy bajo coste computacional para idiomas con poca representacion, en este caso el arabe. El entrenamiento se realizo con MaxText sobre una unica RTX 3090 en 5,79 horas, lo que lo convierte en un ejemplo de pipeline completo (preentrenamiento, SFT, RL con GRPO y cuantizacion) reproducible en hardware de consumo. Su ventana de contexto es de solo 2.048 tokens y su vocabulario propio de 16.384 tokens esta optimizado para arabe e ingles.

Es relevante como referencia educativa y como banco de pruebas para tecnicas de entrenamiento eficiente (JAX/MaxText, AutoRound, ONNX), no como modelo de produccion. El autor lo publica bajo licencia Apache 2.0, aunque advierte explicitamente de que no debe usarse para hechos ni consejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, layout Qwen3 |
| Parametros totales | 100.684.032 (100,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | W4A16 y W8A16 (AutoRound), ONNX fp32 y q8 (variantes de la familia RL) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); ONNX en variante separada |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con el layout de Qwen3: 12 capas, dimension oculta de 768, capa MLP de 2.048, 12 cabezas de consulta y 4 cabezas clave-valor con dimension de cabeza 64, RoPE y embeddings de entrada y salida separados. El vocabulario es un BPE a nivel de byte propio de 16.384 tokens, entrenado para arabe e ingles. El preentrenamiento del modelo base consumio 2.000 millones de tokens.

El ajuste fino supervisado se realizo con MaxText (JAX) sobre 317.165 conversaciones en formato ChatML, calculando la perdida solo sobre los tokens del asistente. Los datos combinan SmolKalam (arabe conversacional), SmolTalk (ingles), OpenR1-Math-220k y CIDAR (arabe). El entrenamiento completo se ejecuto en una unica RTX 3090 durante 5,79 horas, alcanzando una perdida de validacion sobre respuestas de 1.626. No se menciona RLHF ni DPO en esta fase; la variante RL de la familia usa GRPO con recompensa de verificador.

## Capacidades

- Generacion de texto conversacional corto en arabe e ingles.
- Respuesta a instrucciones en formato chat (ChatML) con plantilla de chat integrada.
- Capacidad matematica limitada, derivada del dataset OpenR1-Math.
- Capacidad de razonamiento muy limitada por el tamano (101 M de parametros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo arabe e ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: sirve para demostrar el ciclo completo preentrenamiento, SFT y RL en una sola GPU de consumo, util en cursos y talleres.
- Generacion de respuestas conversacionales breves en arabe: puede gestionar turnos cortos de chat en entornos controlados donde la precision factual no sea critica.
- Banco de pruebas para cuantizacion: las variantes W4A16, W8A16 y ONNX permiten evaluar el impacto de la cuantizacion en un modelo pequeno antes de aplicarla a modelos mayores.
- Despliegue en navegador o dispositivos de borde: la variante ONNX q8 de la familia facilita la inferencia en cliente con Transformers.js, util para demos interactivas.
- Generacion de texto sintetico de bajo coste: puede producir datos de relleno o plantillas en arabe para aumentar datasets de entrenamiento, siempre con revision humana.
- Investigacion sobre sesgos y alucinacion en modelos pequenos: su tamano reducido y su naturaleza de proyecto academico lo hacen idoneo para estudiar fallos de factualidad y deriva de idioma en modelos de baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta una evaluacion propia con el verificador de Moh-llm-101m-rl sobre 200 prompts reservados en modo greedy:

| Metrica | Resultado |
|---|---|
| Recompensa media (verificador) | 0,742 |
| Idioma correcto | 97,5 % |
| Detiene la generacion por si solo | 53,0 % |
| Sin bucles | 46,5 % |
| Perdida de validacion (respuestas) | 1,626 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,2 GB de pesos, mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU moderna.
- VRAM estimada en cuantizacion 4 bits: por debajo de 0,1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.); el autor entreno el modelo en una RTX 3090.
- Cabe en GPU consumer y en CPU; tambien en navegador mediante la variante ONNX q8.
- Opciones de despliegue: transformers, text-generation-inference (tag endpoints_compatible), ONNX Runtime / Transformers.js; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Moh-llm-101m-sft | 100,7 M | 2.048 | ar, en | Apache 2.0 | SFT academico, sin benchmarks estandar |
| Qwen3 (variantes pequenas) | desde 0,6 B | mayor | multilingue | Apache 2.0 | Referencia arquitectonica; mucho mayor |
| SmolLM2-135M | 135 M | 8.192 | en (principalmente) | Apache 2.0 | Mas contexto y datos, sin foco en arabe |
| Modelos arabes pequenos (familia Kalam/SmolKalam) | variable | no disponible | ar | variable | Fuente de datos del SFT; comparacion directa no disponible |

La comparacion cuantitativa con alternativas no esta disponible porque el autor no publica benchmarks estandar.

## Limitaciones y advertencias

- Con 101 M de parametros produce texto fluido corto pero tiene conocimientos factuales y razonamiento muy debiles; alucina con frecuencia. El autor desaconseja su uso para hechos o consejos.
- Entrenado como proyecto de clase en una sola RTX 3090; no ha recibido ajuste de seguridad.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta arabe e ingles; no hay capacidades multilingues adicionales.
- En la evaluacion propia solo se detiene por si mismo en el 53 % de los casos y evita bucles en el 46,5 %, lo que indica problemas de control de generacion en produccion.
- Las licencias de los datos de entrenamiento son heterogeneas (AraMix con licencia personalizada, Wikipedia CC BY-SA, FineWeb ODC-By); conviene revisarlas antes de un uso comercial, aunque los pesos se publican bajo Apache 2.0.
- No dispone de soporte de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superMohammad/Moh-llm-101m-sft
- Modelo base: https://huggingface.co/superMohammad/Moh-llm-101m-base
- Variante RL: https://huggingface.co/superMohammad/Moh-llm-101m-rl
- Variante cuantizada W4A16: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W4A16-AutoRound
- Variante cuantizada W8A16: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W8A16-AutoRound
- Variante ONNX: https://huggingface.co/superMohammad/Moh-llm-101m-rl-ONNX
- MaxText (framework de entrenamiento): https://github.com/AI-Hypercomputer/maxtext
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
