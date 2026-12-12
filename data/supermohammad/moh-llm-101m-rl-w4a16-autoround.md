# superMohammad/Moh-llm-101m-rl-W4A16-AutoRound

## Resumen
Moh-llm-101m-rl-W4A16-AutoRound es la version cuantizada a 4 bits del modelo conversacional Moh-llm-101m-rl, desarrollado por Mohammad Almalke (superMohammad) como proyecto academico. El modelo base sigue la arquitectura Qwen3 con aproximadamente 101 millones de parametros (35,3 millones segun el recuento real de safetensors), entrenado desde cero con MaxText y afinado primero con SFT y despues con RL mediante GRPO y recompensa de verificador. Esta variante aplica cuantizacion de pesos W4A16 con AutoRound de Intel, manteniendo activaciones en 16 bits, lo que reduce el peso en disco de 403 MB a 90 MB con una perdida minima de calidad medida en loss de respuesta.

El modelo esta disenado para conversacion bilingue arabe-ingles en entornos de recursos muy limitados. Su tamano reducido permite ejecutarlo en GPUs de consumo e incluso en navegador mediante la variante ONNX del mismo autor. Es relevante como ejemplo de pipeline completo de entrenamiento (pretraining, SFT, RL y cuantizacion) a escala pequena, y como caso practico de AutoRound para comprimir modelos conversacionales sin degradar de forma apreciable la perplejidad.

No obstante, con solo 101M de parametros sus capacidades factuales y de razonamiento son muy limitadas, y el propio autor advierte que alucina con frecuencia y que no debe usarse para hechos o consejos. Su interes es principalmente educativo y de investigacion sobre tecnicas de cuantizacion y RL a baja escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso estilo Qwen3 |
| Parametros totales | 35.287.296 (recuento real de safetensors); el autor lo denomina 101M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits, group size 128) via AutoRound; embeddings y lm_head en precision completa |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado AutoRound), requiere transformers y auto-round |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de tipo Qwen3 con unos 101M de parametros nominales. El pretraining se realizo con MaxText sobre 2.000 millones de tokens (2B tokens), seguido de un ajuste supervisado (SFT) para conversacion y una fase de aprendizaje por refuerzo con GRPO y recompensa de verificador, usando NeMo Gym y NeMo RL. Los datasets empleados incluyen AdaMLLab/SmolKalam-Arabic-Conversational-SFT, HuggingFaceTB/smoltalk, open-r1/OpenR1-Math-220k y arbml/CIDAR, ademas de AraMix, Wikipedia y FineWeb segun las notas de licencias del autor.

Esta variante concreta aplica AutoRound, un metodo de cuantizacion post-entrenamiento que aprende los valores de redondeo de cada peso en lugar de usar redondeo uniforme. Se usaron 256 conversaciones propias en arabe e ingles como conjunto de calibracion. El resultado es un modelo W4A16 con group size 128: los pesos se almacenan en 4 bits y las activaciones se computan en 16 bits, mientras que los embeddings y la cabeza de salida permanecen en precision completa. Segun el autor, el loss de respuesta pasa de 1,871 a 1,89 en arabe (200 chats) y de 1,303 a 1,317 en ingles, una degradacion muy contenida.

## Capacidades
- Generacion de texto conversacional multi-turno en arabe e ingles.
- Respuestas breves y fluidas sobre temas cotidianos.
- Razonamiento basico y matematicas elementales, reforzados parcialmente por la fase de RL con GRPO sobre OpenR1-Math.
- Capacidad limitada de seguir instrucciones mediante plantilla de chat (apply_chat_template).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think documentadas.
- No tiene vision ni audio.
- Capacidades multilingues reducidas a arabe e ingles.

