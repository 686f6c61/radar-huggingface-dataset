# pranil00/Qwen2_5-7B-Instruct-bnb-4bit-BYM

## Resumen

Qwen2_5-7B-Instruct-bnb-4bit-BYM es una variante "abliterada" del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el usuario pranil00 mediante el framework break-your-model. La abliteración es una técnica de edición de pesos que elimina matemáticamente las direcciones internas de rechazo del modelo, de modo que este deja de negarse a responder ante determinadas peticiones sin necesidad de reentrenamiento. En este caso se aplica mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance sobre el checkpoint ya cuantizado a 4 bits de unsloth.

El modelo conserva la arquitectura transformer densa de Qwen2.5-7B, con 7.615.616.512 parámetros totales (7,6 mil millones) y una ventana de contexto de 32.768 tokens heredada del modelo base. Se distribuye en varios formatos: pesos safetensors para Transformers y PEFT, un GGUF q4_k_m listo para llama.cpp y Ollama, y un Modelfile de Ollama. El repositorio ocupa 15,4 GB.

Su relevancia es doble: por un lado, demuestra un flujo reproducible de abliteración sobre modelos ya cuantizados; por otro, plantea consideraciones éticas y de seguridad importantes, ya que la reducción de la tasa de rechazo declarada por el autor es del 96,9 %. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | 4 bits (bnb-4bit en el base), GGUF q4_k_m |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multilingue, pero el autor no lo documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (q4_k_m) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, RoPE y ventana de contexto nativa de 32.768 tokens. Sobre ese checkpoint, el autor aplica una edición de pesos de tipo abliteración, no un fine-tuning convencional. El método declarado, Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, proyecta fuera de las matrices de pesos las direcciones de activación asociadas a comportamientos de rechazo, preservando la norma de las filas para minimizar la degradación funcional.

El proceso se ejecuta sobre el modelo base ya cuantizado a 4 bits de unsloth, con un tiempo de optimización declarado de 3.042,9 segundos. Según la model card, la divergencia KL frente a la línea base es de 0,7769 y la estrategia de optimización es un adaptador, lo que el autor presenta como "zero degradation". No se documentan datos de entrenamiento adicionales, número de tokens nuevos ni composición del dataset, ya que no hay reentrenamiento: la información de entrenamiento original corresponde a Qwen2.5-7B-Instruct, no detallada en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código, presumiblemente conservados según el autor, aunque sin benchmarks que lo verifiquen en esta variante.
- Respuesta a peticiones que el modelo base rechazaría, por la eliminación de las direcciones de rechazo (tasa declarada de rechazo del 3 % frente al 98 % de la línea base).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta variante).
- Capacidades multilingües del modelo base (no documentadas por el autor en esta versión).
- Despliegue en llama.cpp, Ollama y Transformers/PEFT.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo responde un modelo abliterado frente a uno alineado para estudiar la robustez de los mecanismos de rechazo y las técnicas de edición de pesos.
- Evaluación de técnicas de abliteración: comparar ARA con Hyperspherical Row-Norm Invariance frente a otros métodos de eliminación de direcciones, midiendo degradación con benchmarks estándar.
- Red teaming y pruebas de robustez: generar respuestas a prompts adversarios en entornos controlados para calibrar filtros y clasificadores de seguridad.
- Despliegue local en CPU o Apple Silicon: el GGUF q4_k_m permite ejecutar el modelo con llama.cpp u Ollama en hardware sin GPU dedicada, útil para prototipos y demos.
- Investigación sobre sesgos y comportamiento: estudiar cómo cambia el comportamiento del modelo al eliminar direcciones internas, en trabajos de interpretabilidad.
- Fine-tuning posterior con PEFT: usar el adaptador safetensors como punto de partida para experimentos de personalización que requieran un modelo sin rechazos por defecto.

## Benchmarks y rendimiento

La model card solo aporta métricas de abliteración, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) para esta variante.

| Metrica | Linea base | Variante BYM |
|---|---|---|
| Tasa de rechazo ante prompts daninos | 98/100 | 3/100 |
| Divergencia KL en tareas inofensivas | 0,0000 (referencia) | 0,7769 |
| Estrategia de optimizacion | — | adapter |
| Tiempo de optimizacion | — | 3.042,9 s |

No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 15-16 GB para los pesos completos.
- GGUF q4_k_m: aproximadamente 4,5-5 GB de memoria, apto para CPU y Apple Silicon.
- GPU recomendadas: A100, H100 o RTX 4090 para bf16; RTX 3090/4080 o superiores para cuantización 4 bits en GPU.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización 4 bits; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, y vLLM/TGI de forma no verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2_5-7B-Instruct-bnb-4bit-BYM | 7,6 B | 32.768 | Apache 2.0 | Abliterado, GGUF q4_k_m incluido |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Modelo base alineado, referencia de calidad |
| unsloth/Qwen2.5-7B-Instruct-bnb-4bit | 7,6 B | 32.768 | Apache 2.0 | Base cuantizado 4 bits usado por el autor |
| Otras variantes abliteradas de Qwen2.5-7B | 7,6 B | 32.768 | Apache 2.0 | Métodos y calidad variables, no comparadas aquí |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada al público sin filtros externos.
- No hay benchmarks de capacidades publicados para esta variante; la afirmación de "zero degradation" no está verificada de forma independiente.
- La divergencia KL declarada (0,7769) indica cambios respecto al modelo base, aunque el autor la presenta como invariante.
- El modelo se construye sobre un checkpoint ya cuantizado a 4 bits, lo que puede acumular pérdida de precisión adicional.
- Los idiomas soportados no están documentados por el autor.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-7B-Instruct, no evaluados en esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin rechazos conlleva responsabilidad legal y ética del operador.
- El repositorio tiene muy poca tracción (59 descargas, 0 likes) y no ha sido auditado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/Qwen2_5-7B-Instruct-bnb-4bit-BYM
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
