# superMohammad/Moh-llm-101m-rl-ONNX

## Resumen

Moh-llm-101m-rl-ONNX es la exportación a formato ONNX del modelo Moh-llm-101m-rl, un modelo de lenguaje de 101 millones de parámetros desarrollado por Mohammad Almalke (usuario superMohammad) como proyecto de clase. Está construido sobre la arquitectura Qwen3 y ha pasado por un pipeline completo de preentrenamiento (2.000 millones de tokens), ajuste supervisado (SFT) y aprendizaje por refuerzo con GRPO y recompensa verificable. El modelo base fue entrenado con MaxText y el ajuste por refuerzo con NeMo Gym y NeMo RL.

La relevancia de esta versión concreta radica en su empaquetado para Transformers.js: se distribuye en dos variantes ONNX (fp32 de 403 MB y q8 de 102 MB) que permiten ejecutar el modelo en Node.js y directamente en el navegador mediante WASM o WebGPU, sin conexión y en un teléfono. Esto lo convierte en un ejemplo práctico de inferencia de un modelo conversacional bilingüe árabe-inglés en el cliente, con un consumo de descarga muy reducido en su variante cuantizada.

Se trata de un modelo pequeño orientado a texto corto y fluido, no a razonamiento complejo ni a hechos fiables. Su licencia Apache 2.0 y su tamaño lo hacen útil como base didáctica, demostración técnica o componente embebido de bajo coste, más que como modelo de producción para tareas críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 |
| Parametros totales | 101M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y q8 (pesos int8) en ONNX; además existen variantes W4A16 y W8A16 AutoRound del modelo base |
| Idiomas soportados | árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` fp32, `onnx/model_quantized.onnx` q8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3, con 101 millones de parámetros en un transformer denso (no MoE). El pipeline de entrenamiento consta de tres fases documentadas en la familia: preentrenamiento con 2.000 millones de tokens usando MaxText, ajuste supervisado (SFT) para formato conversacional con MaxText, y una fase de aprendizaje por refuerzo con GRPO y recompensa basada en verificador, ejecutada con NeMo Gym y NeMo RL. Los conjuntos de datos empleados incluyen AdaMLLab/SmolKalam-Arabic-Conversational-SFT, HuggingFaceTB/smoltalk, open-r1/OpenR1-Math-220k y arbml/CIDAR.

La exportación a ONNX se realizó con Transformers.js. La variante fp32 es idéntica bit a bit a la versión PyTorch (0,0 % de diferencia en bits por byte), mientras que la variante q8 introduce una degradación de +3,3 % en árabe y +3,8 % en inglés. El modelo fue entrenado en una única RTX 3090 como proyecto académico, sin ajuste de seguridad.

## Capacidades

- Generación de texto conversacional en árabe e inglés, con respuestas cortas y fluidas.
- Formato de chat con mensajes estructurados (rol y contenido) compatible con el pipeline de Transformers.js.
- Razonamiento matemático básico, reforzado mediante la fase de RL con datos de OpenR1-Math-220k.
- Ejecución en navegador mediante WASM o WebGPU, y en Node.js, sin conexión.
- Inferencia en dispositivos móviles con la variante q8 (102 MB).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Demostración educativa de inferencia en navegador: el modelo se carga con `pipeline("text-generation", ..., { dtype: "q8" })` y permite mostrar generación de texto en una página web sin backend, útil para docencia y talleres sobre Transformers.js.
- Chatbot embebido offline en aplicaciones móviles o PWA: con 102 MB en q8 y ejecución WASM, puede ofrecer respuestas conversacionales breves en árabe o inglés sin conexión ni servidor.
- Prototipado rápido de interfaces conversacionales: al integrarse en Node.js, sirve para validar flujos de chat y formato de mensajes antes de migrar a un modelo mayor.
- Asistente de texto corto en árabe para tareas de relleno o reformulación: adecuado para generar respuestas breves y fluidas en contextos donde no se requiere precisión factual.
- Prácticas de cuantización y evaluación: las variantes fp32 y q8 permiten medir el impacto de la cuantización (diferencias de bits por byte documentadas) en un entorno controlado.
- Componente de bajo coste en pipelines de CI/CD para pruebas de integración de Transformers.js: valida que el código de inferencia funciona sin depender de GPUs ni de servicios externos.

## Benchmarks y rendimiento

La model card solo reporta métricas de exportación y velocidad, no benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | fp32 | q8 |
|---|---|---|
| Tamano de descarga | 403 MB | 102 MB |
| Diferencia en bits por byte vs PyTorch | 0,0 % (identico) | +3,3 % ar · +3,8 % en |
| Tokens por segundo (navegador tamano movil, WASM) | no disponible | 22 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en navegador (WASM usa CPU); en WebGPU o Node.js con GPU, la variante q8 requiere del orden de 0,1 GB y la fp32 en torno a 0,4 GB de memoria.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para la variante de navegador; para Node.js, GPUs consumer como RTX 3060 o superiores son suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en teléfonos mediante WASM.
- Opciones de despliegue: Transformers.js (Node.js y navegador, WASM o WebGPU), y por extensión cualquier runtime compatible con ONNX.
- Latencia y throughput: 22 tokens por segundo en una página de navegador de tamano movil con WASM y cuantización q8; no se han publicado cifras para WebGPU ni para fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Moh-llm-101m-rl-ONNX | 101M | no disponible | ar, en | Apache 2.0 | ONNX (fp32, q8) |
| Qwen3 pequeño (familia base) | no disponible | no disponible | multilingue | no disponible | safetensors, GGUF |
| SmolLM2-135M | 135M | no disponible | en (principalmente) | Apache 2.0 | safetensors, GGUF, ONNX |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada. Moh-llm-101m-rl-ONNX destaca por su empaquetado ONNX listo para navegador y su enfoque bilingüe árabe-inglés, frente a alternativas como SmolLM2-135M, más orientadas al inglés y sin un pipeline de RL documentado de forma equivalente.

## Limitaciones y advertencias

- Con 101M parámetros, el modelo produce texto corto y fluido pero tiene conocimientos factuales y razonamiento débiles; inventa datos con facilidad.
- El autor advierte explícitamente de que no debe usarse para consejos ni para afirmaciones factuales.
- No ha recibido ajuste de seguridad, por lo que puede generar contenido inapropiado o sesgado.
- Entrenado como proyecto de clase en una única RTX 3090, sin validación a escala.
- La longitud de contexto no está documentada, lo que limita su uso en conversaciones largas.
- Las licencias de los datos de entrenamiento son mixtas (AraMix con licencia personalizada, Wikipedia CC BY-SA, FineWeb ODC-By), lo que conviene revisar antes de un uso comercial, aunque el modelo se distribuya con Apache 2.0.
- La cuantización q8 introduce una degradación medible (+3,3 % ar, +3,8 % en) respecto a fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superMohammad/Moh-llm-101m-rl-ONNX
- Modelo base: https://huggingface.co/superMohammad/Moh-llm-101m-rl
- Variante base (preentrenamiento): https://huggingface.co/superMohammad/Moh-llm-101m-base
- Variante SFT: https://huggingface.co/superMohammad/Moh-llm-101m-sft
- Variante W4A16 AutoRound: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W4A16-AutoRound
- Variante W8A16 AutoRound: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W8A16-AutoRound
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
