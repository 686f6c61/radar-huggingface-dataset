# shoumenchougou/RWKV7-G1m-1.5B-GGUF

## Resumen

RWKV7-G1m-1.5B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 "Goose" de 1.500 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7 es una arquitectura de lenguaje autorregresiva sin atención (attention-free), de tipo recurrente, que sustituye el mecanismo de atención clásico y su caché KV de tamaño creciente por un estado recurrente de tamaño constante. Esto implica que el coste de inferencia por token generado es fijo, independiente de la longitud de la secuencia previa, manteniendo a la vez un entrenamiento paralelizable.

El modelo es relevante para desarrolladores que necesitan ejecutar un LLM local en hardware modesto con un consumo de memoria predecible: al no crecer el estado con el contexto, la huella de memoria durante la generación es estable incluso con ventanas de hasta 65.536 tokens. Esta ficha concreta empaqueta los pesos en GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16) para su uso con Ollama 0.33.2 o superior y llama.cpp, con licencia Apache 2.0.

Conviene subrayar que se trata de un modelo base, no de un asistente afinado con instrucciones ni alineado en seguridad; la model card incluye plantillas conversacionales, pero advierte que el seguimiento de instrucciones puede ser inconsistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 "Goose", recurrente sin atención (attention-free), causal-LM |
| Parametros totales | 1.527.799.808 (1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales en .pth; safetensors como dato de referencia) |

## Arquitectura y entrenamiento

RWKV-7, denominado "Goose", es un modelo de lenguaje causal con arquitectura recurrente que prescinde por completo del mecanismo de atención. En lugar de mantener una caché KV que crece linealmente con la longitud del contexto, conserva un estado recurrente de tamaño constante, lo que da lugar a un coste computacional fijo por token generado y a un uso de memoria estable durante la inferencia. La propiedad de estado fijo describe únicamente el estado de secuencia de la arquitectura; el consumo total de memoria sigue dependiendo de los pesos seleccionados, del runtime, de la configuración de contexto, del tamaño de lote y del backend de hardware.

El checkpoint G1m corresponde a una revisión concreta del modelo base BlinkDL/rwkv7-g1, cuyo fichero original (rwkv7-g1m-1.5b-20261130-ctx65536.pth) tiene 3.055.444.605 bytes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones adicionales más allá de la propia arquitectura recurrente sin atención descrita en el paper arXiv:2503.14456. La model card indica que el GGUF embebe la plantilla Jinja de chat original en tokenizer.chat_template, mientras que Ollama emplea una plantilla Go explícita para conversaciones estándar.

## Capacidades

- Generación de texto causal en 12 idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Interfaz conversacional mediante plantillas de prompt incluidas (plantilla Jinja embebida y plantilla Go para Ollama), pese a ser un modelo base.
- Modo de razonamiento con etiquetas think: la plantilla de Ollama abre la etiqueta cuando el flag .Think está activo y emite las etiquetas completas vacías cuando está desactivado.
- Inferencia con estado recurrente de tamaño constante, lo que permite mantener contextos largos sin crecimiento de la caché.
- Compatibilidad con llama.cpp y Ollama 0.33.2 o superior.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales locales en hardware de consumo: con el fichero Q6_K (1,24 GiB) el modelo puede ejecutarse en portátiles sin GPU dedicada mediante Ollama, ofreciendo respuestas multi-turno con una huella de memoria estable gracias al estado recurrente de tamaño constante.
- Generación de texto en dispositivos con recursos limitados: la cuantización Q4_K_M (0,95 GiB) permite desplegar el modelo en entornos embebidos o contenedores con poca RAM, manteniendo la ventana de 65.536 tokens configurable.
- Procesamiento de documentos largos: la ventana de contexto de 65.536 tokens, combinada con el coste fijo por token, lo hace adecuado para resumir o extraer información de textos extensos sin el crecimiento de memoria típico de los transformers con atención.
- Prototipado de pipelines multilingües: al cubrir 12 idiomas, sirve para experimentar con traducción, clasificación o generación en varios idiomas antes de invertir en modelos mayores.
- Servicio de inferencia de bajo coste: al no requerir caché KV creciente, el throughput por token se mantiene estable en secuencias largas, lo que simplifica el dimensionamiento de servidores en despliegues con llama.cpp.
- Investigación en arquitecturas recurrentes: útil para comparar el comportamiento de RWKV-7 frente a transformers de tamaño similar en tareas de generación y perplejidad, con la ventaja de poder ejecutarse en una sola GPU o en CPU.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y en formato GGUF/FP16, puede servir como punto de partida para adaptaciones posteriores en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según fichero: Q4_K_M 0,95 GiB, Q5_K_M 1,09 GiB, Q6_K 1,24 GiB, Q8_0 1,58 GiB, FP16 2,87 GiB; el consumo total de memoria depende además del runtime, contexto, lote y backend.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con al menos 2-4 GB de VRAM libre debería alojar las cuantizaciones pequeñas.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4090 o equivalentes, así como en CPU.
- Opciones de despliegue: Ollama 0.33.2 o superior (con el Modelfile.ollama incluido) y llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; estructuralmente, el coste por token es constante independientemente de la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| RWKV7-G1m-1.5B-GGUF | 1,5B | 65.536 | Recurrente sin atención | Apache 2.0 | GGUF |
| Modelos transformer de ~1,5B con licencia permisiva | ~1,5B | variable (4K-128K) | Transformer con atención | variable | safetensors, GGUF |
| Alternativas recurrentes/SSM de tamaño similar | ~1-3B | variable | SSM/híbrida | variable | variable |

No se dispone en la información proporcionada de datos de rendimiento comparativos con modelos concretos; la comparativa se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Es un modelo base, no un asistente afinado con instrucciones ni alineado en seguridad: puede no seguir instrucciones de forma consistente.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas.
- Las cuantizaciones pequeñas reducen el almacenamiento y la memoria en tiempo de ejecución a costa de cierta pérdida de calidad en la salida.
- El tamaño del fichero no garantiza el uso total de RAM o VRAM; este depende del contexto, lote, runtime y hardware.
- La longitud de contexto de 65.536 tokens está configurada en el Modelfile, pero su comportamiento efectivo en secuencias muy largas no está validado en la información disponible.
- Cobertura multilingüe declarada para 12 idiomas, sin datos sobre calidad relativa por idioma.
- Requiere Ollama 0.33.2 o superior para el flujo documentado; versiones anteriores pueden no soportar RWKV-7.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base conviene evaluar su comportamiento antes de llevarlo a producción.
- Las etiquetas think de la plantilla de Ollama difieren intencionadamente de las etiquetas parciales de la plantilla Jinja original, lo que puede afectar a la reproducibilidad entre backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1m-1.5B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/336a1f0f7464e91992b4623cbab0ff1374cae0af/rwkv7-g1m-1.5b-20261130-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial de RWKV: https://www.rwkv.com/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
