# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3500.5052 es un fine-tune del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.500 de un schedule de 5.052 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsq38_s2, brazo SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un ajuste orientado a la tarea WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma explicitamente.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer decoder-only de aproximadamente 3.606 millones de parametros con ventana de contexto de 128.000 tokens. No se trata de un modelo nuevo ni de una arquitectura innovadora, sino de un experimento de investigacion reproducible: el autor publica unicamente los pesos, manteniendo el estado del optimizador en la maquina de entrenamiento, y adjunta en la carpeta resume/ la configuracion exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada para produccion: cero descargas y cero likes en el momento de la consulta, ausencia de pipeline declarado y una model card minima. Resulta util como artefacto de reproducibilidad para quienes sigan la linea de investigacion del autor, no como modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basado en meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: transformer decoder-only con atencion por grupos (GQA), RoPE y tokenizador BPE de 128.000 entradas. El fine-tune no modifica la topologia; solo actualiza los pesos. El checkpoint publicado corresponde al paso 3.500 de un total de 5.052, con tamano de batch 4 y semilla o configuracion identificada como s2 en el nombre (bs4-s2). El identificador SRq38 y el brazo SRreal apuntan a una variante de un experimento de aprendizaje por refuerzo o de seleccion de respuestas, aunque la model card no detalla el algoritmo.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o alguna variante de optimizacion preferencial. El autor indica que la configuracion exacta, los hashes del dataset y el commit de git estan en la carpeta resume/ del repositorio, lo que permite reproducir el entrenamiento, pero esa informacion no se ha volcado en la model card. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, con las limitaciones propias de un modelo de 3B.
- Soporte de tool calling y function calling segun el formato de chat de Llama 3.2 Instruct.
- Capacidad de seguir instrucciones y mantener roles de sistema, usuario y asistente.
- Capacidades multilingues limitadas y no documentadas en esta ficha; el modelo base cubre principalmente ingles, con soporte parcial de aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- No se documenta modo thinking, vision ni audio en este fine-tune.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite retomar el entrenamiento desde el paso 3.500 usando la configuracion de resume/, util para validar resultados de la linea imagined-experience.
- Evaluacion comparativa de checkpoints intermedios: sirve para estudiar como evoluciona el rendimiento a lo largo del schedule de 5.052 pasos frente al checkpoint final.
- Agentes de navegacion web simulada: si el fine-tune esta orientado a WebShop, puede emplearse en entornos de benchmark de compra y navegacion con acciones discretas, aunque requiere validacion previa.
- Prototipado de asistentes conversacionales en local: al ser un modelo de 3B, cabe en GPUs de consumo y permite iterar rapidamente en tareas de instruccion general.
- Generacion de codigo en entornos con recursos limitados: util para autocompletado o generacion de scripts en pipelines internos, con revision humana obligatoria.
- Base para nuevos fine-tunes: al estar bajo licencia Llama 3.2, puede servir como punto de partida para ajustes especificos en dominios concretos.
- Educacion e investigacion: analisis de como el ajuste fino sobre el modelo base afecta a las capacidades originales, comparando respuestas antes y despues del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits (GGUF Q4_K_M), en torno a 2,5 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al no incluir configuracion de cuantizacion, sera necesario convertir los safetensors a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3500.5052 | 3.606 M | no disponible (base 128.000) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 | MIT | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en razonamiento |

## Limitaciones y advertencias

- Modelo de investigacion sin validacion externa: cero descargas y cero likes, sin benchmarks ni evaluaciones publicadas.
- Checkpoint intermedio (paso 3.500 de 5.052): no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al checkpoint completo.
- Model card minima: no se documentan datos de entrenamiento, hiperparametros, composicion del dataset ni evaluaciones de sesgo.
- Riesgo de alucinacion inherente a los modelos de 3B, agravado por la falta de evaluacion especifica del fine-tune.
- Idiomas no declarados: se desconoce si el ajuste ha degradado el soporte multilingue del modelo base.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribucion, limites de usuarios mensuales para determinados supuestos y cumplimiento de la politica de uso aceptable); es necesario revisar el texto completo antes de desplegar.
- Sin garantias de produccion: no hay informacion sobre estabilidad, latencia ni comportamiento en entornos reales.
- El estado del optimizador no se publica, por lo que la reproducibilidad completa depende de la configuracion en resume/ y del entorno de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
