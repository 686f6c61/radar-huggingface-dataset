# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el conjunto de datos Expert SFT de WebShop, publicado por el usuario `patrickamadeus` dentro del proyecto `imagined-experience`. El modelo está especializado en la tarea de compra online simulada de WebShop, un entorno de agentes donde el modelo debe navegar un catálogo de productos mediante acciones de texto para cumplir un objetivo sintético.

Se trata de un snapshot en el paso 4.000 de un plan de 9.976 pasos (aproximadamente 1,02 épocas sobre 15.678 filas expertas), entrenado con LlamaFactory en precisión bf16, learning rate 1e-5, programación coseno con 3 % de warmup y AdamW paginado de 8 bits. No es un modelo generalista: es un artefacto de investigación orientado a evaluar el ajuste por imitación (behavior cloning) en entornos de agente.

Su relevancia es acotada pero útil para quien investigue agentes de decisión secuencial con modelos pequeños: muestra qué rendimiento alcanza un Llama 3.2 de 3B tras 4.000 actualizaciones de optimizador con lote efectivo de 4 filas, con métricas reportadas de éxito del 15,6 % y puntuación de 54,7 en 256 episodios de validación de WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no especificada por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin declaración explícita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 B parámetros con atención causal estándar y contexto nativo de 128.000 tokens en el modelo base, aunque el ajuste se realizó con longitud máxima de 4.096 tokens. El ajuste es completo (todos los pesos se actualizan), no LoRA ni QLoRA.

El entrenamiento se ejecutó con LlamaFactory en modo SFT, learning rate 1e-5, programación coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits y semilla 0. El conjunto de datos son 15.678 filas expertas del archivo `osunlp/early-experience` (`webshop/expert_sft.jsonl`). El checkpoint corresponde al paso 4.000 de un plan de 9.976 pasos con lote efectivo de 4 filas por paso (una actualización de optimizador por paso), lo que equivale a 1,02 épocas sobre el conjunto. El estado del optimizador no se publica; solo los pesos. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Ejecución de políticas de agente en el entorno WebShop: selección de acciones de navegación y compra a partir de observaciones textuales.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos (configuración de evaluación reportada).
- Formato de salida orientado a acciones de entorno (no se documenta tool calling genérico ni function calling).
- Capacidades multilingües: no documentadas explícitamente; dependen del modelo base.
- No se documenta modo de razonamiento extendido, visión, audio ni otras modalidades.

## Casos de uso

- Investigación en ajuste por imitación para agentes: el checkpoint permite reproducir y comparar curvas de aprendizaje en WebShop frente a otros brazos del mismo proyecto (`ILlong` frente a otras variantes del repositorio `imagined-experience`).
- Evaluación de políticas de compra simulada: sirve como política base para medir éxito y puntuación en el entorno WebShop con los mismos parámetros de evaluación (256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4).
- Línea base para métodos de refuerzo o búsqueda: al ser un snapshot intermedio de un SFT, es un punto de partida natural para comparar contra políticas entrenadas con RL o con datos expertos adicionales.
- Estudio de escalado de datos expertos: con 15.678 filas y 1,02 épocas, permite analizar si más datos expertos o más épocas mejoran el éxito en la tarea.
- Análisis de fallos en agentes pequeños: un 3B con éxito del 15,6 % es útil para caracterizar modos de error (bucles, acciones inválidas, objetivos mal interpretados) antes de escalar a modelos mayores.
- Prototipado de entornos de compra conversacional: se puede integrar en un bucle de agente local con llama.cpp u Ollama para pruebas de concepto de bajo coste, siempre que se respete la licencia Llama 3.2.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WebShop success rate | 15,6 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop score | 54,7 | Mismas condiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones habituales para un modelo de 3,6 B, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para lotes grandes y evaluación por lotes; RTX 4090 (24 GB) para inferencia y evaluación individual.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en bf16 y en GPUs de 8 GB o menos con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; el autor no documenta un pipeline específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976 | 3,6 B | 4.096 (entrenamiento) | Agente WebShop (SFT parcial) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | Instrucciones generales | MIT | Hugging Face |

No se dispone de resultados comparativos de WebShop para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 9.976), no el modelo final del plan de entrenamiento; su rendimiento puede ser inferior al de un checkpoint completado.
- El éxito reportado en WebShop es bajo (15,6 %), lo que limita su uso en producción como agente autónomo de compra.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin reconstruirlo.
- Licencia `llama3.2`: impone restricciones de uso comercial y obligaciones de atribución y de política aceptable de Llama; hay que revisar los términos antes de cualquier despliegue.
- No se documentan idiomas soportados ni sesgos específicos; los sesgos del modelo base Llama 3.2 pueden persistir tras el ajuste.
- Riesgo de alucinación en la generación de acciones o descripciones de productos fuera del dominio de WebShop.
- El contexto de entrenamiento se limita a 4.096 tokens aunque el modelo base soporte 128.000; el comportamiento con contextos más largos no está validado.
- No se documenta soporte de tool calling ni de agentes fuera del entorno WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Expert SFT de WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
