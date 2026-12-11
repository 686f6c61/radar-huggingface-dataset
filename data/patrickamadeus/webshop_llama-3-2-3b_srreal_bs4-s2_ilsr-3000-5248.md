# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3000.5248 es un fine-tuning del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 3.000 de un entrenamiento planificado de 5.248 pasos, dentro de una ejecucion identificada como srrws_s2, brazo SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un ajuste orientado a tareas del entorno WebShop (compra simulada en tienda online), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.606 millones de parametros, con licencia Llama 3.2. El repositorio incluye unicamente los pesos en formato safetensors (7,2 GB), mientras que el estado del optimizador permanece en la maquina de entrenamiento. La carpeta resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es fundamentalmente experimental: se trata de un artefacto de investigacion reproducible, no de un modelo listo para produccion. No tiene descargas ni likes, no declara pipeline ni idiomas soportados, y su model card es minima. Resulta util para quien quiera reproducir o auditar el proceso de entrenamiento descrito en el repositorio asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Llama-3.2-3B-Instruct es 131.072 tokens, no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni AWQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como se distribuye en el modelo base de Meta. El fine-tuning no modifica la topologia, solo los pesos. El checkpoint publicado corresponde al paso 3.000 de un schedule de 5.248 pasos, con un batch size aparente de 4 y 2 (segun la nomenclatura bs4-s2 del identificador), aunque estos detalles no se detallan en la model card.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. El nombre del modelo apunta a un entrenamiento sobre el entorno WebShop, pero no hay confirmacion explicita. La innovacion tecnica declarada es la reproducibilidad: el repositorio incluye configuracion exacta, hashes de dataset y commit de git en la carpeta resume/, lo que permite auditar el proceso. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo original.
- Soporte de tool calling y function calling: no confirmado para este fine-tuning; el modelo base lo soporta parcialmente, pero no hay evidencia de que se haya preservado.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el nombre sugiere entrenamiento para tareas de agente en WebShop, pero la model card no lo detalla.
- Capacidades multilingues: no disponibles; el modelo base soporta varios idiomas, pero no se declara para este checkpoint.
- Capacidad especial: checkpoint intermedio de investigacion, no un modelo final. No se declara modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o auditar el entrenamiento descrito en el repositorio imagined-experience, gracias a la carpeta resume/ con configuracion y hashes.
- Estudio de la evolucion del fine-tuning: al ser un paso intermedio (3.000 de 5.248), sirve para analizar como cambian las capacidades del modelo a lo largo del entrenamiento.
- Evaluacion de agentes en entornos simulados: si el entrenamiento esta orientado a WebShop, puede emplearse para probar politicas de compra en un entorno de tienda online simulado, aunque sin garantias de rendimiento.
- Base para comparativas de checkpoints: util para contrastar el paso 3.000 con el modelo base o con el checkpoint final, midiendo degradacion o mejora en tareas concretas.
- Docencia y formacion: ejemplo practico de fine-tuning reproducible con Llama 3.2, adecuado para talleres sobre entrenamiento y versionado de modelos.
- Pruebas de infraestructura de despliegue: al ser un modelo de 3.600 millones de parametros en safetensors, sirve para validar pipelines de carga y serving (vLLM, TGI) antes de usar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican pesos cuantizados, se podrian generar a partir de los safetensors).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3000.5248 | 3.606 M | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.606 M | 131.072 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, listo para produccion |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Gemma-2-2B-it | 2.610 M | 8.192 tokens | Gemma | Hugging Face | Alternativa de Google, contexto menor |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 3.000 de 5.248; no es un modelo final y su rendimiento puede ser inferior al del modelo base o al del checkpoint completo.
- Sin datos de evaluacion: no hay benchmarks, metricas ni ejemplos de uso que permitan estimar su calidad.
- Model card minima: no se declaran idiomas, pipeline, dataset ni proceso de alineacion, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; sin datos de alineacion especificos, no se puede descartar.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama-3.2-3B-Instruct.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue.
- Uso en produccion: no recomendado sin una evaluacion previa exhaustiva, dado que es un artefacto de investigacion con cero descargas y sin validacion externa.
- Estado del optimizador no incluido: no se puede reanudar el entrenamiento exactamente desde este repositorio sin la maquina original, aunque resume/ contiene la configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3000.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
