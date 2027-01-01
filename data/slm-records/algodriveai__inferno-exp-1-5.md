# SLM-Records/AlgoDriveAI__Inferno-Exp-1.5

## Resumen
Inferno-Exp-1.5 es un modelo de lenguaje base de 76,2 millones de parametros, de tipo decoder-only y entrenado desde cero por AlgoDriveAI. Es la continuacion de Inferno-Exp-1.0, sobre el que se amplia el entrenamiento con un corpus mayor y mas variado. Su enfoque es marcadamente matematico: el entrenamiento prioriza aritmetica y problemas de palabras, y esta orientado a los benchmarks de modelos pequenos de AxiomicLabs empleados en los retos SLM, ArithMark 3.0 y ArithMark 2.0.

La arquitectura mantiene el mismo tamano que la version 1.0 (14 capas de 640 de ancho, atencion grouped-query con 8 cabezas de consulta y 2 de clave/valor, SwiGLU y contexto de 2048 tokens), pero incorpora 75.000 actualizaciones adicionales, aproximadamente 1.200 millones de tokens, sobre un corpus SLM_v3 ampliado de 3.890 millones de tokens. Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y codigo propio incluido en el repositorio.

Su relevancia actual es acotada pero concreta: sirve como referencia reproducible de un modelo pequeno especializado en razonamiento aritmetico, con mejoras medibles frente a su predecesor (por ejemplo, +16,80 puntos en ArithMark 3.0 y +6,11 en el Open SLM Leaderboard Intelligence Index), y como base para versiones futuras orientadas a comprension del lenguaje y razonamiento logico mas amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, atencion grouped-query (GQA), 8 cabezas de consulta y 2 de clave/valor, head dim 80, RoPE de cabeza completa, SwiGLU de ancho interno 1536, embeddings de entrada y salida atados |
| Parametros totales | 76.163.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 14 capas y 640 de ancho, con atencion grouped-query de 8 cabezas de consulta y 2 de clave/valor, dimension de cabeza 80 y RoPE aplicado a la cabeza completa. La capa de feed-forward es SwiGLU simple con ancho interno de 1536, y los embeddings de entrada y salida estan atados. El tokenizador es el de Mistral-7B-v0.1, ampliado a 32.064 tokens, con `<|endoftext|>` como separador de documentos.

El entrenamiento parte de Inferno-Exp-1.0 (AlgoDriveAI/SLM_v3, 2 epocas) y continua con 75.000 actualizaciones adicionales, unos 1.200 millones de tokens, sobre un SLM_v3 ampliado de 3.890 millones de tokens. Se uso AdamW con un plan de tipo WSD. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base sin alineamiento conversacional. El codigo del modelo se incluye en el repositorio y debe cargarse con `trust_remote_code=True`.

## Capacidades
- Generacion de texto autoregresiva en ingles sobre continuaciones y completados.
- Razonamiento aritmetico y resolucion de problemas matematicos de palabras, eje central del entrenamiento.
- Aritmetica entera de uno, dos y tres operadores, con rendimiento decreciente segun la complejidad.
- Evaluacion mediante probabilidad de continuacion (log-likelihood), formato para el que esta optimizado.
- Finalizacion de frases con sentido comun y razonamiento fisico basico, en niveles reducidos.
- Respuesta a preguntas de ciencias en formato de opcion multiple (ARC-Easy y ARC-Challenge).
- No dispone de tool calling, function calling ni modo de razonamiento explicito documentado.
- No dispone de capacidades de vision, audio ni modalidades adicionales.
- Soporte multilingue limitado al ingles.

