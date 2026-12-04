# Yacinthe38/HIAAC-Meta3-Mistral-7B

## Resumen

HIAAC-Meta3-Mistral-7B es un adaptador PEFT (LoRA/QLoRA) publicado por el usuario Yacinthe38 sobre el modelo base mistralai/Mistral-7B-v0.3. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que debe cargarse junto al modelo base de Mistral AI para poder utilizarse. El repositorio tiene un tamano de 0,1 GB, coherente con un adaptador de bajo rango y no con los pesos completos de un modelo de 7.000 millones de parametros.

La model card publicada es practicamente la plantilla por defecto de Hugging Face sin cumplimentar: no incluye descripcion del modelo, autores, datos de entrenamiento, evaluacion ni casos de uso previstos. La unica informacion tecnica concreta es la configuracion de cuantizacion bitsandbytes empleada durante el entrenamiento (QLoRA de 4 bits, tipo fp4, sin doble cuantizacion y con dtype de computo float32) y la version de PEFT utilizada (0.6.2).

Por tanto, esta ficha se limita a documentar los datos verificables del repositorio y del modelo base subyacente. Cualquier dato sobre el proposito del ajuste fino, el dataset empleado o el rendimiento obtenido no esta disponible en la informacion proporcionada. El nombre "HIAAC" sugiere una posible vinculacion con un grupo de investigacion (posiblemente el Instituto de Investigacion en Informatica de Albacete, I3A, o similar), pero esto no se confirma en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Mistral-7B-v0.3); el repositorio contiene un adaptador PEFT |
| Parametros totales | 7.248 millones (modelo base Mistral-7B-v0.3); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Mistral-7B-v0.3) |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4 bits (bitsandbytes, fp4, sin doble cuantizacion, compute dtype float32); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible en la model card (el modelo base Mistral-7B-v0.3 esta entrenado principalmente en ingles y frances, con soporte limitado de otros idiomas) |
| Licencia | No disponible |
| Formato de pesos | Pesos de adaptador PEFT (libreria peft); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-v0.3 es un transformer decoder-only de 7.248 millones de parametros con atencion de ventana deslizante (sliding window attention), activacion SwiGLU, RMSNorm y embeddings rotatorios (RoPE). Su contexto nativo es de 32.768 tokens. El adaptador aqui publicado se entrena mediante PEFT, lo que implica que solo se actualiza un subconjunto reducido de parametros adicionales mientras el modelo base permanece congelado.

Segun la informacion de la model card, el entrenamiento utilizo cuantizacion de 4 bits de bitsandbytes (QLoRA): carga en 4 bits activada, tipo de cuantizacion fp4, doble cuantizacion desactivada, dtype de computo float32 y almacenamiento de cuantizacion en uint8. La version de PEFT empleada fue la 0.6.2. No se especifican el dataset de entrenamiento, el numero de tokens, la composicion de los datos, la existencia de RLHF/DPO ni hiperparametros de entrenamiento (rango del LoRA, alpha, tasa de aprendizaje, epocas).

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Mistral-7B-v0.3.
- Generacion de codigo y resolucion de problemas matematicos basicos, en la medida en que lo soporte el modelo base.
- Capacidades multilingues limitadas: el modelo base esta optimizado para ingles y frances, con rendimiento inferior en castellano y otros idiomas.
- Soporte de tool calling / function calling: no confirmado en el adaptador; el modelo base no incluye un formato de tool calling nativo documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El proposito especifico del ajuste fino (que tarea o dominio mejora respecto al base) no esta documentado.

## Casos de uso

- Experimentacion academica con QLoRA: el adaptador sirve como ejemplo reproducible de ajuste fino eficiente en memoria sobre Mistral-7B-v0.3, util para investigacion sobre PEFT.
- Prototipado rapido de tareas de generacion de texto en ingles o frances, cargando el adaptador sobre el modelo base con la libreria peft.
- Evaluacion comparativa de adaptadores: permite medir el efecto del ajuste fino frente al modelo base en un benchmark propio, siempre que se documente el dataset de origen.
- Investigacion sobre tecnicas de cuantizacion: la configuracion QLoRA registrada (fp4, compute float32) puede replicarse o contrastarse en estudios de eficiencia.
- Base para ajustes posteriores: al ser un adaptador ligero (0,1 GB), puede combinarse o servir de punto de partida para nuevos entrenamientos con PEFT.
- Despliegue en entornos con recursos limitados: al requerir solo el adaptador junto al base, el coste de almacenamiento adicional es minimo, aunque la inferencia sigue necesitando cargar los 7B parametros del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Mistral-7B-v0.3: aproximadamente 14-16 GB en fp16/bf16; 5-6 GB en cuantizacion de 4 bits (GGUF Q4_K_M o GPTQ/AWQ 4 bits); 8-9 GB en 8 bits.
- El adaptador PEFT anade un consumo marginal de memoria (0,1 GB en disco) y puede fusionarse con el modelo base o cargarse en tiempo de inferencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4060 Ti 16 GB o RTX 3060 12 GB para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en 4 bits en GPUs con 8 GB o mas (con contexto reducido), y en fp16 en GPUs de 16-24 GB.
- Opciones de despliegue: vLLM (previa fusion del adaptador), TGI, llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), transformers + peft para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles para este adaptador; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HIAAC-Meta3-Mistral-7B (este) | 7B (base) + adaptador | 32.768 (base) | No disponible | Hugging Face, 0 descargas, 0 likes |
| mistralai/Mistral-7B-v0.3 | 7B | 32.768 | Apache 2.0 | Hugging Face, ampliamente utilizado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Apache 2.0 | Hugging Face, con ajuste instructivo y tool calling |
| Adaptadores LoRA comunitarios sobre Mistral-7B | 7B (base) + adaptador | 32.768 (base) | Variable segun autor | Hugging Face, calidad y documentacion muy dispares |

El rendimiento relativo de este adaptador frente a las alternativas no puede evaluarse sin benchmarks publicados.

## Limitaciones y advertencias

- La model card no documenta el proposito del ajuste fino, el dataset ni la evaluacion; no es posible verificar que el adaptador mejore al modelo base en ninguna tarea.
- Licencia no especificada: no se puede confirmar el uso comercial del adaptador. El modelo base Mistral-7B-v0.3 se distribuye bajo Apache 2.0, pero la licencia del adaptador es independiente y no esta declarada.
- Riesgo de alucinacion inherente al modelo base, no mitigado ni evaluado en este adaptador.
- Sesgos potenciales heredados del corpus de entrenamiento del modelo base (predominantemente ingles y frances), sin documentacion de mitigacion.
- Idiomas: sin garantias de rendimiento en castellano; el modelo base esta optimizado para ingles y frances.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa.
- El adaptador requiere el modelo base mistralai/Mistral-7B-v0.3 para funcionar; no es un modelo autonomo.
- Fecha de creacion del repositorio (2026-12-04) posterior a la fecha actual de referencia habitual; conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.
- No apto para produccion sin una evaluacion propia previa: ausencia total de benchmarks, documentacion y garantias de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yacinthe38/HIAAC-Meta3-Mistral-7B
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de bitsandbytes: https://huggingface.co/docs/bitsandbytes
