# UraionLabs/uraion-forge-2b-gguf

## Resumen

Uraion Forge 2B GGUF es la distribucion optimizada para inferencia local del modelo Uraion Forge 2B, desarrollado por Uraion Labs a partir del modelo base openbmb/MiniCPM5-2B. Se trata de un modelo de 2.516.756.480 parametros (aproximadamente 2.500 millones) orientado a razonamiento cuantitativo y ejecucion de herramientas agente en entornos de borde, empaquetado en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan.ai.

El modelo parte de una arquitectura transformer de tipo Llama y ha sido ajustado para tareas de function calling y razonamiento multi-turno, con una ventana de contexto nativa de 16.384 tokens ampliable hasta 131.072 mediante RoPE. Su propuesta principal es ofrecer ejecucion local determinista en hardware de consumo, incluyendo Apple Silicon (M1 a M6) y dispositivos embebidos como Raspberry Pi, con un footprint que puede situarse por debajo de 1 GB en las cuantizaciones dinamicas mas agresivas.

La relevancia de esta publicacion radica en el uso de Unsloth Dynamic Quantization 2.0, una tecnica de cuantizacion heterogenea guiada por matriz de importancia que preserva las capas sensibles (embeddings, cabeza de salida y proyecciones de atencion) en precision alta mientras comprime las capas MLP redundantes. El autor declara una fiabilidad de tool calling del 90,5 por ciento en las configuraciones dinamicas, lo que lo posiciona como una opcion practica para agentes ligeros en produccion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens nativos; hasta 131.072 con RoPE |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, dynamic_q4_k_xl, dynamic_q3_k_l, dynamic_q2_k_l |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) |

## Arquitectura y entrenamiento

El modelo se construye sobre MiniCPM5-2B, una arquitectura transformer de tipo Llama con vocabulario de 73.440 tokens. El ajuste realizado por Uraion Labs se orienta a razonamiento cuantitativo y ejecucion de herramientas en modo agente multi-turno, aunque la model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset de ajuste. No se especifica si se emplearon tecnicas de RLHF o DPO durante el post-entrenamiento.

La innovacion tecnica mas destacada es la cuantizacion dinamica de Unsloth (Dynamic Quantization 2.0), que aplica precisiones heterogeneas por tipo de tensor segun una matriz de importancia calculada sobre un dataset de calibracion de tipo agente. Los embeddings de tokens y la cabeza de salida del modelo se mantienen en Q8_0 o FP16, las proyecciones de atencion (Q, K, V y output) en Q5_K o Q6_K, y las proyecciones MLP (gate, up, down), que suponen cerca del 65 por ciento de los parametros, se comprimen hasta Q2. El objetivo declarado es evitar el "perplexity cliff" tipico de los modelos sub-3B cuantizados de forma uniforme, que degrada el formato JSON y la fidelidad de los parametros en llamadas a herramientas.

## Capacidades

- Generacion de texto y razonamiento cuantitativo, con enfasis en calculo numerico y respuestas deterministas.
- Function calling y tool calling con salida estructurada en JSON; el autor declara una fiabilidad del 90,5 por ciento en configuraciones dinamicas.
- Razonamiento agente multi-turno con mantenimiento de estado a lo largo de la conversacion.
- Recuperacion de informacion en contexto largo (needle retrieval) hasta 16.384 tokens nativos.
- Capacidades multilingues limitadas al ingles segun la model card.
- Ejecucion en CPU y GPU de gama baja, incluidos dispositivos Apple Silicon y embebidos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido con etiquetas think en la informacion disponible.

## Casos de uso

