# Soundsus/LFM3-1.7B-60-Aditional-Languages-Finetune

## Resumen

LFM3-1.7B-60-Aditional-Languages-Finetune es un ajuste fino del modelo LFM3 de 1.700 millones de parametros (desarrollado originalmente por Liquid AI) realizado por el usuario Soundsus, orientado a ampliar la cobertura de idiomas mediante entrenamiento continuado sobre datos de Wikipedia en decenas de lenguas. El autor publica el modelo principalmente en formato GGUF para su uso con llama.cpp, junto con pesos en safetensors.

Se trata, segun la propia model card, de un intento fallido: el autor advierte explicitamente de que el modelo acabo generando texto incoherente ("jibberish") en muchos idiomas. Esta advertencia es el dato mas relevante para cualquier evaluacion, ya que invalida su uso en produccion para tareas multilingues.

El interes de esta ficha es, por tanto, documental y de aprendizaje: ilustra los riesgos de los ajustes finos de continual pre-training sobre corpus enciclopedicos y sirve como caso de estudio de un experimento de expansion linguistica que no alcanzo los objetivos previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM3 de Liquid AI; detalles no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K_L, Q3_K_M, Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | no disponible (objetivo: 60 idiomas adicionales; resultados deficientes segun el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de LFM3, la familia de modelos de Liquid AI, de la que se heredan la arquitectura transformer y el tokenizador. Sobre esa base se aplico un proceso de continual pre-training (CPT) con datos de Wikipedia en multiples idiomas, segun se deduce de los nombres de los archivos publicados (por ejemplo, `LFM3-1.7B-CPT-Wikipedia-Languages.Q4_K_M.gguf`). No se dispone de informacion sobre el numero de tokens utilizados, la composicion exacta del dataset, la mezcla de idiomas ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La conversion a GGUF se realizo con Unsloth, y los archivos resultantes estan pensados para ejecutarse con llama.cpp mediante `llama-cli` (texto) o `llama-mtmd-cli` (multimodal). No se documentan innovaciones tecnicas adicionales ni detalles sobre la estrategia de entrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada de la base LFM3.
- El objetivo declarado era ampliar la cobertura a 60 idiomas adicionales mediante datos de Wikipedia.
- Soporte de plantillas de chat mediante el flag `--jinja` en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Advertencia: el autor indica que el modelo produce texto incoherente en muchos idiomas, por lo que las capacidades multilingues no son fiables.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Estudio de caso sobre continual pre-training: analizar por que un ajuste fino con datos de Wikipedia en 60 idiomas puede degradar la coherencia linguistica, comparando las salidas del modelo base y las de este ajuste.
- Experimentacion docente en cursos de NLP: usar el modelo como ejemplo de buenas practicas de evaluacion multilingue antes de publicar un checkpoint.
- Pruebas de pipeline GGUF: verificar la integracion de modelos GGUF con llama.cpp y Unsloth en entornos de laboratorio.
- Evaluacion de tecnicas de cuantizacion: comparar el comportamiento de las variantes Q2_K_L a Q8_0 sobre un modelo pequeno de 1.7B en tareas controladas.
- Investigacion sobre olvido catastrofico: medir la degradacion de capacidades del modelo base tras el CPT con datos enciclopedicos.
- Reproduccion de experimentos: replicar el flujo de conversion a GGUF con Unsloth como referencia para otros proyectos.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion real que requiera coherencia linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en Q2_K_L, 1,5 GB en Q4_K_M y 2,5 GB en Q8_0, considerando los 1.7B parametros y el overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (previa importacion del GGUF), servidores compatibles con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| LFM3-1.7B-60-Aditional-Languages-Finetune | 1,7B | no disponible | no disponible | Ajuste fallido segun el autor |
| LFM3-1.7B (base, Liquid AI) | 1,7B | no disponible | no disponible | Modelo base de referencia |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | Alternativa multilingue consolidada |
| Llama 3.2-1B | 1,2B | 128K | Llama 3.2 Community License | Alternativa ligera con amplia cobertura |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo genera texto incoherente en muchos idiomas; no debe usarse en produccion.
- Riesgo elevado de alucinacion y de degradacion del lenguaje tras el continual pre-training.
- No hay informacion sobre la licencia, lo que impide determinar si el uso comercial esta permitido.
- No se documentan sesgos conocidos, pero los datos de Wikipedia introducen sesgos enciclopedicos y de cobertura desigual entre idiomas.
- El contexto maximo no esta documentado.
- La calidad de las cuantizaciones bajas (Q2_K_L) puede agravar aun mas la perdida de coherencia.
- Modelo con 0 likes y 568 descargas, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soundsus/LFM3-1.7B-60-Aditional-Languages-Finetune
- Unsloth (herramienta de conversion a GGUF): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
