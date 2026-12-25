# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M-CIx-Long-Context es un checkpoint experimental de generacion de texto desarrollado por el usuario reaperdoesntknow, derivado por fine-tuning del modelo base AxiomicLabs/GPT-X2-125M. Se trata de un modelo causal decoder-only de 126 millones de parametros (126.006.398 segun los metadatos del Hub) orientado a investigacion en contextos largos y en codificacion posicional mediante RoPE, YaRN y un mecanismo propietario denominado Symplectic Metric-RoPE Governor.

La relevancia del modelo reside en su enfoque experimental: combina una arquitectura compacta con GQA (9 cabezas de consulta y 3 de clave/valor), RMSNorm, SwiGLU y embeddings atados, junto con utilidades de entrenamiento basadas en CIxOpt, un optimizador heterogeneo que enruta distintos tipos de parametros hacia actualizaciones de estilo AdamW, Lion, AdaMax o ASGD. El contexto maximo declarado en la configuracion es de 32.768 posiciones.

El repositorio se publica bajo licencia Apache 2.0, esta implementado con codigo personalizado compatible con Hugging Face Transformers y esta disponible unicamente en ingles. Su uso previsto es la investigacion, las ablaciones de arquitectura y el fine-tuning continuado, no el despliegue en produccion de alta responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (GPT-X2), 30 bloques, GQA, RoPE/YaRN, RMSNorm, SwiGLU |
| Parametros totales | 126.006.398 (126M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 posiciones (max_position_embeddings) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers con custom_code) |

Configuracion destacada: vocab_size 32.768, hidden_size 576, num_hidden_layers 30, num_attention_heads 9, num_key_value_heads 3, head_dim 64, intermediate_size 1.536, rope_theta 100.000,0, rms_norm_eps 1e-6, tie_word_embeddings true.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal decoder-only de 30 bloques con dimension oculta de 576 y MLP de tipo SwiGLU con dimension intermedia de 1.536. La atencion usa Grouped-Query Attention con 9 cabezas de consulta y 3 cabezas de clave/valor (ratio 3:1), con dimension de cabeza de 64. La normalizacion es RMSNorm con epsilon 1e-6 y los embeddings de entrada y salida estan atados. El soporte posicional se basa en RoPE (theta 100.000) con escalado opcional de estilo YaRN y gestion de position IDs compatible con left-padding, ademas de cache dinamica para generacion.

El checkpoint incorpora un mecanismo experimental llamado Symplectic Metric-RoPE Governor, que modula las frecuencias rotacionales mediante una capa de control de espacio de fase aprendida, con estado de reloj global tipo Hamiltoniano, estados de reloj locales por capa, modulos de proyeccion metrica y deltas de masa y espin. Las proyecciones del governor se inicializan de forma que el comportamiento parte del RoPE estandar antes de aprender desviaciones; incluye terminos opcionales de regularizacion del reloj y reordenamiento del estado de reloj seguro para beam search. El entrenamiento se diseno en torno a CIxOpt, un optimizador heterogeneo que combina actualizaciones adaptativas AdamW, momentum de signo tipo Lion, enrutado AdaMax, promediado tipo ASGD, centralizacion de gradientes, decaimiento de peso desacoplado y estado del optimizador en fp32 para seguridad de parametros fp16/bf16. No se proporcionan datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles.
- Modelado de contexto largo hasta 32.768 posiciones, con soporte de YaRN y del governor RoPE experimental.
- Cache dinamica para generacion y manejo de position IDs con left-padding.
- Comportamiento seguro de la funcion de perdida cuando las etiquetas estan enmascaradas.
- Soporte para fine-tuning continuado e investigacion de codificacion posicional.
- Reordenamiento seguro del estado de reloj para busqueda por haz (beam search).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de codificacion posicional: el checkpoint permite comparar RoPE, YaRN y el Symplectic Metric-RoPE Governor en tareas de modelado de lenguaje con contextos de hasta 32.768 tokens.
- Experimentos de optimizadores: sirve para estudiar el comportamiento de CIxOpt frente a AdamW en modelos compactos con parametros de distinto tipo (matrices de proyeccion, normalizacion, embeddings).
- Ablaciones de arquitectura: al ser un modelo de 126M con configuracion documentada, es adecuado para pruebas controladas de GQA, SwiGLU o RMSNorm.
- Fine-tuning de instrucciones a pequena escala: puede usarse como base para prototipos de ajuste instruccional en ingles en entornos con recursos limitados.
- Prototipos locales de generacion de texto: cabe en GPU de consumo y sirve para validar pipelines de transformers con codigo personalizado.
- Evaluacion de estabilidad de generacion en contextos largos: util para medir degradacion de la coherencia en ventanas extendidas sin necesidad de grandes recursos.
- Docencia y formacion: util en cursos de procesamiento del lenguaje natural para demostrar modificaciones de RoPE y de optimizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que los resultados de benchmarks no estan incluidos.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, aproximadamente 250-300 MB para pesos, mas overhead de cache KV y activaciones; en fp32, en torno a 500 MB solo de pesos.
- GPU recomendadas: cualquier GPU moderna con 4 GB o mas de VRAM; A100, H100 o L4 son sobredimensionadas pero aptas. Tambien funciona en CPU para pruebas.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4090, RTX 4070 y similares con 8-24 GB, incluso con contextos largos al ser un modelo de 126M.
- Opciones de despliegue: Hugging Face Transformers con custom_code y trust_remote_code activado; no se documentan empaquetados GGUF para llama.cpp, Ollama ni TGI. vLLM no esta confirmado con este codigo personalizado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126M | 32.768 | Apache 2.0 | Checkpoint experimental con governor RoPE y CIxOpt |
| AxiomicLabs/GPT-X2-125M (base) | 125M aprox. | No disponible | No disponible en esta ficha | Modelo base del fine-tuning; arquitectura GPT-X2 |
| GPT-2 124M (OpenAI) | 124M | 1.024 | MIT (pesos) | Alternativa clasica de tamano equivalente, contexto mucho menor |
| Llama 3.2 1B | 1.000M | 131.072 (segun documentacion publica) | Llama 3.2 Community License | Modelo mas grande, orientado a produccion general |

Nota: los datos de modelos comparables se incluyen solo como referencia de categoria; no se dispone de resultados de benchmarks del checkpoint objeto de esta ficha que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card reconoce que puede inventar hechos, fechas, citas o detalles tecnicos.
- Idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto largo: ampliar la ventana a 32.768 tokens no garantiza razonamiento preciso a larga distancia.
- Experimental: el Symplectic Metric-RoPE Governor y el entrenamiento con CIxOpt son mecanismos experimentales y pueden producir comportamientos distintos a los baselines con AdamW.
- Seguridad: el comportamiento de seguridad no ha sido evaluado.
- Benchmarks: no se han publicado resultados de evaluacion.
- Herencia de limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Uso comercial: Apache 2.0 permite uso comercial, pero la model card advierte de que puede estar restringido por terminos del modelo original o de los datasets.
- No apto como autoridad unica en entornos de alto impacto: medicina, derecho, finanzas, emergencias, seleccion de personal, infraestructura critica, vigilancia u operaciones autonomas de ciberseguridad.
- Sensibilidad al formato del prompt: puede variar segun el formato de entrada.
- Revisar siempre las salidas generadas antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio o paper adicionales: no disponible en la informacion proporcionada.
