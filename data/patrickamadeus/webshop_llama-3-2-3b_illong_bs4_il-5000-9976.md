# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976

## Resumen

`webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. El modelo está especializado en la tarea WebShop, un entorno de compra en línea simulado en el que un agente debe navegar por un catálogo de productos, leer descripciones y ejecutar acciones para completar objetivos de compra sintéticos. El entrenamiento se realizó mediante SFT con LlamaFactory sobre las 15.678 filas expertas del conjunto de datos Early Experience de WebShop (`osunlp/early-experience`).

Se trata de un checkpoint intermedio: los pesos corresponden al paso 5.000 de un calendario de 9.976 pasos (aproximadamente 1,28 épocas sobre el conjunto de entrenamiento), por lo que no es el modelo final de la ejecución. El autor reporta un resultado de éxito del 37,9 % y una puntuación de 58,3 en 256 episodios de validación de WebShop. Es relevante como ejemplo reproducible de ajuste fino de un modelo de 3.600 millones de parámetros para agentes de interacción con entornos, con configuración de entrenamiento, hashes y commits documentados en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponibles (el modelo base Llama 3.2 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Benchmark de entrenamiento | WebShop (Early Experience, filas expertas) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.606.752.256 parámetros con atención causal estándar y contexto nativo de hasta 128.000 tokens en el modelo base. El ajuste fino se realizó con LlamaFactory en modo SFT y full fine-tune (no LoRA), con learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento son las 15.678 filas expertas liberadas de WebShop (`osunlp/early-experience`, `webshop/expert_sft.jsonl`), con un batch efectivo de 4 filas por paso. El calendario total es de 9.976 pasos (unas 1,28 épocas), y el checkpoint publicado corresponde al paso 5.000. No se documenta uso de RLHF, DPO ni decodificación especulativa. La ejecución se identifica como `NR_RUN=srrwsillong`, brazo `IL`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con la configuración exacta, hashes del dataset y commit de git en la carpeta `resume/` del repositorio.

## Capacidades

- Generación de texto y razonamiento en el dominio de WebShop: interpretar instrucciones de compra, descripciones de productos y estado del entorno.
- Toma de decisiones secuenciales en un entorno interactivo: seleccionar acciones de búsqueda, navegación y compra a lo largo de episodios de hasta 15 pasos.
- Seguimiento de instrucciones heredado del modelo base Instruct de Llama 3.2.
- Capacidades multilingües heredadas del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés según la documentación de Llama 3.2), aunque el ajuste fino se realizó únicamente sobre datos en inglés de WebShop.
- No se documenta soporte explícito de tool calling, function calling, modo de razonamiento extendido, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de agentes de compra en línea: el modelo puede ejecutarse como política de un agente en el entorno WebShop para medir tasas de éxito y puntuación en episodios de 15 pasos, tal como reporta el autor (37,9 de éxito, 58,3 de puntuación en 256 episodios).
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de SFT sobre filas expertas de WebShop, con configuración, hashes y commits documentados, para comparar variantes de entrenamiento (brazos, batch, calendarios).
- Punto de partida para ajuste adicional: al ser un checkpoint intermedio de un modelo de 3.600 millones de parámetros, puede reanudarse o continuarse el entrenamiento con datos propios del dominio de comercio electrónico.
- Prototipado de agentes de navegación web: integrado en un bucle de entorno que exponga observaciones textuales y acciones discretas, el modelo puede generar las acciones siguientes en tareas de búsqueda y selección de productos.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y observaciones para aumentar datos de entrenamiento de otros agentes en entornos similares.
- Experimentos de evaluación de robustez: al ser un checkpoint no final, permite estudiar el efecto del número de pasos de entrenamiento sobre el rendimiento en WebShop comparando snapshots intermedios.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop (validacion tipo verl-agent, 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos) | Tasa de exito | 37,9 | 15 pasos, temperatura 0,4, pesos del paso 5.000 de 9.976 |
| WebShop (misma configuracion) | Puntuacion | 58,3 | 15 pasos, temperatura 0,4, pesos del paso 5.000 de 9.976 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se proporcionan resultados del modelo base ni de otros checkpoints de la misma ejecucion para comparar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más memoria para el contexto (hasta 4.096 tokens) y overhead del runtime; en la práctica, entre 8 y 10 GB.
- VRAM estimada con cuantización de 8 bits: alrededor de 4 GB de pesos; con 4 bits, alrededor de 2,2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas con 8 GB usando cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con PyTorch; el formato publicado es safetensors, por lo que para llama.cpp u Ollama sería necesaria una conversión a GGUF.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976 | 3.606.752.256 | 4.096 tokens en entrenamiento (128.000 en el base) | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.606.752.256 | 128.000 tokens | Instrucciones generales | llama3.2 | Hugging Face, modelo oficial de Meta |
| Qwen2.5-3B-Instruct | 3.100 millones (aproximado) | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 millones (aproximado) | 128.000 tokens | Instrucciones generales | MIT | Hugging Face |

No se dispone de resultados comparativos de benchmarks entre este checkpoint y los modelos alternativos en la información proporcionada. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 5.000 de 9.976), no el modelo final de la ejecución; su rendimiento puede ser inferior al de snapshots posteriores.
- El ajuste fino se realizó únicamente sobre datos en inglés de WebShop; el rendimiento en otros idiomas o dominios no está documentado.
- El contexto efectivo durante el entrenamiento fue de 4.096 tokens, aunque el modelo base soporta 128.000; el comportamiento más allá de 4.096 tokens no está validado para esta especialización.
- Riesgo de alucinación heredado del modelo base y posible sobreajuste a las 15.678 filas expertas de WebShop (1,28 épocas), lo que puede degradar capacidades generales no relacionadas con la tarea.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución y cumplimiento de la Llama 3.2 Community License; es necesario revisar sus términos antes de un uso en producción.
- No se documentan sesgos específicos del ajuste fino; los sesgos del modelo base Llama 3.2 aplican.
- El repositorio tiene 24 descargas y 0 likes, sin validación comunitaria ni resultados de terceros; el único dato de rendimiento es el reportado por el autor.
- No se publican pesos cuantizados ni conversiones a GGUF; el despliegue en llama.cpp u Ollama requiere conversión manual.
- No se documenta soporte de tool calling ni de agentes multi-paso fuera del entorno WebShop.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.5000.9976
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
