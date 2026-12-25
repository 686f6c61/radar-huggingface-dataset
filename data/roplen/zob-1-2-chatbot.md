# roplen/zob-1.2-chatbot

## Resumen
Zob 1.2 Chatbot es un modelo de lenguaje de 10.059.840 parametros desarrollado por el usuario roplen como proyecto personal, entrenado desde cero con una unica GPU RTX 4060. Se trata de un ajuste fino del modelo base roplen/zob-1.2-stupid orientado a conversacion en turnos, respuesta a preguntas aritmeticas, generacion de funciones pequenas en Python, charla cotidiana y cuentos.

El modelo emplea una arquitectura transformer de 6 capas con dimension de modelo de 320, tokenizador BPE de 8.192 tokens y una ventana de contexto de solo 512 tokens. Su relevancia es mas didactica que competitiva: demuestra que se puede construir y entrenar desde cero un modelo conversacional funcional con recursos de consumo y publicarlo en formato GGUF listo para llama.cpp, Ollama y LM Studio.

La licencia Apache 2.0 permite reutilizacion libre, pero el propio autor advierte que estos modelos pequenos inventan hechos y pierden el hilo, por lo que deben usarse para experimentacion o aprendizaje y no en produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (6 capas, d_model 320, tokenizador BPE de 8.192 tokens) |
| Parametros totales | 10.059.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F32 (peso completo); el autor indica que cuantizar un modelo tan pequeno apenas ahorra espacio |
| Idiomas soportados | Ingles (y Python como lenguaje de codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura estandar `llama`, precision completa F32) |

## Arquitectura y entrenamiento
Zob 1.2 Chatbot hereda la arquitectura de Zob 1.2 Stupid: un transformer de 6 capas, d_model de 320, contexto de 512 tokens y tokenizador BPE de 8.192 tokens. Sobre ese checkpoint se realizo un ajuste fino de 2.100 pasos con aproximadamente 136M de tokens procedentes de conversaciones You/Zob construidas a partir de los mismos datasets que el modelo base: preguntas aritmeticas, peticiones de codigo Python, dialogos de allenai/soda, cuentos generados con TinyStories y algunas respuestas predefinidas.

Los datos de entrenamiento provienen de roneneldan/TinyStories (licencia cdla-sharing-1.0), allenai/soda (cc-by-4.0), flytech/python-codes-25k (mit) y ProCreations/SimpleMath (mit); parte de los ejemplos aritmeticos se generaron con un script siempre correcto. La model card no reporta metodos de RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat integrada en el GGUF.
- Aritmetica basica (respuesta media del 69%: sumas de 1-2 digitos 100%, sumas de 3 digitos 95%, division 59%, multiplicacion 33%, problemas en palabras 5%).
- Generacion de funciones Python pequenas a partir de peticiones en lenguaje natural.
- Narracion de cuentos cortos a peticion.
- Charla cotidiana y respuestas predefinidas sobre un personaje (Zob, un pequeno robot).
- Soporte de plantilla de chat con rol de sistema que sustituye la persona.
- No se documenta soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso
- Aprendizaje y docencia: permite estudiar como se entrena un LLM desde cero y como se hace ajuste fino conversacional sobre un checkpoint base, con un coste de computo accesible en una RTX 4060.
- Prototipado de pipelines llama.cpp/Ollama: sirve para probar integraciones con LM Studio, Ollama y llama.cpp sin coste de descarga y con tiempos de carga minimos.
- Generacion de respuestas aritmeticas simples en entornos educativos: puede emplearse como ayuda para practicar sumas y restas de 1-3 digitos, dado su 95-100% de acierto en esas categorias.
- Asistente de cuentos infantiles: genera narraciones breves a partir de prompts gracias al entrenamiento con TinyStories, adecuado para demos interactivas.
- Mini ayudante de Python en notebooks: responde a peticiones muy concretas de funciones pequenas, util para talleres de iniciacion.
- Pruebas de plantillas de chat y tokenizacion: su tokenizador BPE de 8.192 tokens y su contexto corto lo convierten en un banco de pruebas ligero para validar prompts y clases de inferencia.
- Evaluacion comparativa de cuantizacion: al venir en F32 y ser pequeno, permite medir diferencias de salida entre motores (llama.cpp frente a PyTorch) sin ruido de cuantizacion.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Aritmetica media | 69% |
| Sumas de 1-2 digitos | 100% |
| Sumas de 3 digitos | 95% |
| Division | 59% |
| Multiplicacion | 33% |
| Problemas aritmeticos en palabras | 5% |
| "Brain Dead" quiz | 4/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 40 MB en F32 (10M parametros), facilmente por debajo de 100 MB en cualquier configuracion.
- GPU recomendadas: ninguna en concreto; corre en CPU sin dificultad y en cualquier GPU consumer (RTX 4060 usada para el entrenamiento, GTX 1650, integradas modernas, etc.).
- Cabe en cualquier GPU consumer, incluso en Raspberry Pi o telefonos con llama.cpp.
- Opciones de despliegue: LM Studio (buscar `roplen/zob-1.2-chatbot`), Ollama (`ollama run hf.co/roplen/zob-1.2-chatbot` o `ollama create` con el Modelfile), llama.cpp (`llama-cli -m zob-1.2-chatbot.gguf`). Compatible con endpoints estandar de Hugging Face.
- Latencia y throughput: no se han publicado mediciones; por tamano y contexto, la generacion sera del orden de cientos de tokens por segundo en CPU moderna, aunque no se aportan cifras oficiales.
- Verificacion del autor: mismo token y misma salida greedy que el modelo original en PyTorch en todas las pruebas, con log-probabilidades dentro de 0,01.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| roplen/zob-1.2-chatbot | 10M | 512 | Apache 2.0 | GGUF en HF |
| roplen/zob-1.2-stupid (base) | 10M | 512 | Apache 2.0 | HF (modelo base) |
| TinyStories-1M (Ron Andelman) | 1M | 2048 | MIT | HF |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | HF |

Los modelos comparables en la misma liga (TinyStories y derivados) son notoriamente mas pequenos o mas grandes; SmolLM-135M ofrece contexto mayor y mejor calidad generalizada, mientras que Zob 1.2 Chatbot apuesta por un ajuste conversacional y de Python en un modelo de 10M. No hay datos publicos de benchmarks cruzados.

## Limitaciones y advertencias
- Tamano extremadamente reducido: el propio autor avisa de que el modelo inventa hechos, se equivoca y suele perder el hilo.
- Contexto de 512 tokens: mas alla de ese limite el modelo no fue entrenado y el texto se degrada.
- Solo ingles y Python; no ofrece capacidades multilingues.
- Rendimiento aritmetico muy desigual (33% en multiplicacion, 5% en problemas en palabras).
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso.
- No apto para uso en produccion real; orientado a diversion y aprendizaje.
- La model card no reporta sesgos especificos, pero los datasets de origen (SODA, TinyStories) pueden introducir sesgos narrativos.
- Aunque la licencia del modelo es Apache 2.0, cada dataset de entrenamiento conserva su propia licencia (cdla-sharing-1.0, cc-by-4.0, mit), lo que debe tenerse en cuenta en redistribuciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/roplen/zob-1.2-chatbot
- Modelo base: https://huggingface.co/roplen/zob-1.2-stupid
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset python-codes-25k: https://huggingface.co/datasets/flytech/python-codes-25k
- Dataset SimpleMath: https://huggingface.co/datasets/ProCreations/SimpleMath