## Casos de uso
- Evaluacion reproducida de modelos pequenos en retos SLM: el modelo esta entrenado explicitamente para ArithMark 3.0 y ArithMark 2.0, de modo que sirve como linea base comparable en scripts oficiales de AxiomicLabs con precision float32 o bfloat16.
- Investigacion sobre especializacion matematica en modelos de menos de 100 millones de parametros: permite estudiar como el aumento de corpus y de actualizaciones (de 1.0 a 1.5) mejora la aritmetica sin cambiar la arquitectura.
- Generacion de continuaciones controladas en tareas de completion: su formato de evaluacion por log-likelihood lo hace adecuado para puntuar candidatos en lugar de generar texto libre largo.
- Prototipado educativo de transformers desde cero: el codigo propio incluido en el repositorio y el tamano de 0,3 GB permiten inspeccionar y ejecutar la arquitectura completa en entornos modestos.
- Ajuste fino posterior como base matematica: al ser un modelo base con licencia Apache 2.0, puede tomarse como punto de partida para tareas de aritmetica o razonamiento acotado con datos propios.
- Experimentos de destilacion o comparacion de tokenizadores: el uso del tokenizador de Mistral-7B-v0.1 ampliado a 32.064 tokens facilita comparar con modelos mayores que comparten vocabulario.
- Demostraciones interactivas ligeras: la model card incluye un script de Gradio para Google Colab que funciona en GPU T4 o incluso en CPU, util para validar el comportamiento antes de integrarlo en un pipeline.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Inferno-Exp-1.0 | Inferno-Exp-1.5 | Cambio |
|---|---|---|---|---|
| ArithMark 3.0 (problemas aritmeticos de palabras) | acc_norm | 54,20 % | 71,00 % | +16,80 |
| ArithMark 3.0 | acc (continuacion cruda) | no disponible | 71,20 % | no disponible |
| ArithMark 2.0 (aritmetica entera) | acc global | 67,32 % | 67,00 % | -0,32 (dentro del ruido) |
| ArithMark 2.0 (1 operador) | acc | no disponible | 96,88 % | no disponible |
| ArithMark 2.0 (2 operadores) | acc | no disponible | 43,87 % | no disponible |
| ArithMark 2.0 (3 operadores) | acc | no disponible | 27,00 % | no disponible |
| HellaSwag (validacion, 0-shot) | acc_norm | 27,46 % | 27,85 % | +0,39 |
| ARC-Easy (test, 0-shot) | acc_norm | 40,24 % | 43,39 % | +3,15 |
| ARC-Challenge (test, 0-shot) | acc_norm | 24,66 % | 26,62 % | +1,96 |
| PIQA (validacion, 0-shot) | acc_norm | 56,58 % | 58,49 % | +1,91 |
| Open SLM Leaderboard Intelligence Index | indice | 14,16 | 20,27 | +6,11 |

Procedencia de las metricas: ArithMark 3.0 con el script oficial `bencharithmark-3.py` en float32; ArithMark 2.0 con `benchmark_arithmark-2.0.py` en bfloat16; HellaSwag, ARC-Easy, ARC-Challenge y PIQA con lm-evaluation-harness, 0-shot y float32.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3 GB en float32 (76,2 millones de parametros), unos 0,15 GB en bfloat16 o float16; por debajo de 0,15 GB con cuantizacion de 8 bits y aproximadamente 0,08 GB en 4 bits, aunque el modelo no publica pesos pre-cuantizados.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; cabe holgadamente en RTX 4090, RTX 3090, RTX 3060, GTX 1650 y similares. Tambien funciona en T4 de Google Colab y en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos anos, e incluso en entornos integrados con suficiente memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada y la unica oficial; dado que el codigo es propio y no un modelo estandar de la libreria, no se documenta compatibilidad con vLLM, TGI, llama.cpp, Ollama ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la demo de Gradio se indica que el modelo se ejecuta en CPU, pero de forma mas lenta, sin cifras concretas.

## Comparativa con modelos similares
No se han publicado comparativas frente a otros modelos en la informacion disponible. Los unicos datos comparativos que aporta el autor son frente a su propia version anterior, Inferno-Exp-1.0, con la misma arquitectura y tamano. Como referencia estructural, el modelo comparte tokenizador con Mistral-7B-v0.1, pero no hay datos que permitan una comparacion de rendimiento con otros modelos de ~76 millones de parametros.

## Limitaciones y advertencias
- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable; se debe usar para completar texto o puntuar continuaciones.
- Idioma unico: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Ventana de contexto limitada: 2048 tokens, insuficiente para documentos largos o historiales extensos.
- Razonamiento aritmetico fragil con multiples operaciones: la precision cae del 96,88 % con un operador al 27,00 % con tres operadores.
- Resultados de sentido comun y ciencias bajos: HellaSwag 27,85 %, ARC-Challenge 26,62 % y PIQA 58,49 %, propios de un modelo pequeno sin alineamiento.
- Riesgo de alucinacion alto en generacion libre: al no estar ajustado ni alineado, puede producir continuaciones plausibles pero incorrectas, especialmente fuera del dominio aritmetico.
- Sesgos: no se documenta analisis de sesgos; el corpus SLM_v3 no detalla su composicion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar avisos de licencia y atribucion; no hay restricciones adicionales documentadas por los autores en materia de uso.
- Requiere ejecucion con codigo remoto: el modelo se carga con `trust_remote_code=True`, lo que implica revisar el codigo del repositorio antes de ejecutarlo en entornos de produccion.
- Metricas no verificadas: todos los resultados proceden del model-index declarado por el autor con `verified: false`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de redactar la ficha, sin evidencia de uso en produccion por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/AlgoDriveAI__Inferno-Exp-1.5
- Modelo base: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.0
- Dataset ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark 2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset PIQA: https://huggingface.co/datasets/ybisk/piqa
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Demo interactiva (script Gradio para Google Colab): https://colab.research.google.com