- Agentes locales de automatizacion de escritorio: el modelo puede ejecutar llamadas a funciones del sistema operativo en un portatil sin conexion, aprovechando su formato GGUF y su compatibilidad con Ollama y llama.cpp para invocar herramientas de ficheros, shell o APIs locales.
- Asistente de extraccion de datos estructurados: su entrenamiento en salida JSON y su fiabilidad de tool calling declarada lo hacen adecuado para convertir texto libre en registros con esquema fijo dentro de pipelines ETL ligeros.
- Razonamiento cuantitativo en hojas de calculo o herramientas financieras: el ajuste especifico en tareas numericas permite usarlo como motor de calculo y validacion de formulas en asistentes de contabilidad o presupuestos.
- Automatizacion en dispositivos embebidos: con cuantizaciones dinamicas por debajo de 1 GB, puede desplegarse en Raspberry Pi o Linux embebido para tareas de clasificacion, enrutamiento de comandos y agentes de monitorizacion.
- Prototipado rapido de agentes en Apple Silicon: gracias al soporte Metal en llama.cpp y a los tags especificos para M1 a M6, sirve para iterar sobre disenos de agentes en un MacBook sin GPU dedicada.
- Enrutador de intenciones en pipelines multi-modelo: su bajo coste de inferencia permite usarlo como primera etapa que clasifica consultas y decide que modelo mayor invocar, reduciendo latencia y coste en arquitecturas de cascada.
- Generacion de codigo asistida en entornos con restricciones de red: al ejecutarse localmente, puede ofrecer autocompletado y explicacion de fragmentos sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada por el autor es una fiabilidad de tool calling del 90,5 por ciento en configuraciones de cuantizacion dinamica, sin especificar el conjunto de evaluacion ni el protocolo de medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en F16, 1,4 GB en Q8_0, 1,1 GB en Q4_K_M y por debajo de 1 GB en las variantes dynamic_q2_k_l y dynamic_q3_k_l.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para F16 con contexto completo; A100 y H100 no son necesarias y aportarian poco por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, asi como en iGPU y en Apple Silicon unificado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan.ai; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla el mecanismo.
- Latencia y throughput estimados: no disponibles. El autor menciona ejecucion "sub-millisecond" en el resumen ejecutivo, pero sin especificar hardware ni condiciones de medicion, por lo que no debe tomarse como dato de rendimiento verificable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uraion Forge 2B GGUF | 2,52B | 16k (131k con RoPE) | Apache 2.0 | GGUF | Ajuste para agentes y tool calling, cuantizacion dinamica Unsloth |
| openbmb/MiniCPM5-2B | 2,5B (aprox.) | No disponible en la informacion | No disponible en la informacion | Safetensors | Modelo base del que deriva Forge 2B |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Alternativa multilingue con contexto mayor y soporte de tool calling |
| Llama 3.2 3B Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community License | Safetensors, GGUF | Contexto largo nativo, licencia con restricciones para grandes despliegues |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas puede degradar la calidad y el formato de las respuestas.
- No se han publicado evaluaciones independientes de sesgo, toxicidad o alucinacion; se desconoce el comportamiento en dominios sensibles.
- La fiabilidad de tool calling del 90,5 por ciento implica que aproximadamente una de cada diez llamadas puede fallar o producir JSON invalido, por lo que en produccion conviene validar y reintentar las salidas.
- Las cuantizaciones de 2 y 3 bits, aunque sean dinamicas, siguen siendo agresivas para un modelo de este tamano; el propio autor reconoce el riesgo de degradacion si no se aplica la matriz de importancia.
- La ventana de 131.072 tokens depende de configuracion RoPE y no de entrenamiento nativo, por lo que la calidad en contextos muy largos puede no mantenerse.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base MiniCPM5-2B deberia verificarse por separado para confirmar la compatibilidad de licencias.
- El modelo tiene 698 descargas y cero likes en el momento de la ficha, lo que indica una adopcion todavia muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/uraion-forge-2b-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Sitio web de Uraion Labs: https://www.uraionlabs.com/
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Ollama: https://ollama.com/
- LM Studio: https://lmstudio.ai/
- Jan.ai: https://jan.ai/