## Casos de uso
- Demo educativa de pipeline completo de IA: sirve para ilustrar en clase o en un blog el ciclo pretraining, SFT, RL y cuantizacion con un modelo que cabe en cualquier GPU.
- Chatbot ligero en dispositivos con pocos recursos: con 90 MB en disco y W4A16 puede desplegarse en GPUs de consumo o entornos embebidos para conversaciones cortas en arabe.
- Pruebas de cuantizacion AutoRound: util como banco de comparacion entre fp32, W4 y W8 para medir el impacto de la cuantizacion en loss y tamano.
- Generacion de texto de relleno o plantillas: para producir respuestas cortas y genericas en aplicaciones donde la precision factual no es critica.
- Investigacion sobre RL a baja escala: la variante base con GRPO permite estudiar el efecto del RL en modelos pequenos con recompensa de verificador.
- Despliegue en navegador mediante la variante ONNX del mismo autor (Transformers.js) para demos interactivas sin backend.
- Fine-tuning posterior sobre dominios concretos: su tamano permite reentrenar o adaptar el modelo en una sola GPU RTX 3090.

## Benchmarks y rendimiento
El autor solo publica metricas de loss de respuesta antes y despues de la cuantizacion:

| Metrica | fp32 | W4A16 |
|---|---|---|
| Tamano en disco | 403 MB | 90 MB |
| Loss de respuesta, arabe (200 chats) | 1,871 | 1,89 |
| Loss de respuesta, ingles (200 chats) | 1,303 | 1,317 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en W4A16 (90 MB de pesos mas overhead de activaciones y KV cache).
- Requiere GPU CUDA segun la model card; el ejemplo oficial usa device_map="cuda".
- Cabe holgadamente en cualquier GPU de consumo: RTX 3090, RTX 4090, RTX 3060, e incluso GPUs con 4 GB o menos.
- El entrenamiento original se realizo en una sola RTX 3090.
- Opciones de despliegue: transformers con auto-round (oficial), text-generation-inference (tag text-generation-inference), endpoints compatibles; existe variante ONNX para Transformers.js en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por tamano se espera muy baja latencia en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moh-llm-101m-rl-W4A16-AutoRound | 35,3M reales (101M nominales) | no disponible | Apache 2.0 | Bilingue ar/en, cuantizado W4A16, proyecto academico |
| Moh-llm-101m-rl (base fp32) | 101M nominales | no disponible | Apache 2.0 | Version sin cuantizar, 403 MB, misma calidad |
| Qwen3 pequenos (0.6B) | 600M | no disponible | Apache 2.0 | Mayor capacidad y contexto, mucho mas pesado |
| SmolLM2-135M | 135M | no disponible | Apache 2.0 | Alternativa inglesa de tamano similar, sin foco arabe |

La comparativa con modelos de la misma categoria es limitada porque no se han publicado benchmarks comunes; la principal ventaja de esta variante es el tamano minimo (90 MB) manteniendo el soporte de arabe conversacional.

## Limitaciones y advertencias
- Con 101M de parametros el modelo tiene conocimiento factual muy debil y alucina con frecuencia; el autor desaconseja explicitamente su uso para hechos o consejos.
- No ha recibido ajuste de seguridad (safety tuning); puede producir contenido inapropiado.
- Entrenado como proyecto de clase en una sola RTX 3090, sin validacion a gran escala.
- Contexto maximo no documentado; no apto para conversaciones o documentos largos.
- Solo soporta arabe e ingles; no hay capacidades multilingues adicionales.
- Licencia Apache 2.0 para el modelo, pero los datasets de entrenamiento tienen licencias propias (AraMix con licencia personalizada, Wikipedia CC BY-SA, FineWeb ODC-By) que deben revisarse para uso comercial.
- Requiere GPU CUDA y la libreria auto-round para cargar los pesos cuantizados; no es un GGUF listo para llama.cpp u Ollama.
- Riesgo de sesgos derivados de los datos de entrenamiento (AraMix, FineWeb, Wikipedia), no evaluados por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W4A16-AutoRound
- Modelo base: https://huggingface.co/superMohammad/Moh-llm-101m-rl
- Variante base (pretraining): https://huggingface.co/superMohammad/Moh-llm-101m-base
- Variante SFT: https://huggingface.co/superMohammad/Moh-llm-101m-sft
- Variante W8A16: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W8A16-AutoRound
- Variante ONNX: https://huggingface.co/superMohammad/Moh-llm-101m-rl-ONNX
- AutoRound (Intel): https://github.com/intel/auto-round
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
