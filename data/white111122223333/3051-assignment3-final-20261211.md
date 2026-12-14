# white111122223333/3051-assignment3-final-20261211

## Resumen

Este repositorio contiene un adaptador LoRA de rango 16 (no pesos completos) para el modelo base meta-llama/Llama-2-7b-chat-hf. Lo publica el usuario white111122223333 como entrega final de un trabajo academico ("Assignment 3 final instruction model"). El adaptador se ha entrenado durante tres epocas sobre 84 pares de instruccion-respuesta autoseleccionados a partir del dataset GAIR/lima, con supervision unicamente sobre los tokens de respuesta y una direccion instruccion a respuesta.

El modelo base es Llama 2 7B Chat, un transformer decoder-only denso de 7.000 millones de parametros desarrollado por Meta, con 4.096 tokens de contexto nativo y licencia Llama 2. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye en formato safetensors compatible con la libreria PEFT. Para utilizarlo es necesario descargar por separado los pesos del modelo base y aplicar PeftModel.from_pretrained.

La relevancia de esta ficha es limitada: se trata de un experimento academico con un conjunto de entrenamiento muy pequeno (84 pares, 33 pasos de entrenamiento), sin evaluacion cuantitativa publicada y con advertencias explicitas del propio autor sobre truncamientos y perdida de matices. No debe considerarse un modelo listo para produccion ni una mejora general sobre Llama 2 7B Chat; su interes es documental y metodologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) con adaptador LoRA de rango 16 |
| Parametros totales | 7.000 millones (modelo base); tamano del adaptador no disponible en detalle |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (modelo base); entrenamiento limitado a 2.048 tokens de secuencia |
| Tipos de cuantizacion | no disponible (el autor menciona base BF16; cuantizaciones del adaptador no documentadas) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 2, predominantemente ingles) |
| Licencia | llama2 (adaptador sujeto ademas a terminos de LIMA y CC BY-NC-SA segun el autor) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere pesos base Llama 2 7B Chat en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con atencion multi-cabeza estandar, normalizacion RMSNorm y activacion SwiGLU. El adaptador es un LoRA de rango 16 entrenado con PEFT. La direccion de entrenamiento es instruccion a respuesta y solo se supervisan los tokens de respuesta. El formato de prompt es `<s>[INST] {instruction} [/INST]` con el tokenizer de Llama 2.

El conjunto de entrenamiento consta de 84 pares autoseleccionados del dataset GAIR/lima, con tres epocas, 33 pasos de optimizacion y un limite de secuencia de 2.048 tokens. Segun la auditoria del autor, ocho objetivos de entrenamiento fueron truncados y en algunos ejemplos se perdieron matices importantes (incluida informacion medica). No se documentan fases de RLHF, DPO ni ajuste adicional. La revision 3 se reentreno desde el modelo base limpio sobre los mismos 84 pares tras una autocuracion auditada. El notebook Assignment3_Complete.ipynb contiene la configuracion de entrenamiento y las salidas descriptivas.

## Capacidades

- Generacion de texto instruccional en ingles, heredada del modelo base Llama 2 7B Chat.
- Respuesta a instrucciones de caracter general (cocina, explicaciones, tareas cotidianas) segun los ejemplos descriptivos incluidos.
- Conversacion multi-turno potencial mediante el formato de prompt de Llama 2 Chat, aunque el adaptador se ha entrenado solo en pares instruccion-respuesta de un turno.
- Soporte de tool calling / function calling: no documentado ni entrenado especificamente.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion academica y docencia: sirve para ilustrar el flujo completo de ajuste LoRA sobre un modelo base con PEFT, incluida la carga mediante PeftModel.from_pretrained y el uso de un helper de inferencia con metadatos.
- Reproduccion de resultados: permite replicar el entrenamiento descrito en el notebook y comparar con las cinco generaciones de referencia del autor, siempre que se respeten las condiciones de la auditoria.
- Pruebas de formato de prompt: util para validar pipelines que construyen prompts `<s>[INST] ... [/INST]` y miden tokens generados, finish_reason y presencia de EOS.
- Prototipado rapido de asistentes de instrucciones en ingles: como punto de partida barato (adaptador de 0,1 GB) antes de pasar a un ajuste con datos propios y mayor volumen.
- Evaluacion de riesgos de truncamiento: el repositorio documenta casos donde se perdieron matices, lo que lo hace util como caso de estudio sobre limites de secuencia y calidad de datos.
- Analisis de licencias y trazabilidad de datasets: permite estudiar las restricciones combinadas de Llama 2, LIMA y CC BY-NC-SA en un artefacto derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,1 GB; los pesos base Llama 2 7B Chat en BF16 requieren aproximadamente 14 GB, y en FP16 lo mismo. Con cuantizacion de 8 bits, en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones de referencia para Llama 2 7B, no medidas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar con secuencias largas; RTX 4090 (24 GB) para BF16 con margen; RTX 3090 (24 GB) equivalente.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers + peft + accelerate (ruta documentada por el autor mediante code/inference_with_metadata.py); vLLM, llama.cpp, Ollama o TGI requeririan conversion del adaptador o fusion con el base, no documentada.
- Latencia y throughput: no disponibles; el autor indica que la memoria depende del dispositivo y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Llama 2 7B Chat) | 7B base + LoRA r16 | 4.096 (entreno 2.048) | Sin benchmarks publicados | llama2 + restricciones LIMA/CC BY-NC-SA | Hugging Face, 65 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Benchmarks publicados por Meta | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Benchmarks publicados | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7B | 32.768 | Benchmarks publicados (MT-Bench, AlpacaEval) | MIT | Hugging Face |

## Limitaciones y advertencias

- Conjunto de entrenamiento minimo: 84 pares y 33 pasos; no hay evidencia de mejora general sobre el modelo base.
- Truncamientos documentados: ocho objetivos de entrenamiento se truncaron por el limite de 2.048 tokens y se perdieron matices, incluida informacion medica; el autor renuncia explicitamente a cualquier afirmacion de fiabilidad medica.
- Generaciones de ejemplo no verificables: las cinco salidas guardadas no registraron token IDs ni flags EOS originales; los ejemplos 2 y 4 retokenizan al limite de 512 tokens, lo que es evidencia diagnostica y no una razon de parada observada.
- Riesgo de alucinacion: propio de Llama 2 7B Chat y no mitigado por un ajuste tan pequeno.
- Sesgos: heredados del modelo base y del dataset LIMA; no documentados por el autor.
- Idiomas: no se declaran idiomas soportados; el modelo base esta orientado al ingles.
- Licencia: licencia llama2 con restricciones adicionales derivadas de LIMA y CC BY-NC-SA; el uso comercial requiere revisar los terminos de todas las fuentes.
- Produccion: no apto como modelo de produccion sin evaluacion propia, datos adicionales y auditoria de sesgos y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/white111122223333/3051-assignment3-final-20261211
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset GAIR/lima: https://huggingface.co/datasets/GAIR/lima
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Llama 2: https://ai.meta.com/llama/
